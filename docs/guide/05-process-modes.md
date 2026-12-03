# 5. Process modes

Follow each mode exactly. The agent reads its vendor prompt and substitutes engine calls for upstream
scripts. Standard flow: resolve → ask inputs → engine call → artifact → verify → report.

### `constitution` — Constitution

**Authority:** ART — writes `.specify/memory/constitution.md`

**In plain terms:** Establish or amend the project principles every later phase is checked against.

**Authority:** ART — writes `.specify/memory/constitution.md`

## Purpose

Establish or amend the project principles every later phase is checked against.

## Vendor prompt

Read `assets/commands/constitution.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. If principles were supplied in the arguments, use them. Otherwise ask with the `question` tool:
   which 4-6 principles matter (testing, error handling, dependency policy, security, compatibility)?
2. Read the vendor prompt and the current constitution if one exists.
3. Write `.specify/memory/constitution.md` with numbered Core Principles and a Governance section
   stating how amendments are made.
4. Produce the Sync Impact Report in chat: what changed and which later phases it affects.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_constitution --root .
$sdd template resolve constitution-template --root .
```

## Outputs

- `.specify/memory/constitution.md`

## Verify

- File exists, contains your principles, and a later `plan.md` can cite them.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `specify` — Specify

**Authority:** ART — writes `specs/NNN-slug/spec.md` and the requirements checklist

**In plain terms:** Turn a natural-language description into a reviewable feature specification.

**Authority:** ART — writes `specs/NNN-slug/spec.md` and the requirements checklist

## Purpose

Turn a natural-language description into a reviewable feature specification.

## Vendor prompt

Read `assets/commands/specify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Use the description supplied in the arguments. If empty, ask for it with the `question` tool.
2. Run the engine `feature new` call. It allocates `specs/NNN-slug/`, writes `spec.md` from the
   composed template, creates `checklists/requirements.md`, and records the active feature.
3. Read the vendor prompt. Fill `spec.md` from the description: prioritized user stories, edge
   cases, functional requirements with FR- IDs, key entities, measurable success criteria,
   assumptions. Mark unknowns as `[NEEDS CLARIFICATION: ...]` instead of inventing facts.
4. Review `checklists/requirements.md`; mark only what is genuinely satisfied.
5. Do not create a second feature in this run.
6. Surface the `after_specify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature new "{{DESCRIPTION}}" --root .
$sdd template resolve spec-template --root .
$sdd hooks event before_specify --root .
```

## Outputs

- `specs/NNN-slug/spec.md`
- `specs/NNN-slug/checklists/requirements.md`
- `.specify/feature.json`

## Verify

- `feature list` shows the new directory; `spec.md` has no unfilled placeholder headings.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `clarify` — Clarify

**Authority:** ART — updates the active `spec.md`

**In plain terms:** Reduce ambiguity with up to five targeted questions and encode the answers into the spec.

**Authority:** ART — updates the active `spec.md`

## Purpose

Reduce ambiguity with up to five targeted questions and encode the answers into the spec.

## Vendor prompt

Read `assets/commands/clarify.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature (`feature current`). If none, ask which feature.
2. Read `spec.md`, the requirements checklist, and the vendor prompt.
3. Identify the highest-impact ambiguities (actors, limits, errors, permissions).
4. Ask up to five questions with the `question` tool, one batch. Offer concrete options where
   possible; accept free text for numbers and policies.
5. Write the answers into a Clarifications section and update the affected requirements.
6. If the answers invalidate an assumption in `checklists/requirements.md`, mark it honestly.
7. Surface `before_clarify` / `after_clarify` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_clarify --root .
```

## Outputs

- Updated `specs/NNN-slug/spec.md`

## Verify

- Clarifications section populated; no unresolved `[NEEDS CLARIFICATION]` in the area you covered.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `plan` — Plan

**Authority:** ART — writes `plan.md` and design docs

**In plain terms:** Produce the technical implementation plan from the spec and the live constitution.

**Authority:** ART — writes `plan.md` and design docs

## Purpose

Produce the technical implementation plan from the spec and the live constitution.

## Vendor prompt

Read `assets/commands/plan.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature. If missing, ask or run `specify` first.
2. Ask for the stack and constraints if they were not supplied: language/runtime, dependencies,
   storage, entry points, testing, compatibility constraints.
