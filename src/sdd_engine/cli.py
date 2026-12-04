#!/usr/bin/env python3
"""SDD Engine - a Kilo-native, dependency-free reimplementation of GitHub Spec Kit.

Stdlib only. Manages project scaffolds, template composition, extensions,
presets, workflows, overlays, bundles, catalogs, auth, artifacts and runs.

Engine version 1.0.0. Upstream assets vendored from github/spec-kit
commit f61648db96b5ac5eb65a54577865dafc2c830a7c under MIT (see ../../LICENSE).
"""

from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import UTC, datetime
from pathlib import Path

from .paths import resolve_paths

ENGINE_VERSION = "1.0.0"
SCHEMA_VERSION = "1.0"

SKILL_ROOT, ASSETS, MODES = resolve_paths()
STATE_VERSION = 1

EXIT_OK = 0
EXIT_ERROR = 1
EXIT_USAGE = 2
EXIT_PAUSED = 3
EXIT_AGENT = 4
EXIT_APPROVAL = 5

SAFE_ID = re.compile(r"^[a-z0-9][a-z0-9-]*$")
RESERVED_IDS = {
    "overlays",
    "runs",
    "steps",
    "templates",
    "scripts",
    "memory",
    "extensions",
    "presets",
    "workflows",
    "bundles",
    "bugs",
    "assessments",
    "manifests",
    "catalogs",
    "functions",
}


