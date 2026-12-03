"""Generate sdd-engine mode documents. Kept so the docs can be regenerated."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODES = ROOT / "modes"
MODES.mkdir(exist_ok=True)

ENGINE = 'python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"'

SANDBOX = """
## Rules

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
"""


def page(title, authority, purpose, steps, engine_calls, outputs, verify, vendor=None, rules=""):
    parts = [
        f"# Mode: {title}",
        "",
        f"**Authority:** {authority}",
        "",
        "## Purpose",
        "",
        purpose,
        "",
    ]
    if vendor:
        parts += [
            "## Vendor prompt",
            "",
            f"Read `{vendor}` first. Follow its structure, tone and output rules, except where this",
            "mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and",
            "`scripts/...` invocations.",
            "",
        ]
    parts += ["## Steps", "", steps.strip(), ""]
    if engine_calls:
        parts += [
            "## Engine calls",
            "",
            "```powershell",
            f"$sdd = {ENGINE}",
            engine_calls.strip(),
            "```",
            "",
        ]
    parts += ["## Outputs", "", outputs.strip(), "", "## Verify", "", verify.strip(), ""]
    if rules:
        parts += ["## Rules", "", rules.strip(), ""]
    else:
        parts += SANDBOX.strip().splitlines()[2:]
        parts.append("")
    return "\n".join(parts)


DOCS = {}

DOCS["constitution"] = page(
    "Constitution",
    "ART — writes `.specify/memory/constitution.md`",
    "Establish or amend the project principles every later phase is checked against.",
    """1. If principles were supplied in the arguments, use them. Otherwise ask with the `question` tool:
   which 4-6 principles matter (testing, error handling, dependency policy, security, compatibility)?
2. Read the vendor prompt and the current constitution if one exists.
3. Write `.specify/memory/constitution.md` with numbered Core Principles and a Governance section
   stating how amendments are made.
4. Produce the Sync Impact Report in chat: what changed and which later phases it affects.""",
    """$sdd hooks event before_constitution --root .
$sdd template resolve constitution-template --root .""",
    "- `.specify/memory/constitution.md`",
    "- File exists, contains your principles, and a later `plan.md` can cite them.",
    vendor="assets/commands/constitution.md",
)

DOCS["specify"] = page(
    "Specify",
    "ART — writes `specs/NNN-slug/spec.md` and the requirements checklist",
    "Turn a natural-language description into a reviewable feature specification.",
    """1. Use the description supplied in the arguments. If empty, ask for it with the `question` tool.
2. Run the engine `feature new` call. It allocates `specs/NNN-slug/`, writes `spec.md` from the
   composed template, creates `checklists/requirements.md`, and records the active feature.
3. Read the vendor prompt. Fill `spec.md` from the description: prioritized user stories, edge
   cases, functional requirements with FR- IDs, key entities, measurable success criteria,
   assumptions. Mark unknowns as `[NEEDS CLARIFICATION: ...]` instead of inventing facts.
4. Review `checklists/requirements.md`; mark only what is genuinely satisfied.
5. Do not create a second feature in this run.
6. Surface the `after_specify` hooks.""",
    """$sdd feature new "{{DESCRIPTION}}" --root .
$sdd template resolve spec-template --root .
$sdd hooks event before_specify --root .""",
    "- `specs/NNN-slug/spec.md`\n- `specs/NNN-slug/checklists/requirements.md`\n- `.specify/feature.json`",
    "- `feature list` shows the new directory; `spec.md` has no unfilled placeholder headings.",
    vendor="assets/commands/specify.md",
)

DOCS["clarify"] = page(
    "Clarify",
    "ART — updates the active `spec.md`",
    "Reduce ambiguity with up to five targeted questions and encode the answers into the spec.",
    """1. Resolve the active feature (`feature current`). If none, ask which feature.
2. Read `spec.md`, the requirements checklist, and the vendor prompt.
3. Identify the highest-impact ambiguities (actors, limits, errors, permissions).
4. Ask up to five questions with the `question` tool, one batch. Offer concrete options where
   possible; accept free text for numbers and policies.
