# Mode: Catalog

**Authority:** CFG — discovery sources

## Purpose

Manage the sources used by search/install for each component type.

## Steps

1. Ask the component type (extension, preset, workflow, bundle, step, integration).
2. `list` before modifying; `add` only sources the user trusts and marks install-allowed.
3. `search` requires network; report the source of each result.
4. A catalog listing is not an audit. Say so when presenting third-party results.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd catalog list --kind extension --root .
$sdd catalog add https://example.internal/catalog.json --kind extension --root .
$sdd catalog search bug --kind extension --root .
$sdd catalog remove catalog-1 --kind extension --root .
```

## Outputs

- `.specify/state.json` catalogs block, `.specify/.cache/catalogs/`

## Verify

- `catalog list` reflects the change; search results name their source.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.