# --------------------------------------------------------------------------
# basic utilities
# --------------------------------------------------------------------------
def now() -> str:
    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def die(message: str, code: int = EXIT_ERROR) -> None:
    print(json.dumps({"error": message}))
    sys.exit(code)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(text, encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def write_json(path: Path, obj: object) -> None:
    write_text(path, json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def read_json(path: Path, default=None):
    if not path.exists():
        return default
    try:
        return json.loads(read_text(path))
    except (OSError, ValueError) as exc:
        die(f"unreadable json {path}: {exc}")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def slugify(text: str, limit: int = 4) -> str:
    words = re.findall(r"[a-z0-9]+", text.lower())
    stop = {
        "the",
        "a",
        "an",
        "to",
        "for",
        "of",
        "in",
        "on",
        "at",
        "by",
        "with",
        "from",
        "is",
        "are",
        "was",
        "were",
        "be",
        "have",
        "has",
        "had",
        "do",
        "does",
        "did",
        "will",
        "would",
        "should",
        "could",
        "can",
        "may",
        "add",
        "get",
        "set",
        "my",
        "your",
        "our",
        "their",
        "want",
        "need",
    }
    picked = [w for w in words if w not in stop and len(w) >= 3][:limit]
    if not picked:
        picked = words[:limit]
    return "-".join(picked) or "feature"


def safe_id(value: str, what: str = "id") -> str:
    if not isinstance(value, str) or not SAFE_ID.match(value) or value in RESERVED_IDS:
        die(f"invalid {what}: {value!r} (lowercase letters, digits, hyphens only)")
    return value


def project_root(arg: str | None, must_exist: bool = True) -> Path:
    if arg:
        root = Path(arg).expanduser().resolve()
        if must_exist and not root.is_dir():
            die(f"project root not found: {root}")
        return root
    env = os.environ.get("SDD_PROJECT_ROOT")
    if env:
        return Path(env).expanduser().resolve()
    cur = Path.cwd().resolve()
    for candidate in [cur, *cur.parents]:
        if (candidate / ".specify").is_dir():
            return candidate
    if must_exist:
        die("not an SDD/`.specify` project (run `init` first or pass --root)")
    return cur


def is_project(root: Path) -> bool:
    return (root / ".specify" / "state.json").is_file()


# --------------------------------------------------------------------------
# minimal YAML (fallback when PyYAML is unavailable)
# --------------------------------------------------------------------------
def _scalar(text: str):
    t = text.strip()
    if t == "":
        return None
    if t in ("null", "~"):
        return None
    if t.lower() in ("true", "false"):
        return t.lower() == "true"
    if re.fullmatch(r"-?\d+", t):
        return int(t)
    if re.fullmatch(r"-?\d+\.\d+", t):
        return float(t)
    if (t.startswith('"') and t.endswith('"')) or (t.startswith("'") and t.endswith("'")):
        body = t[1:-1]
        if t.startswith('"'):
            body = body.replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")
        return body
    if t.startswith("[") and t.endswith("]"):
        inner = t[1:-1].strip()
        if not inner:
            return []
        parts, buf, quote = [], "", None
        for ch in inner:
            if quote:
                buf += ch
                if ch == quote:
                    quote = None
            elif ch in "\"'":
                quote = ch
                buf += ch
            elif ch == ",":
                parts.append(buf.strip())
                buf = ""
            else:
                buf += ch
        if buf.strip():
            parts.append(buf.strip())
        return [_scalar(p) for p in parts]
    return t


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def load_yaml_fallback(text: str):
    raw = [ln.rstrip("\r\n") for ln in text.replace("\t", "  ").splitlines()]
    lines = [
        (i, _indent(ln), ln.strip())
        for i, ln in enumerate(raw)
        if ln.strip() and not ln.strip().startswith("#")
    ]

    def block(pos: int, indent: int):
        if pos >= len(lines):
            return {}, pos
        if lines[pos][1] < indent:
            return {}, pos
        if lines[pos][2].startswith("- "):
            return seq(pos, indent)
        return mapping(pos, indent)

    def seq(pos: int, indent: int):
        items = []
        while pos < len(lines):
            _, ind, text = lines[pos]
            if ind < indent or not text.startswith("-"):
                break
            if ind > indent:
                break
            rest = text[1:].strip()
            pos += 1
            if rest == "":
                value, pos = block(pos, indent + 2)
                items.append(value)
                continue
            if ":" in rest and not rest.startswith(("http://", "https://")):
                key, _, tail = rest.partition(":")
                item = {}
                if tail.strip():
                    item[key.strip()] = _scalar(tail)
                else:
                    value, pos = block(pos, indent + 2)
                    item[key.strip()] = value
                # continuation keys of same item
                while (
                    pos < len(lines)
                    and lines[pos][1] > indent
                    and not lines[pos][2].startswith("- ")
                ):
                    k2, _, t2 = lines[pos][2].partition(":")
                    if not _:
                        break
                    pos += 1
                    if t2.strip():
                        item[k2.strip()] = _scalar(t2)
                    else:
                        value, pos = block(pos, lines[pos - 1][1] + 2)
                        item[k2.strip()] = value
                items.append(item)
            else:
                items.append(_scalar(rest))
        return items, pos

    def mapping(pos: int, indent: int):
        obj = {}
        while pos < len(lines):
            _, ind, text = lines[pos]
            if ind < indent:
                break
            if ind > indent:
                pos += 1
                continue
            if text.startswith("- "):
                break
            key, sep, tail = text.partition(":")
            if not sep:
                pos += 1
                continue
            key = key.strip()
            pos += 1
            if tail.strip() in ("|", ">"):
                buf = []
                while pos < len(lines) and lines[pos][1] > indent:
                    buf.append(lines[pos][2])
                    pos += 1
                obj[key] = "\n".join(buf) + ("\n" if tail.strip() == "|" else "")
            elif tail.strip():
                obj[key] = _scalar(tail)
            else:
                if pos < len(lines) and lines[pos][1] > indent:
                    value, pos = block(pos, lines[pos][1])
                else:
                    value = {}
                obj[key] = value
        return obj, pos

    result, _ = block(0, 0 if not lines else lines[0][1])
    return result if isinstance(result, dict | list) else {}


def load_yaml(path: Path):
    try:
        import yaml  # type: ignore

        with path.open("r", encoding="utf-8") as fh:
            return yaml.safe_load(fh) or {}
    except ImportError:
        return load_yaml_fallback(read_text(path))
    except OSError as exc:
        die(f"cannot read {path}: {exc}")


def load_yaml_text(text: str):
    try:
        import yaml  # type: ignore

        return yaml.safe_load(text) or {}
    except ImportError:
        return load_yaml_fallback(text)


# --------------------------------------------------------------------------
# state and manifests
# --------------------------------------------------------------------------
def state_path(root: Path) -> Path:
    return root / ".specify" / "state.json"


def default_state() -> dict:
    return {
        "schema_version": SCHEMA_VERSION,
        "engine_version": ENGINE_VERSION,
        "created_at": now(),
        "updated_at": now(),
        "integration": {"default": "kilocode", "installed": ["kilocode"]},
        "features": {"active": None, "items": []},
        "counters": {"feature": 0},
        "installed": {
            "extensions": {},
            "presets": {},
            "workflows": {},
            "bundles": {},
            "steps": {},
            "functions": {},
        },
        "hooks": {},
        "settings": {"network": True, "auto_execute_hooks": True},
        "catalogs": {},
    }


def load_state(root: Path, required: bool = True) -> dict:
    path = state_path(root)
    if not path.exists():
        if required:
            die("not an SDD project: .specify/state.json missing (run `init`)")
        return default_state()
    st = read_json(path, {})
    st.setdefault("installed", {})
    for kind in ("extensions", "presets", "workflows", "bundles", "steps", "functions"):
        st["installed"].setdefault(kind, {})
    st.setdefault("hooks", {})
    st.setdefault("settings", {"network": True, "auto_execute_hooks": True})
    st.setdefault("catalogs", {})
    st.setdefault("features", {"active": None, "items": []})
    return st


def save_state(root: Path, st: dict) -> None:
    st["updated_at"] = now()
    write_json(state_path(root), st)
    sync_extensions_yml(root, st)


def sync_extensions_yml(root: Path, st: dict) -> None:
    lines = ["# Managed by SDD Engine. Upstream Spec Kit compatibility file.", ""]
    lines.append("installed:")
    ids = sorted(st["installed"]["extensions"])
    if ids:
        for item in ids:
            lines.append(f"  - {item}")
    else:
        lines.append("  []")
    lines.append("")
    lines.append("settings:")
    lines.append(
        f"  auto_execute_hooks: {'true' if st['settings'].get('auto_execute_hooks') else 'false'}"
    )
    lines.append("")
    lines.append("hooks:")
    any_hook = False
    for event in sorted(st.get("hooks", {})):
        entries = st["hooks"][event]
        if not entries:
            continue
        any_hook = True
        lines.append(f"  {event}:")
        for hook in entries:
            lines.append(f"    - extension: {hook['extension']}")
            lines.append(f"      command: {hook['command']}")
            lines.append(f"      enabled: {'true' if hook.get('enabled', True) else 'false'}")
            lines.append(f"      optional: {'true' if hook.get('optional', True) else 'false'}")
            if hook.get("prompt"):
                lines.append(f"      prompt: {json.dumps(hook['prompt'])}")
            if hook.get("description"):
                lines.append(f"      description: {json.dumps(hook['description'])}")
            if hook.get("priority"):
                lines.append(f"      priority: {hook['priority']}")
    if not any_hook:
        lines.append("  {}")
    write_text(root / ".specify" / "extensions.yml", "\n".join(lines) + "\n")


def ensure_dirs(root: Path) -> None:
    for rel in (
        ".specify",
        ".specify/memory",
        ".specify/templates",
        ".specify/scripts",
        ".specify/manifests",
        ".specify/manifests/extensions",
        ".specify/manifests/presets",
        ".specify/manifests/workflows",
        ".specify/manifests/bundles",
        ".specify/extensions",
        ".specify/presets",
        ".specify/workflows",
        ".specify/overlays",
        ".specify/steps",
        ".specify/functions",
        ".specify/bugs",
        ".specify/assessments",
        ".specify/.cache",
        ".kilo/commands",
        "specs",
    ):
        (root / rel).mkdir(parents=True, exist_ok=True)


# --------------------------------------------------------------------------
# manifests
# --------------------------------------------------------------------------
def manifest_file(src: Path, kind: str) -> Path | None:
    names = {
        "extension": ["extension.yml", "extension.yaml"],
        "preset": ["preset.yml", "preset.yaml"],
        "workflow": ["workflow.yml", "workflow.yaml"],
        "bundle": ["bundle.yml", "bundle.yaml"],
        "step": ["step.yml", "step.yaml"],
    }[kind]
    for name in names:
        if (src / name).is_file():
            return src / name
    return None


def load_manifest(src: Path, kind: str) -> dict:
    path = manifest_file(src, kind)
    if path is None:
        die(f"{kind} manifest not found in {src}")
    data = load_yaml(path)
    if not isinstance(data, dict):
        die(f"{kind} manifest is not a mapping: {path}")
    return data


def manifest_root(data: dict, kind: str) -> dict:
    if kind == "step":
        return data.get("step") or data
    return data.get(kind)


def validate_manifest(data: dict, kind: str) -> dict:
    root = manifest_root(data, kind)
    if not isinstance(root, dict):
        die(f"invalid {kind} manifest: missing '{kind}' block")
    sid = root.get("id")
    if not isinstance(sid, str) or not sid:
        die(f"invalid {kind} manifest: missing id")
    safe_id(sid, f"{kind} id")
    version = str(root.get("version", "0.0.0"))
    if kind == "extension":
        provides = data.get("provides") or {}
        cmds = provides.get("commands") or []
        for cmd in cmds:
            if not cmd.get("name") or not cmd.get("file"):
                die(f"extension {sid}: command needs name and file")
            if not (data.get("__src__") and (Path(data["__src__"]) / cmd["file"]).is_file()):
                die(f"extension {sid}: command file missing: {cmd['file']}")
        hooks = data.get("hooks") or {}
        for event, decls in hooks.items():
            decl_list = decls if isinstance(decls, list) else [decls]
            for decl in decl_list:
                if not isinstance(decl, dict) or not decl.get("command"):
                    die(f"extension {sid}: hook {event} needs command")
    if kind == "preset":
        provides = data.get("provides") or {}
        for tpl in provides.get("templates") or []:
            if not tpl.get("name") or not tpl.get("file"):
                die(f"preset {sid}: template needs name and file")
            if not (Path(data["__src__"]) / tpl["file"]).is_file():
                die(f"preset {sid}: template file missing: {tpl['file']}")
        for cmd in provides.get("commands") or []:
            if not cmd.get("name") or not cmd.get("file"):
                die(f"preset {sid}: command needs name and file")
            if not (Path(data["__src__"]) / cmd["file"]).is_file():
                die(f"preset {sid}: command file missing: {cmd['file']}")
    if kind in ("workflow", "bundle", "step"):
        # structure checks are performed by their engines
        pass
    return {"id": sid, "version": version, "name": str(root.get("name") or sid)}


# --------------------------------------------------------------------------
# template + command composition
# --------------------------------------------------------------------------
def _layers(root: Path, st: dict):
    """Return ordered layers: core, extensions, presets, project (last wins)."""
    layers = [{"layer": "core", "id": None, "priority": 1000, "path": ASSETS}]
    for eid, rec in sorted(
        st["installed"]["extensions"].items(), key=lambda kv: (kv[1].get("priority", 10), kv[0])
    ):
        if rec.get("enabled", True):
            layers.append(
                {
                    "layer": "extension",
                    "id": eid,
                    "priority": rec.get("priority", 10),
                    "path": root / ".specify" / "extensions" / eid,
                    "manifest": rec.get("manifest", {}),
                }
            )
    for pid, rec in sorted(
        st["installed"]["presets"].items(), key=lambda kv: (kv[1].get("priority", 10), kv[0])
    ):
        if rec.get("enabled", True):
            layers.append(
                {
                    "layer": "preset",
                    "id": pid,
                    "priority": rec.get("priority", 10),
                    "path": root / ".specify" / "presets" / pid,
                    "manifest": rec.get("manifest", {}),
                }
            )
    return layers


def _contributions(layer: dict, kind: str):
    if layer["layer"] == "core":
        base = ASSETS / ("templates" if kind == "template" else "commands")
        return [(p.stem, p, "replace") for p in sorted(base.glob("*.md"))]
    manifest = layer.get("manifest") or {}
    provides = manifest.get("provides") or {}
    entries = []
    if kind == "command":
        entries += [e for e in (provides.get("commands") or []) if isinstance(e, dict)]
        entries += [
            e
            for e in (provides.get("templates") or [])
            if isinstance(e, dict) and str(e.get("type", "")).lower() == "command"
        ]
    else:
        entries += [
            e
            for e in (provides.get("templates") or [])
            if isinstance(e, dict) and str(e.get("type", "")).lower() != "command"
        ]
        entries += [
            e
            for e in (provides.get("commands") or [])
            if isinstance(e, dict) and str(e.get("type", "")).lower() == "template"
        ]
    out = []
    for entry in entries:
        out.append(
            (
                entry.get("name"),
                layer["path"] / entry["file"],
                str(entry.get("strategy", "replace")).lower(),
            )
        )
    return out


def resolve_artifact(
    root: Path, st: dict, kind: str, name: str, include_hidden: bool = False
) -> dict:
    """Compose a template or command by layer precedence."""
    core_name = name
    if kind == "template" and not core_name.endswith("-template"):
        core_name = core_name
    candidates = {name, core_name}
    if "." in name:
        bare = name.rsplit(".", 1)[-1]
        candidates |= {
            bare,
            "speckit." + name.split(".", 1)[1]
            if name.startswith("sdd.")
            else "sdd." + name.split(".", 1)[1],
        }
    else:
        candidates |= {"speckit." + name, "sdd." + name}
    sources = []
    for layer in _layers(root, st):
        for cname, path, strategy in _contributions(layer, kind):
            if cname in candidates:
                sources.append(
                    {
                        "layer": layer["layer"],
                        "id": layer.get("id"),
                        "path": path,
                        "strategy": strategy,
                        "priority": layer.get("priority", 1000),
                    }
                )
    override = (
        root
        / ".specify"
        / ("templates" if kind == "template" else "commands")
        / "overrides"
        / f"{name}.md"
    )
    if override.is_file():
        sources.append(
            {"layer": "project", "id": None, "path": override, "strategy": "replace", "priority": 0}
        )
    if not sources:
        die(f"unknown {kind}: {name}")
    content = ""
    stack = []
    for src in sources:
        try:
            text = read_text(src["path"])
        except OSError as exc:
            die(f"cannot read {src['path']}: {exc}")
        strategy = src["strategy"]
        if strategy == "replace" or content == "":
            content = text
        elif strategy == "prepend":
            content = text.rstrip() + "\n\n" + content.lstrip()
        elif strategy == "append":
            content = content.rstrip() + "\n\n" + text.lstrip()
        elif strategy == "wrap":
            token = "{{CORE}}" if "{{CORE}}" in text else "{{SPECKIT_WRAP}}"
            if token not in text:
                die(f"{kind} {name}: wrap layer {src['path']} lacks {token}")
            content = text.replace(token, content)
        else:
            die(f"{kind} {name}: unknown strategy {strategy}")
        stack.append({k: (str(v) if isinstance(v, Path) else v) for k, v in src.items()})
    return {"name": name, "kind": kind, "content": content, "stack": stack}


def render_command(src: Path, dest: Path, description: str) -> dict:
    text = read_text(src)
    text = text.replace("speckit.", "sdd.").replace("/speckit-", "/sdd-")
    text = text.replace("__SPECKIT_", "__SDD_")
    front = "---\n"
    if description:
        front += f"description: {json.dumps(description)}\n"
    front += "---\n\n"
    if text.lstrip().startswith("---"):
        text = text.lstrip()
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4 :].lstrip("\n")
    write_text(dest, front + text)
    return {"path": str(dest), "sha256": sha256_file(dest)}


# --------------------------------------------------------------------------
# sources: local, url, catalog, zip
# --------------------------------------------------------------------------
def _safe_extract(zip_path: Path, dest: Path) -> None:
    dest.mkdir(parents=True, exist_ok=True)
    base = dest.resolve()
    with zipfile.ZipFile(zip_path) as zf:
        if len(zf.infolist()) > 512:
            die("archive has too many entries")
        for info in zf.infolist():
            name = info.filename
            if name.startswith("/") or ".." in Path(name).parts:
                die(f"unsafe archive member: {name}")
            target = (dest / name).resolve()
            if base not in target.parents and target != base:
                die(f"archive escapes destination: {name}")
            zf.extract(info, dest)


def _download(url: str, dest: Path, limit: int = 50 * 1024 * 1024) -> None:
    headers = {"User-Agent": f"sdd-engine/{ENGINE_VERSION}"}
    headers.update(auth_headers(url))
    req = urllib.request.Request(url, headers=headers)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(req, timeout=30) as resp:
        total = 0
        with dest.open("wb") as fh:
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                total += len(chunk)
                if total > limit:
                    die("download exceeds size limit")
                fh.write(chunk)


def _materialize(source: str, kind: str, cache: Path) -> tuple[Path, bool]:
    """Return (directory containing the component, temporary?)."""
    p = Path(source).expanduser()
    if p.exists() and p.is_dir():
        return p.resolve(), False
    if p.exists() and p.is_file():
        tmp = cache / f"{kind}-{sha256_file(p)[:12]}"
        if tmp.exists():
            shutil.rmtree(tmp)
        tmp.mkdir(parents=True)
        if zipfile.is_zipfile(p):
            _safe_extract(p, tmp)
        else:
            die(f"unsupported local archive: {p}")
        return _find_manifest_dir(tmp, kind), True
    if re.match(r"^https?://", source):
        tmp = cache / f"{kind}-{hashlib.sha256(source.encode()).hexdigest()[:12]}"
        if tmp.exists():
            shutil.rmtree(tmp)
        tmp.mkdir(parents=True)
        archive = tmp / "download.zip"
        _download(source, archive)
        _safe_extract(archive, tmp / "root")
        return _find_manifest_dir(tmp / "root", kind), True
    die(f"source not found: {source}")


def _find_manifest_dir(base: Path, kind: str) -> Path:
    for candidate in [base, *[p for p in base.iterdir() if p.is_dir()]]:
        if manifest_file(candidate, kind):
            return candidate
    die(f"no {kind} manifest found under {base}")


# --------------------------------------------------------------------------
# installers
# --------------------------------------------------------------------------
def _record(root: Path, kind: str, sid: str, record: dict) -> None:
    write_json(root / ".specify" / "manifests" / f"{kind}s" / f"{sid}.json", record)


def install_component(
    root: Path, st: dict, kind: str, source: str, priority: int = 10, force: bool = False
) -> dict:
    cache = root / ".specify" / ".cache" / "downloads"
    cache.mkdir(parents=True, exist_ok=True)
    src, temporary = _materialize(source, kind, cache)
    data = load_manifest(src, kind)
    data["__src__"] = str(src)
    info = validate_manifest(data, kind)
    sid = info["id"]
    target = {
        "extension": root / ".specify" / "extensions" / sid,
        "preset": root / ".specify" / "presets" / sid,
        "workflow": root / ".specify" / "workflows" / sid,
        "bundle": root / ".specify" / "bundles" / sid,
        "step": root / ".specify" / "steps" / sid,
        "function": root / ".specify" / "functions" / sid,
    }[kind]
    existing = st["installed"][kind + "s"].get(sid)
    if existing and not force:
        die(f"{kind} '{sid}' already installed (use --force to replace)")
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(src, target)
    record = {
        "id": sid,
        "version": info["version"],
        "name": info["name"],
        "kind": kind,
        "enabled": True,
        "priority": int(priority),
        "source": source if not temporary else "archive",
        "installed_at": now(),
        "path": str(target.relative_to(root)),
        "manifest": {k: v for k, v in data.items() if k != "__src__"},
        "files": {},
        "commands": [],
    }
    for file in target.rglob("*"):
        if file.is_file():
            record["files"][str(file.relative_to(target))] = sha256_file(file)
    if kind == "extension":
        record["commands"] = _render_extension_commands(root, target, data)
        _register_hooks(st, sid, data)
    st["installed"][kind + "s"][sid] = record
    _record(root, kind, sid, record)
    if temporary:
        shutil.rmtree(src, ignore_errors=True)
    return record


def _render_extension_commands(root: Path, target: Path, data: dict) -> list:
    rendered = []
    commands_dir = root / ".kilo" / "commands"
    commands_dir.mkdir(parents=True, exist_ok=True)
    for cmd in (data.get("provides") or {}).get("commands", []) or []:
        name = str(cmd["name"]).replace("speckit.", "sdd.")
        dest = commands_dir / f"{name}.md"
        out = render_command(target / cmd["file"], dest, cmd.get("description", ""))
        rendered.append(
            {"name": name, "file": str(dest.relative_to(root)), "sha256": out["sha256"]}
        )
    return rendered


def _register_hooks(st: dict, sid: str, data: dict) -> None:
    hooks = data.get("hooks") or {}
    for event, decls in hooks.items():
        decl_list = decls if isinstance(decls, list) else [decls]
        for decl in decl_list:
            if not isinstance(decl, dict):
                continue
            st["hooks"].setdefault(event, []).append(
                {
                    "extension": sid,
                    "command": str(decl.get("command", "")).replace("speckit.", "sdd."),
                    "enabled": bool(decl.get("enabled", True)),
                    "optional": bool(decl.get("optional", True)),
                    "prompt": decl.get("prompt"),
                    "description": decl.get("description"),
                    "priority": decl.get("priority", 10),
                }
            )


def remove_component(root: Path, st: dict, kind: str, sid: str, force: bool = False) -> dict:
    key = kind + "s"
    rec = st["installed"][key].get(sid)
    if not rec:
        die(f"{kind} '{sid}' is not installed")
    removed, skipped = [], []
    for rel, digest in rec.get("files", {}).items():
        path = root / rec["path"] / rel
        if not path.exists():
            continue
        if sha256_file(path) != digest and not force:
            skipped.append(str(path.relative_to(root)))
            continue
        path.unlink()
        removed.append(str(path.relative_to(root)))
    for cmd in rec.get("commands", []):
        path = root / cmd["file"]
        if path.exists():
            if sha256_file(path) != cmd["sha256"] and not force:
                skipped.append(cmd["file"])
                continue
            path.unlink()
            removed.append(cmd["file"])
        hook_cmd = cmd["name"]
        for event in list(st["hooks"]):
            st["hooks"][event] = [
                h
                for h in st["hooks"][event]
                if not (h["extension"] == sid and h["command"] == hook_cmd)
            ]
    base = root / rec["path"]
    if base.exists():
        for child in sorted(base.rglob("*"), reverse=True):
            if child.is_dir():
                try:
                    child.rmdir()
                except OSError:
                    pass
        try:
            base.rmdir()
        except OSError:
            pass
    if kind == "extension":
        st["hooks"] = {e: [h for h in hs if h["extension"] != sid] for e, hs in st["hooks"].items()}
    del st["installed"][key][sid]
    manifest = root / ".specify" / "manifests" / key / f"{sid}.json"
    if manifest.exists():
        manifest.unlink()
    return {"removed": removed, "skipped": skipped, "id": sid, "kind": kind}


def refresh_component(root: Path, st: dict, kind: str, sid: str) -> dict:
    rec = st["installed"][kind + "s"].get(sid)
    if not rec:
        die(f"{kind} '{sid}' is not installed")
    if kind == "extension":
        data = rec["manifest"]
        target = root / rec["path"]
        rec["commands"] = _render_extension_commands(root, target, data)
        st["hooks"] = {e: [h for h in hs if h["extension"] != sid] for e, hs in st["hooks"].items()}
        _register_hooks(st, sid, data)
        rec["files"] = {
            str(p.relative_to(target)): sha256_file(p) for p in target.rglob("*") if p.is_file()
        }
        _record(root, kind, sid, rec)
    return rec


# --------------------------------------------------------------------------
# catalog + auth
# --------------------------------------------------------------------------
_RAW = "https://raw.githubusercontent.com/github/spec-kit/main"


def _cat(component: str) -> list:
    return [
        {
            "id": "spec-kit-official",
            "install_allowed": True,
            "url": f"{_RAW}/{component}/catalog.json",
        },
        {
            "id": "spec-kit-community",
            "install_allowed": False,
            "url": f"{_RAW}/{component}/catalog.community.json",
        },
    ]


DEFAULT_CATALOGS = {
    "extension": _cat("extensions"),
    "preset": _cat("presets"),
    "workflow": _cat("workflows"),
    "bundle": _cat("bundles"),
    "integration": _cat("integrations"),
    "step": [],
}


def catalogs_config(root: Path, st: dict) -> dict:
    if not st.get("catalogs"):
        st["catalogs"] = {k: list(v) for k, v in DEFAULT_CATALOGS.items()}
    return st["catalogs"]


def auth_paths() -> list[Path]:
    return [
        Path.home() / ".specify" / "auth.json",
        Path.home() / ".config" / "kilo" / "sdd-engine" / "auth.json",
    ]


def load_auth() -> dict:
    merged = {"providers": []}
    for path in reversed(auth_paths()):  # lowest precedence first
        if path.is_file():
            try:
                data = json.loads(read_text(path))
            except (OSError, ValueError):
                continue
            if isinstance(data, dict) and isinstance(data.get("providers"), list):
                merged["providers"].extend(data["providers"])
    return merged


def _host_matches(host: str, patterns: list) -> bool:
    for pattern in patterns:
        pattern = str(pattern).lower()
        if pattern.startswith("*."):
            if host.endswith(pattern[1:]) and host != pattern[2:]:
                return True
        elif host == pattern:
            return True
    return False


def auth_headers(url: str) -> dict:
    parsed = urllib.parse.urlparse(url)
    host = (parsed.hostname or "").lower()
    for entry in load_auth().get("providers", []):
        if not isinstance(entry, dict) or not _host_matches(host, entry.get("hosts") or []):
            continue
        scheme = str(entry.get("auth", "bearer")).lower()
        token = entry.get("token")
        if not token and entry.get("token_env"):
            token = os.environ.get(str(entry["token_env"]))
        if not token and scheme == "github-cli":
            try:
                token = subprocess.run(
                    ["gh", "auth", "token"], capture_output=True, text=True, timeout=15
                ).stdout.strip()
            except (OSError, subprocess.SubprocessError):
                token = None
        if not token and entry.get("client_secret_env"):
            token = os.environ.get(str(entry["client_secret_env"]))
        if not token:
            continue
        if scheme in ("bearer", "github-cli"):
            return {"Authorization": f"Bearer {token}"}
        if scheme in ("basic-pat", "basic"):
            user = str(entry.get("username", ""))
            raw = f"{user}:{token}".encode()
            return {"Authorization": "Basic " + base64.b64encode(raw).decode()}
    return {}


def fetch_catalog(url: str, cache_dir: Path, refresh: bool = False) -> dict:
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(url.encode()).hexdigest()[:16]
    cached = cache_dir / f"{key}.json"
    if cached.is_file() and not refresh:
        age = time.time() - cached.stat().st_mtime
        if age < 86400:
            return read_json(cached, {})
    try:
        headers = {"User-Agent": f"sdd-engine/{ENGINE_VERSION}"}
        headers.update(auth_headers(url))
        with urllib.request.urlopen(
            urllib.request.Request(url, headers=headers), timeout=20
        ) as resp:
            raw = resp.read(2 * 1024 * 1024 + 1)
        if len(raw) > 2 * 1024 * 1024:
            die("catalog exceeds size limit")
        data = json.loads(raw.decode("utf-8-sig"))
        write_json(cached, data)
        return data
    except (urllib.error.URLError, ValueError, OSError) as exc:
        if cached.is_file():
            return read_json(cached, {})
        die(f"catalog fetch failed: {url}: {exc}")


def catalog_entries(component: str, data: dict) -> dict:
    for key in (component + "s", component, "components", "items"):
        value = data.get(key)
        if isinstance(value, dict):
            return value
        if isinstance(value, list):
            return {str(item.get("id")): item for item in value if isinstance(item, dict)}
    return {}


def local_assets(kind: str) -> dict:
    base = ASSETS / (kind + "s")
    out = {}
    if not base.is_dir():
        return out
    for child in sorted(base.iterdir()):
        if child.is_dir() and manifest_file(child, kind):
            out[child.name] = {"id": child.name, "local": str(child)}
    return out


def search_components(
    root: Path, st: dict, kind: str, query: str = "", refresh: bool = False
) -> list:
    results = []
    for _cid, entry in local_assets(kind).items():
        item = dict(entry)
        item["_source"] = "bundled"
        results.append(item)
    for source in catalogs_config(root, st).get(kind, []) or []:
        data = fetch_catalog(source["url"], root / ".specify" / ".cache" / "catalogs", refresh)
        for cid, entry in catalog_entries(kind, data).items():
            if not isinstance(entry, dict):
                continue
            item = dict(entry)
            item["id"] = entry.get("id", cid)
            item["_source"] = source.get("id")
            item["_install_allowed"] = bool(source.get("install_allowed"))
            results.append(item)
    if query:
        q = query.lower()
        results = [
            r
            for r in results
            if q in str(r.get("id", "")).lower()
            or q in str(r.get("name", "")).lower()
            or q in str(r.get("description", "")).lower()
            or any(q in str(t).lower() for t in r.get("tags", []) or [])
        ]
    dedup = {}
    for item in results:
        key = item.get("id") or item.get("local")
        dedup.setdefault(key, item)
    return sorted(dedup.values(), key=lambda r: str(r.get("id")))


def resolve_source_by_id(root: Path, st: dict, kind: str, cid: str, refresh: bool = False) -> str:
    local = local_assets(kind).get(cid)
    if local:
        return local["local"]
    for entry in search_components(root, st, kind, cid, refresh):
        if entry.get("id") == cid:
            if entry.get("_source") == "bundled":
                return entry["local"]
            if not entry.get("_install_allowed", False):
                die(f"catalog source for '{cid}' is not install-allowed")
            url = entry.get("download_url") or entry.get("url") or entry.get("source")
            if url:
                return str(url)
    die(f"{kind} '{cid}' not found in bundled assets or catalogs")


# --------------------------------------------------------------------------
# artifacts inventory
# --------------------------------------------------------------------------
def artifact_rows(root: Path, st: dict) -> list:
    rows = {}
    names_t = set()
    for _eid, rec in st["installed"]["extensions"].items():
        for tpl in (rec.get("manifest", {}).get("provides") or {}).get("templates", []) or []:
            names_t.add(tpl.get("name"))
    for _pid, rec in st["installed"]["presets"].items():
        for tpl in (rec.get("manifest", {}).get("provides") or {}).get("templates", []) or []:
            names_t.add(tpl.get("name"))
    for path in sorted((ASSETS / "templates").glob("*.md")):
        names_t.add(path.stem)
    if (root / ".specify" / "templates" / "overrides").is_dir():
        for path in (root / ".specify" / "templates" / "overrides").glob("*.md"):
            names_t.add(path.stem)
    for name in sorted(n for n in names_t if n):
        composed = resolve_artifact(root, st, "template", str(name))
        rows[f"template:{name}"] = {
            "id": f"template:{name}",
            "name": name,
            "kind": "template",
            "description": "",
            "stack": [
                {
                    "layer": s["layer"],
                    "sourceId": s["id"],
                    "strategy": s["strategy"],
                    "sourcePath": _rel(root, Path(s["path"])),
                }
                for s in composed["stack"]
            ],
        }
    names_c = set()
    for path in sorted((ASSETS / "commands").glob("*.md")):
        names_c.add(path.stem)
    for _eid, rec in st["installed"]["extensions"].items():
        for cmd in (rec.get("manifest", {}).get("provides") or {}).get("commands", []) or []:
            names_c.add(str(cmd.get("name")))
    for _pid, rec in st["installed"]["presets"].items():
        for cmd in (rec.get("manifest", {}).get("provides") or {}).get("commands", []) or []:
            names_c.add(str(cmd.get("name")))
    for name in sorted(names_c):
        try:
            composed = resolve_artifact(root, st, "command", name)
        except SystemExit:
            continue
        desc = ""
        first = composed["content"].splitlines()[:8]
        for line in first:
            if line.lower().startswith("description:"):
                desc = line.split(":", 1)[1].strip()
                break
        rows[f"command:{name}"] = {
            "id": f"command:{name}",
            "name": name,
            "kind": "command",
            "description": desc,
            "stack": [
                {
                    "layer": s["layer"],
                    "sourceId": s["id"],
                    "strategy": s["strategy"],
                    "sourcePath": _rel(root, Path(s["path"])),
                }
                for s in composed["stack"]
            ],
        }

    scripts = set()
    scripts_dir = root / ".specify" / "scripts"
    if scripts_dir.is_dir():
        for path in scripts_dir.rglob("*"):
            if path.is_file():
                scripts.add(path.stem)
    for name in sorted(scripts):
        rows[f"script:{name}"] = {
            "id": f"script:{name}",
            "name": name,
            "kind": "script",
            "description": "",
            "stack": [
                {"layer": "core", "sourceId": None, "strategy": "replace", "sourcePath": None}
            ],
        }
    for event, entries in st.get("hooks", {}).items():
        for hook in entries:
            key = f"hook:{event}:{hook['command']}"
            rows[key] = {
                "id": key,
                "name": key.replace("hook:", "", 1),
                "kind": "hook",
                "description": hook.get("description") or "",
                "eventName": event,
                "targetCommand": hook["command"],
                "registered": bool(hook.get("enabled", True)),
                "stack": [
                    {
                        "layer": "extension",
                        "sourceId": hook["extension"],
                        "strategy": "additive",
                        "sourcePath": None,
                        "active": bool(hook.get("enabled", True)),
                        "optional": hook.get("optional", True),
                        "priority": hook.get("priority", 10),
                    }
                ],
            }
    return [rows[k] for k in sorted(rows)]


def _rel(root: Path, path: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return str(path).replace("\\", "/")


# --------------------------------------------------------------------------
# expression + workflow engine
# --------------------------------------------------------------------------
EXPR = re.compile(r"\{\{\s*(.*?)\s*\}\}", re.S)
_TRUSTED_FUNCTIONS: dict = {}


class Dot(dict):
    """Mapping with attribute access so workflow expressions read naturally."""

    def __getattr__(self, key):
        try:
            return self[key]
        except KeyError:
            return None


def _wrap(value):
    if isinstance(value, dict):
        return Dot({k: _wrap(v) for k, v in value.items()})
    if isinstance(value, list):
        return [_wrap(v) for v in value]
    return value


def eval_expr(expr: str, ctx: dict):
    namespace = {
        "inputs": _wrap(ctx.get("inputs", {})),
        "steps": _wrap(ctx.get("steps", {})),
        "run": _wrap(ctx.get("run", {})),
        "env": dict(os.environ),
        "to_json": json.dumps,
        **_TRUSTED_FUNCTIONS,
    }
    try:
        return eval(compile(expr, "<expression>", "eval"), {"__builtins__": {}}, namespace)
    except Exception as exc:  # noqa: BLE001 - surface a clear workflow error
        die(f"expression failed: {expr}: {exc}")


def interpolate(value, ctx: dict):
    if isinstance(value, str):
        stripped = value.strip()
        if stripped.count("{{") == 1:
            match = EXPR.fullmatch(stripped)
            if match:
                return eval_expr(match.group(1), ctx)
        return EXPR.sub(lambda m: str(eval_expr(m.group(1), ctx)), value)
    if isinstance(value, list):
        return [interpolate(v, ctx) for v in value]
    if isinstance(value, dict):
        return {k: interpolate(v, ctx) for k, v in value.items()}
    return value


def _step_find(steps, sid):
    for step in steps or []:
        if isinstance(step, dict):
            if step.get("id") == sid:
                return step
            for key in ("then", "else", "steps"):
                found = _step_find(step.get(key), sid)
                if found:
                    return found
            for case in (step.get("cases") or {}).values():
                found = _step_find(case, sid)
                if found:
                    return found
            found = _step_find(step.get("default"), sid)
            if found:
                return found
    return None


def _step_replace(steps, sid, new_step):
    for i, step in enumerate(steps or []):
        if step.get("id") == sid:
            steps[i] = new_step
            return True
        for key in ("then", "else", "steps"):
            if _step_replace(step.get(key), sid, new_step):
                return True
        for case in (step.get("cases") or {}).values():
            if _step_replace(case, sid, new_step):
                return True
        if _step_replace(step.get("default"), sid, new_step):
            return True
    return False


def _step_remove(steps, sid):
    return _step_replace(steps, sid, None)


def apply_overlays(root: Path, st: dict, wf_id: str, steps: list) -> tuple[list, list]:
    reg = st.setdefault("overlays", {})
    applied = []
    overlays = [
        (oid, rec)
        for oid, rec in reg.items()
        if rec.get("extends") == wf_id and rec.get("enabled", True)
    ]
    overlays.sort(key=lambda kv: (-int(kv[1].get("priority", 10)), kv[0]))
    for oid, rec in overlays:
        path = root / rec["path"] / "overlay.yml"
        if not path.is_file():
            continue
        data = load_yaml(path)
        edits = data.get("edits") or []
        for edit in edits:
            if not isinstance(edit, dict):
                continue
            op = edit.get("operation")
            if not op:
                for candidate in ("insert_after", "insert_before", "replace", "remove"):
                    if candidate in edit:
                        op = candidate
                        break
            anchor = edit.get("anchor")
            if not anchor and op:
                anchor = edit.get(op)
            if not anchor:
                continue
            if op == "remove":
                _step_remove(steps, anchor)
            elif op in ("insert_before", "insert_after", "replace"):
                step = edit.get("step")
                if not isinstance(step, dict):
                    die(f"overlay {oid}: {op} needs a step")
                if op == "replace":
                    _step_replace(steps, anchor, step)
                else:
                    for i, item in enumerate(steps):
                        if item.get("id") == anchor:
                            steps.insert(i + (1 if op == "insert_after" else 0), step)
                            break
        applied.append(oid)
    return steps, applied


def _run_id(root: Path) -> str:
    base = datetime.now().strftime("run-%Y%m%d-%H%M%S")
    path = root / ".specify" / "runs"
    path.mkdir(parents=True, exist_ok=True)
    candidate, n = base, 1
    while (path / f"{candidate}.json").exists():
        n += 1
        candidate = f"{base}-{n}"
    return candidate


def _save_run(root: Path, run: dict) -> None:
    run["updated_at"] = now()
    write_json(root / ".specify" / "runs" / f"{run['id']}.json", run)


def _load_run(root: Path, run_id: str) -> dict:
    path = root / ".specify" / "runs" / f"{run_id}.json"
    if not path.is_file():
        die(f"run not found: {run_id}")
    return read_json(path, {})


def _command_mode(command) -> str | None:
    if not isinstance(command, str):
        return None
    name = command.strip()
    for prefix in ("speckit.", "sdd."):
        if name.startswith(prefix):
            name = name[len(prefix) :]
    return name or None


def run_workflow(
    root: Path,
    st: dict,
    workflow_id: str,
    inputs: dict,
    approve: bool = False,
    dry_run: bool = False,
    run: dict | None = None,
    start_index: int = 0,
    trust_steps: bool = False,
    trusted_functions: bool = False,
) -> int:
    if run is None:
        wf_rec = st["installed"]["workflows"].get(workflow_id)
        if not wf_rec:
            die(f"workflow '{workflow_id}' is not installed")
        wf_dir = root / wf_rec["path"]
        wf_data = load_yaml(wf_dir / "workflow.yml")
        wf = wf_data.get("workflow") or {}
        steps = list(wf_data.get("steps") or [])
        steps, applied = apply_overlays(root, st, workflow_id, steps)
        merged = {}
        for name, spec in (wf_data.get("inputs") or {}).items():
            default = spec.get("default", "" if spec.get("type") == "string" else None)
            merged[name] = default
        merged.update(inputs)
        for name, spec in (wf_data.get("inputs") or {}).items():
            if spec.get("required") and merged.get(name) in (None, ""):
                die(f"workflow input '{name}' is required")
        run = {
            "id": _run_id(root),
            "workflow": workflow_id,
            "workflow_version": str(wf.get("version", "")),
            "inputs": merged,
            "steps": {},
            "index": 0,
            "status": "running",
            "created_at": now(),
            "overlays": applied,
            "queue": [],
            "paused": None,
            "workflow_dir": str(wf_dir),
        }
        _save_run(root, run)
    else:
        wf_dir = Path(run["workflow_dir"])
        wf_data = load_yaml(wf_dir / "workflow.yml")
        steps = list(wf_data.get("steps") or [])
        steps, _ = apply_overlays(root, st, workflow_id, steps)

    ctx = {"inputs": run["inputs"], "steps": run["steps"], "run": run}
    if trust_steps and st["installed"].get("functions"):
        import importlib.util

        for fid, rec in st["installed"]["functions"].items():
            fpath = root / rec["path"] / "function.py"
            if not fpath.is_file():
                continue
            spec = importlib.util.spec_from_file_location(f"sdd_fn_{fid}", fpath)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)  # type: ignore[union-attr]
            _TRUSTED_FUNCTIONS[fid] = getattr(module, "run", None)
    shell_planned = []

    def gather_shell(items):
        for item in items or []:
            if not isinstance(item, dict):
                continue
            if item.get("type") in (None, "shell", "command"):
                if item.get("type") == "shell" and item.get("run"):
                    shell_planned.append(str(item["run"]))
            for key in ("then", "else", "steps"):
                gather_shell(item.get(key))
            for case in (item.get("cases") or {}).values():
                gather_shell(case)
            gather_shell(item.get("default"))

    gather_shell(steps)
    if shell_planned and not approve and not dry_run:
        print(
            json.dumps(
                {
                    "status": "approval_required",
                    "run_id": run["id"],
                    "shell_steps": shell_planned,
                    "note": "re-run with --approve to execute shell steps",
                },
                indent=2,
            )
        )
        return EXIT_APPROVAL

    def exec_list(items, index_start=0):
        nonlocal run
        i = index_start
        while i < len(items):
            step = items[i]
            if not isinstance(step, dict):
                i += 1
                continue
            sid = str(step.get("id") or f"step-{i}")
            stype = str(step.get("type") or ("command" if step.get("command") else ""))
            stype = {
                "if_then": "if",
                "while_loop": "while",
                "do_while": "do-while",
                "fan_out": "fan-out",
                "fan_in": "fan-in",
            }.get(stype, stype)
            run["index"] = i
            if run["steps"].get(sid, {}).get("status") == "completed":
                i += 1
                continue

            if stype == "shell":
                cmd = str(interpolate(step.get("run", ""), ctx))
                timeout = step.get("timeout", 300)
                if not isinstance(timeout, int | float) or timeout <= 0:
                    timeout = 300
                env = dict(os.environ)
                for k, v in (step.get("env") or {}).items():
                    env[str(k)] = str(interpolate(v, ctx))
                env["SPECKIT_WORKFLOW_DIR"] = run["workflow_dir"]
                if dry_run:
                    run["steps"][sid] = {"status": "planned", "output": {"command": cmd}}
                    i += 1
                    continue
                proc = subprocess.run(
                    cmd,
                    shell=True,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    env=env,
                    cwd=str(root),
                )
                output = {
                    "exit_code": proc.returncode,
                    "stdout": proc.stdout,
                    "stderr": proc.stderr,
                }
                run["steps"][sid] = {"status": "completed", "output": output}
                _save_run(root, run)
                if proc.returncode != 0 and step.get("continue_on_error") is not True:
                    run["status"] = "failed"
                    _save_run(root, run)
                    print(json.dumps({"status": "failed", "step": sid, "output": output}, indent=2))
                    return EXIT_ERROR

            elif stype in ("command", "prompt"):
                if dry_run:
                    run["steps"][sid] = {"status": "planned", "output": {"type": stype}}
                    i += 1
                    continue
                completion = run["steps"].get(sid, {})
                if completion.get("status") == "pending_agent" and completion.get("completed"):
                    i += 1
                    continue
                if completion.get("status") == "pending_agent":
                    run["status"] = "pending_agent"
                    _save_run(root, run)
                    print(
                        json.dumps(
                            {
                                "status": "pending_agent",
                                "run_id": run["id"],
                                "step": sid,
                                "type": stype,
                                "command": step.get("command"),
                                "input": interpolate(step.get("input") or {}, ctx),
                                "prompt": interpolate(step.get("prompt", ""), ctx),
                            },
                            indent=2,
                        )
                    )
                    return EXIT_AGENT
                run["steps"][sid] = {"status": "pending_agent", "completed": False, "output": {}}
                _save_run(root, run)
                print(
                    json.dumps(
                        {
                            "status": "pending_agent",
                            "run_id": run["id"],
                            "step": sid,
                            "type": stype,
                            "command": step.get("command"),
                            "mode": _command_mode(step.get("command")),
                            "input": interpolate(step.get("input") or {}, ctx),
                            "prompt": interpolate(step.get("prompt", ""), ctx),
                        },
                        indent=2,
                    )
                )
                return EXIT_AGENT

            elif stype == "gate":
                verdict_key = step.get("verdict_input")
                verdict = str(run["inputs"].get(verdict_key, "")) if verdict_key else ""
                paused = run.get("paused") or {}
                if paused.get("step") == sid and paused.get("decision"):
                    choice = str(paused["decision"])
                    run["paused"] = None
                elif verdict:
                    choice = verdict
                else:
                    run["status"] = "paused"
                    run["paused"] = {
                        "step": sid,
                        "message": step.get("message", ""),
                        "options": step.get("options") or ["approve", "reject"],
                        "verdict_input": verdict_key,
                    }
                    _save_run(root, run)
                    print(
                        json.dumps(
                            {"status": "paused", "run_id": run["id"], "gate": run["paused"]},
                            indent=2,
                        )
                    )
                    return EXIT_PAUSED
                run["steps"][sid] = {"status": "completed", "output": {"choice": choice}}
                run["paused"] = None
                _save_run(root, run)
                if verdict_key:
                    run["inputs"][verdict_key] = ""
                if choice in ("reject", "no", "abort") and step.get("on_reject") == "abort":
                    run["status"] = "aborted"
                    _save_run(root, run)
                    print(json.dumps({"status": "aborted", "step": sid}, indent=2))
                    return EXIT_ERROR

            elif stype == "if":
                cond = bool(interpolate(step.get("condition", ""), ctx))
                branch = step.get("then") if cond else step.get("else")
                code = exec_list(branch or [], 0)
                if code != EXIT_OK:
                    return code

            elif stype == "switch":
                value = str(interpolate(step.get("expression", ""), ctx))
                case = (step.get("cases") or {}).get(value)
                if case is None:
                    case = step.get("default") or []
                code = exec_list(case, 0)
                if code != EXIT_OK:
                    return code

            elif stype in ("while", "do-while"):
                limit = int(step.get("max_iterations", 10))
                for _ in range(max(1, limit)):
                    cond = bool(interpolate(step.get("condition", ""), ctx))
                    if stype == "while" and not cond:
                        break
                    code = exec_list(step.get("steps") or [], 0)
                    if code != EXIT_OK:
                        return code
                    if stype == "do-while" and not bool(
                        interpolate(step.get("condition", ""), ctx)
                    ):
                        break
                run["steps"][sid] = {"status": "completed", "output": {}}

            elif stype == "fan-out":
                items = interpolate(step.get("items", []), ctx)
                if isinstance(items, str):
                    try:
                        items = json.loads(items)
                    except ValueError:
                        items = [items]
                if not isinstance(items, list):
                    items = [items]
                template = step.get("step") or {}
                results = []
                for item in items:
                    child_ctx = {
                        "inputs": dict(ctx["inputs"]),
                        "steps": dict(ctx["steps"]),
                        "run": ctx["run"],
                    }
                    child_ctx["inputs"]["item"] = item
                    clone = json.loads(json.dumps(template))
                    clone["id"] = f"{sid}:{len(results)}"
                    code = exec_list([clone], 0)
                    if code != EXIT_OK:
                        return code
                    results.append(run["steps"].get(clone["id"], {}).get("output", {}))
                run["steps"][sid] = {"status": "completed", "output": {"results": results}}

            elif stype == "fan-in":
                for target in step.get("wait_for") or []:
                    if target not in run["steps"]:
                        die(f"fan-in {sid}: '{target}' has not run")
                run["steps"][sid] = {
                    "status": "completed",
                    "output": interpolate(step.get("output") or {}, ctx),
                }

            elif stype == "workflow":
                child = str(interpolate(step.get("workflow", ""), ctx))
                child_inputs = interpolate(step.get("input") or {}, ctx)
                code = run_workflow(
                    root,
                    st,
                    child,
                    child_inputs,
                    approve=approve,
                    run=None,
                    trust_steps=trust_steps,
                    trusted_functions=trusted_functions,
                )
                if code not in (EXIT_OK,):
                    return code
                run["steps"][sid] = {"status": "completed", "output": {}}

            elif stype == "init":
                opts = {
                    k: interpolate(v, ctx)
                    for k, v in step.items()
                    if k in ("here", "project", "integration", "script", "force", "preset")
                }
                do_init(
                    root if opts.get("here") else root / str(opts.get("project") or "."),
                    force=bool(opts.get("force")),
                    script=str(opts.get("script") or "ps"),
                    agent=str(opts.get("integration") or st["integration"]["default"]),
                    offline=not st["settings"].get("network", True),
                    preset=opts.get("preset"),
                )
                run["steps"][sid] = {"status": "completed", "output": {}}

            elif stype == "github":
                repo = str(interpolate(step.get("repository", ""), ctx))
                number = str(interpolate(step.get("number", ""), ctx))
                label = str(interpolate(step.get("label", ""), ctx))
                target = str(interpolate(step.get("target", "issue"), ctx))
                if not re.fullmatch(r"[^/\s]+/[^/\s]+", repo):
                    die("github step: repository must be owner/repo")
                if not re.fullmatch(r"\d+", number):
                    die("github step: number must be a positive integer")
                path = "issues" if target == "issue" else "pulls"
                proc = subprocess.run(
                    [
                        "gh",
                        "api",
                        f"repos/{repo}/{path}/{number}/labels",
                        "-f",
                        f"labels[]={label}",
                    ],
                    capture_output=True,
                    text=True,
                    timeout=60,
                )
                added = proc.returncode == 0
                run["steps"][sid] = {
                    "status": "completed",
                    "output": {
                        "repository": repo,
                        "target": target,
                        "number": int(number),
                        "label": label,
                        "added": added,
                    },
                }
                if not added:
                    print(
                        json.dumps(
                            {
                                "status": "failed",
                                "step": sid,
                                "output": run["steps"][sid]["output"],
                                "error": proc.stderr.strip(),
                            },
                            indent=2,
                        )
                    )
                    return EXIT_ERROR

            elif stype == "slot":
                run["steps"][sid] = {"status": "skipped", "output": {"slot": sid}}

            elif stype in ("do_while",):
                i += 1
                continue
            else:
                custom = st["installed"]["steps"].get(stype)
                if custom and trust_steps:
                    import importlib.util

                    module_path = root / custom["path"] / "step.py"
                    if not module_path.is_file():
                        die(f"custom step '{stype}' has no step.py")
                    spec = importlib.util.spec_from_file_location(f"sdd_step_{stype}", module_path)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)  # type: ignore[union-attr]
                    handler = getattr(module, "run", None)
                    if not callable(handler):
                        die(f"custom step '{stype}' must define run(context, config)")
                    value = handler(ctx, step) or {}
                    run["steps"][sid] = {"status": "completed", "output": value}
                elif custom:
                    die(f"custom step '{stype}' requires --trust")
                else:
                    die(f"unsupported step type '{stype}' at {sid}")

            if run["steps"].get(sid, {}).get("status") != "pending_agent":
                i += 1
            else:
                i += 1

        return EXIT_OK

    code = exec_list(steps, start_index)
    if code == EXIT_OK:
        run["status"] = "completed"
        run["index"] = len(steps)
        _save_run(root, run)
        print(
            json.dumps(
                {
                    "status": "completed",
                    "run_id": run["id"],
                    "steps": {k: v.get("status") for k, v in run["steps"].items()},
                },
                indent=2,
            )
        )
    return code