5. Write the answers into a Clarifications section and update the affected requirements.
6. If the answers invalidate an assumption in `checklists/requirements.md`, mark it honestly.
7. Surface `before_clarify` / `after_clarify` hooks.""",
    """$sdd feature current --root .
$sdd hooks event before_clarify --root .""",
    "- Updated `specs/NNN-slug/spec.md`",
    "- Clarifications section populated; no unresolved `[NEEDS CLARIFICATION]` in the area you covered.",
    vendor="assets/commands/clarify.md",
)

DOCS["plan"] = page(
    "Plan",
    "ART — writes `plan.md` and design docs",
    "Produce the technical implementation plan from the spec and the live constitution.",
    """1. Resolve the active feature. If missing, ask or run `specify` first.
2. Ask for the stack and constraints if they were not supplied: language/runtime, dependencies,
   storage, entry points, testing, compatibility constraints.
3. Read `spec.md`, `.specify/memory/constitution.md`, the plan template, and the vendor prompt.
4. Write `plan.md`: Summary, Technical Context, Constitution Check (quote the real principles),
   Project Structure (concrete paths), and Complexity Tracking for any deviation.
5. Create only the design docs the plan needs: `research.md`, `data-model.md`, `contracts/`,
   `quickstart.md`. Do not invent APIs the spec does not imply.
6. Surface `before_plan` / `after_plan` hooks.""",
    """$sdd feature current --root .
$sdd template resolve plan-template --root .
$sdd hooks event before_plan --root .""",
    "- `specs/NNN-slug/plan.md` plus any design docs",
    "- Constitution Check names real principles; another developer could build the same design.",
    vendor="assets/commands/plan.md",
)

DOCS["checklist"] = page(
    "Checklist",
    "ART — writes a custom checklist under `checklists/`",
    "Generate requirements-quality checks for a feature area.",
    """1. Resolve the active feature and read spec/plan.
2. If no focus was supplied, ask whether to do a broad pass or target an area.
3. Read the vendor prompt and write `specs/NNN-slug/checklists/<domain>.md`.
4. Items test requirement completeness, clarity and consistency, not code completion.
5. Custom checklists are reviewer-owned: never tick an item on the user's behalf.
6. Do not modify `checklists/requirements.md` (that belongs to specify/clarify).""",
    """$sdd feature current --root .
$sdd hooks event before_checklist --root .""",
    "- `specs/NNN-slug/checklists/<domain>.md`",
    "- New file exists with unticked items and a stated scope.",
    vendor="assets/commands/checklist.md",
)

DOCS["tasks"] = page(
    "Tasks",
    "ART — writes `tasks.md`",
    "Break the plan into a dependency-ordered, phased task list.",
    """1. Resolve the active feature; require `plan.md`.
2. Read spec, plan, design docs and the vendor prompt.
3. Write `tasks.md` with Setup, Foundational, one phase per user story in priority order, and
   Polish. Use stable task IDs (`T001`), file paths, and `[P]` markers for parallel-safe tasks.
4. Tasks must be verifiable units, not "build the app".
5. Surface the `after_tasks` hooks.""",
    """$sdd feature current --root .
$sdd hooks event before_tasks --root .""",
    "- `specs/NNN-slug/tasks.md`",
    "- Every phase ends with something the user can run or observe.",
    vendor="assets/commands/tasks.md",
)

DOCS["analyze"] = page(
    "Analyze",
    "READ-ONLY — chat report only",
    "Check consistency across spec, plan and tasks before implementation.",
    """1. Resolve the active feature and require `spec.md`, `plan.md`, `tasks.md`.
2. Read the vendor prompt and build a requirement inventory (FR-/SC- IDs).
3. Report: uncovered requirements, orphan tasks, terminology drift, contradictions, missing
   acceptance criteria. Grade severity (high/medium/low).
