# 15. Security playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Security Hardening (`security-hardening`)

**Why it exists:** Review and harden an existing system against recognized baselines.

**Outcomes:** Threat model; ASVS/supply-chain findings; Remediation and verification

**Inputs asked for:**

- `system` — Which system and what data does it handle?
- `level` — ASVS level and threat sensitivity?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Threat model -> Assess -> Remediate -> Verify -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Threat model

**Goal:** complete threat model and prove it.

**Modes:** `security-review`

**Engine calls:** `assets, actors, trust boundaries, abuse cases`

**Artifacts:** threat-model.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Assets and actors listed — evidence: link, file, output
- [ ] `c2` Top risks ranked — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Assess

**Goal:** complete assess and prove it.

**Modes:** `security-review`

**Engine calls:** `ASVS, secrets, deps, SBOM, scorecard`

**Artifacts:** security-review.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Baseline controls checked — evidence: link, file, output
- [ ] `c2` Findings severity-rated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Remediate

**Goal:** complete remediate and prove it.

**Modes:** `implement`, `bug`

**Engine calls:** `fixes with tests`

**Artifacts:** code, tests

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Critical/high fixed or accepted — evidence: link, file, output
- [ ] `c2` Tests added — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`, `security-review`

**Engine calls:** `retest, regression`

**Artifacts:** verification.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Findings retested — evidence: link, file, output
- [ ] `c2` No regressions — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Operate

**Goal:** complete operate and prove it.

**Modes:** `operate`, `doc`

**Engine calls:** `monitoring, rotation, incident runbook`

**Artifacts:** runbook.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Incident path tested — evidence: link, file, output
- [ ] `c2` Rotation policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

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

### Stage 13: Close out and hand over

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

### Stage 14: Close out and hand over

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

### Stage 15: Close out and hand over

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

### Stage 16: Close out and hand over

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

### Stage 17: Close out and hand over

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

**Next:** incident-remediation, production-feature

## Incident / Bug Remediation (`incident-remediation`)

**Why it exists:** Resolve a production incident or serious bug with evidence and a postmortem.

**Outcomes:** Scoped fix; Verified symptom; Regression test and postmortem

**Inputs asked for:**

- `report` — Paste the incident/bug report and impact
- `slug` — Short kebab-case slug

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Assess -> Contain -> Fix -> Verify -> Postmortem -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Assess

**Goal:** complete assess and prove it.

**Modes:** `bug-assess`

**Engine calls:** `cause hypothesis, blast radius, repro`

**Artifacts:** .specify/bugs/<slug>/assessment.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Reproduction recorded — evidence: link, file, output
- [ ] `c2` Severity assigned — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Contain

**Goal:** complete contain and prove it.

**Modes:** `deploy`

**Engine calls:** `feature flag, rollback or mitigation`

**Artifacts:** containment.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Impact stopped or bounded — evidence: link, file, output
- [ ] `c2` Decision recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Fix

**Goal:** complete fix and prove it.

**Modes:** `bug-fix`

**Engine calls:** `minimal change, regression test`

**Artifacts:** fix.md, code

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Scope matches assessment — evidence: link, file, output
- [ ] `c2` Regression test added — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Verify

**Goal:** complete verify and prove it.

**Modes:** `bug-test`

**Engine calls:** `reproduction + tests`

**Artifacts:** test.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Reproduction passes — evidence: link, file, output
- [ ] `c2` No new failures — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Postmortem

**Goal:** complete postmortem and prove it.

**Modes:** `postmortem`

**Engine calls:** `timeline, causes, actions`

**Artifacts:** postmortem.md

**Standards:** maintenance

**Gate checklist:**

- [ ] `c1` Contributing causes named — evidence: link, file, output
- [ ] `c2` Actions owned and dated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Close out and hand over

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

### Stage 13: Close out and hand over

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

### Stage 14: Close out and hand over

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

### Stage 15: Close out and hand over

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

### Stage 16: Close out and hand over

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

### Stage 17: Close out and hand over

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

**Next:** security-hardening, operate

## Compliance Readiness (`compliance-readiness`)

**Why it exists:** Prepare auditable evidence for SOC 2, ISO 27001 or GDPR without pretending to certify.

**Outcomes:** Scope and control map; Evidence register; Gap remediation plan

**Inputs asked for:**

- `framework` — Framework (SOC 2, ISO 27001, GDPR) and scope?
- `deadline` — Audit or customer deadline?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Scope and criteria -> Control map -> Gap assessment -> Evidence system -> Internal test -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the workspace

**Goal:** complete set up the workspace and prove it.

**Modes:** `status`, `assess-intake`, `doc`

**Engine calls:** `confirm environment and constraints`

**Artifacts:** workspace notes

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Inputs and constraints recorded — evidence: link, file, output
- [ ] `c2` Owner and deadline named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Scope and criteria

**Goal:** complete scope and criteria and prove it.

**Modes:** `security-review`, `checklist`

**Engine calls:** `boundary, systems, criteria selection`

**Artifacts:** scope.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Boundary written — evidence: link, file, output
- [ ] `c2` Criteria justified — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Control map

**Goal:** complete control map and prove it.

**Modes:** `security-review`

**Engine calls:** `map controls to criteria, owners, evidence`

**Artifacts:** control-map.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Every criterion mapped — evidence: link, file, output
- [ ] `c2` Owners named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Gap assessment

**Goal:** complete gap assessment and prove it.

**Modes:** `checklist`, `analyze`

**Engine calls:** `gaps, severity, remediation`

**Artifacts:** gap-plan.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Gaps prioritized — evidence: link, file, output
- [ ] `c2` Remediation dated — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Evidence system

**Goal:** complete evidence system and prove it.

**Modes:** `operate`, `doc`

**Engine calls:** `automated evidence, retention, sampling`

**Artifacts:** evidence-register.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Evidence reproducible — evidence: link, file, output
- [ ] `c2` Retention policy — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Internal test

**Goal:** complete internal test and prove it.

**Modes:** `bug-test`, `postmortem`

**Engine calls:** `dry-run sampling, findings`

**Artifacts:** internal-audit.md

**Standards:** security

**Gate checklist:**

- [ ] `c1` Sample passes — evidence: link, file, output
- [ ] `c2` Findings closed or accepted — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Close out and hand over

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

### Stage 12: Close out and hand over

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

### Stage 13: Close out and hand over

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

### Stage 14: Close out and hand over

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

### Stage 15: Close out and hand over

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

**Next:** security-hardening, consulting-engagement