# --------------------------------------------------------------------------
# init / scaffold / upgrade
# --------------------------------------------------------------------------
CORE_TEMPLATES = [
    "constitution-template",
    "spec-template",
    "plan-template",
    "tasks-template",
    "checklist-template",
]


def _scaffold_files(script: str) -> dict:
    files = {}
    for name in CORE_TEMPLATES:
        files[f".specify/templates/{name}.md"] = ASSETS / "templates" / f"{name}.md"
    variant = {"ps": "powershell", "sh": "bash", "py": "python"}[script]
    for p in (ASSETS / "scripts").rglob("*"):
        if p.is_file() and p.parent.name in (variant, "python"):
            rel = p.relative_to(ASSETS / "scripts").as_posix()
            files[f".specify/scripts/{rel}"] = p
    return files


def do_init(
    target: Path,
    force: bool = False,
    script: str = "ps",
    agent: str = "kilocode",
    offline: bool = False,
    preset: str | None = None,
    extensions: list | None = None,
) -> dict:
    if script not in ("ps", "py", "sh"):
        die("script must be ps, py or sh")
    target.mkdir(parents=True, exist_ok=True)
    created, refreshed = [], []
    ensure_dirs(target)
    state_file = state_path(target)
    st = load_state(target, required=False) if state_file.exists() else default_state()
    st["settings"]["network"] = not offline
    if not (target / ".specify" / "memory" / "constitution.md").exists():
        write_text(
            target / ".specify" / "memory" / "constitution.md",
            read_text(ASSETS / "templates" / "constitution-template.md"),
        )
        created.append(".specify/memory/constitution.md")
    for rel, src in _scaffold_files(script).items():
        dest = target / rel
        existed = dest.exists()
        if existed and not force:
            continue
        write_text(dest, read_text(src))
        (refreshed if existed else created).append(rel)
    feature_file = target / ".specify" / "feature.json"
    if not feature_file.exists():
        write_json(feature_file, {"feature": None, "directory": None})
        created.append(".specify/feature.json")
    catalogs_config(target, st)
    save_state(target, st)
    created.append(".specify/state.json")
    manifest = {}
    for rel in created + refreshed:
        path = target / rel
        if path.is_file():
            manifest[rel] = sha256_file(path)
    write_json(
        target / ".specify" / "manifests" / "scaffold.json",
        {"created_at": now(), "files": manifest, "script": script},
    )
    if not st["installed"]["workflows"].get("speckit") or force:
        install_component(
            target, st, "workflow", str(ASSETS / "workflows" / "speckit"), priority=10, force=force
        )
    if preset:
        install_component(
            target,
            st,
            "preset",
            resolve_source_by_id(target, st, "preset", preset),
            priority=10,
            force=force,
        )
    for ext in extensions or []:
        install_component(
            target,
            st,
            "extension",
            resolve_source_by_id(target, st, "extension", ext),
            priority=10,
            force=force,
        )
    save_state(target, st)
    return {
        "project": str(target),
        "created": sorted(created),
        "refreshed": sorted(refreshed),
        "integration": agent,
        "script": script,
        "state": str(state_file),
    }


def upgrade_project(root: Path, st: dict, force: bool = False) -> dict:
    manifest_path = root / ".specify" / "manifests" / "scaffold.json"
    manifest = read_json(manifest_path, {}) or {}
    recorded = manifest.get("files", {})
    changed, preserved, added = [], [], []
    for rel, src in _scaffold_files(manifest.get("script", "ps")).items():
        dest = root / rel
        if not dest.exists():
            write_text(dest, read_text(src))
            added.append(rel)
        elif rel in recorded and sha256_file(dest) == recorded[rel]:
            write_text(dest, read_text(src))
            changed.append(rel)
        elif force:
            write_text(dest, read_text(src))
            changed.append(rel)
        else:
            preserved.append(rel)
    for kind in ("extensions", "presets", "workflows"):
        for sid in list(st["installed"][kind]):
            refresh_component(root, st, kind[:-1], sid)
    fresh = {}
    for rel in sorted(set(recorded) | set(changed) | set(added) | set(preserved)):
        path = root / rel
        if path.is_file():
            fresh[rel] = sha256_file(path)
    write_json(
        manifest_path,
        {
            "created_at": manifest.get("created_at", now()),
            "updated_at": now(),
            "script": manifest.get("script", "ps"),
            "files": fresh,
        },
    )
    save_state(root, st)
    return {"changed": changed, "added": added, "preserved": preserved}


# --------------------------------------------------------------------------
# features
# --------------------------------------------------------------------------
def feature_new(
    root: Path,
    st: dict,
    description: str,
    slug: str | None = None,
    number: int | None = None,
    timestamp: bool = False,
) -> dict:
    specs = root / "specs"
    specs.mkdir(parents=True, exist_ok=True)
    max_num = 0
    for child in specs.iterdir():
        if child.is_dir():
            m = re.match(r"^(\d{3,})-", child.name)
            if m and not re.match(r"^\d{8}-\d{6}-", child.name):
                max_num = max(max_num, int(m.group(1)))
    if timestamp:
        prefix = datetime.now().strftime("%Y%m%d-%H%M%S")
        name = f"{prefix}-{slug or slugify(description)}"
    else:
        num = number if number is not None else max_num + 1
        if number is not None and (specs / f"{num:03d}").exists():
            num = max_num + 1
        name = f"{num:03d}-{slug or slugify(description)}"
        st["counters"]["feature"] = max(int(st.get("counters", {}).get("feature", 0)), num)
    target = specs / name
    if target.exists():
        die(f"feature directory already exists: {target}")
    target.mkdir(parents=True)
    spec = resolve_artifact(root, st, "template", "spec-template")["content"]
    write_text(target / "spec.md", spec)
    check_template = resolve_artifact(root, st, "template", "checklist-template")["content"]
    (target / "checklists").mkdir(exist_ok=True)
    write_text(target / "checklists" / "requirements.md", check_template)
    feature = {
        "name": name,
        "directory": _rel(root, target),
        "created_at": now(),
        "status": "specifying",
    }
    st["features"]["active"] = name
    st["features"]["items"] = [f for f in st["features"]["items"] if f.get("name") != name] + [
        feature
    ]
    write_json(
        root / ".specify" / "feature.json", {"feature": name, "directory": feature["directory"]}
    )
    save_state(root, st)
    return feature


def feature_list(root: Path) -> list:
    out = []
    specs = root / "specs"
    if specs.is_dir():
        for child in sorted(specs.iterdir()):
            if child.is_dir() and (child / "spec.md").is_file():
                out.append(
                    {
                        "name": child.name,
                        "directory": _rel(root, child),
                        "artifacts": sorted(p.name for p in child.iterdir() if p.is_file()),
                    }
                )
    return out


def feature_switch(root: Path, st: dict, target: str) -> dict:
    path = Path(target)
    if not path.is_absolute():
        path = (root / "specs" / target) if (root / "specs" / target).is_dir() else (root / target)
    if not (path / "spec.md").is_file():
        die(f"feature not found or missing spec.md: {target}")
    name = path.name
    feature = {"name": name, "directory": _rel(root, path), "created_at": now(), "status": "active"}
    st["features"]["active"] = name
    st["features"]["items"] = [f for f in st["features"]["items"] if f.get("name") != name] + [
        feature
    ]
    write_json(
        root / ".specify" / "feature.json", {"feature": name, "directory": feature["directory"]}
    )
    save_state(root, st)
    return feature


# --------------------------------------------------------------------------
# diagnostics / uninstall
# --------------------------------------------------------------------------
def check_project(root: Path, st: dict) -> dict:
    problems, notes = [], []
    required = ["state.json", "feature.json", "extensions.yml"]
    for name in required:
        if not (root / ".specify" / name).exists():
            problems.append(f"missing .specify/{name}")
    for name in CORE_TEMPLATES:
        if not (root / ".specify" / "templates" / f"{name}.md").exists():
            problems.append(f"missing template {name}.md")
    if not (ASSETS / "templates" / "spec-template.md").is_file():
        problems.append("engine assets missing")
    for kind in ("extensions", "presets", "workflows"):
        for sid, rec in st["installed"][kind].items():
            if not (root / rec["path"]).is_dir():
                problems.append(f"{kind[:-1]} '{sid}' directory missing")
            if kind == "extensions":
                for cmd in rec.get("commands", []):
                    if not (root / cmd["file"]).exists():
                        problems.append(f"rendered command missing: {cmd['file']}")
    for event, hooks in st.get("hooks", {}).items():
        for hook in hooks:
            ext = hook["extension"]
            if ext not in st["installed"]["extensions"]:
                problems.append(f"hook {event} references missing extension '{ext}'")
    active = st["features"].get("active")
    if active and not (root / "specs" / active).is_dir():
        problems.append(f"active feature '{active}' missing on disk")
    if not problems:
        notes.append("project integrity OK")
    return {"ok": not problems, "problems": problems, "notes": notes}


def uninstall_project(
    root: Path, st: dict, remove_specs: bool = False, remove_commands: bool = False
) -> dict:
    removed = []
    if remove_commands:
        cmds = root / ".kilo" / "commands"
        if cmds.is_dir():
            for path in cmds.glob("sdd.*.md"):
                path.unlink()
                removed.append(_rel(root, path))
    for kind in ("extensions", "presets", "workflows", "steps", "functions"):
        for sid in list(st["installed"].get(kind, {})):
            try:
                remove_component(root, st, kind[:-1], sid, force=True)
            except SystemExit:
                pass
    st["installed"]["bundles"] = {}
    if remove_specs:
        shutil.rmtree(root / "specs", ignore_errors=True)
        removed.append("specs/")
    shutil.rmtree(root / ".specify", ignore_errors=True)
    removed.append(".specify/")
    return {"removed": removed, "kept_specs": not remove_specs}


# --------------------------------------------------------------------------
# cli
# --------------------------------------------------------------------------
# ==========================================================================
# plan engine: long-horizon plan execution (.sdd)
# ==========================================================================
# ==========================================================================
# playbooks: stage-gated end-to-end workflows
# ==========================================================================
PLAYBOOK_CATALOG = ASSETS / "playbooks" / "catalog.json"


FEATURE_GROUPS = {
    "playbooks": ["playbook-start", "playbook-resume", "playbook-compose"],
    "build": [
        "constitution",
        "specify",
        "clarify",
        "plan",
        "checklist",
        "tasks",
        "analyze",
        "implement",
        "converge",
    ],
    "bug": ["bug", "bug-assess", "bug-fix", "bug-test"],
    "assessment": [
        "assess",
        "assess-intake",
        "assess-research",
        "assess-define",
        "assess-shape",
        "assess-decide",
    ],
    "plan": [
        "plan-init",
        "plan-import",
        "plan-status",
        "today",
        "close",
        "week",
        "month",
        "gate",
        "metrics",
        "portfolio",
        "vault",
        "doc",
        "research",
    ],
    "project": ["init", "status", "feature", "doctor", "upgrade", "uninstall", "integration"],
    "customize": [
        "extension",
        "preset",
        "bundle",
        "catalog",
        "auth",
        "step",
        "function",
        "hooks",
        "overlay",
        "workflow",
    ],
    "inspect": ["template", "artifact"],
    "delivery": ["deploy", "operate", "publish", "postmortem"],
    "writing": ["case-study", "editorial-review", "proposal"],
    "security": ["security-review"],
}
FEATURE_CATEGORY_LABELS = {
    "playbooks": ("Playbooks", "Stage-gated end-to-end workflows with resume, gates and evidence."),
    "build": (
        "Build with SDD",
        "Constitution, specification, clarification, planning, tasks, analysis and implementation.",
    ),
    "bug": ("Bug workflow", "Assess, fix and verify a bug with scoped evidence."),
    "assessment": (
        "Assess an idea",
        "Intake, research, define, shape and decide go / clarify / kill.",
    ),
    "plan": (
        "Plan execution",
        "Import, daily execution, reviews, gates, metrics, portfolio and vault.",
    ),
    "project": (
        "Project setup and health",
        "Init, status, feature, doctor, upgrade, uninstall and integrations.",
    ),
    "customize": (
        "Customize",
        "Extensions, presets, bundles, catalogs, auth, steps, functions, hooks, overlays and workflows.",
    ),
    "inspect": ("Inspect", "Template resolution and artifact inventory."),
    "delivery": ("Deliver and operate", "Deploy, operate, publish and postmortem workflows."),
    "writing": ("Writing and research", "Case studies, editorial review and proposals."),
    "security": ("Security", "Security review and hardening workflow."),
}
FEATURE_INPUTS = {
    "specify": "Feature description",
    "clarify": "Optional focus area",
    "plan": "Stack and constraints",
    "constitution": "4ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã¢â‚¬Å“6 governing principles",
    "bug-assess": "Bug report text or URL, plus a slug",
    "bug-fix": "Bug slug",
    "bug-test": "Bug slug",
    "assess-intake": "Idea text and a short slug",
    "assess-research": "Assessment slug",
    "assess-define": "Assessment slug and problem statement",
    "assess-shape": "Assessment slug and problem statement",
    "assess-decide": "Assessment slug",
    "init": "Target directory and script variant",
    "uninstall": "Scope: components, commands or everything",
    "overlay": "Overlay YAML file",
    "workflow": "Workflow id and declared inputs",
    "catalog": "URL and component type",
    "playbook-start": "Playbook id and required parameters",
    "playbook-resume": "Playbook id and project path",
    "playbook-compose": "Stage ids in order and a name",
    "plan-init": "Plan folder and vault path",
    "plan-import": "Plan folder",
    "today": "Plan folder",
    "close": "Plan folder and evidence",
    "week": "Plan folder",
    "month": "Plan folder",
    "gate": "Phase number and evidence",
    "doc": "Markdown path and optional PDF output path",
    "deploy": "Release scope and target environment",
    "publish": "Artifact and destination",
    "proposal": "Client, scope and fee",
    "security-review": "System, scope and evidence",
}


def _mode_purpose(text: str) -> str:
    marker = "## Purpose"
    if marker not in text:
        return ""
    part = text.split(marker, 1)[1]
    part = part.split("\n## ", 1)[0]
    lines = [line.strip() for line in part.splitlines() if line.strip()]
    return " ".join(lines)[:400]


def feature_catalog() -> dict:
    categories = []
    features = []
    for cid, ids in FEATURE_GROUPS.items():
        label, desc = FEATURE_CATEGORY_LABELS[cid]
        cat_features = []
        for mid in ids:
            path = MODES / f"{mid}.md"
            if not path.is_file():
                continue
            text = read_text(path)
            heading = text.splitlines()[0].removeprefix("# Mode: ").strip() if text else mid
            purpose = _mode_purpose(text) or f"Run the {mid.replace('-', ' ')} mode."
            usage = f"$sdd mode {mid}"
            if mid == "playbook-start":
                usage = "$sdd playbook open <playbook-id>"
            elif mid == "playbook-resume":
                usage = "$sdd playbook resume <playbook-id> --path <project>"
            elif mid == "playbook-compose":
                usage = "$sdd playbook compose --name <name> --stages <a,b,c>"
            item = {
                "id": mid,
                "name": heading,
                "category": cid,
                "purpose": purpose,
                "inputs": FEATURE_INPUTS.get(mid, "Only the inputs the mode asks for"),
                "usage": usage,
                "related": [x for x in ids if x != mid][:4],
            }
            cat_features.append(item)
            features.append(item)
        categories.append(
            {"id": cid, "name": label, "description": desc, "count": len(cat_features)}
        )
    return {
        "root": {
            "question": "What should the SDD engine do?",
            "header": "SDD engine",
            "options": [
                {
                    "label": "Start a playbook",
                    "description": "Browse stage-gated workflows, then resume or start a project.",
                },
                {
                    "label": "Explore all features",
                    "description": "Browse or search every individual SDD feature, inspect details and run it.",
                },
            ],
            "multiple": False,
        },
        "playbook_flow": ["domain", "playbook", "project"],
        "categories": categories,
        "features": features,
    }


def menu_payload(category: str | None = None, search: str | None = None) -> dict:
    catalog = feature_catalog()
    features = catalog["features"]
    if category:
        features = [f for f in features if f["category"] == category]
    if search:
        needle = search.lower()
        features = [
            f
            for f in features
            if needle in f["name"].lower()
            or needle in f["purpose"].lower()
            or needle in f["id"].lower()
        ]
    catalog["features"] = features
    if category:
        catalog["category"] = next((c for c in catalog["categories"] if c["id"] == category), None)
    return catalog


def playbook_catalog() -> dict:
    if not PLAYBOOK_CATALOG.is_file():
        die("playbook catalog missing (run scripts/gen_playbooks.py)")
    return read_json(PLAYBOOK_CATALOG, {})


def _pb_base(path: Path) -> Path:
    if (path / ".specify").is_dir():
        return path / ".specify" / "playbooks"
    if (path / ".sdd").is_dir():
        return path / ".sdd" / "playbooks"
    return path / ".playbooks"


def _pb_state(path: Path, pid: str) -> Path:
    return _pb_base(path) / f"{pid}.json"


def _custom_defs(path: Path = Path(".")) -> list:
    out = []
    base = path / ".playbooks" / "defs"
    if base.is_dir():
        for f in sorted(base.glob("*.json")):
            try:
                out.append(read_json(f, {}))
            except SystemExit:
                pass
    return out


def _projects_root() -> Path:
    env = os.environ.get("SDD_PROJECTS_ROOT")
    return Path(env).expanduser().resolve() if env else Path("D:/Projects").resolve()


def _registry_path() -> Path:
    env = os.environ.get("SDD_PROJECTS_REGISTRY")
    if env:
        return Path(env).expanduser().resolve()
    return Path.home() / ".config" / "kilo" / "sdd-engine" / "projects.json"


def _project_mirror(path: Path) -> Path:
    return path / ".specify" / "sdd-project.json"


def _projects_root_health() -> dict:
    root = _projects_root()
    drive = root.drive or str(root)[:2]
    return {
        "path": str(root),
        "drive": drive,
        "exists": root.is_dir(),
        "drive_available": Path(root.anchor).is_dir() if root.anchor else True,
    }


def _ensure_projects_root() -> Path:
    health = _projects_root_health()
    if not health["drive_available"] or not health["exists"]:
        die(
            f"default projects root is unavailable: {health['path']}. "
            "Ask the user for another path and pass --path, or set SDD_PROJECTS_ROOT."
        )
    return _projects_root()


def _input_source_prompt(stage: dict | None = None, current: str | None = None) -> dict:
    stage_name = stage["name"] if stage else "the next stage"
    options = [
        {
            "label": "Use both and show conflicts",
            "description": "Recommended. Use your existing plan and engine research together, show conflicts, and ask you to choose with evidence.",
            "recommended": True,
            "action": "input-both",
        },
        {
            "label": "Use my existing plan",
            "description": "Use a local file, document URL, pasted text, existing folder or Git repository as the source of truth for this stage.",
            "recommended": False,
            "action": "input-existing",
        },
        {
            "label": "Use engine-researched suggestions",
            "description": "Ask the engine to research this stage with Parallel search and fetch, return cited recommendations and rebuild the options.",
            "recommended": False,
            "action": "input-research",
        },
    ]
    return {
        "question": f"How should we source inputs for {stage_name}?",
        "header": "Input source",
        "options": options,
        "multiple": False,
        "current": current,
        "then": "Record the source with `sdd playbook intake <id> --stage <stage> --source <existing|research|both> ...` before asking stage questions.",
    }


def _plan_sources(
    path: Path,
    pid: str,
    stage: str,
    files: list,
    urls: list,
    texts: list,
    folders: list,
    repo: str | None,
) -> dict:
    dest = _stage_dir(path, pid, stage) / "inputs"
    dest.mkdir(parents=True, exist_ok=True)
    stored = []
    extracted = []
    for raw in files:
        src = Path(raw).expanduser().resolve()
        if not src.is_file():
            die(f"plan file not found: {src}")
        target = dest / src.name
        shutil.copy2(src, target)
        stored.append(str(target))
        if src.suffix.lower() in (".md", ".txt", ".rst", ".json", ".yaml", ".yml", ".csv"):
            extracted.append(read_text(src))
        elif src.suffix.lower() == ".pdf":
            try:
                from pypdf import PdfReader

                extracted.append(
                    "\n".join(page.extract_text() or "" for page in PdfReader(src).pages)
                )
            except Exception:
                extracted.append(f"[PDF stored but text extraction unavailable: {src.name}]")
    for raw in texts:
        target = dest / f"pasted-{len(stored) + 1}.md"
        target.write_text(raw, encoding="utf-8")
        stored.append(str(target))
        extracted.append(raw)
    for raw in folders:
        src = Path(raw).expanduser().resolve()
        if not src.is_dir():
            die(f"plan folder not found: {src}")
        for item in sorted(src.rglob("*")):
            if item.is_file() and item.suffix.lower() in (
                ".md",
                ".txt",
                ".rst",
                ".json",
                ".yaml",
                ".yml",
                ".csv",
            ):
                target = dest / item.relative_to(src)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target)
                stored.append(str(target))
                extracted.append(read_text(item))
    for raw in urls:
        try:
            req = urllib.request.Request(raw, headers={"User-Agent": "sdd-engine/2.3"})
            with urllib.request.urlopen(req, timeout=20) as response:
                body = response.read(2_000_000).decode("utf-8", errors="replace")
            target = dest / f"url-{len(stored) + 1}.html"
            target.write_text(body, encoding="utf-8")
            stored.append(str(target))
            extracted.append(body)
        except (OSError, urllib.error.URLError, ValueError):
            stored.append(raw)
    return {
        "files": stored,
        "urls": list(urls),
        "repo": repo or "",
        "text": "\n\n".join(extracted),
        "words": len(" ".join(extracted).split()),
    }


def _gap_report(stage: dict, source_text: str) -> dict:
    haystack = source_text.lower()
    missing = []
    covered = []
    for question in stage.get("questions", []):
        words = [w for w in re.findall(r"[a-z]{5,}", question["prompt"].lower())]
        if not words or any(word in haystack for word in words[:6]):
            covered.append(question["id"])
        else:
            missing.append(question["id"])
    return {
        "covered": covered,
        "missing": missing,
        "coverage": round(len(covered) / max(1, len(stage.get("questions", []))), 2),
        "conflicts": [],
        "policy": "show-conflict-and-ask",
    }


def playbook_intake(
    path: Path,
    pid: str,
    stage_ref: str | None,
    source: str,
    files: list,
    urls: list,
    texts: list,
    folders: list,
    repo: str | None,
    finding: list | None = None,
    title: str | None = None,
    published: str | None = None,
    brief: str | None = None,
    conflicts: list | None = None,
) -> dict:
    pb = playbook_show(pid, path)
    st = playbook_load(path, pid)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    index = _stage_ref(pb, stage_ref or int(st.get("current", 0)) + 1)
    stage = pb["stages"][index]
    if source not in ("existing", "research", "both"):
        die("input source must be existing, research or both")
    if source in ("existing", "both") and not (files or urls or texts or folders or repo):
        die("existing input requires --plan, --plan-url, --plan-text, --plan-folder or --repo")
    plan = _plan_sources(path, pid, stage["id"], files, urls, texts, folders, repo)
    st["input_source"] = source
    st.setdefault("stage_input_sources", {})[stage["id"]] = source
    if plan["files"] or plan["urls"] or plan["repo"]:
        st.setdefault("input_sources", {})[stage["id"]] = {
            "source": source,
            "files": plan["files"],
            "urls": plan["urls"],
            "repo": plan["repo"],
            "words": plan["words"],
            "at": now(),
        }
    st["updated_at"] = now()
    _register_project(path, pid)
    write_json(_pb_state(path, pid), st)
    _sync_project(path, pid, st)
    _event(
        path,
        pid,
        "intake",
        {
            "stage": stage["id"],
            "source": source,
            "files": len(plan["files"]),
            "urls": len(plan["urls"]),
        },
    )
    gaps = _gap_report(stage, plan["text"])
    gaps["conflicts"] = list(conflicts or [])
    result = playbook_interview(path, pid, stage["id"])
    result["intake_summary"] = {
        "stage": stage["name"],
        "source": source,
        "files": len(plan["files"]),
        "urls": len(plan["urls"]),
        "repo": plan["repo"],
        "words": plan["words"],
        "gaps": gaps,
        "conflicts": list(conflicts or []),
        "review_required": bool(conflicts),
        "then": "Confirm the intake summary, resolve conflicts, then ask the stage questions.",
        "input_source_prompt": _input_source_prompt(stage, source),
    }
    return result


def _canonical(path: Path) -> Path:
    return path.expanduser().resolve()


def _read_registry() -> dict:
    return read_json(_registry_path(), {"version": 1, "updated_at": None, "projects": {}})


def _write_registry(registry: dict) -> None:
    registry["updated_at"] = now()
    write_json(_registry_path(), registry)


def _project_id(path: Path) -> str:
    text = str(_canonical(path)).lower()
    return "prj-" + hashlib.sha1(text.encode("utf-8")).hexdigest()[:10]


def _git_snapshot(path: Path) -> dict:
    def run(*args):
        try:
            proc = subprocess.run(
                ["git", "-C", str(path), *args],
                capture_output=True,
                text=True,
                timeout=4,
                check=False,
            )
            return proc.stdout.strip() if proc.returncode == 0 else ""
        except (OSError, subprocess.SubprocessError):
            return ""

    return {
        "branch": run("rev-parse", "--abbrev-ref", "HEAD"),
        "commit": run("rev-parse", "HEAD"),
        "dirty": bool(run("status", "--porcelain")),
        "remote": run("remote", "get-url", "origin"),
    }


def _read_project_mirror(path: Path) -> dict:
    data = read_json(_project_mirror(path), {})
    return data if isinstance(data, dict) else {}


def _project_name(path: Path, params: dict | None = None) -> str:
    params = params or {}
    return (
        params.get("name")
        or params.get("product")
        or params.get("idea")
        or params.get("client")
        or path.name
        or "SDD project"
    )


def _register_project(
    path: Path,
    playbook_id: str | None = None,
    params: dict | None = None,
    name: str | None = None,
    create: bool = False,
) -> dict:
    path = _canonical(path)
    if create:
        path.mkdir(parents=True, exist_ok=True)
        (path / ".specify" / "playbooks").mkdir(parents=True, exist_ok=True)
    registry = _read_registry()
    projects = registry.setdefault("projects", {})
    mirror = _read_project_mirror(path)
    pid = mirror.get("id") or _project_id(path)
    record = projects.get(pid) or mirror or {}
    record.update(
        {
            "id": pid,
            "name": name or record.get("name") or _project_name(path, params),
            "path": str(path),
            "created_at": record.get("created_at") or now(),
            "updated_at": now(),
            "last_opened_at": now(),
            "pinned": bool(record.get("pinned", False)),
            "archived": bool(record.get("archived", False)),
            "playbooks": record.get("playbooks", {}),
        }
    )
    record.update(_git_snapshot(path))
    if playbook_id:
        entry = record["playbooks"].setdefault(playbook_id, {})
        entry.setdefault("started_at", now())
        entry["updated_at"] = now()
        entry["last_opened_at"] = now()
    if record.get("remote"):
        twin = next(
            (
                other
                for other in projects.values()
                if other.get("id") != pid and other.get("remote") == record["remote"]
            ),
            None,
        )
        record["duplicate_of"] = twin.get("id") if twin else None
    projects[pid] = record
    _write_registry(registry)
    _project_mirror(path).parent.mkdir(parents=True, exist_ok=True)
    write_json(_project_mirror(path), record)
    return record