4. Write nothing to disk. Offer remediations, but do not apply them.
5. If the user wants fixes, tell them which mode owns each fix (specify, clarify, plan, tasks).""",
    """$sdd feature current --root .
$sdd hooks event before_analyze --root .""",
    "- No files. A chat report is the deliverable.",
    "- Report lists concrete IDs and file paths, not vague concerns.",
    vendor="assets/commands/analyze.md",
)

DOCS["implement"] = page(
    "Implement",
    "SRC — edits code and `tasks.md` checkboxes",
    "Execute `tasks.md` in dependency order, respecting phases and parallel markers.",
    """1. Resolve the active feature and require `tasks.md`.
2. Count checklist state: read `checklists/*.md`, report checked/unchecked counts, and ask before
   proceeding if any are unchecked. Never modify checklist markers.
3. If arguments scope the work (for example "only Setup"), honor that scope.
4. Execute tasks phase by phase. Mark a task complete only after its verification step passes.
5. Update only task checkboxes in `tasks.md`; do not rewrite task text.
6. Run the project's tests or the task's verification command; report exact output.
7. Surface the `before_implement` / `after_implement` hooks.""",
    """$sdd feature current --root .
$sdd hooks event before_implement --root .""",
    "- Source changes, updated `tasks.md` checkboxes",
    "- Each completed task has evidence (command + output). Unrelated files untouched.",
    vendor="assets/commands/implement.md",
)

DOCS["converge"] = page(
    "Converge",
    "ART — append-only write to `tasks.md`",
    "Assess what was actually built and append remaining work as new tasks.",
    """1. Resolve the active feature and require spec/plan/tasks.
2. Read the vendor prompt. Compare the codebase against the artifacts.
3. Report severity-graded findings first.
4. If gaps exist, append exactly one `## Phase N: Convergence` section to `tasks.md`. Never edit,
   reorder, renumber or delete existing tasks; never edit code.
5. If no gaps exist, leave `tasks.md` byte-identical and report `Converged`.
6. Run the project's tests before declaring success; Converged means artifact coverage, not proven
   behaviour. State that distinction in the report.""",
    """$sdd feature current --root .
$sdd hooks event before_converge --root .""",
    "- `tasks.md` (appended tasks) or unchanged",
    "- Appended task count drops each pass; final pass appends nothing.",
    vendor="assets/commands/converge.md",
)

# --- bug -------------------------------------------------------------------
BUG_REQUIRE = """
## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.
"""

DOCS["bug-assess"] = (
    page(
        "Bug Assess",
        "ART — writes `.specify/bugs/<slug>/assessment.md`",
        "Triage a bug report against the codebase and propose a remediation without editing source.",
        """1. Require the bug report. If it was not supplied, ask for pasted text or a URL.
2. Normalise the slug to lowercase kebab-case. If none was supplied, derive one from the symptom
   and confirm it with the `question` tool.
3. Create `.specify/bugs/<slug>/`. If `assessment.md` exists, ask before overwriting.
4. Read the vendor prompt. Judge whether the report is a real bug, locate suspected code paths,
   define a reproduction, and propose a minimal remediation.
5. Write `assessment.md`. Do not modify source code.
6. Surface `before_bug_assess` / `after_bug_assess` hooks.""",
        """$sdd extension list --root .
$sdd hooks event before_bug_assess --root .""",
        "- `.specify/bugs/<slug>/assessment.md`",
        "- Assessment names concrete files and a runnable reproduction.",
        vendor=".specify/extensions/bug/commands/speckit.bug.assess.md",
    )
    + BUG_REQUIRE
)

DOCS["bug-fix"] = (
    page(
        "Bug Fix",
        "SRC — edits source, writes `.specify/bugs/<slug>/fix.md`",
        "Apply the assessed remediation and record exactly what changed.",
        """1. Require `assessment.md`; ask for the slug if missing.
2. Read the vendor prompt and the assessment's proposed remediation.
3. Edit only the files the assessment names. If new evidence forces wider scope, log it under
   "Deviations from Assessment".
