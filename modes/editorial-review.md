# Mode: Editorial Review

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

Review a document for structure, sources, clarity, consistency and accessibility.

## Steps

1. Check structure: one idea per section, headings in order, summaries front-loaded.
2. Apply the two-source rule to material claims; verify quotes and links.
3. Run a plain-language pass: active voice, short sentences, defined acronyms.
4. Check accessibility: alt text, heading order, descriptive links, tables have headers.
5. Record findings and require a second reviewer pass before publish.

## Standards to enforce

- Two-source rule; fact-check; plain language; WCAG basics; independent 2i review

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd check --root .
```

## Outputs

- `review.md` with blocking and non-blocking findings

## Verify

- Blocking findings resolved or explicitly accepted; sources listed.

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