def _project_state_hash(path: Path, pid: str) -> str:
    state = _pb_state(path, pid)
    if not state.is_file():
        return ""
    return hashlib.sha256(state.read_bytes()).hexdigest()


def _file_manifest(path: Path, pid: str) -> dict:
    base = _pb_base(path) / pid
    files = {}
    state = _pb_state(path, pid)
    candidates = [state]
    if base.is_dir():
        candidates += [p for p in base.rglob("*") if p.is_file()]
    for item in candidates:
        if not item.is_file():
            continue
        try:
            rel = str(item.relative_to(path)).replace("\\", "/")
            files[rel] = hashlib.sha256(item.read_bytes()).hexdigest()
        except OSError:
            continue
    return files


def _sync_project(path: Path, pid: str, state: dict | None = None) -> dict:
    state = state or playbook_load(path, pid)
    record = _register_project(path, pid)
    current = int(state.get("current", 0))
    stages = state.get("stages", [])
    stage = stages[current] if current < len(stages) else {}
    entry = record["playbooks"].setdefault(pid, {})
    entry.update(
        {
            "status": state.get("status", "running"),
            "current": current,
            "stage": stage.get("id"),
            "stage_name": stage.get("name"),
            "stage_status": stage.get("status"),
            "completed_stages": sum(1 for s in stages if s.get("status") == "passed"),
            "total_stages": len(stages),
            "state_hash": _project_state_hash(path, pid),
            "files": _file_manifest(path, pid),
            "updated_at": now(),
            "last_opened_at": now(),
        }
    )
    registry = _read_registry()
    registry["projects"][record["id"]] = record
    _write_registry(registry)
    write_json(_project_mirror(path), record)
    return record