4. Add or update a regression test when the assessment calls for it.
5. Write `fix.md` with the changed files, the rationale, and deviations.
6. Surface the `after_bug_fix` hook.""",
        """$sdd hooks event before_bug_fix --root .""",
        "- Source changes and `.specify/bugs/<slug>/fix.md`",
        "- Diff matches the assessment or deviations are documented.",
        vendor=".specify/extensions/bug/commands/speckit.bug.fix.md",
    )
    + BUG_REQUIRE
)

DOCS["bug-test"] = (
    page(
        "Bug Test",
        "RO — writes only `.specify/bugs/<slug>/test.md`",
        "Verify the reported symptom is resolved and record the verdict.",
        """1. Require `assessment.md` and the fix.
2. Read the vendor prompt. Re-run the assessment's reproduction and any added tests.
3. Record the exact commands and output in `test.md`.
4. Verdict: `verified` only if the named reproduction actually ran and passed; `partial` if a
   listed step was not exercised; `failed` otherwise. Never over-claim.
5. Surface the `after_bug_test` hook.""",
        """$sdd hooks event before_bug_test --root .""",
        "- `.specify/bugs/<slug>/test.md`",
        "- Verdict is backed by commands and output in the report.",
        vendor=".specify/extensions/bug/commands/speckit.bug.test.md",
    )
    + BUG_REQUIRE
)

# --- assess ----------------------------------------------------------------
ASSESS_REQUIRE = """
## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
"""


def assess_page(stage, title, purpose, steps, outputs, verify):
    return (
        page(
            title,
            "ART — writes inside `.specify/assessments/<slug>/`",
            purpose,
            steps,
            """$sdd extension list --root .""",
            outputs,
            verify,
            vendor=f".specify/extensions/assess/commands/speckit.assess.{stage}.md",
        )
        + ASSESS_REQUIRE
    )


DOCS["assess-intake"] = assess_page(
    "intake",
    "Assess Intake",
    "Capture an idea into a structured assessment directory.",
    """1. Require the idea text. Ask if missing.
2. Normalise and confirm the slug.
3. Read the vendor prompt and create `.specify/assessments/<slug>/intake.md`: the claim, the source,
   the audience, and what would count as success.""",
    "- `.specify/assessments/<slug>/intake.md`",
    "- The claim is testable and the slug is reused by later stages.",
)

DOCS["assess-research"] = assess_page(
    "research",
    "Assess Research",
    "Gather evidence for and against the idea.",
    """1. Require intake (or ask for the idea and run intake first).
2. Read the vendor prompt.
3. Gather evidence with sources; include evidence against. Mark unsourced claims `ASSUMPTION`.
4. Write `research.md` with confidence tags.""",
    "- `.specify/assessments/<slug>/research.md`",
    "- Every material claim has a source or an explicit assumption tag.",
)

DOCS["assess-define"] = assess_page(
    "define",
    "Assess Define",
    "Define users, problem, goals, non-goals, metrics, cost of inaction.",
    """1. Read problem.md if it exists, plus intake/research.
2. Ask for any missing metric values (numbers and dates, not adjectives).
3. Write `problem.md` with measurable goals and explicit non-goals.""",
    "- `.specify/assessments/<slug>/problem.md`",
    "- Goals are falsifiable and non-goals are stated.",
)

DOCS["assess-shape"] = assess_page(
    "shape",
    "Assess Shape",
    "Compare concept-level options and trade-offs.",
    """1. Require `problem.md`.
2. Read the vendor prompt.
3. Write `concept.md` with at least two real options, including a "do less" option, plus appetite and
   a recommendation. Stay at concept level: no architecture, APIs or tasks.""",
    "- `.specify/assessments/<slug>/concept.md`",
    "- At least two distinct options; recommendation justified.",
)

DOCS["assess-decide"] = assess_page(
    "decide",
    "Assess Decide",
    "Record a scorecard and a go / needs-clarification / kill verdict.",
    """1. Require `problem.md`; read every available assessment artifact.