3. Read `spec.md`, `.specify/memory/constitution.md`, the plan template, and the vendor prompt.
4. Write `plan.md`: Summary, Technical Context, Constitution Check (quote the real principles),
   Project Structure (concrete paths), and Complexity Tracking for any deviation.
5. Create only the design docs the plan needs: `research.md`, `data-model.md`, `contracts/`,
   `quickstart.md`. Do not invent APIs the spec does not imply.
6. Surface `before_plan` / `after_plan` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd template resolve plan-template --root .
$sdd hooks event before_plan --root .
```

## Outputs

- `specs/NNN-slug/plan.md` plus any design docs

## Verify

- Constitution Check names real principles; another developer could build the same design.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `checklist` — Checklist

**Authority:** ART — writes a custom checklist under `checklists/`

**In plain terms:** Generate requirements-quality checks for a feature area.

**Authority:** ART — writes a custom checklist under `checklists/`

## Purpose

Generate requirements-quality checks for a feature area.

## Vendor prompt

Read `assets/commands/checklist.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and read spec/plan.
2. If no focus was supplied, ask whether to do a broad pass or target an area.
3. Read the vendor prompt and write `specs/NNN-slug/checklists/<domain>.md`.
4. Items test requirement completeness, clarity and consistency, not code completion.
5. Custom checklists are reviewer-owned: never tick an item on the user's behalf.
6. Do not modify `checklists/requirements.md` (that belongs to specify/clarify).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_checklist --root .
```

## Outputs

- `specs/NNN-slug/checklists/<domain>.md`

## Verify

- New file exists with unticked items and a stated scope.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `tasks` — Tasks

**Authority:** ART — writes `tasks.md`

**In plain terms:** Break the plan into a dependency-ordered, phased task list.

**Authority:** ART — writes `tasks.md`

## Purpose

Break the plan into a dependency-ordered, phased task list.

## Vendor prompt

Read `assets/commands/tasks.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature; require `plan.md`.
2. Read spec, plan, design docs and the vendor prompt.
3. Write `tasks.md` with Setup, Foundational, one phase per user story in priority order, and
   Polish. Use stable task IDs (`T001`), file paths, and `[P]` markers for parallel-safe tasks.
4. Tasks must be verifiable units, not "build the app".
5. Surface the `after_tasks` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_tasks --root .
```

## Outputs

- `specs/NNN-slug/tasks.md`

## Verify

- Every phase ends with something the user can run or observe.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `analyze` — Analyze

**Authority:** READ-ONLY — chat report only

**In plain terms:** Check consistency across spec, plan and tasks before implementation.

**Authority:** READ-ONLY — chat report only

## Purpose

Check consistency across spec, plan and tasks before implementation.

## Vendor prompt

Read `assets/commands/analyze.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `spec.md`, `plan.md`, `tasks.md`.
2. Read the vendor prompt and build a requirement inventory (FR-/SC- IDs).
3. Report: uncovered requirements, orphan tasks, terminology drift, contradictions, missing
   acceptance criteria. Grade severity (high/medium/low).
4. Write nothing to disk. Offer remediations, but do not apply them.
5. If the user wants fixes, tell them which mode owns each fix (specify, clarify, plan, tasks).

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_analyze --root .
```

## Outputs

- No files. A chat report is the deliverable.

## Verify

- Report lists concrete IDs and file paths, not vague concerns.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `implement` — Implement

**Authority:** SRC — edits code and `tasks.md` checkboxes

**In plain terms:** Execute `tasks.md` in dependency order, respecting phases and parallel markers.

**Authority:** SRC — edits code and `tasks.md` checkboxes

## Purpose

Execute `tasks.md` in dependency order, respecting phases and parallel markers.

## Vendor prompt

Read `assets/commands/implement.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require `tasks.md`.
2. Count checklist state: read `checklists/*.md`, report checked/unchecked counts, and ask before
   proceeding if any are unchecked. Never modify checklist markers.
