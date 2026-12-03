# Mode: Bundle

**Authority:** CFG — installs a set of components

## Purpose

Install, validate, build or remove bundles of extensions/presets/workflows.

## Steps

1. Ask for the bundle id or path. Bundled: `bugfix`, `assess`.
2. Show `provides` from the manifest and confirm before installing.
3. Install; report which components were installed and which were already present.
4. `validate` a local bundle directory; `build` archives it.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd bundle search "" --root .
$sdd bundle info bugfix --root .
$sdd bundle install bugfix --root .
$sdd bundle validate <PATH> --root .
$sdd bundle build <PATH> --root .
```

## Outputs

- Component installs and a bundle record

## Verify

- Each component appears in its own list; bundle record exists.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