2. Read the vendor prompt and score criteria strong/adequate/weak/unknown with justifications.
3. `go` requires adequate problem validity and evidence plus a shaped concept. Otherwise
   `needs-clarification` or `kill`.
4. Write `decision.md`, including an SDD handoff summary when the verdict is `go`.
5. To resolve unknowns, edit the artifacts and revise the decision; do not rerun whole stages.""",
    "- `.specify/assessments/<slug>/decision.md`",
    "- Verdict defensible from the artifacts alone; unknowns are named.",
)

# --- project ---------------------------------------------------------------
DOCS["init"] = page(
    "Init",
    "CFG — scaffolds a project",
    "Create `.specify/`, templates, scripts, the default workflow, and the Kilo integration marker.",
    """1. Determine the target directory. Ask if it is ambiguous.
2. Ask which script variant to install (`ps` for PowerShell 5.1, `py`, or `sh`) and whether to work
   offline. Default: `ps`, network allowed.
3. Run the engine init call. If the directory already has `.specify/`, confirm before using `--force`.
4. Report created files and the next mode (`constitution`).""",
    """$sdd init . --here --script ps --agent kilocode --root .
$sdd status --root .""",
    "- `.specify/` tree, `.specify/memory/constitution.md`, `.specify/state.json`, the `speckit` workflow",
    "- `status` shows the workflow installed and no active feature; `check` is clean.",
)

DOCS["status"] = page(
    "Status",
    "READ-ONLY",
    "Report project state: active feature, installed components, runs, and integrity.",
    """1. Collect state with the calls below.
2. Report: project root, active feature, installed extensions/presets/workflows/bundles, recent runs,
   and any integrity problems.
3. If `check` reports problems, name the owning mode (upgrade, extension, feature) instead of fixing
   them here.""",
    """$sdd status --root .
$sdd check --root .
$sdd feature current --root .
$sdd workflow status --root .""",
    "- Chat report only",
    "- Report matches `status`/`check` output; problems are named, not guessed.",
)

DOCS["feature"] = page(
    "Feature",
    "ART — creates or switches the active feature",
    "List features, create one, or switch the active pointer.",
    """1. Ask which action: list, new, or switch.
2. list: run the list call and show name, directory, artifacts.
3. new: ask for the description if missing; run `feature new`.
4. switch: ask which feature; run `feature switch <name-or-path>`.
5. Report the active feature and its directory.""",
    """$sdd feature list --root .
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd feature switch <NAME> --root .""",
    "- `specs/NNN-slug/` and `.specify/feature.json` for new/switch",
    "- `feature current` matches the intended feature; the directory exists.",
)

DOCS["doctor"] = page(
    "Doctor",
    "READ-ONLY diagnostics",
    "Check engine/project integrity and show configuration surface.",
    """1. Run preflight, check and doctor.
2. Report assets presence, missing templates, broken component directories, missing rendered commands,
   hooks referencing missing extensions, and catalog sources.
3. Recommend the owning mode for each problem. Do not repair without asking.""",
    """$sdd preflight --root .
$sdd check --root .
$sdd doctor --root .""",
    "- Chat report only",
    "- Every reported problem is actionable and names a mode or command.",
)

DOCS["upgrade"] = page(
    "Upgrade",
    "CFG — refreshes managed files",
    "Refresh the scaffold and installed components while preserving local modifications.",
    """1. Ask whether to force-overwrite modified managed files. Default: no.
2. Run preflight and check first; upgrade should not be used to repair a corrupt project silently.
3. Run the upgrade call and report changed, added and preserved files.
4. Report any preserved file the user must merge manually.""",
    """$sdd upgrade --root .
$sdd check --root .""",
    "- Updated `.specify/templates/`, `.specify/scripts/`, component manifests",
    "- `check` clean; preserved files listed.",
)

DOCS["uninstall"] = page(
    "Uninstall",
    "CFG — removes engine state and components",
    "Remove the engine scaffold from a project, keeping specs by default.",
    """1. Ask exactly what to remove: components only (default), components plus rendered commands, or
   everything including `specs/`. Use `multiple: false` with explicit options.
