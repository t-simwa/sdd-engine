# 9. Software playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Product Zero-to-One (`product-zero-to-one`)

**Why it exists:** Take a new product from validated problem to a released, operable v1.

**Outcomes:** Spec and plan committed; Working v1 with tests and CI; Release with rollback and runbook

**Inputs asked for:**

- `product` — What is the product and who is it for?
- `stack` — Language, framework, data store, hosting?
- `constraints` — Budget, deadline, compliance or platform constraints?

**Flow:**

```
Set up the workspace -> Validate the problem -> Set engineering constitution -> Specify v1 -> Plan and shape tasks -> Build and converge -> Harden for production -> Release and operate -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Validate the problem

**Goal:** complete validate the problem and prove it.

**Modes:** `assess-intake`, `assess-research`, `assess-decide`

**Engine calls:** `design research with citations`; `record go/kill`

**Artifacts:** .specify/assessments/<slug>/decision.md

**Standards:** research

**Gate checklist:**

- [ ] `c1` Problem is evidenced, not assumed — evidence: link, file, output
- [ ] `c2` At least two independent sources — evidence: link, file, output
- [ ] `c3` Go/kill recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set engineering constitution

**Goal:** complete set engineering constitution and prove it.

**Modes:** `constitution`

**Engine calls:** `write principles: quality, security, ops, docs`

**Artifacts:** .specify/memory/constitution.md

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` 4-6 specific principles — evidence: link, file, output
- [ ] `c2` Governance stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Specify v1

**Goal:** complete specify v1 and prove it.

**Modes:** `specify`, `clarify`

**Engine calls:** `feature new <product>`; `answer ambiguity questions`

**Artifacts:** specs/001-*/spec.md, checklists/requirements.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Acceptance criteria measurable — evidence: link, file, output
- [ ] `c2` Edge cases defined — evidence: link, file, output
- [ ] `c3` No unresolved ambiguity — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Plan and shape tasks

**Goal:** complete plan and shape tasks and prove it.

**Modes:** `plan`, `checklist`, `tasks`, `analyze`

**Engine calls:** `plan template`; `custom checklists`; `task breakdown`

**Artifacts:** plan.md, data-model.md, contracts/, tasks.md

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Architecture and stack approved — evidence: link, file, output
- [ ] `c2` Constitution check passes — evidence: link, file, output
- [ ] `c3` No orphan tasks — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Build and converge

**Goal:** complete build and converge and prove it.

**Modes:** `implement`, `converge`, `bug`

**Engine calls:** `phase-scoped implementation`; `convergence loop`

**Artifacts:** code, tests, tasks.md convergence block

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` All tasks complete — evidence: link, file, output
- [ ] `c2` Tests pass — evidence: link, file, output
- [ ] `c3` Converged with no appended tasks — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Harden for production

**Goal:** complete harden for production and prove it.

**Modes:** `security-review`, `deploy`

**Engine calls:** `ASVS/SLSA review`; `SBOM`; `deployment plan`; `rollback`

**Artifacts:** security-review.md, release-plan.md, runbook.md

**Standards:** security, operability

**Gate checklist:**

- [ ] `c1` No unresolved high findings — evidence: link, file, output
- [ ] `c2` Rollback rehearsed — evidence: link, file, output
- [ ] `c3` Secrets and deps reviewed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Release and operate

**Goal:** complete release and operate and prove it.

**Modes:** `deploy`, `operate`, `postmortem`

**Engine calls:** `release checklist`; `SLOs and alerts`; `post-launch review`

**Artifacts:** CHANGELOG.md, SLO.md, post-launch-review.md

**Standards:** release, operability, maintenance

**Gate checklist:**

- [ ] `c1` Smoke tests pass — evidence: link, file, output
- [ ] `c2` SLOs and alerts live — evidence: link, file, output
- [ ] `c3` Rollback tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, micro-saas, security-hardening

## Production Feature (`production-feature`)

**Why it exists:** Ship one significant feature into an existing production codebase safely.

**Outcomes:** Spec-anchored implementation; Tests and CI green; Release and rollback evidence

**Inputs asked for:**

- `feature` — What feature and which repo?
- `risk` — What can break: money, data, auth, availability?

**Flow:**

```
Set up the workspace -> Baseline and risk -> Specify and clarify -> Plan, checklist, tasks -> Implement -> Verify -> Release -> Performance and capacity -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Baseline and risk

