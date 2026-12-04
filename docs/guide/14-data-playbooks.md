# 14. Data playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Data / ML System (`data-ml-system`)

**Why it exists:** Move a model or analysis pipeline from experiment to monitored production.

**Outcomes:** Reproducible data and experiments; Evaluation suite and thresholds; Model card and monitoring

**Inputs asked for:**

- `task` — Prediction/analysis task and decision it supports?
- `data` — Data sources, labels, volume and permission?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Frame and baseline -> Data and splits -> Experiment -> Evaluate -> Deploy -> Monitor -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 7: Frame and baseline

**Goal:** complete frame and baseline and prove it.

**Modes:** `assess-define`, `specify`

**Engine calls:** `decision, metric, baseline`

**Artifacts:** problem.md, spec.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Metric and threshold fixed — evidence: link, file, output
- [ ] `c2` Baseline exists — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Data and splits

**Goal:** complete data and splits and prove it.

**Modes:** `plan`, `implement`

**Engine calls:** `provenance, schema, train/val/test`

**Artifacts:** data-card.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Leakage checked — evidence: link, file, output
- [ ] `c2` Splits reproducible — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Experiment

**Goal:** complete experiment and prove it.

**Modes:** `implement`

**Engine calls:** `tracked runs, evaluation routine`

**Artifacts:** experiments.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Every run tracked — evidence: link, file, output
- [ ] `c2` Eval routine fixed — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Evaluate

**Goal:** complete evaluate and prove it.

**Modes:** `checklist`, `analyze`, `bug-test`

**Engine calls:** `holdout, slices, bias, robustness`

**Artifacts:** evaluation.md

**Standards:** data, security

**Gate checklist:**

- [ ] `c1` Thresholds met on holdout — evidence: link, file, output
- [ ] `c2` Slice analysis done — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Deploy

**Goal:** complete deploy and prove it.

**Modes:** `deploy`, `security-review`

**Engine calls:** `serving, latency, rollback, model card`

**Artifacts:** model-card.md, release-plan.md

**Standards:** release, security

**Gate checklist:**

- [ ] `c1` Staging parity — evidence: link, file, output
- [ ] `c2` Rollback ready — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Monitor

**Goal:** complete monitor and prove it.

**Modes:** `operate`, `postmortem`

**Engine calls:** `drift, quality, alerts, retraining`

**Artifacts:** monitoring.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Drift alerts — evidence: link, file, output
- [ ] `c2` Retraining path — evidence: link, file, output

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

### Stage 18: Close out and hand over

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

**Next:** production-feature, launch-gtm

## AI / LLM Product (`ai-llm-product`)

**Why it exists:** Ship an AI feature or agent with evaluations, red teaming, safety and cost controls.

**Outcomes:** Evaluation suite; Risk assessment; Monitored deployment

**Inputs asked for:**

- `use_case` — User task and decision the AI supports?
- `model` — Model/provider, data sources and constraints?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Frame risk -> Specify and design -> Evaluate and red team -> Deploy with controls -> Monitor and improve -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 6: Frame risk

**Goal:** complete frame risk and prove it.

**Modes:** `assess-define`, `assess-research`

**Engine calls:** `NIST AI RMF map, misuse cases, alternatives`

**Artifacts:** ai-risk.md

**Standards:** research, security

**Gate checklist:**

- [ ] `c1` Intended use and limits — evidence: link, file, output
- [ ] `c2` Non-AI alternative considered — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Specify and design

**Goal:** complete specify and design and prove it.

**Modes:** `specify`, `plan`

**Engine calls:** `prompts, tools, retrieval, human oversight`

**Artifacts:** spec.md, plan.md

**Standards:** engineering

**Gate checklist:**

- [ ] `c1` Evaluation criteria defined — evidence: link, file, output
- [ ] `c2` Human override path — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Evaluate and red team

**Goal:** complete evaluate and red team and prove it.

**Modes:** `implement`, `bug-test`, `security-review`

**Engine calls:** `golden set, adversarial cases, OWASP LLM checks`

**Artifacts:** eval-report.md, red-team.md

**Standards:** data, security

**Gate checklist:**

- [ ] `c1` Quality thresholds met — evidence: link, file, output
- [ ] `c2` Injection and data-leak tests pass — evidence: link, file, output
- [ ] `c3` Safety failures triaged — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Deploy with controls

**Goal:** complete deploy with controls and prove it.

**Modes:** `deploy`, `operate`

**Engine calls:** `rate/cost limits, logging, fallbacks`

**Artifacts:** release-plan.md, SLO.md

**Standards:** release, operability

**Gate checklist:**

- [ ] `c1` Cost and latency budgets — evidence: link, file, output
- [ ] `c2` Fallback and rollback — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Monitor and improve

**Goal:** complete monitor and improve and prove it.

**Modes:** `operate`, `metrics`, `postmortem`

**Engine calls:** `drift, quality sampling, incident path`

**Artifacts:** monitoring.md

**Standards:** operability, maintenance

**Gate checklist:**

- [ ] `c1` Quality and drift alerts — evidence: link, file, output
- [ ] `c2` Review cadence — evidence: link, file, output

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

**Next:** data-ml-system, security-hardening, launch-gtm

## Analytics / Data Product (`data-product`)

**Why it exists:** Ship a dashboard or internal data product with trustworthy metric definitions.

**Outcomes:** Metric definitions; Validated pipeline; Adoption and QA

**Inputs asked for:**

- `decision` — Which decisions will this data product support?
- `sources` — Data sources, freshness and ownership?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Define metrics -> Build pipeline -> Validate -> Publish -> Adoption and review -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 6: Define metrics

**Goal:** complete define metrics and prove it.

**Modes:** `assess-define`, `specify`

**Engine calls:** `metric contracts, grain, ownership`

**Artifacts:** metrics-spec.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Definitions unambiguous — evidence: link, file, output
- [ ] `c2` Owners named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Build pipeline

**Goal:** complete build pipeline and prove it.

**Modes:** `implement`, `converge`

**Engine calls:** `ingestion, transforms, tests`

**Artifacts:** code, tests

**Standards:** engineering, data

**Gate checklist:**

- [ ] `c1` Freshness and schema tests — evidence: link, file, output
- [ ] `c2` Idempotent loads — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Validate

**Goal:** complete validate and prove it.

**Modes:** `bug-test`, `checklist`

**Engine calls:** `reconciliation, edge cases, row counts`

**Artifacts:** validation.md

**Standards:** data

**Gate checklist:**

- [ ] `c1` Reconciles to source — evidence: link, file, output
- [ ] `c2` Null/duplicate handling — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Publish

**Goal:** complete publish and prove it.

**Modes:** `doc`, `publish`

**Engine calls:** `dashboard, definitions, access`

**Artifacts:** dashboard.md

**Standards:** documentation

**Gate checklist:**

- [ ] `c1` Access and permissions — evidence: link, file, output
- [ ] `c2` Definitions visible — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Adoption and review

**Goal:** complete adoption and review and prove it.

**Modes:** `metrics`, `operate`

**Engine calls:** `usage, trust feedback, iteration`

**Artifacts:** adoption.md

**Standards:** operability

**Gate checklist:**

- [ ] `c1` Usage measured — evidence: link, file, output
- [ ] `c2` Feedback loop — evidence: link, file, output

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

**Next:** data-ml-system, automation-internal-tool