2. Confirm once more before deleting `specs/`.
3. Run the uninstall call with the chosen flags.
4. Report removed paths and remaining residue (`.specify/`, `.kilo/commands`, overlays, runs).
5. Never delete a project's source code or git history.""",
    """$sdd uninstall --root . --remove-commands
$sdd uninstall --root . --remove-commands --remove-specs""",
    "- Removed `.specify/` and component files; optional `specs/`",
    "- Directory listing shows only intended removals; specs kept unless explicitly approved.",
)

DOCS["integration"] = page(
    "Integration",
    "CFG — agent integration marker",
    "Install, switch, upgrade or remove the coding-agent integration entry.",
    """1. Run `integration status` first.
2. For this environment the integration key is `kilocode`; it has no CLI dispatch, so workflow
   `command` steps are queued to chat.
3. install/upgrade re-renders extension commands; uninstall removes them but keeps the engine.
4. Report the default integration and installed keys.""",
    """$sdd integration status --root .
$sdd integration install kilocode --root .
$sdd integration upgrade kilocode --root .
$sdd integration uninstall kilocode --root .""",
    "- `.specify/state.json` integration block, `.kilo/commands/`",
    "- `integration status` matches the intended key.",
)

DOCS["extension"] = page(
    "Extension",
    "CFG — installs commands/hooks/templates",
    "Add, remove, enable, update or inspect extensions.",
    """1. Ask what to do and which extension. Bundled first-party ids: `bug`, `assess`, `git`, `github`,
   `agent-context`.
2. Before installing third-party code, read its manifest and scripts with `Read`; show the commands
   and hooks it adds, then confirm with the `question` tool.
3. Install with the bundled id, `--dev <path>`, or `--from <url>`. Report rendered commands.
4. Removing an extension preserves modified files unless `--force` is passed; report skipped files.
5. Never auto-enable hooks from an extension you have not reviewed.""",
    """$sdd extension search "" --root .
$sdd extension add bug --root .
$sdd extension add --dev <PATH> --priority 10 --root .
$sdd extension list --root .
$sdd extension remove bug --root .""",
    "- `.specify/extensions/<id>/`, `.kilo/commands/sdd.<name>.md`, `.specify/state.json`",
    "- `extension list` shows it enabled; rendered command files exist; hooks reported.",
)

DOCS["preset"] = page(
    "Preset",
    "CFG — layered template/command overrides",
    "Install or inspect presets that change how existing commands and templates work.",
    """1. Ask which preset. Bundled: `lean`, `constitution-sync`.
2. Explain the effect before installing: which files it replaces/appends/wraps, and at what priority
   (lower number wins).
3. Install and verify with `preset resolve <name>`; report the winning stack.
4. Remove with `preset remove`; a project override still outranks any preset.""",
    """$sdd preset add lean --root .
$sdd preset list --root .
$sdd preset resolve spec-template --root .
$sdd preset remove lean --root .""",
    "- `.specify/presets/<id>/`, state record",
    "- `preset resolve` shows the expected layer winning.",
)

DOCS["bundle"] = page(
    "Bundle",
    "CFG — installs a set of components",
    "Install, validate, build or remove bundles of extensions/presets/workflows.",
    """1. Ask for the bundle id or path. Bundled: `bugfix`, `assess`.
2. Show `provides` from the manifest and confirm before installing.
3. Install; report which components were installed and which were already present.
4. `validate` a local bundle directory; `build` archives it.""",
    """$sdd bundle search "" --root .
$sdd bundle info bugfix --root .
$sdd bundle install bugfix --root .
$sdd bundle validate <PATH> --root .
$sdd bundle build <PATH> --root .""",
    "- Component installs and a bundle record",
    "- Each component appears in its own list; bundle record exists.",
)