3. If arguments scope the work (for example "only Setup"), honor that scope.
4. Execute tasks phase by phase. Mark a task complete only after its verification step passes.
5. Update only task checkboxes in `tasks.md`; do not rewrite task text.
6. Run the project's tests or the task's verification command; report exact output.
7. Surface the `before_implement` / `after_implement` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_implement --root .
```

## Outputs

- Source changes, updated `tasks.md` checkboxes

## Verify

- Each completed task has evidence (command + output). Unrelated files untouched.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `converge` — Converge

**Authority:** ART — append-only write to `tasks.md`

**In plain terms:** Assess what was actually built and append remaining work as new tasks.

**Authority:** ART — append-only write to `tasks.md`

## Purpose

Assess what was actually built and append remaining work as new tasks.

## Vendor prompt

Read `assets/commands/converge.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Resolve the active feature and require spec/plan/tasks.
2. Read the vendor prompt. Compare the codebase against the artifacts.
3. Report severity-graded findings first.
4. If gaps exist, append exactly one `## Phase N: Convergence` section to `tasks.md`. Never edit,
   reorder, renumber or delete existing tasks; never edit code.
5. If no gaps exist, leave `tasks.md` byte-identical and report `Converged`.
6. Run the project's tests before declaring success; Converged means artifact coverage, not proven
   behaviour. State that distinction in the report.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd feature current --root .
$sdd hooks event before_converge --root .
```

## Outputs

- `tasks.md` (appended tasks) or unchanged

## Verify

- Appended task count drops each pass; final pass appends nothing.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `bug` — Bug (router)

**Authority:** ART/SRC

**In plain terms:** Route a bug to assess, fix or test.

**Authority:** ART/SRC

## Purpose

Route a bug to assess, fix or test.

## Steps

1. Ask which stage or infer: no assessment → assess; assessment but no fix → fix; fix but no
   verification → test.
2. Resolve and follow `bug-<stage>`.
3. Never fix before an assessment exists.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks list --root .
```

## Outputs

- `.specify/bugs/<slug>/`

## Verify

- Final verdict is `verified`, `partial` or `failed`, with evidence.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `bug-assess` — Bug Assess

**Authority:** ART — writes `.specify/bugs/<slug>/assessment.md`

**In plain terms:** Triage a bug report against the codebase and propose a remediation without editing source.

**Authority:** ART — writes `.specify/bugs/<slug>/assessment.md`

## Purpose

Triage a bug report against the codebase and propose a remediation without editing source.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.assess.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the bug report. If it was not supplied, ask for pasted text or a URL.
2. Normalise the slug to lowercase kebab-case. If none was supplied, derive one from the symptom
   and confirm it with the `question` tool.
3. Create `.specify/bugs/<slug>/`. If `assessment.md` exists, ask before overwriting.
4. Read the vendor prompt. Judge whether the report is a real bug, locate suspected code paths,
   define a reproduction, and propose a minimal remediation.
5. Write `assessment.md`. Do not modify source code.
6. Surface `before_bug_assess` / `after_bug_assess` hooks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
$sdd hooks event before_bug_assess --root .
```

## Outputs

- `.specify/bugs/<slug>/assessment.md`

## Verify

- Assessment names concrete files and a runnable reproduction.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `bug-fix` — Bug Fix

**Authority:** SRC — edits source, writes `.specify/bugs/<slug>/fix.md`

**In plain terms:** Apply the assessed remediation and record exactly what changed.

**Authority:** SRC — edits source, writes `.specify/bugs/<slug>/fix.md`

## Purpose

Apply the assessed remediation and record exactly what changed.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.fix.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md`; ask for the slug if missing.
2. Read the vendor prompt and the assessment's proposed remediation.
3. Edit only the files the assessment names. If new evidence forces wider scope, log it under
   "Deviations from Assessment".
4. Add or update a regression test when the assessment calls for it.
5. Write `fix.md` with the changed files, the rationale, and deviations.
6. Surface the `after_bug_fix` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_fix --root .
```

## Outputs

- Source changes and `.specify/bugs/<slug>/fix.md`

## Verify

- Diff matches the assessment or deviations are documented.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `bug-test` — Bug Test

**Authority:** RO — writes only `.specify/bugs/<slug>/test.md`

**In plain terms:** Verify the reported symptom is resolved and record the verdict.

**Authority:** RO — writes only `.specify/bugs/<slug>/test.md`

## Purpose

Verify the reported symptom is resolved and record the verdict.

## Vendor prompt

Read `.specify/extensions/bug/commands/speckit.bug.test.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `assessment.md` and the fix.
2. Read the vendor prompt. Re-run the assessment's reproduction and any added tests.
3. Record the exact commands and output in `test.md`.
4. Verdict: `verified` only if the named reproduction actually ran and passed; `partial` if a
   listed step was not exercised; `failed` otherwise. Never over-claim.