**Goal:** complete baseline and risk and prove it.

**Modes:** `status`, `analyze`

**Engine calls:** `read repo state`; `risk note`

**Artifacts:** risk-note.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Affected paths identified — evidence: link, file, output
- [ ] `c2` Risk class recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Specify and clarify

**Goal:** complete specify and clarify and prove it.

**Modes:** `specify`, `clarify`

**Engine calls:** `write spec`; `resolve ambiguity`

**Artifacts:** specs/00N-*/spec.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Acceptance criteria — evidence: link, file, output
- [ ] `c2` Edge cases — evidence: link, file, output
- [ ] `c3` Non-goals — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Plan, checklist, tasks

**Goal:** complete plan, checklist, tasks and prove it.

**Modes:** `plan`, `checklist`, `tasks`, `analyze`

**Engine calls:** `design`; `task breakdown`; `consistency pass`

**Artifacts:** plan.md, tasks.md, checklists/

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Constitution check — evidence: link, file, output
- [ ] `c2` Traceability complete — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Implement

**Goal:** complete implement and prove it.

**Modes:** `implement`

**Engine calls:** `phase-scoped work`; `tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Tests added for new logic — evidence: link, file, output
- [ ] `c2` No unrelated changes — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`, `converge`, `security-review`

**Engine calls:** `regression tests`; `convergence`; `focused security review`

**Artifacts:** test evidence, converge result

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Reproduction passes — evidence: link, file, output
- [ ] `c2` No critical findings — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `staged rollout`; `smoke`; `rollback`

**Artifacts:** release notes, rollback plan

**Standards:** release, operability

**Gate checklist:**

- [ ] `c1` CI green — evidence: link, file, output
- [ ] `c2` Smoke passes — evidence: link, file, output
- [ ] `c3` Rollback ready — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Performance and capacity

**Goal:** complete performance and capacity and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `define latency/throughput budgets`; `load test`; `capacity plan`

**Artifacts:** perf-budget.md, load-test-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Budgets met under peak — evidence: link, file, output
- [ ] `c2` Capacity headroom recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** incident-remediation, launch-gtm

## Open-Source Tool (`open-source-tool`)

**Why it exists:** Ship a CLI, library or dev tool with docs, releases and community surface.

**Outcomes:** Stable public API; Docs and examples; Versioned release and issue templates

**Inputs asked for:**

- `tool` — What tool and who is the user?
- `license` — License and governance model?

**Flow:**

```
Set up the workspace -> Specify the interface -> Build and test -> Document -> Release -> Community surface -> Maintain -> Community and DevRel -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `init`, `feature`, `status`, `template`

**Engine calls:** `init . --script ps`; `feature new <name>`; `template resolve plan-template`

**Artifacts:** .specify/state.json, .specify/templates/, specs/

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Project initialized — evidence: link, file, output
- [ ] `c2` Active feature recorded — evidence: link, file, output
- [ ] `c3` Template stack resolves — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Specify the interface

**Goal:** complete specify the interface and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `CLI/API contract, non-goals`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Public surface named — evidence: link, file, output
- [ ] `c2` Compatibility policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Build and test

**Goal:** complete build and test and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `implementation, fixtures, tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Tests cover failure paths — evidence: link, file, output
- [ ] `c2` Cross-platform check — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Document

**Goal:** complete document and prove it.

**Modes:** `editorial-review`, `doc`

**Engine calls:** `README, usage, examples, ADR`

**Artifacts:** README.md, docs/

**Standards:** documentation, editorial

**Gate checklist:**

- [ ] `c1` Stranger can install and run — evidence: link, file, output
- [ ] `c2` Examples tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `SemVer, changelog, artifacts, provenance`

**Artifacts:** CHANGELOG.md, release notes

**Standards:** release, security

**Gate checklist:**

- [ ] `c1` Tag and artifacts verified — evidence: link, file, output
- [ ] `c2` Install path tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Community surface

**Goal:** complete community surface and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `issue templates, contributing, security policy`

**Artifacts:** CONTRIBUTING.md, SECURITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path documented — evidence: link, file, output
- [ ] `c2` Triage policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Maintain

**Goal:** complete maintain and prove it.

**Modes:** `operate`, `postmortem`

**Engine calls:** `release cadence, deprecation, upgrade notes`

**Artifacts:** MAINTENANCE.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Owner named — evidence: link, file, output
- [ ] `c2` Upgrade policy written — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Community and DevRel

