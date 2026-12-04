# 11. Plan playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Long-Horizon Plan Execution (`plan-execution`)

**Why it exists:** Execute a phased plan (Route A / Pathway / Wealth) day by day with gates and reviews.

**Outcomes:** Imported plan state; Daily execution with evidence; Phase gates and reviews

**Inputs asked for:**

- `folder` — Plan folder path
- `vault` — Vault path (default career-research\career)

**Flow:**

```
Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Import plan -> Generate day packs -> Execute days -> Weekly review -> Monthly checkpoint -> Phase gate -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over -> Refresh and portfolio -> Close out and hand over
```

### Stage 1: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Import plan

**Goal:** complete import plan and prove it.

**Modes:** `plan-init`

**Engine calls:** `plan init <folder> --vault <path>`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Phases/weeks/tasks parsed — evidence: link, file, output
- [ ] `c2` Checkboxes and projects found — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Generate day packs

**Goal:** complete generate day packs and prove it.

**Modes:** `today`

**Engine calls:** `plan days --phase 1`

**Artifacts:** .sdd/days/, .sdd/context/current.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Day packs exist — evidence: link, file, output
- [ ] `c2` Context under 2 KB — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Execute days

**Goal:** complete execute days and prove it.

**Modes:** `today`, `close`

**Engine calls:** `plan today`; `tick with evidence`; `close`

**Artifacts:** .sdd/daily/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Every tick has evidence — evidence: link, file, output
- [ ] `c2` Daily log written — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Weekly review

**Goal:** complete weekly review and prove it.

**Modes:** `week`, `metrics`

**Engine calls:** `plan week`; `metrics set`

**Artifacts:** .sdd/weeks/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Metrics recorded — evidence: link, file, output
- [ ] `c2` Next week set — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Monthly checkpoint

**Goal:** complete monthly checkpoint and prove it.

**Modes:** `month`

**Engine calls:** `plan month`

**Artifacts:** .sdd/months/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Progress and decisions reviewed — evidence: link, file, output
- [ ] `c2` Constraints named — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Phase gate

**Goal:** complete phase gate and prove it.

**Modes:** `gate`

**Engine calls:** `plan gate <n> with evidence`

**Artifacts:** .sdd/gates/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Criteria evidenced — evidence: link, file, output
- [ ] `c2` Decision recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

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

### Stage 15: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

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

### Stage 17: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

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

### Stage 19: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 20: Close out and hand over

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

### Stage 21: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 22: Close out and hand over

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

### Stage 23: Refresh and portfolio

**Goal:** complete refresh and portfolio and prove it.

**Modes:** `plan-import`, `plan-status`, `portfolio`, `vault`

**Engine calls:** `plan import`; `plan status`; `portfolio list`; `vault export`

**Artifacts:** .sdd/plan.json, career/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Model refreshed — evidence: link, file, output
- [ ] `c2` Progress preserved — evidence: link, file, output
- [ ] `c3` Vault exported — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 24: Close out and hand over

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

**Next:** career-evidence-pack, plan-execution

## Personal Operations (`personal-operations`)

**Why it exists:** Run a personal operating system for health, finances admin and relationships without medical or financial advice.

**Outcomes:** Weekly review; Habit and admin systems; Escalation to professionals

**Inputs asked for:**

- `areas` — Areas: health, money admin, home, relationships, learning?
- `constraints` — Time, budget and non-negotiables?

**Flow:**

```
Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Set up the plan workspace -> Baseline -> Design routines -> Execute -> Review -> Escalate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
```

### Stage 1: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Set up the plan workspace

**Goal:** complete set up the plan workspace and prove it.

**Modes:** `plan-init`, `plan-status`, `portfolio`

**Engine calls:** `plan init <folder> --vault <path>`; `plan status`; `portfolio list`

**Artifacts:** .sdd/plan.json, .sdd/state.json

**Standards:** career

**Gate checklist:**

- [ ] `c1` Plan imported — evidence: link, file, output
- [ ] `c2` Cursor and projects recorded — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Baseline

**Goal:** complete baseline and prove it.

**Modes:** `assess-intake`, `metrics`

**Engine calls:** `current state, constraints, professional support`

**Artifacts:** baseline.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Baseline recorded — evidence: link, file, output
- [ ] `c2` Out-of-scope flagged — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Design routines

**Goal:** complete design routines and prove it.

**Modes:** `plan`

**Engine calls:** `weekly review, habits, admin cadence`

**Artifacts:** operating-system.md

**Standards:** career

**Gate checklist:**

- [ ] `c1` Routines sustainable — evidence: link, file, output
- [ ] `c2` Owners and times — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Execute

**Goal:** complete execute and prove it.

**Modes:** `today`, `close`

**Engine calls:** `daily/weekly actions with evidence`

**Artifacts:** .sdd/daily/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Actions recorded — evidence: link, file, output
- [ ] `c2` Evidence per action — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Review

**Goal:** complete review and prove it.

**Modes:** `week`, `month`, `metrics`

**Engine calls:** `trends, blockers, adjustments`

**Artifacts:** reviews/

**Standards:** career

**Gate checklist:**

- [ ] `c1` Trends reviewed — evidence: link, file, output
- [ ] `c2` Adjustments made — evidence: link, file, output

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Escalate

**Goal:** complete escalate and prove it.

**Modes:** `bug-assess`, `proposal`

**Engine calls:** `professional referrals for health/legal/financial issues`

**Artifacts:** escalation.md

**Standards:** consulting

**Gate checklist:**

- [ ] `c1` Professional path named — evidence: link, file, output
- [ ] `c2` No advice substituted — evidence: link, file, output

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

**Next:** plan-execution, career-evidence-pack