5. Surface the `after_bug_test` hook.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd hooks event before_bug_test --root .
```

## Outputs

- `.specify/bugs/<slug>/test.md`

## Verify

- Verdict is backed by commands and output in the report.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `bug` extension must be installed:

```powershell
python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py" extension list --root .
```

If `bug` is absent, install it with `extension add bug` before continuing.

### `assess` — Assess (router)

**Authority:** ART

**In plain terms:** Route an idea assessment to the right stage.

**Authority:** ART

## Purpose

Route an idea assessment to the right stage.

## Steps

1. Ask which stage: intake, research, define, shape, decide.
2. Resolve and follow `.specify`-independent mode `assess-<stage>` from this skill.
3. Never skip `problem.md` before shape/decide; `go` requires evidence and a concept.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- Stage artifacts under `.specify/assessments/<slug>/`

## Verify

- Verdict is defensible from the artifacts.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

### `assess-intake` — Assess Intake

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Capture an idea into a structured assessment directory.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Capture an idea into a structured assessment directory.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.intake.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require the idea text. Ask if missing.
2. Normalise and confirm the slug.
3. Read the vendor prompt and create `.specify/assessments/<slug>/intake.md`: the claim, the source,
   the audience, and what would count as success.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/intake.md`

## Verify

- The claim is testable and the slug is reused by later stages.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-research` — Assess Research

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Gather evidence for and against the idea.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Gather evidence for and against the idea.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.research.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require intake (or ask for the idea and run intake first).
2. Read the vendor prompt.
3. Gather evidence with sources; include evidence against. Mark unsourced claims `ASSUMPTION`.
4. Write `research.md` with confidence tags.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/research.md`

## Verify

- Every material claim has a source or an explicit assumption tag.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-define` — Assess Define

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Define users, problem, goals, non-goals, metrics, cost of inaction.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Define users, problem, goals, non-goals, metrics, cost of inaction.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.define.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Read problem.md if it exists, plus intake/research.
2. Ask for any missing metric values (numbers and dates, not adjectives).
3. Write `problem.md` with measurable goals and explicit non-goals.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/problem.md`

## Verify

- Goals are falsifiable and non-goals are stated.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-shape` — Assess Shape

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Compare concept-level options and trade-offs.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Compare concept-level options and trade-offs.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.shape.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`.
2. Read the vendor prompt.
3. Write `concept.md` with at least two real options, including a "do less" option, plus appetite and
   a recommendation. Stay at concept level: no architecture, APIs or tasks.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/concept.md`

## Verify

- At least two distinct options; recommendation justified.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).

### `assess-decide` — Assess Decide

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

**In plain terms:** Record a scorecard and a go / needs-clarification / kill verdict.

**Authority:** ART — writes inside `.specify/assessments/<slug>/`

## Purpose

Record a scorecard and a go / needs-clarification / kill verdict.

## Vendor prompt

Read `.specify/extensions/assess/commands/speckit.assess.decide.md` first. Follow its structure, tone and output rules, except where this
mode tells you to call the engine or ask a question. Ignore upstream `{SCRIPT}` and
`scripts/...` invocations.

## Steps

1. Require `problem.md`; read every available assessment artifact.
2. Read the vendor prompt and score criteria strong/adequate/weak/unknown with justifications.
3. `go` requires adequate problem validity and evidence plus a shaped concept. Otherwise
   `needs-clarification` or `kill`.
4. Write `decision.md`, including an SDD handoff summary when the verdict is `go`.
5. To resolve unknowns, edit the artifacts and revise the decision; do not rerun whole stages.

## Engine calls

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"
$sdd extension list --root .
```

## Outputs

- `.specify/assessments/<slug>/decision.md`

## Verify

- Verdict defensible from the artifacts alone; unknowns are named.

- Ask with the `question` tool for every missing input; never invent content.
- Use only the engine calls listed here in place of upstream script invocations.
- Do not create or switch git branches.
- Keep writes inside the paths listed under Outputs.

## Preconditions

The `assess` extension must be installed (`extension list`; install with `extension add assess`).