**Goal:** complete community and devrel and prove it.

**Modes:** `publish`, `case-study`

**Engine calls:** `contribution funnel, events, advocacy`

**Artifacts:** COMMUNITY.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contribution path tested — evidence: link, file, output
- [ ] `c2` Response commitments stated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Close out and hand over

**Goal:** complete close out and hand over and prove it.

**Modes:** `doc`, `artifact`, `upgrade`, `postmortem`

**Engine calls:** `write runbook/changelog/decision log`; `artifact list`; `upgrade if managed`

**Artifacts:** README.md, CHANGELOG.md, decision-log.md, artifact inventory

**Standards:** documentation, maintenance, release

**Gate checklist:**

- [ ] `c1` Documentation current — evidence: link, file, output
- [ ] `c2` Artifacts inventoried — evidence: link, file, output
- [ ] `c3` Lessons and follow-ups owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, security-hardening

## Mobile App Delivery (`mobile-app`)

**Why it exists:** Ship a mobile app through store review with privacy, accessibility and release discipline.

**Outcomes:** Store-compliant build; Device and accessibility evidence; Staged rollout

**Inputs asked for:**

- `app` — App, audience, platforms and monetisation?
- `stores` — Target stores and markets?

**Flow:**

```
Specify -> Build -> Device and accessibility QA -> Privacy and store compliance -> Release -> Operate
```

### Stage 1: Specify

**Goal:** complete specify and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `scope, platforms, permissions`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Platform scope fixed — evidence: link, file, output
- [ ] `c2` Permissions justified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Build

**Goal:** complete build and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `screens, offline/error states`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Core journeys work offline — evidence: link, file, output
- [ ] `c2` Tests pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Device and accessibility QA

**Goal:** complete device and accessibility qa and prove it.

**Modes:** `bug-test`, `editorial-review`

**Engine calls:** `device matrix, VoiceOver/TalkBack, text scaling`

**Artifacts:** device-matrix.md, a11y-report.md

**Standards:** engineering, editorial

**Gate checklist:**

- [ ] `c1` Oldest and newest OS tested — evidence: link, file, output
- [ ] `c2` Screen reader journeys pass — evidence: link, file, output
- [ ] `c3` Touch targets and contrast pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Privacy and store compliance

**Goal:** complete privacy and store compliance and prove it.

**Modes:** `security-review`

**Engine calls:** `privacy manifest, data safety, account deletion`

**Artifacts:** privacy-review.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Declarations match collection — evidence: link, file, output
- [ ] `c2` Deletion path exists — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `signing, staged rollout, crash symbols`

**Artifacts:** release-plan.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Signed and versioned — evidence: link, file, output
- [ ] `c2` Staged rollout set — evidence: link, file, output
- [ ] `c3` Crash reporting symbols uploaded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `metrics`

**Engine calls:** `crash/ANR budgets, reviews, updates`

**Artifacts:** SLO.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Crash/ANR thresholds — evidence: link, file, output
- [ ] `c2` Update cadence owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, production-feature

## API / SDK Platform (`api-platform`)

**Why it exists:** Design, document and release a public API or SDK with versioning and deprecation.

**Outcomes:** OpenAPI contract; SDK/docs; Versioning and deprecation policy

**Inputs asked for:**

- `surface` — API/SDK surface and consumers?
- `versioning` — Versioning and support window?

**Flow:**

```
Design the contract -> Build and test -> Document and publish SDK -> Release and deprecate -> Operate
```

### Stage 1: Design the contract

**Goal:** complete design the contract and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `OpenAPI-first, resources, errors, pagination`

**Artifacts:** openapi.yaml, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Contract reviewed — evidence: link, file, output
- [ ] `c2` Error model defined — evidence: link, file, output
- [ ] `c3` Versioning chosen — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Build and test

**Goal:** complete build and test and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `server, SDK, contract tests`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Contract tests pass — evidence: link, file, output
- [ ] `c2` Backward compatibility checked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Document and publish SDK

**Goal:** complete document and publish sdk and prove it.

**Modes:** `editorial-review`, `doc`, `publish`

**Engine calls:** `reference, guides, examples, changelog`

**Artifacts:** docs/, CHANGELOG.md

**Standards:** documentation, editorial

**Gate checklist:**

- [ ] `c1` Every endpoint documented — evidence: link, file, output
- [ ] `c2` Examples tested — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Release and deprecate