def _event(path: Path, pid: str, kind: str, detail: dict | None = None) -> None:
    base = _pb_base(path) / pid
    base.mkdir(parents=True, exist_ok=True)
    record = {
        "at": now(),
        "event": kind,
        "playbook": pid,
        "git": _git_snapshot(path),
        "detail": detail or {},
    }
    with (base / "events.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record, ensure_ascii=False) + "\n")


def _lock_path(path: Path, pid: str) -> Path:
    return _pb_base(path) / f"{pid}.lock.json"


def _lock_owner() -> str:
    return os.environ.get("SDD_SESSION_ID") or f"ppid-{os.getppid()}"


def _acquire_lock(path: Path, pid: str, force: bool = False) -> dict:
    lock_path = _lock_path(path, pid)
    lock = read_json(lock_path, {}) if lock_path.is_file() else {}
    now_ts = time.time()
    if lock and not force and now_ts - float(lock.get("at", 0)) < 900:
        if lock.get("owner") != _lock_owner():
            die(
                "playbook is already open in another session "
                f"({lock.get('owner')}); use --force or `playbook unlock` if that session is gone"
            )
    lock = {"owner": _lock_owner(), "at": now_ts, "pid": pid}
    write_json(lock_path, lock)
    return lock


def _release_lock(path: Path, pid: str) -> None:
    lock_path = _lock_path(path, pid)
    if lock_path.is_file():
        lock = read_json(lock_path, {})
        if lock.get("owner") in (None, _lock_owner()):
            lock_path.unlink(missing_ok=True)


def _project_progress(record: dict, pid: str | None = None) -> dict:
    entry = (record.get("playbooks") or {}).get(pid or "") if pid else None
    if entry is None and pid:
        entry = {}
    return {
        "status": (entry or {}).get("status", "not-started"),
        "stage": (entry or {}).get("stage"),
        "stage_name": (entry or {}).get("stage_name"),
        "completed_stages": (entry or {}).get("completed_stages", 0),
        "total_stages": (entry or {}).get("total_stages", 0),
    }


def _project_rows(pid: str | None = None, verify: bool = False) -> list:
    registry = _read_registry()
    rows = []
    for record in registry.get("projects", {}).values():
        project_path = Path(record.get("path", ""))
        stale = not project_path.is_dir()
        entry = (record.get("playbooks") or {}).get(pid or "")
        if pid and not entry:
            continue
        if stale:
            record["stale"] = True
        if verify and entry:
            actual = _project_state_hash(project_path, pid)
            record["integrity"] = "ok" if actual == entry.get("state_hash") else "changed"
        rows.append(
            {
                "id": record.get("id"),
                "name": record.get("name"),
                "path": record.get("path"),
                "repo": record.get("remote"),
                "pinned": bool(record.get("pinned")),
                "archived": bool(record.get("archived")),
                "stale": stale,
                "last_opened_at": record.get("last_opened_at"),
                "playbook": pid,
                "progress": _project_progress(record, pid) if pid else record.get("playbooks", {}),
                "integrity": record.get("integrity"),
            }
        )
    rows.sort(
        key=lambda r: (not r["pinned"], r["archived"], r.get("last_opened_at") or ""), reverse=False
    )
    return rows


def _discover_projects() -> None:
    root = _projects_root()
    if not root.is_dir():
        return
    registry = _read_registry()
    known = {Path(p.get("path", "")).resolve() for p in registry.get("projects", {}).values()}
    for child in root.iterdir():
        if not child.is_dir():
            continue
        has_state = (child / ".specify").is_dir() or (child / ".sdd").is_dir()
        if has_state and child.resolve() not in known:
            _register_project(child)


def playbook_projects(pid: str | None = None, verify: bool = False) -> dict:
    _discover_projects()
    return {
        "registry": str(_registry_path()),
        "projects_root": str(_projects_root()),
        "health": _projects_root_health(),
        "projects": _project_rows(pid, verify),
    }


def playbook_open(pid: str, path: str | None = None, force: bool = False) -> dict:
    if path:
        project = _canonical(Path(path))
        if not project.is_dir():
            die(f"project folder not found: {project}")
        if not (project / ".specify").is_dir() and not (project / ".sdd").is_dir():
            die("provided project has no SDD state; initialize it first or start a new project")
        record = _register_project(project, pid)
        state_file = _pb_state(project, pid)
        if not state_file.is_file():
            return {
                "playbook": pid,
                "project": record,
                "started": False,
                "next_question": {
                    "question": f"{project} is registered but this playbook has not started there. What next?",
                    "header": "Playbook open",
                    "options": [
                        {
                            "label": "Start this playbook here",
                            "description": "Begin the workflow in the selected project.",
                        },
                        {
                            "label": "Choose another project",
                            "description": "Return to the known project list.",
                        },
                    ],
                    "multiple": False,
                },
            }
        _acquire_lock(project, pid, force)
        _event(project, pid, "open")
        return {
            "playbook": pid,
            "project": record,
            "started": True,
            **playbook_resume(project, pid),
        }
    rows = _project_rows(pid)
    if not rows:
        return {
            "playbook": pid,
            "projects": [],
            "next_question": {
                "question": "No project has started this playbook yet. How should we begin?",
                "header": "New project",
                "options": [
                    {
                        "label": "Start a new project",
                        "description": "Create a project folder under the default SDD projects root.",
                    },
                    {
                        "label": "Open an existing SDD project",
                        "description": "Register a folder that already has `.specify` or `.sdd`.",
                    },
                ],
                "multiple": False,
            },
        }
    options = [
        {
            "label": row["name"],
            "description": f"{row['path']} ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â {row['progress']['stage_name'] or 'not started'} "
            f"({row['progress']['completed_stages']}/{row['progress']['total_stages']} stages)",
        }
        for row in rows[:20]
    ]
    options += [
        {
            "label": "Open another project",
            "description": "Provide a folder path that already contains SDD state.",
        },
        {
            "label": "Start a new project",
            "description": "Create a new project under the default projects root.",
        },
    ]
    return {
        "playbook": pid,
        "projects": rows,
        "projects_root": str(_projects_root()),
        "next_question": {
            "question": f"Resume an existing {pid} project or start a new one?",
            "header": "Resume or new",
            "options": options,
            "multiple": False,
        },
    }


def playbook_new(
    pid: str,
    name: str,
    path: str | None = None,
    params: dict | None = None,
    input_source: str | None = None,
    files: list | None = None,
    urls: list | None = None,
    texts: list | None = None,
    folders: list | None = None,
    repo: str | None = None,
    finding: list | None = None,
    title: str | None = None,
    published: str | None = None,
    brief: str | None = None,
    conflicts: list | None = None,
) -> dict:
    params = dict(params or {})
    params.setdefault("product", name)
    project = (
        _canonical(Path(path)) if path else (_ensure_projects_root() / slugify(name, 5)).resolve()
    )
    project.mkdir(parents=True, exist_ok=True)
    (project / ".specify" / "playbooks").mkdir(parents=True, exist_ok=True)
    _register_project(project, pid, params=params, name=name, create=True)
    started = playbook_start(pid, project, params)
    if input_source:
        return playbook_intake(
            project,
            pid,
            None,
            input_source,
            list(files or []),
            list(urls or []),
            list(texts or []),
            list(folders or []),
            repo,
            list(finding or []),
            title,
            published,
            brief,
            list(conflicts or []),
        )
    started["intake_question"] = _input_source_prompt(None)
    started["intake_required"] = True
    return started


def playbook_relocate(project_id: str, new_path: str) -> dict:
    registry = _read_registry()
    record = registry.get("projects", {}).get(project_id)
    if not record:
        die(f"unknown project id: {project_id}")
    target = _canonical(Path(new_path))
    if not target.is_dir():
        die(f"target folder not found: {target}")
    old = Path(record["path"])
    record["path"] = str(target)
    record["updated_at"] = now()
    registry["projects"][project_id] = record
    _write_registry(registry)
    if old.is_dir() and _project_mirror(old).is_file():
        _project_mirror(old).unlink(missing_ok=True)
    _project_mirror(target).parent.mkdir(parents=True, exist_ok=True)
    write_json(_project_mirror(target), record)
    return record


def playbook_project_update(project_id: str, action: str, value: str | None = None) -> dict:
    registry = _read_registry()
    record = registry.get("projects", {}).get(project_id)
    if not record:
        die(f"unknown project id: {project_id}")
    if action == "pin":
        record["pinned"] = True
    elif action == "unpin":
        record["pinned"] = False
    elif action == "archive":
        record["archived"] = True
    elif action == "unarchive":
        record["archived"] = False
    elif action == "rename" and value:
        record["name"] = value
    else:
        die("project action must be pin, unpin, archive, unarchive or rename")
    record["updated_at"] = now()
    registry["projects"][project_id] = record
    _write_registry(registry)
    path = Path(record["path"])
    if path.is_dir():
        write_json(_project_mirror(path), record)
    return record


def playbook_dashboard() -> dict:
    registry = _read_registry()
    rows = []
    for record in registry.get("projects", {}).values():
        for pid, entry in (record.get("playbooks") or {}).items():
            rows.append(
                {
                    "project": record.get("name"),
                    "project_id": record.get("id"),
                    "path": record.get("path"),
                    "playbook": pid,
                    "status": entry.get("status"),
                    "stage": entry.get("stage_name"),
                    "completed": entry.get("completed_stages"),
                    "total": entry.get("total_stages"),
                    "updated_at": entry.get("updated_at"),
                }
            )
    return {"projects": rows}


def playbook_export(pid: str, path: Path, output: str | None = None) -> dict:
    project = _canonical(path)
    state = _pb_state(project, pid)
    if not state.is_file():
        die(f"playbook '{pid}' not started in {project}")
    out = Path(output).expanduser().resolve() if output else project / f"{pid}-state.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(state, arcname=f"playbooks/{pid}.json")
        stage_dir = _pb_base(project) / pid
        if stage_dir.is_dir():
            for item in stage_dir.rglob("*"):
                if item.is_file():
                    zf.write(item, arcname=f"playbooks/{pid}/{item.relative_to(stage_dir)}")
        mirror = _project_mirror(project)
        if mirror.is_file():
            zf.write(mirror, arcname="sdd-project.json")
    return {"exported": str(out), "bytes": out.stat().st_size}


def playbook_import(bundle: str, path: Path) -> dict:
    project = _canonical(path)
    project.mkdir(parents=True, exist_ok=True)
    (project / ".specify" / "playbooks").mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(Path(bundle).expanduser().resolve(), "r") as zf:
        names = zf.namelist()
        if not any(name.startswith("playbooks/") for name in names):
            die("bundle has no playbook state")
        zf.extractall(project / ".specify")
    state_files = list((project / ".specify" / "playbooks").glob("*.json"))
    if state_files:
        pid = state_files[0].stem
        _register_project(project, pid)
        _event(project, pid, "import", {"bundle": str(bundle)})
    return {
        "imported": str(project),
        "playbooks": sorted(p.stem for p in _pb_base(project).glob("*.json")),
    }


def playbook_list(domain: str | None = None, path: Path = Path(".")) -> list:
    cat = playbook_catalog()
    items = cat.get("playbooks", []) + _custom_defs(path)
    if domain:
        items = [p for p in items if p.get("domain") == domain]
    return [
        {
            "id": p["id"],
            "name": p["name"],
            "domain": p["domain"],
            "purpose": p["purpose"],
            "stages": len(p["stages"]),
        }
        for p in items
    ]


def playbook_show(pid: str, path: Path = Path(".")) -> dict:
    for p in playbook_catalog().get("playbooks", []) + _custom_defs(path):
        if p["id"] == pid:
            return p
    die(f"unknown playbook: {pid}")


def _stage_ref(pb: dict, ref: str | int | None) -> int:
    stages = pb.get("stages", [])
    if ref in (None, ""):
        return 0
    value = str(ref)
    for i, s in enumerate(stages):
        if s["id"] == value or str(i + 1) == value:
            return i
    die(f"unknown stage for playbook {pb['id']}: {ref}")


def _sync_state(pb: dict, st: dict) -> bool:
    aliases = {
        "validate": "discovery",
        "specify": "requirements",
        "design": "architecture",
        "harden": "security",
        "closeout": "operate",
    }
    old_stages = st.get("stages") or []
    old_current = int(st.get("current", 0))
    current_id = old_stages[old_current]["id"] if old_current < len(old_stages) else None
    by_id = {}
    for old in old_stages:
        sid = aliases.get(old.get("id"), old.get("id"))
        by_id.setdefault(sid, old)
    merged = []
    for definition in pb["stages"]:
        item = by_id.get(definition["id"])
        if item is None:
            item = {
                "id": definition["id"],
                "name": definition["name"],
                "status": "pending",
                "evidence": [],
                "gate": None,
            }
        else:
            item["id"] = definition["id"]
            item["name"] = definition["name"]
        item.setdefault("status", "pending")
        item.setdefault("evidence", [])
        item.setdefault("gate", None)
        merged.append(item)
    target_id = aliases.get(current_id, current_id)
    target = next(
        (i for i, item in enumerate(merged) if item["id"] == target_id),
        min(old_current, len(merged) - 1),
    )
    changed = st.get("stages") != merged or st.get("current") != target
    st["stages"] = merged
    st["current"] = target
    if target < len(merged) and merged[target].get("status") in ("pending", "skipped"):
        merged[target]["status"] = "active"
    return changed


def _stage_dir(path: Path, pid: str, sid: str) -> Path:
    d = _pb_base(path) / pid / "stages" / sid
    d.mkdir(parents=True, exist_ok=True)
    return d


def _answers_path(path: Path, pid: str, sid: str) -> Path:
    return _stage_dir(path, pid, sid) / "answers.json"


def _load_answers(path: Path, pid: str, sid: str) -> dict:
    data = read_json(_answers_path(path, pid, sid), {})
    if not isinstance(data, dict):
        data = {}
    data.setdefault("stage", sid)
    data.setdefault("answers", {})
    return data


def _save_answers(path: Path, pid: str, sid: str, data: dict) -> None:
    data["stage"] = sid
    data["updated_at"] = now()
    write_json(_answers_path(path, pid, sid), data)


def _research_path(path: Path, pid: str, sid: str) -> Path:
    return _stage_dir(path, pid, sid) / "research.json"


def _load_research(path: Path, pid: str, sid: str) -> dict:
    data = read_json(_research_path(path, pid, sid), {})
    if not isinstance(data, dict):
        data = {}
    data.setdefault("stage", sid)
    data.setdefault("status", "not-started")
    data.setdefault("queries", [])
    data.setdefault("sources", [])
    data.setdefault("findings", [])
    data.setdefault("brief", "")
    data.setdefault("questions", {})
    return data


def _save_research(path: Path, pid: str, sid: str, data: dict) -> None:
    data["stage"] = sid
    data["updated_at"] = now()
    write_json(_research_path(path, pid, sid), data)
    lines = [
        f"# Stage research: {sid}",
        "",
        f"Status: {data.get('status', 'not-started')}",
        f"Updated: {data.get('updated_at', '')}",
        "",
        "## Brief",
        "",
        data.get("brief") or "No research brief recorded yet.",
        "",
        "## Queries",
        "",
    ]
    lines += [f"- {q}" for q in data.get("queries", [])] or ["- None recorded"]
    lines += ["", "## Sources", ""]
    sources = data.get("sources", [])
    if sources:
        for src in sources:
            title = src.get("title") or src.get("url") or "Untitled source"
            url = src.get("url", "")
            published = src.get("published", "")
            suffix = f" ({published})" if published else ""
            lines.append(f"- [{title}]({url}){suffix}" if url else f"- {title}{suffix}")
    else:
        lines.append("- None recorded")
    lines += ["", "## Question research", ""]
    question_research = data.get("questions", {})
    if question_research:
        for qid, entry in question_research.items():
            lines.append(f"### {qid}")
            lines.append("")
            lines.append(f"Status: {entry.get('status', 'not-started')}")
            if entry.get("brief"):
                lines.append("")
                lines.append(entry["brief"])
            if entry.get("options"):
                lines += ["", "Options:"]
                for option in entry["options"]:
                    rec = " (Recommended)" if option.get("recommended") else ""
                    lines.append(f"- {option['label']}{rec}: {option.get('description', '')}")
            if entry.get("sources"):
                lines += ["", "Sources:"]
                lines += [f"- {url}" for url in entry["sources"]]
            lines.append("")
    else:
        lines.append("- None recorded")
    lines += ["", "## Findings", ""]
    lines += [f"- {f}" for f in data.get("findings", [])] or ["- None recorded"]
    (_stage_dir(path, pid, sid) / "research.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def _stage_progress(stage: dict, answers: dict, research: dict | None = None) -> dict:
    questions = stage.get("questions", [])
    required = [q for q in questions if q.get("required", False)]
    recorded = answers.get("answers", {})
    missing = []
    for q in required:
        entry = recorded.get(q["id"])
        if not entry or entry.get("choice") in ("unknown", "research", "brainstorm", "discovery"):
            missing.append(q["id"])
    answered = sum(
        1
        for q in questions
        if q["id"] in recorded
        and recorded[q["id"]].get("choice") not in ("research", "brainstorm", "discovery")
    )
    deferred = [qid for qid, a in recorded.items() if a.get("choice") == "deferred"]
    unknown = [qid for qid, a in recorded.items() if a.get("choice") == "unknown"]
    decisions = [qid for qid, a in recorded.items() if a.get("choice") == "decide"]
    research_pending = [qid for qid, a in recorded.items() if a.get("choice") == "research"]
    brainstorm_pending = [qid for qid, a in recorded.items() if a.get("choice") == "brainstorm"]
    open_discovery = [qid for qid, a in recorded.items() if a.get("choice") == "discovery"]
    return {
        "total": len(questions),
        "answered": answered,
        "required_total": len(required),
        "required_answered": len(required) - len(missing),
        "missing_required": missing,
        "deferred": deferred,
        "unknown": unknown,
        "needs_decision": decisions,
        "research_pending": research_pending,
        "brainstorm_pending": brainstorm_pending,
        "open_discovery": open_discovery,
        "complete": not missing,
    }


def _stage_status_update(pb: dict, index: int, stage: dict, progress: dict, research: dict) -> str:
    research_state = research.get("status", "not-started")
    sources = len(research.get("sources", []))
    lines = [
        f"Stage {index + 1} of {len(pb['stages'])}: {stage['name']}.",
        f"Inputs recorded: {progress['answered']}/{progress['total']} "
        f"({progress['required_answered']}/{progress['required_total']} required).",
        f"Research: {research_state} with {sources} cited source(s).",
    ]
    if progress["missing_required"]:
        lines.append("Still needed: " + ", ".join(progress["missing_required"]) + ".")
    if progress["needs_decision"]:
        lines.append("Decision prompts: " + ", ".join(progress["needs_decision"]) + ".")
    if progress.get("brainstorm_pending"):
        lines.append("Brainstorm pending: " + ", ".join(progress["brainstorm_pending"]) + ".")
    if progress.get("open_discovery"):
        lines.append("Deferred to discovery: " + ", ".join(progress["open_discovery"]) + ".")
    return " ".join(lines)


def _next_step_prompt(pb: dict, index: int, stage: dict, progress: dict, research: dict) -> dict:
    options = []
    if not progress["complete"]:
        options.append(
            {
                "label": "Answer the remaining stage questions (Recommended)",
                "description": f"Collect {len(progress['missing_required'])} required input(s) before research or gate review.",
            }
        )
    if research.get("status") != "complete":
        options.append(
            {
                "label": "Run cited research for this stage",
                "description": "Research current industry standards, options and recommendations before implementation.",
            }
        )
    else:
        options.append(
            {
                "label": "Review the cited stage research",
                "description": "Inspect the cached brief, sources and recommendations before implementation.",
            }
        )
    options.append(
        {
            "label": "Run the stage gate",
            "description": "Validate evidence against the gate criteria and capture any override reason.",
        }
    )
    options.append(
        {
            "label": "Brainstorm the next decision with me",
            "description": "Use a focused question prompt to resolve ambiguity before moving on.",
        }
    )
    options.append(
        {
            "label": "Pause and resume later",
            "description": "Save all answers and continue from this exact stage and question next time.",
        }
    )
    return {
        "question": f"Stage {index + 1} ({stage['name']}) is ready for your next decision. What should we do?",
        "header": "Playbook next step"[:30],
        "options": options,
        "multiple": False,
    }


def _question_tool_option(option: dict) -> dict:
    label = option.get("label") or option.get("value", "")
    if option.get("recommended"):
        label += " (Recommended)"
    description = (
        option.get("description") or "Choose this when it matches the evidence for this question."
    )
    if option.get("rationale"):
        description += " Why: " + option["rationale"]
    if option.get("confidence"):
        description += " Confidence: " + option["confidence"] + "."
    if option.get("action"):
        description += f" Action: {option['action']}."
    return {
        "label": label,
        "description": description,
        "recommended": bool(option.get("recommended")),
        "exclusive": bool(option.get("exclusive") or option.get("action")),
        "action": option.get("action"),
    }


def _question_tool_question(question: dict) -> dict:
    options = [_question_tool_option(o) for o in question.get("options", [])]
    if question.get("select_all_recommended") and not any(
        o.get("action") == "select-recommended" for o in options
    ):
        options.append(
            {
                "label": "Select all recommended",
                "description": "Select every option marked Recommended for this question, with the recorded rationale and confidence. Use this when you accept the engine's shortlist.",
                "recommended": False,
                "exclusive": True,
                "action": "select-recommended",
            }
        )

    def order(option: dict) -> tuple:
        if option.get("recommended"):
            return (0, 0)
        if option.get("action") == "select-recommended":
            return (1, 0)
        if option.get("action"):
            return (3, 0)
        return (2, 0)

    options.sort(key=order)
    return {
        "question": question["prompt"],
        "header": (question.get("section") or "Stage input")[:30],
        "options": options,
        "multiple": bool(question.get("multiple", False)),
    }


def _research_request(stage: dict, question: dict) -> dict:
    spec = question.get("research") or {}
    queries = list(spec.get("queries", []))
    if question["id"].replace("-", " ") not in queries:
        queries.append(question["id"].replace("-", " "))
    return {
        "stage": stage["id"],
        "question": question["id"],
        "objective": spec.get("objective") or question["prompt"],
        "queries": queries,
        "source_types": spec.get("source_types", []),
        "deliverable": spec.get("deliverable")
        or "Cited findings and recommended options with plain-language descriptions.",
        "record_with": (
            f"sdd playbook research {stage['id']} --stage {stage['id']} "
            f"--question {question['id']} --status complete "
            f'--option "Label|Plain-language description" --finding "..." --source "..."'
        ),
        "then": "Present cited recommendations, include the researched options, and ask this question with the question tool.",
    }


def _researched_question(stage: dict, research: dict) -> dict | None:
    entries = research.get("questions") or {}
    for question in stage.get("questions", []):
        if not entries.get(question["id"], {}).get("status") == "complete":
            return question
        if entries[question["id"]].get("options"):
            continue
        return question
    return None


def _apply_researched_options(stage: dict, research: dict) -> None:
    entries = research.get("questions") or {}
    for question in stage.get("questions", []):
        entry = entries.get(question["id"]) or {}
        if entry.get("status") != "complete" or not entry.get("options"):
            continue
        current = {o["value"]: o for o in question.get("options", [])}
        merged = []
        for option in entry["options"]:
            question_option = {
                "value": option.get("value") or option["label"].lower().replace(" ", "-"),
                "label": option["label"],
                "description": option.get("description", ""),
                "recommended": bool(option.get("recommended")),
            }
            current[question_option["value"]] = question_option
        for option in current.values():
            merged.append(option)
        question["options"] = merged
        question["researched"] = True


def _question_batches(stage: dict, answers: dict, batch_size: int = 3) -> list:
    recorded = answers.get("answers", {})
    pending = [q for q in stage.get("questions", []) if q["id"] not in recorded]
    batches = []
    for i in range(0, len(pending), batch_size):
        chunk = pending[i : i + batch_size]
        batches.append(
            {
                "stage": stage["id"],
                "batch": i // batch_size + 1,
                "question_count": len(chunk),
                "question_tool": {"questions": [_question_tool_question(q) for q in chunk]},
            }
        )
    return batches


def _next_interview_question(stage: dict, answers: dict, research: dict) -> dict | None:
    recorded = answers.get("answers", {})
    entries = research.get("questions") or {}
    for question in stage.get("questions", []):
        if question["id"] in recorded:
            continue
        entry = entries.get(question["id"]) or {}
        if question.get("research_before_ask") and entry.get("status") != "complete":
            return {
                "research_required": True,
                "question": question["id"],
                "prompt": question["prompt"],
                "research_request": _research_request(stage, question),
                "question_tool": None,
            }
        return {
            "research_required": False,
            "question": question["id"],
            "prompt": question["prompt"],
            "research_request": None,
            "question_tool": _question_tool_question(question),
        }
    return None


def _brainstorm_request(stage: dict, question: dict) -> dict:
    prompts = list(stage.get("brainstorm") or [])
    if len(prompts) < 3:
        prompts += [
            "Which user or customer assumption should we challenge first?",
            "Which option would be cheapest to test, and what would prove it wrong?",
            "What would a senior engineer or product leader ask that we have not answered?",
        ]
    prompts = prompts[:4]
    option_bank = [
        {
            "label": "Explore user value (Recommended)",
            "description": "Recommended: focus on whether the user truly needs this and what evidence would prove it.",
            "recommended": True,
            "rationale": "The strongest brainstorming starts with user value because every later choice depends on it.",
            "confidence": "high",
        },
        {
            "label": "Explore risk (Recommended)",
            "description": "Recommended: focus on what could cause harm, failure or an irreversible decision.",
            "recommended": True,
            "rationale": "Risk-first brainstorming prevents expensive commitments before evidence exists.",
            "confidence": "high",
        },
        {
            "label": "Research this direction (Recommended)",
            "description": "Recommended: use Parallel web search and fetch to validate this direction with cited evidence before shortlisting options.",
            "recommended": True,
            "rationale": "Cited evidence turns a brainstorm into a defensible shortlist.",
            "confidence": "high",
        },
        {
            "label": "Explore feasibility",
            "description": "Focus on whether the team can build and operate it within real constraints.",
            "recommended": False,
        },
        {
            "label": "Explore alternatives",
            "description": "Compare credible alternatives, including doing nothing or buying instead of building.",
            "recommended": False,
        },
    ]
    return {
        "stage": stage["id"],
        "question": question["id"],
        "objective": f"Brainstorm credible options for: {question['prompt']}",
        "research_required": True,
        "research_request": {
            "objective": f"Research evidence and expert practice for: {question['prompt']}",
            "queries": list((stage.get("research") or {}).get("queries", []))[:3]
            + [question["id"].replace("-", " ")],
            "source_types": list((stage.get("research") or {}).get("source_types", [])),
            "deliverable": "Cited findings, specific reasons and recommended brainstorm options.",
            "then": "Research before asking; include cited reasons for every recommended option.",
        },
        "question_tool": {
            "questions": [
                {
                    "question": prompt,
                    "header": "Brainstorm",
                    "options": option_bank,
                    "multiple": True,
                }
                for prompt in prompts
            ]
        },
        "then": "Return a shortlist of 4ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦ÃƒÂ¢Ã¢â€šÂ¬Ã…â€œ8 options with descriptions. Offer optional Parallel research, then ask the original question again.",
        "original_question_tool": _question_tool_question(question),
    }


def playbook_change(
    path: Path,
    pid: str,
    stage_ref: str,
    aspect: str,
    current: str,
    proposed: str,
    reason: str,
    sources: list,
    decision: str,
    note: str | None,
) -> dict:
    pb = playbook_show(pid, path)
    st = playbook_load(path, pid)
    index = _stage_ref(pb, stage_ref)
    stage = pb["stages"][index]
    change_id = slugify(aspect, 5) + "-" + stage["id"]
    st.setdefault("pending_changes", [])
    st.setdefault("approved_changes", [])
    change = {
        "id": change_id,
        "stage": stage["id"],
        "aspect": aspect,
        "current": current,
        "proposed": proposed,
        "reason": reason,
        "sources": sources,
        "decision": decision,
        "note": note or "",
        "at": now(),
    }
    if decision == "approve":
        st.setdefault("project_brief", {})[aspect] = proposed
        st["approved_changes"].append(change)
    elif decision == "reject":
        st.setdefault("exceptions", []).append(change)
    else:
        st["pending_changes"] = [c for c in st["pending_changes"] if c.get("id") != change_id]
        st["pending_changes"].append(change)
    st["updated_at"] = now()
    write_json(_pb_state(path, pid), st)
    _sync_project(path, pid, st)
    _event(path, pid, "change", change)
    return {
        "change": change,
        "pending": st["pending_changes"],
        "approved": st["approved_changes"],
        "exceptions": st.get("exceptions", []),
        "next_question": {
            "question": f"How should the proposed change to {aspect} be handled?",
            "header": "Research change",
            "options": [
                {
                    "label": "Approve change",
                    "description": f"Replace the current project detail with: {proposed}",
                },
                {
                    "label": "Reject change",
                    "description": f"Keep: {current}. Record the research conflict as an exception.",
                },
                {
                    "label": "Defer change",
                    "description": "Keep the current detail and revisit this change later.",
                },
            ],
            "multiple": False,
        },
    }


def _stage_todos(stage: dict) -> list:
    todos = [
        {"id": "research", "task": "Complete cited stage research and record sources"},
        {"id": "intake", "task": "Confirm input source and resolve conflicts"},
    ]
    for question in stage.get("questions", []):
        todos.append(
            {
                "id": f"q-{question['id']}",
                "task": f"Capture: {question['prompt'][:90]}",
            }
        )
    todos += [
        {"id": "artifact", "task": "Write and verify the stage artifact"},
        {"id": "gate", "task": "Run the stage gate and record evidence"},
        {"id": "navigator", "task": "Present the stage navigator and choose next action"},
    ]
    return todos


def _stage_navigator(pb: dict, st: dict) -> dict:
    options = []
    for i, stage in enumerate(pb["stages"], 1):
        state = st["stages"][i - 1] if i - 1 < len(st["stages"]) else {}
        status = state.get("status", "pending")
        gate = state.get("gate") or {}
        gate_status = "gate-passed" if gate.get("status") == "passed" else "gate-open"
        options.append(
            {
                "label": f"{i}. {stage['name']} [{status}]",
                "description": f"{stage.get('note', '')} Status: {status}; {gate_status}.",
            }
        )
    options += [
        {
            "label": "Skip a stage",
            "description": "Mark a stage skipped and invalidate dependent downstream gates until it is resolved.",
        },
        {
            "label": "Redo a stage",
            "description": "Archive the current stage answers and research, then restart that stage from the beginning.",
        },
        {
            "label": "Return to interview",
            "description": "Continue the current stage without changing the workflow.",
        },
    ]
    return {
        "question": "Stage overview: what is complete, what remains, and where do you want to go?",
        "header": "Stage navigator",
        "options": options,
        "multiple": False,
        "completed": sum(1 for s in st.get("stages", []) if s.get("status") == "passed"),
        "total": len(pb["stages"]),
        "actions": {
            "skip": "playbook stage <id> --stage <n> --action skip",
            "redo": "playbook stage <id> --stage <n> --action redo",
        },
    }


def playbook_stage_action(path: Path, pid: str, stage_ref: str, action: str) -> dict:
    pb = playbook_show(pid, path)
    st = playbook_load(path, pid)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    index = _stage_ref(pb, stage_ref)
    stage = pb["stages"][index]
    if action == "redo":
        archive = _pb_base(path) / pid / "archive" / f"{stage['id']}-{int(time.time())}"
        archive.mkdir(parents=True, exist_ok=True)
        for name in ("answers.json", "research.json", "research.md"):
            src = _stage_dir(path, pid, stage["id"]) / name
            if src.is_file():
                shutil.copy2(src, archive / name)
        for name in ("answers.json", "research.json", "research.md"):
            target = _stage_dir(path, pid, stage["id"]) / name
            target.unlink(missing_ok=True)
        st["stages"][index]["status"] = "active"
        st["stages"][index]["gate"] = None
        for later in st["stages"][index + 1 :]:
            later["status"] = "pending"
            later["gate"] = None
            later["invalidated"] = True
        st["current"] = index
    elif action == "skip":
        st["stages"][index]["status"] = "skipped"
        for later in st["stages"][index + 1 :]:
            later["invalidated"] = True
            if later.get("status") == "passed":
                later["status"] = "pending"
                later["gate"] = None
        st["current"] = min(index + 1, len(st["stages"]) - 1)
        st["stages"][st["current"]]["status"] = "active"
    elif action == "open":
        st["stages"][index]["status"] = "active"
        st["current"] = index
    else:
        die("stage action must be open, skip or redo")
    st["updated_at"] = now()
    write_json(_pb_state(path, pid), st)
    _sync_project(path, pid, st)
    _event(path, pid, f"stage-{action}", {"stage": stage["id"]})
    result = playbook_interview(path, pid, stage["id"])
    result["stage_navigator"] = _stage_navigator(pb, st)
    return result


def playbook_interview(path: Path, pid: str, stage_ref: str | None = None) -> dict:
    pb = playbook_show(pid, path)
    st = playbook_load(path, pid)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    index = _stage_ref(pb, stage_ref or st.get("current", 0) + 1)
    stage = pb["stages"][index]
    answers = _load_answers(path, pid, stage["id"])
    research = _load_research(path, pid, stage["id"])
    _apply_researched_options(stage, research)
    progress = _stage_progress(stage, answers, research)
    batches = _question_batches(stage, answers)
    next_interview = _next_interview_question(stage, answers, research)
    research_requests = [
        _research_request(stage, question)
        for question in stage.get("questions", [])
        if question["id"] not in answers.get("answers", {})
        and question.get("research_before_ask")
        and (research.get("questions") or {}).get(question["id"], {}).get("status") != "complete"
    ]
    stage_source = (st.get("stage_input_sources") or {}).get(stage["id"]) or st.get("input_source")
    stage_research_required = stage_source not in ("existing",)
    stage_research_request = None
    if stage_research_required and research.get("status") != "complete":
        stage_research_request = {
            "required": True,
            "stage": stage["id"],
            "source": stage_source,
            "objective": (stage.get("research") or {}).get("objective")
            or f"Research industry-standard inputs and recommendations for {stage['name']}.",
            "queries": list((stage.get("research") or {}).get("queries", [])),
            "source_types": list((stage.get("research") or {}).get("source_types", [])),
            "deliverable": (stage.get("research") or {}).get("deliverable", ""),
            "then": "Present cited recommendations and rebuild the stage options before asking any question.",
            "record_with": f"$sdd playbook research {pid} --stage {stage['id']} --status complete --finding \"...\" --source \"\" --title \"\" --path \"{path}\"",
        }
    return {
        "playbook": pid,
        "stage": {
            "index": index + 1,
            "total": len(pb["stages"]),
            "id": stage["id"],
            "name": stage["name"],
            "purpose": stage.get("note", ""),
            "artifacts": stage.get("artifacts", []),
            "industry_standards": stage.get("industry_standards", []),
        },
        "status_update": _stage_status_update(pb, index, stage, progress, research),
        "progress": progress,
        "research": {
            "required": (stage.get("research") or {}).get("required", True),
            "status": research.get("status", "not-started"),
            "sources": len(research.get("sources", [])),
            "brief": research.get("brief", ""),
            "plan": stage.get("research", {}),
            "path": str(_stage_dir(path, pid, stage["id"]) / "research.md"),
        },
        "questions": stage.get("questions", []),
        "question_batches": batches,
        "next_interview_question": next_interview,
        "research_requests": research_requests,
        "input_source": stage_source,
        "input_source_prompt": _input_source_prompt(stage, stage_source),
        "stage_research_required": stage_research_required,
        "stage_research_request": stage_research_request,
        "brainstorm": stage.get("brainstorm", []),
        "stage_navigator": _stage_navigator(pb, st),
        "stage_todos": _stage_todos(stage),
        "project_brief": st.get("project_brief", {}),
        "pending_changes": st.get("pending_changes", []),
        "approved_changes": st.get("approved_changes", []),
        "next_question": _next_step_prompt(pb, index, stage, progress, research),
    }


def playbook_answer(
    path: Path,
    pid: str,
    stage_ref: str,
    question_id: str,
    values: list,
    evidence: list,
    sources: list,
    note: str | None,
    choice: str,
    select_all_recommended: bool = False,
    provenance: str = "user",
) -> dict:
    pb = playbook_show(pid, path)
    index = _stage_ref(pb, stage_ref)
    stage = pb["stages"][index]
    questions = {q["id"]: q for q in stage.get("questions", [])}
    if question_id not in questions:
        die(f"unknown question for stage {stage['id']}: {question_id}")
    q = questions[question_id]
    if select_all_recommended:
        values = [o["value"] for o in q.get("options", []) if o.get("recommended")]
    if choice == "answered" and q.get("required") and not values:
        die("required question needs at least one --value")
    if choice == "deferred" and not note:
        note = "Deferred with an explicit assumption; revisit before release."
    if choice == "decide" and not note:
        note = "User requested a joint decision; capture the options and recommendation."
    if choice == "discovery" and not note:
        note = "Recorded as an open discovery item; validate the assumption before the gate."
    if choice == "brainstorm" and not note:
        note = "User requested a brainstorming pass before selecting an option."
    answers = _load_answers(path, pid, stage["id"])
    answers["answers"][question_id] = {
        "values": values,
        "choice": choice,
        "note": note or "",
        "evidence": evidence,
        "sources": sources,
        "provenance": provenance,
        "answered_at": now(),
    }
    _save_answers(path, pid, stage["id"], answers)
    st = playbook_load(path, pid)
    idx = int(st.get("current", 0))
    if idx == index:
        stage_state = st["stages"][idx]
        stage_state["inputs"] = _stage_progress(
            stage, answers, _load_research(path, pid, stage["id"])
        )
        stage_state["last_activity"] = now()
        st["updated_at"] = now()
        write_json(_pb_state(path, pid), st)
        _sync_project(path, pid, st)
    _event(path, pid, "answer", {"question": question_id, "choice": choice, "values": values})
    research = _load_research(path, pid, stage["id"])
    progress = _stage_progress(stage, answers, research)
    return {
        "saved": question_id,
        "stage": stage["name"],
        "choice": choice,
        "progress": progress,
        "status_update": _stage_status_update(pb, index, stage, progress, research),
        "research_request": _research_request(stage, q) if choice == "research" else None,
        "brainstorm_request": _brainstorm_request(stage, q) if choice == "brainstorm" else None,
        "next_question": _next_step_prompt(pb, index, stage, progress, research),
    }


def playbook_research(
    path: Path,
    pid: str,
    stage_ref: str,
    status: str,
    queries: list,
    sources: list,
    title: str | None,
    published: str | None,
    findings: list,
    brief: str | None,
    question_id: str | None = None,
    options: list | None = None,
) -> dict:
    pb = playbook_show(pid, path)
    index = _stage_ref(pb, stage_ref)
    stage = pb["stages"][index]
    research = _load_research(path, pid, stage["id"])
    if status:
        research["status"] = status
    for query in queries:
        if query not in research["queries"]:
            research["queries"].append(query)
    if sources:
        for url in sources:
            src = {"url": url}
            if title:
                src["title"] = title
            if published:
                src["published"] = published
            research["sources"].append(src)
    for finding in findings:
        if finding not in research["findings"]:
            research["findings"].append(finding)
    if brief is not None:
        research["brief"] = brief
    if question_id:
        entry = research["questions"].setdefault(
            question_id,
            {"status": "not-started", "queries": [], "sources": [], "findings": [], "options": []},
        )
        entry["status"] = status or "complete"
        for query in queries:
            if query not in entry["queries"]:
                entry["queries"].append(query)
        for url in sources:
            if url not in entry["sources"]:
                entry["sources"].append(url)
        for finding in findings:
            if finding not in entry["findings"]:
                entry["findings"].append(finding)
        if brief is not None:
            entry["brief"] = brief
        for raw in options:
            label, _, desc = raw.partition("|")
            option = {
                "value": re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-"),
                "label": label,
                "description": desc or f"{label}. Chosen from cited research for this question.",
                "recommended": False,
            }
            if not any(o["value"] == option["value"] for o in entry["options"]):
                entry["options"].append(option)
    if research["status"] == "not-started" and (queries or sources or findings or brief):
        research["status"] = "in-progress"
    _save_research(path, pid, stage["id"], research)
    st = playbook_load(path, pid)
    idx = int(st.get("current", 0))
    if idx == index:
        st["stages"][idx]["research"] = research["status"]
        st["stages"][idx]["research_sources"] = len(research["sources"])
        st["updated_at"] = now()
        write_json(_pb_state(path, pid), st)
        _sync_project(path, pid, st)
    _event(
        path,
        pid,
        "research",
        {
            "stage": stage["id"],
            "question": question_id,
            "status": research["status"],
            "sources": len(research["sources"]),
        },
    )
    answers = _load_answers(path, pid, stage["id"])
    progress = _stage_progress(stage, answers, research)
    return {
        "stage": stage["name"],
        "research": {
            "status": research["status"],
            "queries": len(research["queries"]),
            "sources": len(research["sources"]),
            "findings": len(research["findings"]),
            "questions": len(research.get("questions", {})),
            "path": str(_stage_dir(path, pid, stage["id"]) / "research.md"),
        },
        "progress": progress,
        "status_update": _stage_status_update(pb, index, stage, progress, research),
        "next_question": _next_step_prompt(pb, index, stage, progress, research),
    }


def playbook_resume(
    path: Path, pid: str, stage_ref: str | None = None, force: bool = False
) -> dict:
    pb = playbook_show(pid, path)
    st = playbook_load(path, pid)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    _register_project(path, pid)
    _acquire_lock(path, pid, force)
    _event(path, pid, "resume", {"stage": stage_ref})
    _sync_project(path, pid, st)
    index = _stage_ref(pb, stage_ref) if stage_ref else int(st.get("current", 0))
    if stage_ref:
        for i, item in enumerate(st["stages"]):
            if i < index and item.get("status") in ("pending", "active"):
                item["status"] = "skipped"
        st["stages"][index]["status"] = "active"
        st["current"] = index
        st["updated_at"] = now()
        write_json(_pb_state(path, pid), st)
    stage = pb["stages"][index]
    answers = _load_answers(path, pid, stage["id"])
    research = _load_research(path, pid, stage["id"])
    _apply_researched_options(stage, research)
    progress = _stage_progress(stage, answers, research)
    stage_source = (st.get("stage_input_sources") or {}).get(stage["id"]) or st.get("input_source")
    stage_research_required = stage_source not in ("existing",)
    stage_research_request = None
    if stage_research_required and research.get("status") != "complete":
        stage_research_request = {
            "required": True,
            "stage": stage["id"],
            "source": stage_source,
            "objective": (stage.get("research") or {}).get("objective")
            or f"Research industry-standard inputs and recommendations for {stage['name']}.",
            "queries": list((stage.get("research") or {}).get("queries", [])),
            "source_types": list((stage.get("research") or {}).get("source_types", [])),
            "deliverable": (stage.get("research") or {}).get("deliverable", ""),
            "then": "Present cited recommendations and rebuild the stage options before asking any question.",
        }
    return {
        "playbook": pid,
        "status": st.get("status"),
        "stage": {
            "index": index + 1,
            "total": len(pb["stages"]),
            "id": stage["id"],
            "name": stage["name"],
            "status": st["stages"][index].get("status"),
        },
        "progress": progress,
        "research": research.get("status", "not-started"),
        "status_update": _stage_status_update(pb, index, stage, progress, research),
        "resume_with": str(_stage_dir(path, pid, stage["id"]) / "answers.json"),
        "questions": stage.get("questions", []),
        "question_batches": _question_batches(stage, answers),
        "next_interview_question": _next_interview_question(stage, answers, research),
        "research_requests": [
            _research_request(stage, question)
            for question in stage.get("questions", [])
            if question["id"] not in answers.get("answers", {})
            and question.get("research_before_ask")
            and (research.get("questions") or {}).get(question["id"], {}).get("status")
            != "complete"
        ],
        "input_source": stage_source,
        "input_source_prompt": _input_source_prompt(stage, stage_source),
        "stage_research_required": stage_research_required,
        "stage_research_request": stage_research_request,
        "brainstorm": stage.get("brainstorm", []),
        "stage_navigator": _stage_navigator(pb, st),
        "stage_todos": _stage_todos(stage),
        "project_brief": st.get("project_brief", {}),
        "pending_changes": st.get("pending_changes", []),
        "approved_changes": st.get("approved_changes", []),
        "next_question": _next_step_prompt(pb, index, stage, progress, research),
    }


def playbook_start(pid: str, path: Path, params: dict) -> dict:
    pb = playbook_show(pid, path)
    path = path.resolve()
    path.mkdir(parents=True, exist_ok=True)
    dest = _pb_state(path, pid)
    if dest.exists():
        die(f"playbook '{pid}' already started in {path} (resume with `playbook status`)")
    missing = [
        p["key"] for p in pb.get("parameters", []) if p.get("required") and not params.get(p["key"])
    ]
    if missing:
        die(f"missing required parameters: {', '.join(missing)}")
    state = {
        "id": pid,
        "name": pb["name"],
        "domain": pb["domain"],
        "started_at": now(),
        "updated_at": now(),
        "params": params,
        "current": 0,
        "status": "running",
        "stages": [
            {"id": s["id"], "name": s["name"], "status": "pending", "evidence": [], "gate": None}
            for s in pb["stages"]
        ],
    }
    state["stages"][0]["status"] = "active"
    dest.parent.mkdir(parents=True, exist_ok=True)
    _register_project(path, pid, params=params, name=_project_name(path, params), create=True)
    _acquire_lock(path, pid)
    write_json(dest, state)
    _sync_project(path, pid, state)
    _event(path, pid, "start", {"params": params})
    first = pb["stages"][0]
    view = playbook_interview(path, pid, first["id"])
    return {
        "started": pid,
        "state": str(dest),
        "stage": first["name"],
        "modes": first["modes"],
        "gate": [i["criterion"] for i in (first.get("gate") or {}).get("items", [])],
        "status_update": view["status_update"],
        "research": view["research"],
        "question_count": len(view["questions"]),
        "question_batches": view["question_batches"],
        "next_interview_question": view["next_interview_question"],
        "research_requests": view["research_requests"],
        "stage_navigator": view["stage_navigator"],
        "stage_todos": view["stage_todos"],
        "next_question": view["next_question"],
    }


def playbook_compose(name: str, stage_ids: list, path: Path) -> dict:
    stage_lib = read_json(ASSETS / "playbooks" / "stages.json", {}).get("stages", {})
    chosen = []
    for sid in stage_ids:
        if sid not in stage_lib:
            die(f"unknown stage: {sid}")
        chosen.append(json.loads(json.dumps(stage_lib[sid])))
    if not chosen:
        die("choose at least one stage")
    slug = slugify(name, 4)
    pid = f"custom-{slug}"
    defs = path / ".playbooks" / "defs"
    defs.mkdir(parents=True, exist_ok=True)
    definition = {
        "id": pid,
        "name": name,
        "domain": "custom",
        "version": "1.0.0",
        "purpose": f"Custom playbook: {name}",
        "outcomes": [],
        "parameters": [],
        "stages": chosen,
        "next": [],
    }
    write_json(defs / f"{pid}.json", definition)
    return {
        "composed": pid,
        "stages": [s["id"] for s in chosen],
        "definition": str(defs / f"{pid}.json"),
    }


def playbook_load(path: Path, pid: str | None = None) -> dict:
    base = _pb_base(path)
    if pid:
        f = base / f"{pid}.json"
        if not f.is_file():
            die(f"playbook '{pid}' not started in {path}")
        return read_json(f, {})
    files = sorted(base.glob("*.json")) if base.is_dir() else []
    if not files:
        die("no playbook started here")
    return read_json(files[0], {})


def playbook_status(path: Path, pid: str | None = None) -> dict:
    st = playbook_load(path, pid)
    pb = playbook_show(st["id"], path)
    if _sync_state(pb, st):
        write_json(_pb_state(path, st["id"]), st)
    out = {
        k: st.get(k) for k in ("id", "name", "domain", "params", "current", "status", "started_at")
    } | {"stages": st.get("stages", [])}
    idx = int(st.get("current", 0))
    if idx < len(st.get("stages", [])):
        sid = st["stages"][idx]["id"]
        answers = _load_answers(path, st["id"], sid)
        research = _load_research(path, st["id"], sid)
        progress = _stage_progress(pb["stages"][idx], answers, research)
        out["answers_path"] = str(_answers_path(path, st["id"], sid))
        out["research_path"] = str(_research_path(path, st["id"], sid))
        out["recorded_answers"] = len(answers.get("answers", {}))
        out["research_status"] = research.get("status", "not-started")
        out["input_progress"] = progress
        out["status_update"] = _stage_status_update(pb, idx, pb["stages"][idx], progress, research)
        out["next_question"] = _next_step_prompt(pb, idx, pb["stages"][idx], progress, research)
    return out


def playbook_gate(
    path: Path,
    pid: str,
    evidence: str | None,
    override: bool = False,
    reason: str | None = None,
    items: list | None = None,
) -> dict:
    st = playbook_load(path, pid)
    pb = playbook_show(pid, path)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    idx = int(st.get("current", 0))
    if idx >= len(st["stages"]):
        die("playbook already complete")
    stage = st["stages"][idx]
    if stage["status"] == "passed":
        return {"stage": stage["name"], "status": "already-passed"}
    definition = pb["stages"][idx]
    criteria = (definition.get("gate") or {}).get("items", [])
    supplied = {}
    for item in items or []:
        if "=" not in item:
            die("--item must be id=evidence")
        key, val = item.split("=", 1)
        supplied[key] = val
    if criteria and not supplied and evidence:
        supplied = {c["id"]: evidence for c in criteria}
    missing = [c["id"] for c in criteria if c.get("mandatory", True) and c["id"] not in supplied]
    if criteria and missing and not override:
        die(
            f"gate evidence missing for: {', '.join(missing)} (use --item id=evidence or --override --reason)"
        )
    if not evidence and not supplied and not override:
        die("gate requires --evidence, --item id=evidence, or --override --reason ...")
    if override and not reason:
        die("override requires --reason")
    answers = _load_answers(path, pid, definition["id"])
    research = _load_research(path, pid, definition["id"])
    progress = _stage_progress(definition, answers, research)
    if progress["open_discovery"] and not override:
        die(
            "gate blocked by deferred discovery items: "
            + ", ".join(progress["open_discovery"])
            + " (resolve them or use --override --reason)"
        )
    for key, val in supplied.items():
        stage["evidence"].append({"criterion": key, "value": val, "at": now()})
    if evidence and not supplied:
        stage["evidence"].append({"value": evidence, "at": now()})
    stage["status"] = "passed"
    stage["gate"] = {
        "at": now(),
        "by": "evidence" if (evidence or supplied) else "override",
        "reason": reason,
        "items": supplied,
        "evidence": evidence,
    }
    st["updated_at"] = now()
    write_json(_pb_state(path, pid), st)
    _sync_project(path, pid, st)
    _event(
        path,
        pid,
        "gate",
        {
            "stage": definition["id"],
            "status": "passed",
            "override": bool(override),
            "reason": reason,
        },
    )
    answers = _load_answers(path, pid, definition["id"])
    research = _load_research(path, pid, definition["id"])
    progress = _stage_progress(definition, answers, research)
    return {
        "stage": stage["name"],
        "status": "passed",
        "override": bool(override),
        "items": supplied,
        "input_progress": progress,
        "status_update": _stage_status_update(pb, idx, definition, progress, research),
        "next_question": _next_step_prompt(pb, idx, definition, progress, research),
    }


def playbook_next(path: Path, pid: str) -> dict:
    st = playbook_load(path, pid)
    pb = playbook_show(pid, path)
    if _sync_state(pb, st):
        write_json(_pb_state(path, pid), st)
    idx = int(st.get("current", 0))
    if idx >= len(st["stages"]):
        return {"status": "complete"}
    if st["stages"][idx]["status"] != "passed":
        die("current stage gate has not passed")
    st["stages"][idx]["status"] = "done"
    if idx + 1 >= len(st["stages"]):
        st["status"] = "complete"
        st["current"] = idx + 1
        write_json(_pb_state(path, pid), st)
        _sync_project(path, pid, st)
        _event(path, pid, "complete")
        return {
            "status": "complete",
            "playbook": pid,
            "next_question": {
                "question": "The playbook is complete. What should we do with the delivered artifacts?",
                "header": "Playbook complete",
                "options": [
                    {
                        "label": "Run a post-launch review",
                        "description": "Assess outcomes, evidence, operational readiness and lessons learned.",
                    },
                    {
                        "label": "Start a follow-on playbook",
                        "description": "Choose the next playbook while preserving this project's artifacts.",
                    },
                    {
                        "label": "Export the artifact inventory",
                        "description": "Package the complete evidence trail for handover.",
                    },
                ],
                "multiple": False,
            },
        }
    st["current"] = idx + 1
    st["stages"][idx + 1]["status"] = "active"
    write_json(_pb_state(path, pid), st)
    _sync_project(path, pid, st)
    _event(path, pid, "next", {"stage": st["stages"][idx + 1]["id"]})
    pb = playbook_show(pid, path)
    nxt = pb["stages"][idx + 1]
    view = playbook_interview(path, pid, nxt["id"])
    return {
        "status": "running",
        "stage": nxt["name"],
        "modes": nxt["modes"],
        "gate": [i["criterion"] for i in (nxt.get("gate") or {}).get("items", [])],
        "artifacts": nxt["artifacts"],
        "status_update": view["status_update"],
        "question_count": len(view["questions"]),
        "next_question": view["next_question"],
    }


PLAN_STATE = "state.json"
PLAN_MODEL = "plan.json"
DAY_ABBR = {
    "mon": "Monday",
    "tue": "Tuesday",
    "wed": "Wednesday",
    "thu": "Thursday",
    "fri": "Friday",
    "sat": "Saturday",
    "sun": "Sunday",
}


def _sdd_dir(folder: Path) -> Path:
    return folder / ".sdd"


def _pstate(folder: Path) -> Path:
    return _sdd_dir(folder) / PLAN_STATE


def plan_load(folder: Path, required: bool = True) -> dict:
    path = _pstate(folder)
    if not path.is_file():
        if required:
            die(f"not a plan workspace: {path} missing (run `plan init`)")
        return {}
    return read_json(path, {})


def plan_save(folder: Path, st: dict) -> None:
    st["updated_at"] = now()
    write_json(_pstate(folder), st)


def _ensure_plan_dirs(folder: Path) -> None:
    for rel in (
        ".sdd",
        ".sdd/days",
        ".sdd/context",
        ".sdd/evidence",
        ".sdd/gates",
        ".sdd/backups",
        ".sdd/daily",
        ".sdd/weeks",
        ".sdd/months",
        ".sdd/portfolio",
        ".sdd/research",
    ):
        (folder / rel).mkdir(parents=True, exist_ok=True)


def _nearest_heading(lines: list, index: int) -> str:
    for i in range(index, -1, -1):
        if lines[i].startswith("#"):
            return lines[i].lstrip("#").strip()
    return ""


def _table_rows(lines: list, start: int) -> tuple[list, int]:
    rows = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c.replace(" ", "")) for c in cells if c):
            rows.append(cells)
        i += 1
    return rows, i