DOCS["catalog"] = page(
    "Catalog",
    "CFG — discovery sources",
    "Manage the sources used by search/install for each component type.",
    """1. Ask the component type (extension, preset, workflow, bundle, step, integration).
2. `list` before modifying; `add` only sources the user trusts and marks install-allowed.
3. `search` requires network; report the source of each result.
4. A catalog listing is not an audit. Say so when presenting third-party results.""",
    """$sdd catalog list --kind extension --root .
$sdd catalog add https://example.internal/catalog.json --kind extension --root .
$sdd catalog search bug --kind extension --root .
$sdd catalog remove catalog-1 --kind extension --root .""",
    "- `.specify/state.json` catalogs block, `.specify/.cache/catalogs/`",
    "- `catalog list` reflects the change; search results name their source.",
)

DOCS["auth"] = page(
    "Auth",
    "CFG — credentials for private catalogs",
    "Inspect credential coverage and test a host.",
    """1. Explain the precedence: `~/.specify/auth.json` first, then
   `~/.config/kilo/sdd-engine/auth.json`. Host-scoped entries only.
2. Use `auth list` to show providers/hosts; `auth test <host>` to confirm a matching entry.
3. Never print token values, never write credentials into the project, never ask the user to paste a
   token into chat. Tell them to edit the file themselves.""",
    """$sdd auth list --root .
$sdd auth test api.github.com --root .""",
    "- No project writes; report only whether credentials exist",
    "- `has_credentials` matches the expected host coverage.",
)

DOCS["step"] = page(
    "Step",
    "CFG — custom workflow step packages",
    "Inspect built-in step types and install custom step packages.",
    """1. Show `step types` when asked what is available.
2. Installing a custom step copies code. Read `step.py` first and explain that running it requires
   `--trust`.
3. Install with `step add --dev <dir>`; list/remove with the same group.
4. Never run a workflow with `--trust` unless the user approved that custom step.""",
    """$sdd step types --root .
$sdd step add --dev <PATH> --root .
$sdd step list --root .
$sdd step remove <ID> --root .""",
    "- `.specify/steps/<id>/` and state record",
    "- `step list` shows it; the workflow run refuses it without `--trust`.",
)

DOCS["function"] = page(
    "Function",
    "CFG — expression helper functions",
    "Install or remove Python helper functions used by workflow expressions.",
    """1. Read the function file first; it executes inside the engine process when trusted.
2. Install with `function add <file>`; list/remove with the same group.
3. Functions are only loaded when a run is executed with trust; do not enable trust silently.""",
    """$sdd function add <FILE> --root .
$sdd function list --root .
$sdd function remove <ID> --root .""",
    "- `.specify/functions/<id>/function.py` and state record",
    "- `function list` shows it; removal cleans the record.",
)

DOCS["hooks"] = page(
    "Hooks",
    "READ-ONLY",
    "Inspect hooks registered before or after SDD steps.",
    """1. `hooks list` for all events, or `hooks event <event>` for one.
2. Present each hook as a prompt with its extension, command, optional flag and description.
3. Hooks are never executed automatically. If the user accepts one, run the referenced command mode
   explicitly.
4. If `optional: false`, still ask; the engine's rule overrides upstream auto-execution.""",
    """$sdd hooks list --root .
$sdd hooks event before_implement --root .""",
    "- Chat report only",
    "- Every hook shown is actionable and none is executed without consent.",
)

DOCS["workflow"] = page(
    "Workflow",
    "CFG — runs and inspects workflows",
    "Run YAML automation with gates and agent steps, resume paused runs, and inspect state.",
    """1. Ask which action: list, info, search, add, run, resume, status, remove.
2. Before `run`, show `workflow info` and the definition; run with `--dry-run` first when shell steps
   exist, then ask and re-run with `--approve`.
3. Exit 5 = approval needed; show `shell_steps` and ask.
4. Exit 3 = gate paused; ask the gate question with the `question` tool, then resume with
   `--input <verdict_input or choice>=<answer>`.
5. Exit 4 = pending agent step. Perform the step in chat using the printed `mode`, then resume with
   `--complete-step <step> --output "<summary>"`.
6. Never pass `--trust` without explicit approval for custom steps.""",
    """$sdd workflow list --root .
$sdd workflow info speckit --root .
$sdd workflow run speckit --input spec="<DESCRIPTION>" --root .
$sdd workflow status <RUN_ID> --root .
$sdd workflow resume <RUN_ID> --input <KEY>=<VALUE> --approve --root .""",
    "- `.specify/runs/<run-id>.json`, workflow artifacts",
    "- Final `status` is `completed`; every step has a terminal status.",
)