**Goal:** complete release and deprecate and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `versioned release, deprecation headers, migration guide`

**Artifacts:** release-plan.md, deprecation.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Migration guide — evidence: link, file, output
- [ ] `c2` Deprecation timeline — evidence: link, file, output
- [ ] `c3` Rollback — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `metrics`

**Engine calls:** `usage analytics, rate limits, support`

**Artifacts:** SLO.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Usage and error budgets — evidence: link, file, output
- [ ] `c2` Support path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** open-source-tool, security-hardening

## Frontend & Accessibility (`frontend-accessibility`)

**Why it exists:** Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.

**Outcomes:** Design tokens/components; Accessibility evidence; Performance budgets met

**Inputs asked for:**

- `product` — Pages/components and target browsers?
- `level` — WCAG level and performance budgets?

**Flow:**

```
Design system and flows -> Build -> Accessibility audit -> Performance -> Release
```

### Stage 1: Design system and flows

**Goal:** complete design system and flows and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `tokens, components, states, responsive rules`

**Artifacts:** design-system.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` States defined — evidence: link, file, output
- [ ] `c2` Responsive rules — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Build

**Goal:** complete build and prove it.

**Modes:** `implement`

**Engine calls:** `components, semantics, focus management`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Keyboard paths work — evidence: link, file, output
- [ ] `c2` Semantics correct — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Accessibility audit

**Goal:** complete accessibility audit and prove it.

**Modes:** `editorial-review`, `bug-test`

**Engine calls:** `WCAG 2.2 AA checks, screen reader, zoom`

**Artifacts:** a11y-report.md

**Standards:** editorial, engineering

**Gate checklist:**

- [ ] `c1` No critical violations — evidence: link, file, output
- [ ] `c2` Screen reader flows pass — evidence: link, file, output
- [ ] `c3` Focus and target size pass — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Performance

**Goal:** complete performance and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75`

**Artifacts:** perf-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Core Web Vitals budgets — evidence: link, file, output
- [ ] `c2` Bundle budget — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Release

**Goal:** complete release and prove it.

**Modes:** `deploy`, `publish`

**Engine calls:** `staged rollout, monitoring`

**Artifacts:** release-plan.md

**Standards:** release

**Gate checklist:**

- [ ] `c1` Smoke and rollback — evidence: link, file, output
- [ ] `c2` RUM enabled — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, production-feature

## Legacy Migration (`legacy-migration`)

**Why it exists:** Replace a legacy system with controlled cutover and rollback.

**Outcomes:** Inventory and risks; Dual-run evidence; Cutover and decommission

**Inputs asked for:**

- `legacy` — Legacy system, scope and consumers?
- `target` — Target architecture and cutover constraint?

**Flow:**

```
Inventory -> Migration plan -> Migrate slices -> Verify dual-run -> Cut over and decommission
```

### Stage 1: Inventory

**Goal:** complete inventory and prove it.

**Modes:** `analyze`, `assess-intake`

**Engine calls:** `data flows, integrations, owners, unknowns`

**Artifacts:** inventory.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Consumers mapped — evidence: link, file, output
- [ ] `c2` Unknowns owned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Migration plan

**Goal:** complete migration plan and prove it.

**Modes:** `plan`, `checklist`

**Engine calls:** `strangler slices, dual-run, rollback`

**Artifacts:** migration-plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Slice order — evidence: link, file, output
- [ ] `c2` Rollback path — evidence: link, file, output
- [ ] `c3` Success metrics — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Migrate slices

**Goal:** complete migrate slices and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `adapters, data migration, parity`

**Artifacts:** code, tests

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Slice parity tests — evidence: link, file, output
- [ ] `c2` No consumer breakage — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Verify dual-run

**Goal:** complete verify dual-run and prove it.

**Modes:** `bug-test`, `deploy`

**Engine calls:** `shadow traffic, reconciliation`

**Artifacts:** dual-run-report.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Reconciliation clean — evidence: link, file, output
- [ ] `c2` Latency acceptable — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Cut over and decommission

**Goal:** complete cut over and decommission and prove it.

**Modes:** `deploy`, `postmortem`

**Engine calls:** `cutover runbook, rollback, retire`

**Artifacts:** cutover.md

**Standards:** release, maintenance

**Gate checklist:**

- [ ] `c1` Cutover rehearsal — evidence: link, file, output
- [ ] `c2` Decommission approved — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** security-hardening, production-feature