def _find_table(lines: list, start: int) -> tuple[list, int]:
    """Skip prose/blank lines after a heading until the first table row."""
    j = start
    while j < len(lines):
        s = lines[j].strip()
        if s.startswith("|"):
            return _table_rows(lines, j)
        if s.startswith("#"):
            break
        j += 1
    return [], start


def parse_phase_doc(path: Path) -> dict:
    lines = read_text(path).splitlines()
    m = re.match(r"^(\d{2})-phase-(.+)\.md$", path.name)
    number = int(m.group(1)) if m else 0
    label = m.group(2).replace("-", " ") if m else path.stem
    title = next((ln[2:].strip() for ln in lines if ln.startswith("# ")), path.stem)
    phase = {
        "number": number,
        "label": label,
        "title": title,
        "file": path.name,
        "gate_criteria": [],
        "weeks": [],
        "days": [],
        "checkboxes": [],
        "goals": [],
        "entry_exit": [],
    }
    section = ""
    subsection = ""
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line[3:].strip()
            subsection = ""
            i += 1
            continue
        if line.startswith("### "):
            subsection = line[4:].strip()
            wm = re.match(r"Week\s+(\d+)\s*[^\w\s]+\s*(.*)", subsection)
            if wm:
                week_no = int(wm.group(1))
                rows, i2 = _find_table(lines, i + 1)
                tasks = []
                if rows:
                    header = [c.lower() for c in rows[0]]
                    for r_idx, row in enumerate(rows[1:], start=1):
                        if len(row) < 3:
                            continue
                        day = (
                            row[header.index("day")]
                            if "day" in header and len(row) > header.index("day")
                            else ""
                        )
                        block = (
                            row[header.index("block")]
                            if "block" in header and len(row) > header.index("block")
                            else ""
                        )
                        task = (
                            row[header.index("task")]
                            if "task" in header and len(row) > header.index("task")
                            else row[-2]
                        )
                        proof = (
                            row[header.index("proof")]
                            if "proof" in header and len(row) > header.index("proof")
                            else row[-1]
                        )
                        tasks.append(
                            {
                                "id": f"p{number:02d}-w{week_no:02d}-t{r_idx}",
                                "day": day,
                                "block": block,
                                "text": task,
                                "proof": proof,
                                "line": None,
                            }
                        )
                phase["weeks"].append(
                    {"number": week_no, "title": wm.group(2).strip(), "tasks": tasks, "line": i + 1}
                )
                i = max(i2, i + 1)
                continue
            dm = re.match(r"Day\s+(\d+)", subsection)
            if dm:
                rows, i2 = _find_table(lines, i + 1)
                entries = []
                if rows:
                    header = [c.lower() for c in rows[0]]
                    for _r_idx, row in enumerate(rows[1:], start=1):
                        if len(row) < 2:
                            continue
                        time = row[0]
                        action = (
                            row[header.index("action")]
                            if "action" in header and len(row) > header.index("action")
                            else row[1]
                        )
                        done = (
                            row[header.index("done when")]
                            if "done when" in header and len(row) > header.index("done when")
                            else (row[2] if len(row) > 2 else "")
                        )
                        entries.append({"time": time, "action": action, "done": done})
                phase["days"].append(
                    {"day": int(dm.group(1)), "title": subsection, "entries": entries}
                )
                i = max(i2, i + 1)
                continue
        if section.startswith("1.") and subsection == "The gate" and line.strip().startswith(">"):
            text = line.lstrip("> ").strip()
            gm = re.match(r"\d+\.\s*(.*)", text)
            if gm:
                phase["gate_criteria"].append(gm.group(1))
        if section.startswith("2. SMART") and re.match(r"^[-*]\s+", line.strip()):
            phase["goals"].append(line.strip()[2:])
        if section.startswith("3. Entry") and re.match(r"^[-*]\s+", line.strip()):
            phase["entry_exit"].append(line.strip()[2:])
        cb = re.match(r"^\s*-\s*\[([ xX])\]\s*(.*)", line)
        if cb:
            phase["checkboxes"].append(
                {
                    "id": f"p{number:02d}-c{len(phase['checkboxes']) + 1:03d}",
                    "text": cb.group(2).strip(),
                    "done": cb.group(1).lower() == "x",
                    "line": i + 1,
                    "section": section,
                    "subsection": subsection,
                }
            )
        i += 1
    for week in phase["weeks"]:
        for task in week["tasks"]:
            task["week"] = week["number"]
    return phase


def parse_projects(path: Path) -> list:
    if not path.is_file():
        return []
    lines = read_text(path).splitlines()
    projects = []
    current = None
    for i, line in enumerate(lines):
        m = re.match(r"^##\s+\d+\.\s+(F\d+)\s*[^\w\s]+\s*(.+)", line)
        if m:
            current = {
                "id": m.group(1),
                "title": m.group(2).strip(),
                "line": i + 1,
                "repo": None,
                "status": "planned",
                "summary": "",
            }
            projects.append(current)
            continue
        if current and line.startswith("## "):
            current = None
        if (
            current
            and line.strip()
            and not current["summary"]
            and not line.startswith(("#", "|", ">"))
        ):
            current["summary"] = line.strip()[:500]
    return projects


def parse_metrics(path: Path) -> list:
    if not path.is_file():
        return []
    text = read_text(path)
    m = re.search(r"##\s+6\.\s+The twelve metrics(.*?)(?:\n##\s+7\.)", text, re.S)
    block = m.group(1) if m else ""
    names = []
    idx = None
    for line in block.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if idx is None:
            lowered = [c.lower() for c in cells]
            idx = lowered.index("metric") if "metric" in lowered else 1
            continue
        if len(cells) > idx and not set(cells[idx]) <= {"-", ":"}:
            names.append(cells[idx])
    return names


def import_plan(folder: Path, vault: str | None = None) -> dict:
    folder = folder.resolve()
    if not folder.is_dir():
        die(f"plan folder not found: {folder}")
    docs = sorted(folder.glob("*.md"), key=lambda p: p.name)
    phase_files = [p for p in docs if re.match(r"^\d{2}-phase-.+\.md$", p.name)]
    if not phase_files:
        die("no NN-phase-*.md files found; pass the plan folder")
    phases = [parse_phase_doc(p) for p in phase_files]
    phases.sort(key=lambda p: p["number"])
    projects = parse_projects(folder / "13-projects-and-shipped-systems.md")
    metrics = parse_metrics(folder / "14-tracking-and-tooling.md")
    model = {
        "schema_version": SCHEMA_VERSION,
        "plan": {
            "id": folder.name,
            "title": phases[0]["title"],
            "folder": str(folder),
            "imported_at": now(),
            "docs": [p.name for p in docs],
        },
        "phases": phases,
        "projects": projects,
        "metrics": metrics,
        "vault": vault or str((folder.parent / "career").resolve()),
    }
    _ensure_plan_dirs(folder)
    write_json(_sdd_dir(folder) / PLAN_MODEL, model)
    old = plan_load(folder, required=False)
    tasks_state = old.get("tasks", {})
    for phase in phases:
        for week in phase["weeks"]:
            for task in week["tasks"]:
                tasks_state.setdefault(task["id"], {"done": False, "evidence": [], "counter": None})
        for cb in phase["checkboxes"]:
            tasks_state.setdefault(cb["id"], {"done": cb["done"], "evidence": [], "counter": None})
    st = {
        "schema_version": SCHEMA_VERSION,
        "engine_version": ENGINE_VERSION,
        "plan_id": model["plan"]["id"],
        "folder": str(folder),
        "vault": model["vault"],
        "created_at": old.get("created_at", now()),
        "cursor": old.get("cursor") or {"phase": phases[0]["number"], "week": 1, "day": 1},
        "tasks": tasks_state,
        "gates": old.get("gates", {}),
        "metrics": old.get("metrics", []),
        "evidence": old.get("evidence", []),
        "projects": old.get("projects", {}),
        "research": old.get("research", []),
        "log": old.get("log", []),
    }
    plan_save(folder, st)
    phase_count = len(phases)
    task_count = sum(len(w["tasks"]) for p in phases for w in p["weeks"])
    return {
        "project": str(folder),
        "phases": phase_count,
        "weeks": sum(len(p["weeks"]) for p in phases),
        "tasks": task_count,
        "checkboxes": sum(len(p["checkboxes"]) for p in phases),
        "projects": [p["id"] for p in projects],
        "metrics": metrics,
        "vault": st["vault"],
        "state": str(_pstate(folder)),
    }


def plan_status(folder: Path) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    by_phase = []
    for phase in model.get("phases", []):
        ids = [t["id"] for w in phase["weeks"] for t in w["tasks"]]
        ids += [c["id"] for c in phase["checkboxes"]]
        done = sum(1 for tid in ids if st["tasks"].get(tid, {}).get("done"))
        by_phase.append(
            {
                "phase": phase["number"],
                "title": phase["title"],
                "tasks": len(ids),
                "done": done,
                "weeks": len(phase["weeks"]),
                "gate": st.get("gates", {})
                .get(str(phase["number"]), {})
                .get("decision", "pending"),
            }
        )
    cur = st["cursor"]
    phase = next((p for p in model.get("phases", []) if p["number"] == cur["phase"]), None)
    return {
        "plan": model.get("plan"),
        "cursor": cur,
        "current_phase": phase["title"] if phase else None,
        "phases": by_phase,
        "metrics": len(st.get("metrics", [])),
        "evidence": len(st.get("evidence", [])),
        "projects": model.get("projects", []),
    }


def _phase_by_number(model: dict, number: int) -> dict:
    phase = next((p for p in model.get("phases", []) if p["number"] == number), None)
    if not phase:
        die(f"phase {number} not found")
    return phase


def _day_tasks(phase: dict, week_no: int, day_no: int) -> list:
    """Canonical tasks come from the week table; day scripts supply time guidance."""
    week = next((w for w in phase["weeks"] if w["number"] == week_no), None)
    day_name = list(DAY_ABBR.values())[(day_no - 1) % 7]
    guide = []
    for d in phase.get("days", []):
        if d["day"] == day_no:
            guide = [
                {"time": e["time"], "action": e["action"], "done": e["done"]} for e in d["entries"]
            ]
            break
    out = []
    if week:
        for task in week["tasks"]:
            if str(task.get("day", "")).strip().lower()[:3] == day_name[:3].lower():
                out.append({**task, "source": "week-table"})
    if not out and guide:
        out = [
            {
                "id": f"p{phase['number']:02d}-d{day_no:02d}-e{i}",
                "day": day_name,
                "time": e["time"],
                "text": e["action"],
                "proof": e["done"],
                "source": "day-script",
            }
            for i, e in enumerate(guide, 1)
        ]
    return out


def plan_today(
    folder: Path,
    phase_no: int | None = None,
    week_no: int | None = None,
    day_no: int | None = None,
    advance: bool = False,
) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    cur = st["cursor"]
    if phase_no is not None:
        cur.update({"phase": phase_no, "week": 1, "day": 1})
    if week_no is not None:
        cur["week"] = week_no
    if day_no is not None:
        cur["day"] = day_no
    phase = _phase_by_number(model, cur["phase"])
    tasks = _day_tasks(phase, cur["week"], cur["day"])
    guide = next((d["entries"] for d in phase.get("days", []) if d["day"] == cur["day"]), [])
    for task in tasks:
        done = st["tasks"].get(task["id"], {})
        task["done"] = bool(done.get("done"))
        task["evidence"] = done.get("evidence", [])
        task["counter"] = done.get("counter")
    week = next((w for w in phase["weeks"] if w["number"] == cur["week"]), {})
    pack = {
        "phase": phase["number"],
        "phase_title": phase["title"],
        "week": cur["week"],
        "week_title": week.get("title"),
        "day": cur["day"],
        "tasks": tasks,
        "gate": phase.get("gate_criteria", []),
        "goals": phase.get("goals", [])[:5],
        "guide": guide,
        "context_file": str(_sdd_dir(folder) / "context" / "current.md"),
        "progress": {"done": sum(1 for t in tasks if t["done"]), "total": len(tasks)},
    }
    context = [
        f"# {phase['title']} ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â Week {cur['week']}, Day {cur['day']}",
        "",
    ]
    if week.get("title"):
        context.append(f"**Week theme:** {week['title']}")
    context.append("")
    for t in tasks:
        mark = "x" if t["done"] else " "
        context.append(f"- [{mark}] {t.get('time', '')} {t['text']}  ")
        if t.get("proof"):
            context.append(f"  Proof: {t['proof']}")
    if phase.get("gate_criteria"):
        context += ["", "## Phase gate", ""]
        context += [f"- {g}" for g in phase["gate_criteria"]]
    write_text(_sdd_dir(folder) / "context" / "current.md", "\n".join(context) + "\n")
    st["cursor"] = cur
    if advance:
        if cur["day"] < 7:
            st["cursor"]["day"] = cur["day"] + 1
        else:
            st["cursor"] = {"phase": cur["phase"], "week": cur["week"] + 1, "day": 1}
    plan_save(folder, st)
    return pack


def plan_tick(
    folder: Path,
    task_id: str,
    evidence: str | None = None,
    counter: int | None = None,
    override: bool = False,
    reason: str | None = None,
) -> dict:
    st = plan_load(folder)
    rec = st["tasks"].setdefault(task_id, {"done": False, "evidence": [], "counter": None})
    if not evidence and not override:
        die("hard evidence required: pass --evidence <link-or-path> or --override --reason ...")
    if override and not reason:
        die("override requires --reason")
    if evidence:
        entry = {"task": task_id, "value": evidence, "at": now()}
        st["evidence"].append(entry)
        rec["evidence"].append(entry)
    if counter is not None:
        rec["counter"] = counter
    rec["done"] = True
    if override:
        rec["override"] = {"reason": reason, "at": now()}
        st["log"].append({"type": "override", "task": task_id, "reason": reason, "at": now()})
    plan_save(folder, st)
    return {
        "task": task_id,
        "done": True,
        "evidence": rec["evidence"],
        "counter": rec.get("counter"),
        "override": rec.get("override"),
    }


def generate_days(folder: Path, phase_no: int | None = None, all_phases: bool = False) -> dict:
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    targets = model.get("phases", [])
    if not all_phases:
        targets = [p for p in targets if p["number"] == (phase_no or 1)]
    written = []
    for phase in targets:
        out_dir = _sdd_dir(folder) / "days" / f"phase-{phase['number']:02d}"
        out_dir.mkdir(parents=True, exist_ok=True)
        day_no = 0
        for week in phase["weeks"]:
            for d in range(1, 8):
                day_no += 1
                tasks = _day_tasks(phase, week["number"], d)
                lines = [
                    f"# Phase {phase['number']}, Week {week['number']}, Day {d}",
                    "",
                    f"**Week theme:** {week['title']}",
                    "",
                ]
                if tasks:
                    lines.append("| Task | Proof | Done |")
                    lines.append("| --- | --- | --- |")
                    for t in tasks:
                        lines.append(f"| {t['text']} | {t.get('proof', '')} | [ ] |")
                else:
                    lines.append("_No scheduled tasks; use the week deliverables._")
                path = out_dir / f"day-{day_no:03d}.md"
                write_text(path, "\n".join(lines) + "\n")
                written.append(str(path.relative_to(folder)))
    return {"written": len(written), "sample": written[:3]}


def plan_month(folder: Path) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    cur = st["cursor"]
    phase = _phase_by_number(model, cur["phase"])
    lines = [
        f"# Phase {phase['number']} ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â monthly checkpoint",
        "",
        f"**Phase:** {phase['title']}",
        f"**Cursor:** week {cur['week']}, day {cur['day']}",
        "",
    ]
    total = done = 0
    for week in phase["weeks"]:
        wdone = sum(1 for t in week["tasks"] if st["tasks"].get(t["id"], {}).get("done"))
        total += len(week["tasks"])
        done += wdone
        lines.append(
            f"- Week {week['number']}: {wdone}/{len(week['tasks'])} ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â {week['title']}"
        )
    lines += ["", f"**Phase progress:** {done}/{total} scheduled tasks", "", "## Gate", ""]
    lines += [f"- {g}" for g in phase.get("gate_criteria", [])]
    lines += ["", "## Metrics", ""]
    latest = {}
    for m in st.get("metrics", []):
        latest[m["name"]] = m["value"]
    lines += [f"- {k}: {v}" for k, v in latest.items()] or ["- none recorded"]
    lines += ["", "## Decisions", ""]
    lines += [
        f"- {e['at']} {e.get('type')}: {e.get('reason', '')}"
        for e in st.get("log", [])
        if e.get("type") in ("override", "gate-override")
    ] or ["- none"]
    path = (
        _sdd_dir(folder) / "months" / f"phase-{phase['number']:02d}-m{cur['week'] // 4 + 1:02d}.md"
    )
    write_text(path, "\n".join(lines) + "\n")
    return {"monthly": str(path), "tasks_done": done, "tasks_total": total}


def plan_close(
    folder: Path, note: str | None = None, shipped: str | None = None, advance: bool = True
) -> dict:
    pack = plan_today(folder)
    date = datetime.now().strftime("%Y-%m-%d")
    done = [t for t in pack["tasks"] if t["done"]]
    pending = [t for t in pack["tasks"] if not t["done"]]
    lines = [
        f"# {date}",
        "",
        f"**Phase:** {pack['phase']} ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â {pack['phase_title']}",
        f"**Week {pack['week']}, Day {pack['day']}**",
        "",
        "## Shipped",
        "",
        f"- {shipped or 'none recorded'}",
        "",
        "## Completed",
        "",
    ]
    lines += [f"- {t['id']} {t['text']}" for t in done] or ["- none"]
    lines += ["", "## Pending", ""]
    lines += [f"- {t['id']} {t['text']}" for t in pending] or ["- none"]
    if note:
        lines += ["", "## Note", "", note]
    path = _sdd_dir(folder) / "daily" / f"{date}.md"
    write_text(path, "\n".join(lines) + "\n")
    if advance:
        plan_today(folder, advance=True)
    return {
        "daily": str(path),
        "completed": len(done),
        "pending": len(pending),
        "advanced": advance,
    }


def plan_week(folder: Path) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    cur = st["cursor"]
    phase = _phase_by_number(model, cur["phase"])
    week = next((w for w in phase["weeks"] if w["number"] == cur["week"]), {})
    done, pending = [], []
    for task in week.get("tasks", []):
        rec = st["tasks"].get(task["id"], {})
        (done if rec.get("done") else pending).append(task)
    evidence = [
        e
        for e in st.get("evidence", [])
        if e.get("task") in {t["id"] for t in week.get("tasks", [])}
    ]
    lines = [
        f"# Phase {phase['number']}, Week {week.get('number')}",
        "",
        f"**Theme:** {week.get('title', '')}",
        "",
        f"Completed: {len(done)} / {len(week.get('tasks', []))}",
        "",
        "## Completed",
        "",
    ]
    lines += [f"- {t['id']} {t['text']}" for t in done] or ["- none"]
    lines += ["", "## Pending", ""]
    lines += [f"- {t['id']} {t['text']}" for t in pending] or ["- none"]
    lines += ["", "## Evidence", ""]
    lines += [f"- {e['at']} {e['task']}: {e['value']}" for e in evidence] or ["- none"]
    lines += ["", "## Metrics snapshot", ""]
    recent = {}
    for m in st.get("metrics", []):
        recent[m["name"]] = m["value"]
    lines += [f"- {k}: {v}" for k, v in recent.items()] or ["- none recorded"]
    path = (
        _sdd_dir(folder)
        / "weeks"
        / f"phase-{phase['number']:02d}-w{week.get('number', cur['week']):02d}.md"
    )
    write_text(path, "\n".join(lines) + "\n")
    return {
        "weekly": str(path),
        "completed": len(done),
        "pending": len(pending),
        "evidence": len(evidence),
    }


def _export_daily_weekly(folder: Path, vault: Path) -> list:
    written = []
    daily_src = _sdd_dir(folder) / "daily"
    if daily_src.is_dir():
        for src in sorted(daily_src.glob("*.md")):
            dest = vault / "01-daily" / src.name
            write_text(dest, read_text(src))
            written.append(str(dest))
    weekly_src = _sdd_dir(folder) / "weeks"
    if weekly_src.is_dir():
        for src in sorted(weekly_src.glob("*.md")):
            dest = vault / "02-weekly" / src.name
            write_text(dest, read_text(src))
            written.append(str(dest))
    return written


def plan_evidence_add(
    folder: Path, task: str | None, value: str, kind: str = "link", note: str | None = None
) -> dict:
    st = plan_load(folder)
    entry = {
        "id": f"ev-{len(st['evidence']) + 1:04d}",
        "task": task,
        "kind": kind,
        "value": value,
        "note": note,
        "at": now(),
    }
    st["evidence"].append(entry)
    if task and task in st["tasks"]:
        st["tasks"][task].setdefault("evidence", []).append(entry)
    plan_save(folder, st)
    return entry


def plan_gate(
    folder: Path,
    phase_no: int,
    decision: str | None = None,
    override: bool = False,
    reason: str | None = None,
) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    phase = _phase_by_number(model, phase_no)
    ids = [t["id"] for w in phase["weeks"] for t in w["tasks"]]
    ids += [c["id"] for c in phase["checkboxes"]]
    missing = [tid for tid in ids if not st["tasks"].get(tid, {}).get("done")]
    evidence_ids = {e.get("task") for e in st.get("evidence", [])}
    evidence_gaps = [
        g
        for g in phase.get("gate_criteria", [])
        if not any(g[:40] in str(e.get("note") or "") for e in st.get("evidence", []))
    ]
    report = {
        "phase": phase_no,
        "title": phase["title"],
        "at": now(),
        "tasks_total": len(ids),
        "tasks_done": len(ids) - len(missing),
        "missing_total": len(missing),
        "missing_tasks": missing[:50],
        "gate_criteria": phase.get("gate_criteria", []),
        "criteria_without_matching_evidence": evidence_gaps,
        "evidence_count": len(evidence_ids - {None}),
    }
    ready = not missing and not evidence_gaps
    if decision is None:
        decision = "go" if ready else ("hold" if override else "hold")
    if override:
        if not reason:
            die("gate override requires --reason")
        st["log"].append(
            {"type": "gate-override", "phase": phase_no, "reason": reason, "at": now()}
        )
        report["override"] = {"reason": reason, "at": now()}
    if decision == "go" and not ready and not override:
        die("gate cannot pass without evidence; use --override --reason to record an exception")
    report["decision"] = decision
    st["gates"][str(phase_no)] = {**report, "decision": decision}
    out = _sdd_dir(folder) / "gates"
    out.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# Gate {phase_no}: {phase['title']}",
        "",
        f"- Decision: **{decision.upper()}**",
        f"- Date: {now()}",
        f"- Tasks: {report['tasks_done']}/{report['tasks_total']}",
        "",
        "## Criteria",
        "",
    ]
    for g in phase.get("gate_criteria", []):
        lines.append(f"- {g}")
    lines += ["", "## Missing tasks", ""]
    lines += [f"- {t}" for t in missing[:50]] or ["- none"]
    lines += ["", "## Evidence", ""]
    lines += [
        f"- {e['at']} {e.get('task') or ''}: {e['value']}"
        for e in st["evidence"]
        if e.get("task") in ids
    ] or ["- none"]
    if report.get("override"):
        lines += ["", f"**Override:** {reason}"]
    write_text(out / f"phase-{phase_no:02d}.md", "\n".join(lines) + "\n")
    plan_save(folder, st)
    return report


def plan_metrics_set(folder: Path, name: str, value: float, note: str | None = None) -> dict:
    st = plan_load(folder)
    entry = {"name": name, "value": value, "note": note, "at": now()}
    st["metrics"].append(entry)
    plan_save(folder, st)
    return entry


def markdown_to_pdf(src: Path, out: Path) -> dict:
    """Render a single markdown file to PDF with reportlab."""
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.platypus import (
            Paragraph,
            Preformatted,
            SimpleDocTemplate,
            Spacer,
            Table,
            TableStyle,
        )
    except ImportError:
        die("reportlab is required for PDF rendering")
    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=9.5, leading=13)
    small = ParagraphStyle("small", parent=body, fontSize=8, leading=10)
    doc = SimpleDocTemplate(
        str(out),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=src.stem,
    )
    story = []
    lines = read_text(src).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            story.append(Preformatted("\n".join(buf), body))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if (
            line.startswith("|")
            and i + 1 < len(lines)
            and set(lines[i + 1].replace("|", "").replace(" ", "")) <= {"-", ":"}
        ):
            rows, i = _table_rows(lines, i)
            if rows:
                data = [[Paragraph(_md_inline(c), small) for c in row] for row in rows]
                table = Table(data, repeatRows=1)
                table.setStyle(
                    TableStyle(
                        [
                            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
                            ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ]
                    )
                )
                story.append(table)
                story.append(Spacer(1, 6))
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            story.append(Paragraph(_md_inline(m.group(2)), styles[f"Heading{min(level, 3)}"]))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if re.match(r"^\s*[-*]\s+", line):
            text_ = re.sub(r"^\s*[-*]\s+", "", line)
            story.append(
                Paragraph(
                    "ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ "
                    + _md_inline(text_),
                    body,
                )
            )
            i += 1
            continue
        if line.strip().startswith(">"):
            story.append(Paragraph("<i>" + _md_inline(line.strip()[1:].strip()) + "</i>", body))
            i += 1
            continue
        if line.strip():
            story.append(Paragraph(_md_inline(line), body))
        else:
            story.append(Spacer(1, 5))
        i += 1
    doc.build(story)
    return {"pdf": str(out), "bytes": out.stat().st_size}