DOCS["overlay"] = page(
    "Overlay",
    "CFG — patches an installed workflow",
    "Add, list, enable, disable, reprioritise or remove workflow overlays.",
    """1. Ask for the overlay file when adding. Validate `id`, `extends`, `edits`.
2. Show which step ids the edit anchors on; confirm they exist in the base workflow.
3. Add with the engine; verify with `workflow resolve <workflow>`.
4. Lower priority wins; explain that before changing priorities.""",
    """$sdd workflow overlay list --root .
$sdd workflow overlay add <FILE> --root .
$sdd workflow overlay set-priority add-lint 5 --root .
$sdd workflow overlay remove add-lint --root .
$sdd workflow resolve <WORKFLOW> --root .""",
    "- `.specify/workflows/overlays/<id>/overlay.yml`, state record",
    "- `workflow resolve` lists the overlay's steps or the base steps after removal.",
)

DOCS["template"] = page(
    "Template",
    "READ-ONLY",
    "Resolve the composed template and show the layer stack.",
    """1. Ask which template (constitution-template, spec-template, plan-template, tasks-template,
   checklist-template) or list them.
2. Resolve and report the winning layer per contribution: project override, preset, extension, core.
3. Explain how to change it: project override for one repo, preset for reuse.
4. `--raw` prints the content; otherwise the JSON includes layer provenance.""",
    """$sdd template list --root .
$sdd template resolve spec-template --root .
$sdd template resolve spec-template --raw --root .""",
    "- Chat report; no writes",
    "- Layer stack reflects installed presets/overrides.",
)

DOCS["artifact"] = page(
    "Artifact",
    "READ-ONLY — JSON inventory",
    "List every command, template, script and hook with provenance.",
    """1. `artifact list` for the full inventory; `artifact info <name>` for one; `artifact lookup <id>`
   for manifest resolution.
2. Report id, kind, description, and the stack (layer, sourceId, strategy, path).
3. Use this when a command looks wrong: identify the winning layer before editing anything.""",
    """$sdd artifact list --root .
$sdd artifact info command:speckit.specify --root .
$sdd artifact lookup <LOOKUP_ID> --root .""",
    "- Chat report; no writes",
    "- Stack shows a concrete winning source path.",
)

DOCS["assess"] = page(
    "Assess (router)",
    "ART",
    "Route an idea assessment to the right stage.",
    """1. Ask which stage: intake, research, define, shape, decide.
2. Resolve and follow `.specify`-independent mode `assess-<stage>` from this skill.
3. Never skip `problem.md` before shape/decide; `go` requires evidence and a concept.""",
    "$sdd extension list --root .",
    "- Stage artifacts under `.specify/assessments/<slug>/`",
    "- Verdict is defensible from the artifacts.",
)

DOCS["bug"] = page(
    "Bug (router)",
    "ART/SRC",
    "Route a bug to assess, fix or test.",
    """1. Ask which stage or infer: no assessment → assess; assessment but no fix → fix; fix but no
   verification → test.
2. Resolve and follow `bug-<stage>`.
3. Never fix before an assessment exists.""",
    "$sdd hooks list --root .",
    "- `.specify/bugs/<slug>/`",
    "- Final verdict is `verified`, `partial` or `failed`, with evidence.",
)

for name, body in DOCS.items():
    (MODES / f"{name}.md").write_text(body, encoding="utf-8")

print(f"wrote {len(DOCS)} mode docs to {MODES}")