def _backup(folder: Path, path: Path) -> Path:
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    dest = _sdd_dir(folder) / "backups" / stamp / path.name
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(path, dest)
    return dest


def plan_doc_sync(folder: Path, phase_no: int, yes: bool = False) -> dict:
    if not yes:
        die("document changes require --yes (a timestamped backup is written first)")
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    phase = _phase_by_number(model, phase_no)
    st = plan_load(folder)
    path = folder / phase["file"]
    backup = _backup(folder, path)
    lines = read_text(path).splitlines()
    changed = 0
    for cb in phase.get("checkboxes", []):
        idx = cb["line"] - 1
        rec = st["tasks"].get(cb["id"], {})
        if rec.get("done") and idx < len(lines) and "- [ ]" in lines[idx]:
            lines[idx] = lines[idx].replace("- [ ]", "- [x]", 1)
            changed += 1
        elif not rec.get("done") and idx < len(lines) and "- [x]" in lines[idx]:
            lines[idx] = lines[idx].replace("- [x]", "- [ ]", 1)
            changed += 1
    start = "<!-- SDD-PROGRESS:START -->"
    end = "<!-- SDD-PROGRESS:END -->"
    block = [start, "## Progress (managed by sdd-engine)", ""]
    for week in phase["weeks"]:
        for task in week["tasks"]:
            done = st["tasks"].get(task["id"], {}).get("done")
            block.append(f"- [{'x' if done else ' '}] {task['id']} {task['text']}")
    block.append(end)
    text = "\n".join(lines)
    if start in text and end in text:
        pre = text.split(start)[0]
        post = text.split(end, 1)[1]
        text = pre + "\n".join(block) + post
    else:
        text = text.rstrip() + "\n\n" + "\n".join(block) + "\n"
    write_text(path, text)
    return {
        "phase": phase_no,
        "checkbox_changes": changed,
        "backup": str(backup),
        "progress_block": True,
    }


def _md_inline(text: str) -> str:
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"`([^`]+)`", r'<font face="Courier">\1</font>', text)
    return text


def plan_doc_render(folder: Path, phase_no: int, pdf: bool = True) -> dict:
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    phase = _phase_by_number(model, phase_no)
    src = folder / phase["file"]
    text = read_text(src)
    txt_path = src.with_suffix(".txt")
    write_text(txt_path, text)
    result = {"txt": str(txt_path)}
    if not pdf:
        return result
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.platypus import (
            Paragraph,
            Preformatted,
            SimpleDocTemplate,
            Spacer,
            Table,
            TableStyle,
        )
    except ImportError:
        die("reportlab is required for PDF rendering")
    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["BodyText"], fontSize=9.5, leading=13)
    small = ParagraphStyle("small", parent=body, fontSize=8, leading=10)
    doc = SimpleDocTemplate(
        str(src.with_suffix(".pdf")),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
        title=phase["title"],
    )
    story = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            buf = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                buf.append(lines[i])
                i += 1
            story.append(Preformatted("\n".join(buf), body))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if (
            line.startswith("|")
            and i + 1 < len(lines)
            and set(lines[i + 1].replace("|", "").replace(" ", "")) <= {"-", ":"}
        ):
            rows, i = _table_rows(lines, i)
            if rows:
                data = [[Paragraph(_md_inline(c), small) for c in row] for row in rows]
                table = Table(data, repeatRows=1)
                table.setStyle(
                    TableStyle(
                        [
                            ("GRID", (0, 0), (-1, -1), 0.25, colors.grey),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.whitesmoke),
                            ("VALIGN", (0, 0), (-1, -1), "TOP"),
                        ]
                    )
                )
                story.append(table)
                story.append(Spacer(1, 6))
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            style = styles[f"Heading{min(level, 3)}"]
            story.append(Paragraph(_md_inline(m.group(2)), style))
            story.append(Spacer(1, 4))
            i += 1
            continue
        if re.match(r"^\s*[-*]\s+", line):
            text_ = re.sub(r"^\s*[-*]\s+", "", line)
            story.append(
                Paragraph(
                    "ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¾ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¾ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¾Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€šÃ‚Â¦ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬ÃƒÂ¢Ã¢â‚¬Å¾Ã‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã‚Â¦ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã¢â‚¬Â ÃƒÂ¢Ã¢â€šÂ¬Ã¢â€žÂ¢ÃƒÆ’Ã†â€™Ãƒâ€šÃ‚Â¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡Ãƒâ€šÃ‚Â¬ÃƒÆ’Ã¢â‚¬Â¦Ãƒâ€šÃ‚Â¡ÃƒÆ’Ã†â€™Ãƒâ€ Ã¢â‚¬â„¢ÃƒÆ’Ã‚Â¢ÃƒÂ¢Ã¢â‚¬Å¡Ã‚Â¬Ãƒâ€¦Ã‚Â¡ÃƒÆ’Ã†â€™ÃƒÂ¢Ã¢â€šÂ¬Ã…Â¡ÃƒÆ’Ã¢â‚¬Å¡Ãƒâ€šÃ‚Â¢ "
                    + _md_inline(text_),
                    body,
                )
            )
            i += 1
            continue
        if line.strip().startswith(">"):
            story.append(Paragraph("<i>" + _md_inline(line.strip()[1:].strip()) + "</i>", body))
            i += 1
            continue
        if line.strip():
            story.append(Paragraph(_md_inline(line), body))
        else:
            story.append(Spacer(1, 5))
        i += 1
    doc.build(story)
    result["pdf"] = str(src.with_suffix(".pdf"))
    return result


def plan_vault_export(folder: Path) -> dict:
    st = plan_load(folder)
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    vault = Path(st.get("vault") or (folder.parent / "career"))
    dirs = [
        "00-inbox",
        "01-daily",
        "02-weekly",
        "03-monthly",
        "04-quarters",
        "05-phases",
        "06-clients",
        "07-projects",
        "08-pipeline",
        "09-learning",
        "10-money",
        "11-decisions",
    ]
    for d in dirs:
        (vault / d).mkdir(parents=True, exist_ok=True)
    written = []
    for phase in model.get("phases", []):
        path = vault / "05-phases" / f"phase-{phase['number']:02d}.md"
        lines = [
            f"# Phase {phase['number']}: {phase['title']}",
            "",
            f"Source: `{phase['file']}`",
            "",
            "## Gate criteria",
            "",
        ]
        lines += [f"- {g}" for g in phase.get("gate_criteria", [])]
        write_text(path, "\n".join(lines) + "\n")
        written.append(str(path))
    index = ["# Plan Index", "", f"Plan: {model.get('plan', {}).get('title')}", ""]
    for phase in model.get("phases", []):
        index.append(f"- [[phase-{phase['number']:02d}]] {phase['title']}")
    write_text(vault / "00-inbox" / "plan-index.md", "\n".join(index) + "\n")
    metrics = ["# Metrics", ""]
    metrics += [f"- {m['at']} {m['name']}: {m['value']}" for m in st.get("metrics", [])]
    write_text(vault / "10-money" / "metrics.md", "\n".join(metrics) + "\n")
    gates = ["# Gate decisions", ""]
    for pno, gate in st.get("gates", {}).items():
        gates.append(f"- Phase {pno}: {gate.get('decision')} ({gate.get('at')})")
    write_text(vault / "11-decisions" / "gates.md", "\n".join(gates) + "\n")
    written += _export_daily_weekly(folder, vault)
    return {"vault": str(vault), "written": written, "files": len(written)}


def plan_portfolio(
    folder: Path,
    action: str,
    project_id: str | None = None,
    path: str | None = None,
    yes: bool = False,
) -> dict:
    model = read_json(_sdd_dir(folder) / PLAN_MODEL, {})
    projects = model.get("projects", [])
    st = plan_load(folder, required=False)
    if action == "list":
        return {
            "projects": [
                {**p, "repo": st.get("projects", {}).get(p["id"], {}).get("repo")} for p in projects
            ]
        }
    target = next((p for p in projects if p["id"].lower() == str(project_id).lower()), None)
    if not target:
        die(f"project {project_id} not found")
    repo = Path(path or f"D:/Projects/{target['id'].lower()}-{slugify(target['title'], 3)}")
    if repo.exists() and any(repo.iterdir()) and not yes:
        die(f"target exists and is not empty: {repo}; pass --yes after confirming")
    if not yes:
        die("creating a portfolio repo requires --yes (ask the user first)")
    repo.mkdir(parents=True, exist_ok=True)
    do_init(repo, force=False, script="ps", agent="kilocode")
    st.setdefault("projects", {})[target["id"]] = {
        "repo": str(repo),
        "initialized_at": now(),
        "status": "specifying",
    }
    plan_save(folder, st)
    return {"project": target["id"], "repo": str(repo), "initialized": True}


def plan_research_add(
    folder: Path,
    claim: str,
    url: str | None = None,
    title: str | None = None,
    published: str | None = None,
) -> dict:
    st = plan_load(folder)
    entry = {"claim": claim, "url": url, "title": title, "published": published, "at": now()}
    st["research"].append(entry)
    plan_save(folder, st)
    return entry


def emit(obj, as_json: bool = True):
    print(json.dumps(obj, indent=2, ensure_ascii=False))


def add_common(p):
    p.add_argument("--root", default=None)
    p.add_argument("--json", action="store_true", default=False)


def build_parser():
    parser = argparse.ArgumentParser(prog="sdd", description="SDD Engine")
    parser.add_argument("--version", action="store_true")
    sub = parser.add_subparsers(dest="cmd")

    p = sub.add_parser("version")
    add_common(p)
    p = sub.add_parser("preflight")
    add_common(p)
    p = sub.add_parser("status")
    add_common(p)
    p = sub.add_parser("check")
    add_common(p)
    p = sub.add_parser("doctor")
    add_common(p)
    p = sub.add_parser("mode")
    add_common(p)
    p.add_argument("name")
    p.add_argument("--print", action="store_true")

    p = sub.add_parser("init")
    add_common(p)
    p.add_argument("path", nargs="?", default=".")
    p.add_argument("--here", action="store_true")
    p.add_argument("--force", action="store_true")
    p.add_argument("--script", default="ps", choices=["ps", "py", "sh"])
    p.add_argument("--agent", default="kilocode")
    p.add_argument("--offline", action="store_true")
    p.add_argument("--preset")
    p.add_argument("--extensions", nargs="*", default=[])

    p = sub.add_parser("feature")
    add_common(p)
    fs = p.add_subparsers(dest="action")
    f = fs.add_parser("new")
    f.add_argument("description")
    f.add_argument("--slug")
    f.add_argument("--number", type=int)
    f.add_argument("--timestamp", action="store_true")
    fs.add_parser("list")
    f = fs.add_parser("switch")
    f.add_argument("target")
    fs.add_parser("current")

    p = sub.add_parser("template")
    add_common(p)
    ts = p.add_subparsers(dest="action")
    t = ts.add_parser("resolve")
    t.add_argument("name")
    t.add_argument("--raw", action="store_true")
    ts.add_parser("list")

    p = sub.add_parser("command")
    add_common(p)
    cs = p.add_subparsers(dest="action")
    c = cs.add_parser("resolve")
    c.add_argument("name")
    c.add_argument("--raw", action="store_true")
    cs.add_parser("list")

    for kind in ("extension", "preset", "workflow", "bundle", "step", "function"):
        p = sub.add_parser(kind)
        add_common(p)
        ks = p.add_subparsers(dest="action")
        k = ks.add_parser("list")
        k = ks.add_parser("info")
        k.add_argument("id")
        k = ks.add_parser("add")
        k.add_argument("id_or_source", nargs="?")
        k.add_argument("--dev")
        k.add_argument("--from", dest="from_src")
        k.add_argument("--priority", type=int, default=10)
        k.add_argument("--force", action="store_true")
        k = ks.add_parser("install")
        k.add_argument("id_or_source", nargs="?")
        k.add_argument("--dev")
        k.add_argument("--from", dest="from_src")
        k.add_argument("--priority", type=int, default=10)
        k.add_argument("--force", action="store_true")
        k = ks.add_parser("remove")
        k.add_argument("id")
        k.add_argument("--force", action="store_true")
        k = ks.add_parser("enable")
        k.add_argument("id")
        k = ks.add_parser("disable")
        k.add_argument("id")
        k = ks.add_parser("update")
        k.add_argument("id", nargs="?")
        k = ks.add_parser("search")
        k.add_argument("query", nargs="?", default="")
        k.add_argument("--refresh", action="store_true")
        k = ks.add_parser("set-priority")
        k.add_argument("id")
        k.add_argument("priority", type=int)
        if kind == "preset":
            k = ks.add_parser("resolve")
            k.add_argument("name")
            k.add_argument("--json", action="store_true")
        if kind == "workflow":
            k = ks.add_parser("run")
            k.add_argument("id")
            k.add_argument("--input", action="append", default=[])
            k.add_argument("--approve", action="store_true")
            k.add_argument("--dry-run", action="store_true")
            k.add_argument("--trust", action="store_true")
            k = ks.add_parser("status")
            k.add_argument("run_id", nargs="?")
            k = ks.add_parser("resume")
            k.add_argument("run_id")
            k.add_argument("--input", action="append", default=[])
            k.add_argument("--approve", action="store_true")
            k.add_argument("--complete-step")
            k.add_argument("--output", default="")
            k.add_argument("--trust", action="store_true")
            k = ks.add_parser("resolve")
            k.add_argument("id")
            k = ks.add_parser("overlay")
            k.add_argument(
                "overlay_action",
                choices=["list", "add", "remove", "enable", "disable", "set-priority"],
            )
            k.add_argument("value", nargs="?")
            k.add_argument("--priority", type=int, default=10)
            k.add_argument("--force", action="store_true")
        if kind == "bundle":
            k = ks.add_parser("validate")
            k.add_argument("path")
            k = ks.add_parser("build")
            k.add_argument("path")
            k.add_argument("--out")
        if kind == "step":
            k = ks.add_parser("types")

    p = sub.add_parser("catalog")
    add_common(p)
    c = p.add_subparsers(dest="action")
    for name in ("list", "add", "remove", "search"):
        x = c.add_parser(name)
        x.add_argument("value", nargs="?")
        x.add_argument("--kind", default="extension")
        x.add_argument("--refresh", action="store_true")

    p = sub.add_parser("auth")
    add_common(p)
    a = p.add_subparsers(dest="action")
    a.add_parser("list")
    t = a.add_parser("test")
    t.add_argument("host")

    p = sub.add_parser("integration")
    add_common(p)
    i = p.add_subparsers(dest="action")
    i.add_parser("list")
    i.add_parser("status")
    x = i.add_parser("install")
    x.add_argument("key", nargs="?", default="kilocode")
    x.add_argument("--force", action="store_true")
    x = i.add_parser("upgrade")
    x.add_argument("key", nargs="?", default="kilocode")
    x = i.add_parser("uninstall")
    x.add_argument("key", nargs="?", default="kilocode")
    x.add_argument("--force", action="store_true")
    x = i.add_parser("use")
    x.add_argument("key")

    p = sub.add_parser("artifact")
    add_common(p)
    a = p.add_subparsers(dest="action")
    a.add_parser("list")
    for _act in ("info", "lookup"):
        _x = a.add_parser(_act)
        _x.add_argument("name")

    p = sub.add_parser("hooks")
    add_common(p)
    h = p.add_subparsers(dest="action")
    h.add_parser("list")
    x = h.add_parser("event")
    x.add_argument("event")

    p = sub.add_parser("playbook")
    add_common(p)
    ps = p.add_subparsers(dest="action")
    x = ps.add_parser("list")
    x.add_argument("--domain")
    x = ps.add_parser("show")
    x.add_argument("id")
    x = ps.add_parser("start")
    x.add_argument("id")
    x.add_argument("--path", default=".")
    x.add_argument("--param", action="append", default=[])
    x = ps.add_parser("status")
    x.add_argument("id", nargs="?")
    x.add_argument("--path", default=".")
    x = ps.add_parser("gate")
    x.add_argument("id")
    x.add_argument("--path", default=".")
    x.add_argument("--evidence")
    x.add_argument("--item", action="append", default=[])
    x.add_argument("--override", action="store_true")
    x.add_argument("--reason")
    x = ps.add_parser("next")
    x.add_argument("id")
    x.add_argument("--path", default=".")
    x = ps.add_parser("interview")
    x.add_argument("id")
    x.add_argument("--stage")
    x.add_argument("--path", default=".")
    x = ps.add_parser("answer")
    x.add_argument("id")
    x.add_argument("--stage", required=True)
    x.add_argument("--question", required=True)
    x.add_argument("--value", action="append", default=[])
    x.add_argument("--evidence", action="append", default=[])
    x.add_argument("--source", action="append", default=[])
    x.add_argument("--note")
    x.add_argument("--defer", action="store_true")
    x.add_argument("--unknown", action="store_true")
    x.add_argument("--decide", action="store_true")
    x.add_argument("--research-request", action="store_true")
    x.add_argument("--select-all-recommended", action="store_true")
    x.add_argument("--provenance", default="user")
    x.add_argument("--brainstorm", action="store_true")
    x.add_argument("--defer-to-discovery", action="store_true")
    x.add_argument("--path", default=".")
    x = ps.add_parser("research")
    x.add_argument("id")
    x.add_argument("--stage", required=True)
    x.add_argument("--status", choices=["not-started", "in-progress", "complete"], default=None)
    x.add_argument("--query", action="append", default=[])
    x.add_argument("--source", action="append", default=[])
    x.add_argument("--title")
    x.add_argument("--published")
    x.add_argument("--finding", action="append", default=[])
    x.add_argument("--brief")
    x.add_argument("--question")
    x.add_argument("--option", action="append", default=[])
    x.add_argument("--path", default=".")
    x = ps.add_parser("resume")
    x.add_argument("id")
    x.add_argument("--stage")
    x.add_argument("--force", action="store_true")
    x.add_argument("--path", default=".")
    x = ps.add_parser("stage")
    x.add_argument("id")
    x.add_argument("--stage", required=True)
    x.add_argument(
        "--action", dest="stage_action", choices=["open", "skip", "redo"], default="open"
    )
    x.add_argument("--path", default=".")
    x = ps.add_parser("change")
    x.add_argument("id")
    x.add_argument("--stage", required=True)
    x.add_argument("--aspect", required=True)
    x.add_argument("--current", required=True)
    x.add_argument("--proposed", required=True)
    x.add_argument("--reason", required=True)
    x.add_argument("--source", action="append", default=[])
    x.add_argument("--approve", action="store_true")
    x.add_argument("--reject", action="store_true")
    x.add_argument("--defer", action="store_true")
    x.add_argument("--note")
    x.add_argument("--path", default=".")
    x = ps.add_parser("projects")
    x.add_argument("--playbook")
    x.add_argument("--verify", action="store_true")
    x = ps.add_parser("open")
    x.add_argument("id")
    x.add_argument("--project")
    x.add_argument("--force", action="store_true")
    x = ps.add_parser("new")
    x.add_argument("id")
    x.add_argument("--name", required=True)
    x.add_argument("--path")
    x.add_argument("--param", action="append", default=[])
    x.add_argument("--input-source", choices=["existing", "research", "both"])
    x.add_argument("--plan", action="append", default=[])
    x.add_argument("--source-url", action="append", default=[])
    x.add_argument("--plan-text", action="append", default=[])
    x.add_argument("--plan-folder", action="append", default=[])
    x.add_argument("--repo")
    x.add_argument("--finding", action="append", default=[])
    x.add_argument("--title")
    x.add_argument("--published")
    x.add_argument("--brief")
    x.add_argument("--conflict", action="append", default=[])
    x = ps.add_parser("intake")
    x.add_argument("id")
    x.add_argument("--stage")
    x.add_argument("--source", required=True, choices=["existing", "research", "both"])
    x.add_argument("--source-url", action="append", default=[])
    x.add_argument("--plan", action="append", default=[])
    x.add_argument("--plan-url", action="append", default=[])
    x.add_argument("--plan-text", action="append", default=[])
    x.add_argument("--plan-folder", action="append", default=[])
    x.add_argument("--repo")
    x.add_argument("--finding", action="append", default=[])
    x.add_argument("--title")
    x.add_argument("--published")
    x.add_argument("--brief")
    x.add_argument("--conflict", action="append", default=[])
    x.add_argument("--path", default=".")
    x = ps.add_parser("dashboard")
    x = ps.add_parser("relocate")
    x.add_argument("project_id")
    x.add_argument("--path", required=True)
    x = ps.add_parser("project")
    x.add_argument("project_id")
    x.add_argument("--pin", action="store_true")
    x.add_argument("--unpin", action="store_true")
    x.add_argument("--archive", action="store_true")
    x.add_argument("--unarchive", action="store_true")
    x.add_argument("--rename")
    x = ps.add_parser("export")
    x.add_argument("id")
    x.add_argument("--path", default=".")
    x.add_argument("--output")
    x = ps.add_parser("import")
    x.add_argument("bundle")
    x.add_argument("--path", required=True)
    x = ps.add_parser("unlock")
    x.add_argument("id")
    x.add_argument("--path", default=".")
    x = ps.add_parser("compose")
    x.add_argument("--name", required=True)
    x.add_argument("--stages", required=True)
    x.add_argument("--path", default=".")
    x = ps.add_parser("stages")
    x.add_argument("--path", default=".")

    p = sub.add_parser("menu")
    p.add_argument("--category")
    p.add_argument("--search")

    p = sub.add_parser("doc")
    add_common(p)
    ds = p.add_subparsers(dest="doc_action")
    x = ds.add_parser("pdf")
    x.add_argument("--text", required=True)
    x.add_argument("--output")

    p = sub.add_parser("plan")
    add_common(p)
    p.add_argument("folder", nargs="?", default=".")
    ps = p.add_subparsers(dest="action")
    x = ps.add_parser("init")
    x.add_argument("--vault")
    x.add_argument("--force", action="store_true")
    ps.add_parser("import")
    ps.add_parser("status")
    x = ps.add_parser("today")
    x.add_argument("--phase", type=int)
    x.add_argument("--week", type=int)
    x.add_argument("--day", type=int)
    x.add_argument("--advance", action="store_true")
    x = ps.add_parser("tick")
    x.add_argument("task")
    x.add_argument("--evidence")
    x.add_argument("--counter", type=int)
    x.add_argument("--override", action="store_true")
    x.add_argument("--reason")
    x = ps.add_parser("days")
    x.add_argument("--phase", type=int)
    x.add_argument("--all", action="store_true")
    x = ps.add_parser("gate")
    x.add_argument("phase", type=int)
    x.add_argument("--decision", choices=["go", "hold", "recycle", "kill"])
    x.add_argument("--override", action="store_true")
    x.add_argument("--reason")
    x = ps.add_parser("metrics")
    x.add_argument("--set", dest="metric_name")
    x.add_argument("--value", type=float)
    x.add_argument("--note")
    x = ps.add_parser("evidence")
    x.add_argument("--task")
    x.add_argument("--value")
    x.add_argument("--kind", default="link")
    x.add_argument("--note")
    x = ps.add_parser("close")
    x.add_argument("--note")
    x.add_argument("--shipped")
    x.add_argument("--no-advance", action="store_true")
    ps.add_parser("week")
    ps.add_parser("month")
    x = ps.add_parser("doc")
    x.add_argument("doc_action", choices=["sync", "render", "log"])
    x.add_argument("--phase", type=int, default=1)
    x.add_argument("--yes", action="store_true")
    x.add_argument("--no-pdf", action="store_true")
    x.add_argument("--text")
    ps.add_parser("vault")
    x = ps.add_parser("portfolio")
    x.add_argument("portfolio_action", choices=["list", "init"])
    x.add_argument("--project")
    x.add_argument("--path")
    x.add_argument("--yes", action="store_true")
    x = ps.add_parser("research")
    x.add_argument("--claim")
    x.add_argument("--url")
    x.add_argument("--title")
    x.add_argument("--published")

    p = sub.add_parser("upgrade")
    add_common(p)
    p.add_argument("--force", action="store_true")
    p = sub.add_parser("uninstall")
    add_common(p)
    p.add_argument("--remove-specs", action="store_true")
    p.add_argument("--remove-commands", action="store_true")
    p.add_argument("--yes", action="store_true")
    return parser


def parse_kv(items: list) -> dict:
    out = {}
    for item in items:
        if "=" not in item:
            die(f"expected key=value, got {item!r}")
        k, v = item.split("=", 1)
        out[k] = v
    return out


def main(argv=None) -> int:
    if sys.platform == "win32":
        for stream in (sys.stdout, sys.stderr):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except (AttributeError, ValueError, OSError):
                pass
    raw = list(sys.argv[1:] if argv is None else argv)
    root_override = None
    cleaned = []
    i = 0
    while i < len(raw):
        item = raw[i]
        if item == "--root" and i + 1 < len(raw):
            root_override = raw[i + 1]
            i += 2
            continue
        if item.startswith("--root="):
            root_override = item.split("=", 1)[1]
            i += 1
            continue
        if item == "--json":
            i += 1
            continue
        cleaned.append(item)
        i += 1
    parser = build_parser()
    args = parser.parse_args(cleaned)
    if getattr(args, "version", False):
        print(f"sdd-engine {ENGINE_VERSION}")
        return EXIT_OK
    if not args.cmd:
        parser.print_help()
        return EXIT_OK

    root_arg = root_override or getattr(args, "root", None)

    if args.cmd == "version":
        emit(
            {
                "engine_version": ENGINE_VERSION,
                "schema_version": SCHEMA_VERSION,
                "assets": str(ASSETS),
                "modes": str(MODES),
            },
            True,
        )
        return EXIT_OK

    if args.cmd == "menu":
        emit(menu_payload(args.category, args.search), True)
        return EXIT_OK

    if args.cmd == "mode":
        path = MODES / f"{args.name}.md"
        if not path.is_file():
            die(f"unknown mode: {args.name}")
        if args.print:
            print(read_text(path))
            return EXIT_OK
        emit({"mode": args.name, "path": str(path)})
        return EXIT_OK

    if args.cmd == "playbook":
        action = args.action
        _raw_path = getattr(args, "path", None)
        pb_path = Path(_raw_path) if _raw_path else Path(".")
        if str(pb_path) == "." and root_arg:
            pb_path = Path(root_arg)
        if action == "list":
            emit(playbook_list(getattr(args, "domain", None)), True)
            return EXIT_OK
        if action == "show":
            emit(playbook_show(args.id), True)
            return EXIT_OK
        if action == "projects":
            emit(playbook_projects(getattr(args, "playbook", None), args.verify), True)
            return EXIT_OK
        if action == "open":
            emit(playbook_open(args.id, getattr(args, "project", None), args.force), True)
            return EXIT_OK
        if action == "new":
            emit(
                playbook_new(
                    args.id,
                    args.name,
                    args.path,
                    parse_kv(args.param),
                    args.input_source,
                    args.plan,
                    args.source_url,
                    args.plan_text,
                    args.plan_folder,
                    args.repo,
                    conflicts=args.conflict,
                ),
                True,
            )
            return EXIT_OK
        if action == "intake":
            emit(
                playbook_intake(
                    pb_path,
                    args.id,
                    args.stage,
                    args.source,
                    args.plan,
                    args.source_url,
                    args.plan_text,
                    args.plan_folder,
                    args.repo,
                    conflicts=args.conflict,
                ),
                True,
            )
            return EXIT_OK
        if action == "dashboard":
            emit(playbook_dashboard(), True)
            return EXIT_OK
        if action == "relocate":
            emit(playbook_relocate(args.project_id, args.path), True)
            return EXIT_OK
        if action == "project":
            update = (
                "pin"
                if args.pin
                else "unpin"
                if args.unpin
                else "archive"
                if args.archive
                else "unarchive"
                if args.unarchive
                else "rename"
            )
            emit(playbook_project_update(args.project_id, update, args.rename), True)
            return EXIT_OK
        if action == "export":
            emit(playbook_export(args.id, pb_path, args.output), True)
            return EXIT_OK
        if action == "import":
            emit(playbook_import(args.bundle, pb_path), True)
            return EXIT_OK
        if action == "unlock":
            _release_lock(pb_path, args.id)
            emit({"unlocked": args.id}, True)
            return EXIT_OK
        if action == "start":
            emit(playbook_start(args.id, pb_path, parse_kv(args.param)), True)
            return EXIT_OK
        if action == "compose":
            emit(
                playbook_compose(
                    args.name, [s.strip() for s in args.stages.split(",") if s.strip()], pb_path
                ),
                True,
            )
            return EXIT_OK
        if action == "stages":
            lib = read_json(ASSETS / "playbooks" / "stages.json", {}).get("stages", {})
            emit(
                [{"id": k, "name": v["name"], "modes": v["modes"]} for k, v in sorted(lib.items())],
                True,
            )
            return EXIT_OK
        base = pb_path
        if action == "status":
            emit(playbook_status(base, getattr(args, "id", None)), True)
            return EXIT_OK
        if action == "gate":
            emit(
                playbook_gate(base, args.id, args.evidence, args.override, args.reason, args.item),
                True,
            )
            return EXIT_OK
        if action == "next":
            emit(playbook_next(base, args.id), True)
            return EXIT_OK
        if action == "interview":
            emit(playbook_interview(base, args.id, getattr(args, "stage", None)), True)
            return EXIT_OK
        if action == "answer":
            choice = "answered"
            if getattr(args, "defer", False):
                choice = "deferred"
            if getattr(args, "unknown", False):
                choice = "unknown"
            if getattr(args, "decide", False):
                choice = "decide"
            if getattr(args, "research_request", False):
                choice = "research"
            if getattr(args, "brainstorm", False):
                choice = "brainstorm"
            if getattr(args, "defer_to_discovery", False):
                choice = "discovery"
            emit(
                playbook_answer(
                    base,
                    args.id,
                    args.stage,
                    args.question,
                    args.value,
                    args.evidence,
                    args.source,
                    args.note,
                    choice,
                    args.select_all_recommended,
                    args.provenance,
                ),
                True,
            )
            return EXIT_OK
        if action == "research":
            sources = list(args.source)
            if args.title and not sources:
                sources = [""]
            emit(
                playbook_research(
                    base,
                    args.id,
                    args.stage,
                    args.status,
                    args.query,
                    sources,
                    args.title,
                    args.published,
                    args.finding,
                    args.brief,
                    args.question,
                    args.option,
                ),
                True,
            )
            return EXIT_OK
        if action == "resume":
            emit(playbook_resume(base, args.id, getattr(args, "stage", None), args.force), True)
            return EXIT_OK
        if action == "stage":
            emit(playbook_stage_action(base, args.id, args.stage, args.stage_action), True)
            return EXIT_OK
        if action == "change":
            decision = (
                "approve"
                if args.approve
                else "reject"
                if args.reject
                else "defer"
                if args.defer
                else "propose"
            )
            emit(
                playbook_change(
                    base,
                    args.id,
                    args.stage,
                    args.aspect,
                    args.current,
                    args.proposed,
                    args.reason,
                    args.source,
                    decision,
                    args.note,
                ),
                True,
            )
            return EXIT_OK
        die(f"unknown playbook action: {action}")

    if args.cmd == "doc" and args.doc_action == "pdf":
        src = Path(args.text).expanduser().resolve()
        if not src.is_file():
            die(f"markdown file not found: {src}")
        out = Path(args.output).expanduser().resolve() if args.output else src.with_suffix(".pdf")
        emit(markdown_to_pdf(src, out), True)
        return EXIT_OK

    if args.cmd == "plan":
        folder = Path(getattr(args, "folder", ".")).expanduser().resolve()
        action = args.action
        if action in ("init", "import"):
            if action == "init" and not getattr(args, "force", False) and _pstate(folder).exists():
                emit(
                    {
                        "status": "already-initialized",
                        "folder": str(folder),
                        "hint": "use `plan import` to refresh",
                    },
                    True,
                )
                return EXIT_OK
            result = import_plan(folder, getattr(args, "vault", None))
            emit(result, True)
            return EXIT_OK
        if action == "status":
            emit(plan_status(folder), True)
            return EXIT_OK
        if action == "today":
            emit(plan_today(folder, args.phase, args.week, args.day, args.advance), True)
            return EXIT_OK
        if action == "tick":
            emit(
                plan_tick(
                    folder, args.task, args.evidence, args.counter, args.override, args.reason
                ),
                True,
            )
            return EXIT_OK
        if action == "days":
            emit(generate_days(folder, args.phase, args.all), True)
            return EXIT_OK
        if action == "gate":
            emit(plan_gate(folder, args.phase, args.decision, args.override, args.reason), True)
            return EXIT_OK
        if action == "metrics":
            if args.metric_name:
                if args.value is None:
                    die("--set requires --value")
                emit(plan_metrics_set(folder, args.metric_name, args.value, args.note), True)
            else:
                st = plan_load(folder)
                emit({"metrics": st.get("metrics", [])}, True)
            return EXIT_OK
        if action == "evidence":
            if args.value:
                emit(plan_evidence_add(folder, args.task, args.value, args.kind, args.note), True)
            else:
                st = plan_load(folder)
                emit({"evidence": st.get("evidence", [])}, True)
            return EXIT_OK
        if action == "close":
            emit(plan_close(folder, args.note, args.shipped, not args.no_advance), True)
            return EXIT_OK
        if action == "week":
            emit(plan_week(folder), True)
            return EXIT_OK
        if action == "month":
            emit(plan_month(folder), True)
            return EXIT_OK
        if action == "doc":
            if args.doc_action == "sync":
                emit(plan_doc_sync(folder, args.phase, args.yes), True)
            elif args.doc_action == "render":
                emit(plan_doc_render(folder, args.phase, not args.no_pdf), True)
            elif args.doc_action == "pdf":
                if not args.text:
                    die("doc pdf requires --text <markdown-file>")
                src = Path(args.text).expanduser().resolve()
                if not src.is_file():
                    die(f"markdown file not found: {src}")
                out = (
                    Path(args.output).expanduser().resolve()
                    if args.output
                    else src.with_suffix(".pdf")
                )
                emit(markdown_to_pdf(src, out), True)
            else:
                st = plan_load(folder)
                entry = {"text": args.text or "", "at": now()}
                st.setdefault("log", []).append(entry)
                plan_save(folder, st)
                emit(entry, True)
            return EXIT_OK
        if action == "vault":
            emit(plan_vault_export(folder), True)
            return EXIT_OK
        if action == "portfolio":
            emit(
                plan_portfolio(folder, args.portfolio_action, args.project, args.path, args.yes),
                True,
            )
            return EXIT_OK
        if action == "research":
            if args.claim:
                emit(
                    plan_research_add(folder, args.claim, args.url, args.title, args.published),
                    True,
                )
            else:
                st = plan_load(folder)
                emit({"research": st.get("research", [])}, True)
            return EXIT_OK
        die(f"unknown plan action: {action}")

    if args.cmd == "init":
        target = Path(args.path).expanduser()
        if args.here and str(args.path) in (".", ""):
            target = Path.cwd()
        elif not target.is_absolute():
            target = Path.cwd() / target
        root = target.resolve()
        result = do_init(
            root,
            force=args.force,
            script=args.script,
            agent=args.agent,
            offline=args.offline,
            preset=args.preset,
            extensions=args.extensions,
        )
        emit(result, True)
        return EXIT_OK

    root = project_root(root_arg)
    st = load_state(root)

    if args.cmd == "preflight":
        emit(
            {
                "engine": ENGINE_VERSION,
                "project": str(root),
                "assets": ASSETS.is_dir(),
                "python": sys.version.split()[0],
                "network": st["settings"].get("network", True),
            },
            True,
        )
        return EXIT_OK

    if args.cmd == "status":
        emit(
            {
                "project": str(root),
                "active_feature": st["features"].get("active"),
                "installed": {k: sorted(v) for k, v in st["installed"].items()},
                "integration": st["integration"],
                "hooks": len(st.get("hooks", {})),
                "runs": sorted(p.stem for p in (root / ".specify" / "runs").glob("*.json"))
                if (root / ".specify" / "runs").is_dir()
                else [],
            },
            True,
        )
        return EXIT_OK

    if args.cmd == "check":
        emit(check_project(root, st), True)
        return EXIT_OK if check_project(root, st)["ok"] else EXIT_ERROR

    if args.cmd == "doctor":
        result = check_project(root, st)
        result["templates"] = sorted(p.stem for p in (root / ".specify" / "templates").glob("*.md"))
        result["catalogs"] = {k: [c["id"] for c in v] for k, v in catalogs_config(root, st).items()}
        emit(result, True)
        return EXIT_OK

    if args.cmd == "feature":
        if args.action == "new":
            emit(
                feature_new(root, st, args.description, args.slug, args.number, args.timestamp),
                True,
            )
        elif args.action == "list":
            emit(feature_list(root), True)
        elif args.action == "switch":
            emit(feature_switch(root, st, args.target), True)
        else:
            emit({"active": st["features"].get("active")}, True)
        return EXIT_OK

    if args.cmd in ("template", "command"):
        kind = args.cmd
        if args.action == "list":
            base = ASSETS / ("templates" if kind == "template" else "commands")
            emit({"kind": kind, "names": sorted(p.stem for p in base.glob("*.md"))}, True)
            return EXIT_OK
        composed = resolve_artifact(root, st, kind, args.name)
        if getattr(args, "raw", False):
            print(composed["content"])
        else:
            composed["content_length"] = len(composed["content"])
            emit(composed, True)
        return EXIT_OK

    if args.cmd == "preset" and args.action == "resolve":
        kind = "command" if args.name.startswith(("speckit.", "sdd.")) else "template"
        composed = resolve_artifact(root, st, kind, args.name)
        emit({k: composed[k] for k in ("name", "stack")}, True)
        return EXIT_OK

    if args.cmd == "extension" and args.action in ("add", "install"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a component id, --from URL, or --dev path")
        if not (args.from_src or args.dev):
            source = resolve_source_by_id(root, st, "extension", source)
        emit(install_component(root, st, "extension", source, args.priority, args.force), True)
        save_state(root, st)
        return EXIT_OK

    if args.cmd == "preset" and args.action in ("add", "install"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a component id, --from URL, or --dev path")
        if not (args.from_src or args.dev):
            source = resolve_source_by_id(root, st, "preset", source)
        emit(install_component(root, st, "preset", source, args.priority, args.force), True)
        save_state(root, st)
        return EXIT_OK

    if args.cmd == "workflow" and args.action in ("add", "install"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a component id, --from URL, or --dev path")
        if not (args.from_src or args.dev):
            source = resolve_source_by_id(root, st, "workflow", source)
        emit(install_component(root, st, "workflow", source, args.priority, args.force), True)
        save_state(root, st)
        return EXIT_OK

    if args.cmd == "workflow" and args.action == "run":
        return run_workflow(
            root,
            st,
            args.id,
            parse_kv(args.input),
            approve=args.approve,
            dry_run=args.dry_run,
            trust_steps=getattr(args, "trust", False),
        )

    if args.cmd == "workflow" and args.action == "resume":
        run = _load_run(root, args.run_id)
        inputs = parse_kv(args.input)
        if args.complete_step:
            step = run["steps"].get(args.complete_step)
            if not step or step.get("status") != "pending_agent":
                die(f"step '{args.complete_step}' is not pending")
            step["status"] = "completed"
            step["completed"] = True
            step["output"] = {"agent_output": args.output}
            run["index"] = int(run.get("index", 0)) + 1
            if not inputs and not run.get("paused"):
                run["status"] = "running"
                _save_run(root, run)
                return run_workflow(
                    root,
                    st,
                    run["workflow"],
                    {},
                    approve=args.approve,
                    run=run,
                    start_index=run["index"],
                    trust_steps=getattr(args, "trust", False),
                )
        paused = run.get("paused") or {}
        if paused and (
            paused.get("verdict_input") in inputs or "choice" in inputs or "verdict" in inputs
        ):
            choice = inputs.get("choice") or inputs.get("verdict")
            if paused.get("verdict_input") and paused["verdict_input"] in inputs:
                run["inputs"].update(inputs)
            elif choice:
                paused["decision"] = choice
            run["paused"] = paused
            run["status"] = "running"
            run["index"] = int(run.get("index", 0))
            _save_run(root, run)
            return run_workflow(
                root,
                st,
                run["workflow"],
                {},
                approve=args.approve,
                run=run,
                start_index=run["index"],
                trust_steps=getattr(args, "trust", False),
            )
        run["inputs"].update(inputs)
        _save_run(root, run)
        return run_workflow(
            root,
            st,
            run["workflow"],
            {},
            approve=args.approve,
            run=run,
            start_index=int(run.get("index", 0)),
            trust_steps=getattr(args, "trust", False),
        )

    if args.cmd == "workflow" and args.action == "status":
        if args.run_id:
            run = _load_run(root, args.run_id)
            emit(
                {
                    "id": run["id"],
                    "workflow": run["workflow"],
                    "status": run["status"],
                    "index": run.get("index"),
                    "paused": run.get("paused"),
                    "inputs": run.get("inputs"),
                    "steps": {k: v.get("status") for k, v in run["steps"].items()},
                },
                True,
            )
        else:
            runs = []
            rdir = root / ".specify" / "runs"
            if rdir.is_dir():
                for path in sorted(rdir.glob("*.json")):
                    data = read_json(path, {})
                    runs.append(
                        {
                            "id": data.get("id", path.stem),
                            "workflow": data.get("workflow"),
                            "status": data.get("status"),
                        }
                    )
            emit({"runs": runs}, True)
        return EXIT_OK

    if args.cmd == "workflow" and args.action == "resolve":
        rec = st["installed"]["workflows"].get(args.id)
        if not rec:
            die(f"workflow '{args.id}' is not installed")
        wf_data = load_yaml((root / rec["path"]) / "workflow.yml")
        steps = apply_overlays(root, st, args.id, list(wf_data.get("steps") or []))[0]
        emit({"id": args.id, "steps": [s.get("id") for s in steps if isinstance(s, dict)]}, True)
        return EXIT_OK

    if args.cmd == "workflow" and args.action == "overlay":
        oa = args.overlay_action
        reg = st.setdefault("overlays", {})
        if oa == "list":
            emit({"overlays": reg}, True)
            return EXIT_OK
        if oa == "add":
            src = Path(args.value).expanduser()
            if not src.is_file():
                die("overlay file not found")
            data = load_yaml(src)
            oid = safe_id(str(data.get("id") or src.stem), "overlay id")
            extends = str(data.get("extends") or "")
            safe_id(extends, "workflow id")
            dest = root / ".specify" / "workflows" / "overlays" / oid
            dest.mkdir(parents=True, exist_ok=True)
            write_text(dest / "overlay.yml", read_text(src))
            reg[oid] = {
                "id": oid,
                "extends": extends,
                "priority": int(data.get("priority", args.priority)),
                "enabled": bool(data.get("enabled", True)),
                "path": _rel(root, dest),
            }
            save_state(root, st)
            emit(reg[oid], True)
            return EXIT_OK
        oid = args.value
        if oid not in reg:
            die(f"overlay '{oid}' not installed")
        if oa == "remove":
            shutil.rmtree(root / reg[oid]["path"], ignore_errors=True)
            del reg[oid]
        elif oa == "enable":
            reg[oid]["enabled"] = True
        elif oa == "disable":
            reg[oid]["enabled"] = False
        elif oa == "set-priority":
            reg[oid]["priority"] = int(args.priority)
        save_state(root, st)
        emit(reg[oid], True)
        return EXIT_OK

    if args.cmd == "step" and args.action in ("add", "install"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a step package path, --from URL, or --dev path")
        emit(add_step(root, st, source, args.priority, args.force), True)
        save_state(root, st)
        return EXIT_OK

    if args.cmd == "function" and args.action in ("add", "install"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a function file path")
        emit(add_function(root, st, source, None, args.force), True)
        return EXIT_OK

    if args.cmd == "bundle" and args.action in ("install", "add"):
        source = args.from_src or args.dev or args.id_or_source
        if not source:
            die("provide a bundle id, --from URL, or --dev path")
        if not (args.from_src or args.dev):
            source = resolve_source_by_id(root, st, "bundle", source)
        result = install_bundle(root, st, source, args.force)
        emit(result, True)
        return EXIT_OK

    if args.cmd == "bundle" and args.action == "validate":
        result = validate_bundle(Path(args.path))
        emit(result, True)
        return EXIT_OK if result["ok"] else EXIT_ERROR

    if args.cmd == "bundle" and args.action == "build":
        result = build_bundle(Path(args.path), args.out)
        emit(result, True)
        return EXIT_OK

    if args.cmd == "step" and args.action == "types":
        emit(
            {
                "types": [
                    "command",
                    "prompt",
                    "shell",
                    "github",
                    "init",
                    "gate",
                    "if",
                    "switch",
                    "while",
                    "do-while",
                    "fan-out",
                    "fan-in",
                    "workflow",
                    "slot",
                    "custom",
                ]
            },
            True,
        )
        return EXIT_OK

    if args.cmd == "artifact":
        rows = artifact_rows(root, st)
        if args.action == "list":
            emit(rows, True)
            return EXIT_OK
        if not args.name:
            die("artifact name required")
        key = args.name

        def _norm(value: str) -> str:
            return (
                str(value)
                .replace("speckit.", "")
                .replace("sdd.", "")
                .removeprefix("command:")
                .removeprefix("template:")
            )

        match = next(
            (
                r
                for r in rows
                if r["id"] == key
                or r["name"] == key
                or r["id"] == f"command:{key}"
                or r["id"] == f"template:{key}"
                or _norm(r["id"]) == _norm(key)
                or _norm(r["name"]) == _norm(key)
            ),
            None,
        )
        if not match:
            die(f"unknown artifact {key}")
        if args.action == "lookup":
            emit({"lookupId": match["id"], "artifact": match}, True)
            return EXIT_OK
        emit(match, True)
        return EXIT_OK

    if args.cmd == "hooks":
        if args.action == "event":
            emit({"event": args.event, "hooks": st.get("hooks", {}).get(args.event, [])}, True)
        else:
            emit({"hooks": st.get("hooks", {})}, True)
        return EXIT_OK

    if args.cmd == "catalog":
        action = args.action
        kind = getattr(args, "kind", "extension")
        cfg = catalogs_config(root, st)
        cfg.setdefault(kind, [])
        if action == "list":
            emit({"kind": kind, "sources": cfg[kind]}, True)
        elif action == "add":
            if not args.value:
                die("catalog URL required")
            cid = f"catalog-{len(cfg[kind]) + 1}"
            cfg[kind].append({"id": cid, "url": args.value, "install_allowed": True})
            save_state(root, st)
            emit({"added": cid}, True)
        elif action == "remove":
            before = len(cfg[kind])
            cfg[kind] = [c for c in cfg[kind] if c.get("id") != args.value]
            save_state(root, st)
            emit({"removed": before - len(cfg[kind])}, True)
        else:
            emit(search_components(root, st, kind, args.value or "", args.refresh), True)
        return EXIT_OK

    if args.cmd == "auth":
        if args.action == "test":
            url = f"https://{args.host}/"
            headers = auth_headers(url)
            emit({"host": args.host, "has_credentials": bool(headers)}, True)
        else:
            providers = load_auth().get("providers", [])
            emit(
                {
                    "providers": [
                        {
                            "hosts": p.get("hosts"),
                            "provider": p.get("provider"),
                            "auth": p.get("auth"),
                        }
                        for p in providers
                    ]
                },
                True,
            )
        return EXIT_OK

    if args.cmd == "integration":
        if args.action in ("list", "status"):
            emit(
                {
                    "default": st["integration"].get("default"),
                    "installed": st["integration"].get("installed", []),
                },
                True,
            )
            return EXIT_OK
        if args.action == "use":
            st["integration"]["default"] = args.key
            if args.key not in st["integration"]["installed"]:
                st["integration"]["installed"].append(args.key)
            save_state(root, st)
            emit(st["integration"], True)
            return EXIT_OK
        if args.action == "uninstall":
            if args.key in st["integration"]["installed"]:
                st["integration"]["installed"].remove(args.key)
            if st["integration"].get("default") == args.key:
                st["integration"]["default"] = (st["integration"]["installed"] or ["none"])[0]
            save_state(root, st)
            emit(st["integration"], True)
            return EXIT_OK
        for kind in ("extensions", "presets", "workflows"):
            for sid in list(st["installed"][kind]):
                refresh_component(root, st, kind[:-1], sid)
        save_state(root, st)
        emit(st["integration"], True)
        return EXIT_OK

    if args.cmd == "upgrade":
        emit(upgrade_project(root, st, args.force), True)
        return EXIT_OK

    if args.cmd == "uninstall":
        emit(uninstall_project(root, st, args.remove_specs, args.remove_commands), True)
        return EXIT_OK

    # generic list/info/remove/enable/disable/update/search/set-priority for components
    if args.cmd in ("extension", "preset", "workflow", "bundle", "step", "function"):
        kind = args.cmd
        key = kind + "s"
        action = args.action
        if action == "list":
            emit({"installed": st["installed"][key]}, True)
            return EXIT_OK
        if action == "search":
            emit(
                search_components(
                    root,
                    st,
                    kind,
                    getattr(args, "query", "") or "",
                    getattr(args, "refresh", False),
                ),
                True,
            )
            return EXIT_OK
        if action == "info":
            rec = st["installed"][key].get(args.id)
            if not rec:
                die(f"{kind} '{args.id}' is not installed")
            emit(rec, True)
            return EXIT_OK
        if action == "remove":
            emit(remove_component(root, st, kind, args.id, args.force), True)
            save_state(root, st)
            return EXIT_OK
        if action in ("enable", "disable"):
            rec = st["installed"][key].get(args.id)
            if not rec:
                die(f"{kind} '{args.id}' is not installed")
            rec["enabled"] = action == "enable"
            save_state(root, st)
            emit(rec, True)
            return EXIT_OK
        if action == "set-priority":
            rec = st["installed"][key].get(args.id)
            if not rec:
                die(f"{kind} '{args.id}' is not installed")
            rec["priority"] = int(args.priority)
            save_state(root, st)
            emit(rec, True)
            return EXIT_OK
        if action == "update":
            targets = [args.id] if args.id else list(st["installed"][key])
            out = []
            for sid in targets:
                out.append(refresh_component(root, st, kind, sid))
            save_state(root, st)
            emit({"updated": out}, True)
            return EXIT_OK

    parser.print_help()
    return EXIT_USAGE


def add_function(
    root: Path, st: dict, source: str, fid: str | None = None, force: bool = False
) -> dict:
    src = Path(source).expanduser()
    if not src.is_file():
        die(f"function file not found: {src}")
    ident = safe_id(fid or src.stem, "function id")
    rec = st["installed"]["functions"].get(ident)
    if rec and not force:
        die(f"function '{ident}' already installed (use --force)")
    target_dir = root / ".specify" / "functions" / ident
    target_dir.mkdir(parents=True, exist_ok=True)
    dest = target_dir / "function.py"
    write_text(dest, read_text(src))
    rec = {
        "id": ident,
        "kind": "function",
        "enabled": True,
        "priority": 10,
        "source": str(src),
        "installed_at": now(),
        "path": str(target_dir.relative_to(root)),
        "entry": "function.py",
        "sha256": sha256_file(dest),
    }
    st["installed"]["functions"][ident] = rec
    save_state(root, st)
    return rec


def add_step(root: Path, st: dict, source: str, priority: int = 10, force: bool = False) -> dict:
    return install_component(root, st, "step", source, priority, force)


def install_bundle(root: Path, st: dict, source: str, force: bool = False) -> dict:
    src, temporary = _materialize(source, "bundle", root / ".specify" / ".cache" / "downloads")
    data = load_manifest(src, "bundle")
    data["__src__"] = str(src)
    info = validate_manifest(data, "bundle")
    bid = info["id"]
    provides = data.get("provides") or {}
    installed = {"extensions": [], "workflows": [], "presets": [], "steps": [], "functions": []}
    for kind, items in provides.items():
        singular = {
            "extensions": "extension",
            "workflows": "workflow",
            "presets": "preset",
            "steps": "step",
            "functions": "function",
        }.get(kind)
        if not singular:
            continue
        for item in items or []:
            cid = item.get("id") if isinstance(item, dict) else str(item)
            local = ASSETS / kind / str(cid)
            candidate = str(item.get("source") or "") if isinstance(item, dict) else ""
            if candidate:
                component_source = candidate
            elif local.is_dir():
                component_source = str(local)
            else:
                component_source = resolve_source_by_id(root, st, singular, str(cid))
            if cid in st["installed"].get(kind, {}) and not force:
                installed[kind].append(cid)
                continue
            install_component(
                root,
                st,
                singular,
                component_source,
                priority=int((item or {}).get("priority", 10)) if isinstance(item, dict) else 10,
                force=force,
            )
            installed[kind].append(cid)
    st["installed"]["bundles"][bid] = {
        "id": bid,
        "version": info["version"],
        "name": info["name"],
        "source": source,
        "installed_at": now(),
        "provides": installed,
        "manifest": {k: v for k, v in data.items() if k != "__src__"},
    }
    save_state(root, st)
    if temporary:
        shutil.rmtree(src, ignore_errors=True)
    return {"bundle": bid, "installed": installed}


def validate_bundle(path: Path) -> dict:
    if not path.is_dir():
        return {"ok": False, "problems": [f"not a directory: {path}"]}
    problems = []
    manifest = manifest_file(path, "bundle")
    if not manifest:
        return {"ok": False, "problems": ["bundle.yml not found"]}
    data = load_yaml(manifest)
    root = data.get("bundle") or {}
    if not root.get("id"):
        problems.append("missing bundle.id")
    if not root.get("version"):
        problems.append("missing bundle.version")
    for kind, items in (data.get("provides") or {}).items():
        if kind not in ("extensions", "presets", "workflows", "steps", "functions"):
            problems.append(f"unknown provides key: {kind}")
        for item in items or []:
            cid = item.get("id") if isinstance(item, dict) else item
            singular = {
                "extensions": "extension",
                "workflows": "workflow",
                "presets": "preset",
                "steps": "step",
                "functions": "function",
            }.get(kind)
            if singular and not (ASSETS / kind / str(cid)).is_dir() and not item.get("source"):
                problems.append(f"{kind} '{cid}' is not bundled and has no source")
    return {"ok": not problems, "problems": problems, "id": root.get("id")}


def build_bundle(path: Path, out: Path | None = None) -> dict:
    result = validate_bundle(path)
    if not result["ok"]:
        return result
    archive = Path(out) if out else path.with_suffix(".zip")
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as zf:
        for file in path.rglob("*"):
            if file.is_file():
                zf.write(file, file.relative_to(path).as_posix())
    return {"ok": True, "archive": str(archive), "bytes": archive.stat().st_size}


if __name__ == "__main__":
    sys.exit(main())
