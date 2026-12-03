# Playbook Catalog 2.0

27 stage-gated end-to-end workflows. Every stage gate requires evidence; every playbook
has setup and closeout. Select via `/sdd-engine` → **Start a playbook**.

## Composition

- **Product Zero-to-One** (`product-zero-to-one`) → launch-gtm, micro-saas, security-hardening
- **Production Feature** (`production-feature`) → incident-remediation, launch-gtm
- **Micro-SaaS Business** (`micro-saas`) → launch-gtm, data-ml-system
- **Open-Source Tool** (`open-source-tool`) → launch-gtm, security-hardening
- **Automation / Internal Tool** (`automation-internal-tool`) → data-ml-system, production-feature
- **Data / ML System** (`data-ml-system`) → production-feature, launch-gtm
- **Security Hardening** (`security-hardening`) → incident-remediation, production-feature
- **Incident / Bug Remediation** (`incident-remediation`) → security-hardening, operate
- **Research Brief** (`research-brief`) → longform-guide, consulting-engagement, launch-gtm
- **Long-form Guide / Course** (`longform-guide`) → launch-gtm, open-source-tool
- **Consulting Engagement** (`consulting-engagement`) → proposal-tender, case-study, launch-gtm
- **Proposal / Tender Response** (`proposal-tender`) → consulting-engagement, production-feature
- **Career Evidence Pack** (`career-evidence-pack`) → launch-gtm, consulting-engagement
- **Long-Horizon Plan Execution** (`plan-execution`) → career-evidence-pack, plan-execution
- **Launch / Go-to-Market** (`launch-gtm`) → micro-saas, career-evidence-pack
- **Venture Validation** (`venture-validation`) → product-zero-to-one, micro-saas, consulting-engagement
- **Mobile App Delivery** (`mobile-app`) → launch-gtm, production-feature
- **AI / LLM Product** (`ai-llm-product`) → data-ml-system, security-hardening, launch-gtm
- **API / SDK Platform** (`api-platform`) → open-source-tool, security-hardening
- **Frontend & Accessibility** (`frontend-accessibility`) → launch-gtm, production-feature
- **Analytics / Data Product** (`data-product`) → data-ml-system, automation-internal-tool
- **Legacy Migration** (`legacy-migration`) → security-hardening, production-feature
- **Compliance Readiness** (`compliance-readiness`) → security-hardening, consulting-engagement
- **E-commerce Store** (`commerce-store`) → launch-gtm, micro-saas
- **Content Engine** (`content-engine`) → launch-gtm, career-evidence-pack
- **Personal Operations** (`personal-operations`) → plan-execution, career-evidence-pack
- **Engine Operations** (`engine-operations`) → product-zero-to-one, production-feature

## Playbooks

### Product Zero-to-One (`product-zero-to-one`, v2.0.0)

**Domain:** software  
**Purpose:** Take a new product from validated problem to a released, operable v1.

**Outcomes:** Spec and plan committed; Working v1 with tests and CI; Release with rollback and runbook

**Parameters:** `product` — What is the product and who is it for?; `stack` — Language, framework, data store, hosting?; `constraints` — Budget, deadline, compliance or platform constraints?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Validate the problem | `assess-intake`, `assess-research`, `assess-decide` | .specify/assessments/<slug>/decision.md | Problem is evidenced, not assumed; At least two independent sources; Go/kill recorded |
| 3 | Set engineering constitution | `constitution` | .specify/memory/constitution.md | 4-6 specific principles; Governance stated |
| 4 | Specify v1 | `specify`, `clarify` | specs/001-*/spec.md; checklists/requirements.md | Acceptance criteria measurable; Edge cases defined; No unresolved ambiguity |
| 5 | Plan and shape tasks | `plan`, `checklist`, `tasks`, `analyze` | plan.md; data-model.md; contracts/; tasks.md | Architecture and stack approved; Constitution check passes; No orphan tasks |
| 6 | Build and converge | `implement`, `converge`, `bug` | code; tests; tasks.md convergence block | All tasks complete; Tests pass; Converged with no appended tasks |
| 7 | Harden for production | `security-review`, `deploy` | security-review.md; release-plan.md; runbook.md | No unresolved high findings; Rollback rehearsed; Secrets and deps reviewed |
| 8 | Release and operate | `deploy`, `operate`, `postmortem` | CHANGELOG.md; SLO.md; post-launch-review.md | Smoke tests pass; SLOs and alerts live; Rollback tested |
| 9 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Production Feature (`production-feature`, v2.0.0)

**Domain:** software  
**Purpose:** Ship one significant feature into an existing production codebase safely.

**Outcomes:** Spec-anchored implementation; Tests and CI green; Release and rollback evidence

**Parameters:** `feature` — What feature and which repo?; `risk` — What can break: money, data, auth, availability?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Baseline and risk | `status`, `analyze` | risk-note.md | Affected paths identified; Risk class recorded |
| 3 | Specify and clarify | `specify`, `clarify` | specs/00N-*/spec.md | Acceptance criteria; Edge cases; Non-goals |
| 4 | Plan, checklist, tasks | `plan`, `checklist`, `tasks`, `analyze` | plan.md; tasks.md; checklists/ | Constitution check; Traceability complete |
| 5 | Implement | `implement` | code; tests | Tests added for new logic; No unrelated changes |
| 6 | Verify | `bug-test`, `converge`, `security-review` | test evidence; converge result | Reproduction passes; No critical findings |
| 7 | Release | `deploy`, `operate` | release notes; rollback plan | CI green; Smoke passes; Rollback ready |
| 8 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 9 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Micro-SaaS Business (`micro-saas`, v2.0.0)

**Domain:** business  
**Purpose:** Build and launch a small paid product with pricing, distribution and operations.

**Outcomes:** Validated offer and pricing; Working product; Payment path and launch assets

**Parameters:** `idea` — What is the product and who pays?; `price` — Target price and billing model?; `market` — Primary market and acquisition channel?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Validate demand | `assess` | decision.md | Paid signal or strong proxy; Competitor gap named |
| 3 | Define offer and pricing | `assess-shape`, `assess-decide` | offer.md; pricing.md | Unit economics positive; Offer testable in one sentence |
| 4 | Build the product | `constitution`, `specify`, `plan`, `tasks`, `implement`, `converge` | specs/001-*; code; tests | MVP acceptance met; Billing tested |
| 5 | Launch | `publish`, `deploy` | launch-pack.md | Payment works end to end; Support channel live |
| 6 | Operate | `operate`, `metrics` | runbook.md; metrics ledger | Incident path defined; Metrics reviewed weekly |
| 7 | Post-launch review | `postmortem`, `assess-decide` | review.md | Churn and conversion analyzed; Next bet chosen |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Open-Source Tool (`open-source-tool`, v2.0.0)

**Domain:** software  
**Purpose:** Ship a CLI, library or dev tool with docs, releases and community surface.

**Outcomes:** Stable public API; Docs and examples; Versioned release and issue templates

**Parameters:** `tool` — What tool and who is the user?; `license` — License and governance model?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Specify the interface | `specify`, `plan` | spec.md; plan.md | Public surface named; Compatibility policy |
| 3 | Build and test | `implement`, `converge` | code; tests | Tests cover failure paths; Cross-platform check |
| 4 | Document | `editorial-review`, `doc` | README.md; docs/ | Stranger can install and run; Examples tested |
| 5 | Release | `deploy`, `publish` | CHANGELOG.md; release notes | Tag and artifacts verified; Install path tested |
| 6 | Community surface | `publish`, `case-study` | CONTRIBUTING.md; SECURITY.md | Contribution path documented; Triage policy |
| 7 | Maintain | `operate`, `postmortem` | MAINTENANCE.md | Owner named; Upgrade policy written |
| 8 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 9 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Automation / Internal Tool (`automation-internal-tool`, v2.0.0)

**Domain:** automation  
**Purpose:** Replace a manual process with a reliable, documented automation.

**Outcomes:** Automated flow; Failure handling; Handover and maintenance notes

**Parameters:** `process` — Which manual process, how often, how long?; `inputs` — Inputs, outputs, systems and owners?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Measure the process | `status`, `assess-intake` | baseline.md | Baseline measured; Success metric agreed |
| 3 | Specify | `specify`, `plan` | spec.md; plan.md | Idempotency defined; Failure handling specified |
| 4 | Build | `implement` | code; logs | Dry run works; Logs structured |
| 5 | Verify | `bug-test`, `converge` | test evidence | Real cases pass; Edge cases handled |
| 6 | Handover | `editorial-review`, `doc` | runbook.md | Owner can run it without you; Restore/rollback steps |
| 7 | Maintain | `operate`, `postmortem` | maintenance.md | Review cadence; Deprecation path |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Data / ML System (`data-ml-system`, v2.0.0)

**Domain:** data  
**Purpose:** Move a model or analysis pipeline from experiment to monitored production.

**Outcomes:** Reproducible data and experiments; Evaluation suite and thresholds; Model card and monitoring

**Parameters:** `task` — Prediction/analysis task and decision it supports?; `data` — Data sources, labels, volume and permission?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Frame and baseline | `assess-define`, `specify` | problem.md; spec.md | Metric and threshold fixed; Baseline exists |
| 3 | Data and splits | `plan`, `implement` | data-card.md | Leakage checked; Splits reproducible |
| 4 | Experiment | `implement` | experiments.md | Every run tracked; Eval routine fixed |
| 5 | Evaluate | `checklist`, `analyze`, `bug-test` | evaluation.md | Thresholds met on holdout; Slice analysis done |
| 6 | Deploy | `deploy`, `security-review` | model-card.md; release-plan.md | Staging parity; Rollback ready |
| 7 | Monitor | `operate`, `postmortem` | monitoring.md | Drift alerts; Retraining path |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Security Hardening (`security-hardening`, v2.0.0)

**Domain:** security  
**Purpose:** Review and harden an existing system against recognized baselines.

**Outcomes:** Threat model; ASVS/supply-chain findings; Remediation and verification

**Parameters:** `system` — Which system and what data does it handle?; `level` — ASVS level and threat sensitivity?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Threat model | `security-review` | threat-model.md | Assets and actors listed; Top risks ranked |
| 3 | Assess | `security-review` | security-review.md | Baseline controls checked; Findings severity-rated |
| 4 | Remediate | `implement`, `bug` | code; tests | Critical/high fixed or accepted; Tests added |
| 5 | Verify | `bug-test`, `security-review` | verification.md | Findings retested; No regressions |
| 6 | Operate | `operate`, `doc` | runbook.md | Incident path tested; Rotation policy |
| 7 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Incident / Bug Remediation (`incident-remediation`, v2.0.0)

**Domain:** security  
**Purpose:** Resolve a production incident or serious bug with evidence and a postmortem.

**Outcomes:** Scoped fix; Verified symptom; Regression test and postmortem

**Parameters:** `report` — Paste the incident/bug report and impact; `slug` — Short kebab-case slug

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Assess | `bug-assess` | .specify/bugs/<slug>/assessment.md | Reproduction recorded; Severity assigned |
| 3 | Contain | `deploy` | containment.md | Impact stopped or bounded; Decision recorded |
| 4 | Fix | `bug-fix` | fix.md; code | Scope matches assessment; Regression test added |
| 5 | Verify | `bug-test` | test.md | Reproduction passes; No new failures |
| 6 | Postmortem | `postmortem` | postmortem.md | Contributing causes named; Actions owned and dated |
| 7 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Research Brief (`research-brief`, v2.0.0)

**Domain:** research  
**Purpose:** Produce a defensible, cited evidence brief for a decision.

**Outcomes:** Protocol and search log; Screened evidence; Synthesis with confidence

**Parameters:** `question` — Exact decision question and audience?; `depth` — Quick scan, standard brief, or deep review?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Question and protocol | `assess-define` | protocol.md | Question testable; Inclusion criteria fixed |
| 3 | Search | `research` | search-log.md | Search reproducible; At least two source types |
| 4 | Screen and appraise | `assess-research` | evidence-table.md | Exclusion reasons recorded; Quality appraised |
| 5 | Synthesize | `assess-shape`, `assess-decide` | brief.md | Claims cited; Conflicts and gaps stated |
| 6 | Editorial review | `editorial-review` | review.md | Two-source rule met; Independent review pass |
| 7 | Publish | `publish`, `doc` | final.md; final.pdf | Version and date recorded; Sources archived |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Long-form Guide / Course (`longform-guide`, v2.0.0)

**Domain:** writing  
**Purpose:** Produce a substantial teaching document or course with editorial and accessibility gates.

**Outcomes:** Audience and outline; Draft with examples; Edited, accessible final

**Parameters:** `topic` — Topic, audience, outcome and length?; `format` — Markdown, PDF, course modules, or all?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Frame | `assess-define` | brief.md | Outcome testable; Non-goals stated |
| 3 | Outline | `plan` | outline.md | One idea per section; Exercises mapped |
| 4 | Draft | `implement` | draft.md | Every claim sourced or labelled; Examples run |
| 5 | Edit | `editorial-review` | review.md | Plain language pass; Two-source rule; Accessibility checked |
| 6 | Design | `doc` | final.md; final.pdf | Renders correctly; Alt text present |
| 7 | Publish | `publish`, `case-study` | published.md | Version and changelog; Distribution links verified |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Consulting Engagement (`consulting-engagement`, v2.0.0)

**Domain:** business  
**Purpose:** Run a paid engagement from discovery to handover without scope or payment surprises.

**Outcomes:** Signed scope with exclusions; Delivery artifacts; Handover and closure

**Parameters:** `client` — Client, sponsor and decision-maker?; `problem` — Problem, outcome and constraints?; `fee` — Fee model, payment terms and start date?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Discovery | `assess-intake`, `assess-research` | discovery.md | Problem and success metric agreed; Decision-maker named |
| 3 | Proposal | `proposal` | proposal.md | Acceptance criteria per deliverable; Exclusions explicit |
| 4 | Contract | `proposal` | sow.md | Signed before work; Change and termination process |
| 5 | Mobilize | `doc` | charter.md; raid.md | Roles and cadence agreed; Access and data rules |
| 6 | Deliver | `implement`, `checklist` | deliverables/; status-reports/ | Acceptance per deliverable; Risks current |
| 7 | Handover | `editorial-review`, `doc` | handover.md | Client can operate it; Open items owned |
| 8 | Close | `postmortem`, `case-study` | closure.md; case-study.md | Final payment; Lessons recorded |
| 9 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Proposal / Tender Response (`proposal-tender`, v2.0.0)

**Domain:** business  
**Purpose:** Respond to an RFP or write a high-win proposal with pricing and risk.

**Outcomes:** Requirement matrix; Solution and price; Submission-ready proposal

**Parameters:** `buyer` — Who is the buyer and what is the deadline?; `requirements` — Where are the requirements/scope?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Parse requirements | `assess-intake` | matrix.md | Every requirement mapped; Scoring criteria known |
| 3 | Shape solution | `assess-shape` | solution.md | Approach answers criteria; Assumptions listed |
| 4 | Price | `proposal` | pricing.md | Margin acceptable; Options priced |
| 5 | Risk and compliance | `security-review`, `checklist` | risk.md | Knock-out risks addressed; Compliance evidence |
| 6 | Submit | `editorial-review`, `doc` | proposal.pdf | Requirement coverage complete; Editorial pass |
| 7 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Career Evidence Pack (`career-evidence-pack`, v2.0.0)

**Domain:** career  
**Purpose:** Turn shipped work into a portfolio, case studies, CV and interview evidence.

**Outcomes:** 3-5 strong project stories; Portfolio and CV; Application and interview kit

**Parameters:** `target` — Target roles, market and salary band?; `assets` — What shipped work exists to draw from?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Inventory evidence | `assess-intake` | inventory.md | Every claim has proof; Gaps named |
| 3 | Write case studies | `case-study` | case-studies/ | Four signals present; Measured outcome |
| 4 | Portfolio | `publish`, `doc` | portfolio.md | Loads on mobile; Links live |
| 5 | CV and profiles | `doc` | cv.md | Tailored to target; Consistent dates |
| 6 | Applications | `research`, `doc` | pipeline.md | Volume and quality targets; Conversion tracked |
| 7 | Interview | `case-study` | interview-prep.md | Stories rehearsed; Evidence at hand |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Long-Horizon Plan Execution (`plan-execution`, v2.0.0)

**Domain:** plan  
**Purpose:** Execute a phased plan (Route A / Pathway / Wealth) day by day with gates and reviews.

**Outcomes:** Imported plan state; Daily execution with evidence; Phase gates and reviews

**Parameters:** `folder` — Plan folder path; `vault` — Vault path (default career-research\career)

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 2 | Import plan | `plan-init` | .sdd/plan.json; .sdd/state.json | Phases/weeks/tasks parsed; Checkboxes and projects found |
| 3 | Generate day packs | `today` | .sdd/days/; .sdd/context/current.md | Day packs exist; Context under 2 KB |
| 4 | Execute days | `today`, `close` | .sdd/daily/ | Every tick has evidence; Daily log written |
| 5 | Weekly review | `week`, `metrics` | .sdd/weeks/ | Metrics recorded; Next week set |
| 6 | Monthly checkpoint | `month` | .sdd/months/ | Progress and decisions reviewed; Constraints named |
| 7 | Phase gate | `gate` | .sdd/gates/ | Criteria evidenced; Decision recorded |
| 8 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 9 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Launch / Go-to-Market (`launch-gtm`, v2.0.0)

**Domain:** business  
**Purpose:** Launch a product, service or profile with assets, channels and measurement.

**Outcomes:** Positioning and assets; Channel plan; Launch and post-launch review

**Parameters:** `thing` — What is launching and for whom?; `channel` — Primary channels and budget?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Position | `assess-define`, `assess-shape` | positioning.md | One-sentence promise; Proof assets named |
| 3 | Assets | `publish`, `doc` | launch-pack.md | Claims evidence-backed; Links tested |
| 4 | Channels | `plan` | channel-plan.md | Channel-specific asset per channel; Effort budget |
| 5 | Launch | `publish` | launch-log.md | All links verified; Support path live |
| 6 | Measure | `metrics`, `operate` | metrics.md | Baseline and target; Instrumentation working |
| 7 | Post-launch review | `postmortem`, `assess-decide` | review.md | Decision on next bet; Lessons recorded |
| 8 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Venture Validation (`venture-validation`, v2.0.0)

**Domain:** business  
**Purpose:** Decide whether an idea deserves build investment, with evidence and a kill option.

**Outcomes:** Market evidence; Unit economics; Go / pivot / kill decision

**Parameters:** `idea` — The idea, customer and why now?; `budget` — Time and money you would risk?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Intake | `assess-intake` | intake.md | Claim falsifiable; Audience named |
| 3 | Market evidence | `assess-research`, `research` | research.md | Two independent sources per claim; Against-case included |
| 4 | Unit economics | `assess-shape` | economics.md | Assumptions explicit; Sensitivity checked |
| 5 | Decision | `assess-decide` | decision.md | Go/kill with reasons; Kill criteria pre-written |
| 6 | Handoff | `plan` | handoff.md | Chosen playbook; First gate criteria |
| 7 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Mobile App Delivery (`mobile-app`, v2.0.0)

**Domain:** software  
**Purpose:** Ship a mobile app through store review with privacy, accessibility and release discipline.

**Outcomes:** Store-compliant build; Device and accessibility evidence; Staged rollout

**Parameters:** `app` — App, audience, platforms and monetisation?; `stores` — Target stores and markets?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Specify | `specify`, `plan` | spec.md; plan.md | Platform scope fixed; Permissions justified |
| 2 | Build | `implement`, `converge` | code; tests | Core journeys work offline; Tests pass |
| 3 | Device and accessibility QA | `bug-test`, `editorial-review` | device-matrix.md; a11y-report.md | Oldest and newest OS tested; Screen reader journeys pass; Touch targets and contrast pass |
| 4 | Privacy and store compliance | `security-review` | privacy-review.md | Declarations match collection; Deletion path exists |
| 5 | Release | `deploy`, `publish` | release-plan.md | Signed and versioned; Staged rollout set; Crash reporting symbols uploaded |
| 6 | Operate | `operate`, `metrics` | SLO.md | Crash/ANR thresholds; Update cadence owned |

### AI / LLM Product (`ai-llm-product`, v2.0.0)

**Domain:** data  
**Purpose:** Ship an AI feature or agent with evaluations, red teaming, safety and cost controls.

**Outcomes:** Evaluation suite; Risk assessment; Monitored deployment

**Parameters:** `use_case` — User task and decision the AI supports?; `model` — Model/provider, data sources and constraints?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Frame risk | `assess-define`, `assess-research` | ai-risk.md | Intended use and limits; Non-AI alternative considered |
| 2 | Specify and design | `specify`, `plan` | spec.md; plan.md | Evaluation criteria defined; Human override path |
| 3 | Evaluate and red team | `implement`, `bug-test`, `security-review` | eval-report.md; red-team.md | Quality thresholds met; Injection and data-leak tests pass; Safety failures triaged |
| 4 | Deploy with controls | `deploy`, `operate` | release-plan.md; SLO.md | Cost and latency budgets; Fallback and rollback |
| 5 | Monitor and improve | `operate`, `metrics`, `postmortem` | monitoring.md | Quality and drift alerts; Review cadence |

### API / SDK Platform (`api-platform`, v2.0.0)

**Domain:** software  
**Purpose:** Design, document and release a public API or SDK with versioning and deprecation.

**Outcomes:** OpenAPI contract; SDK/docs; Versioning and deprecation policy

**Parameters:** `surface` — API/SDK surface and consumers?; `versioning` — Versioning and support window?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Design the contract | `specify`, `plan` | openapi.yaml; plan.md | Contract reviewed; Error model defined; Versioning chosen |
| 2 | Build and test | `implement`, `converge` | code; tests | Contract tests pass; Backward compatibility checked |
| 3 | Document and publish SDK | `editorial-review`, `doc`, `publish` | docs/; CHANGELOG.md | Every endpoint documented; Examples tested |
| 4 | Release and deprecate | `deploy`, `publish` | release-plan.md; deprecation.md | Migration guide; Deprecation timeline; Rollback |
| 5 | Operate | `operate`, `metrics` | SLO.md | Usage and error budgets; Support path |

### Frontend & Accessibility (`frontend-accessibility`, v2.0.0)

**Domain:** software  
**Purpose:** Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.

**Outcomes:** Design tokens/components; Accessibility evidence; Performance budgets met

**Parameters:** `product` — Pages/components and target browsers?; `level` — WCAG level and performance budgets?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Design system and flows | `specify`, `plan` | design-system.md; plan.md | States defined; Responsive rules |
| 2 | Build | `implement` | code; tests | Keyboard paths work; Semantics correct |
| 3 | Accessibility audit | `editorial-review`, `bug-test` | a11y-report.md | No critical violations; Screen reader flows pass; Focus and target size pass |
| 4 | Performance | `deploy`, `operate` | perf-report.md | Core Web Vitals budgets; Bundle budget |
| 5 | Release | `deploy`, `publish` | release-plan.md | Smoke and rollback; RUM enabled |

### Analytics / Data Product (`data-product`, v2.0.0)

**Domain:** data  
**Purpose:** Ship a dashboard or internal data product with trustworthy metric definitions.

**Outcomes:** Metric definitions; Validated pipeline; Adoption and QA

**Parameters:** `decision` — Which decisions will this data product support?; `sources` — Data sources, freshness and ownership?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Define metrics | `assess-define`, `specify` | metrics-spec.md | Definitions unambiguous; Owners named |
| 2 | Build pipeline | `implement`, `converge` | code; tests | Freshness and schema tests; Idempotent loads |
| 3 | Validate | `bug-test`, `checklist` | validation.md | Reconciles to source; Null/duplicate handling |
| 4 | Publish | `doc`, `publish` | dashboard.md | Access and permissions; Definitions visible |
| 5 | Adoption and review | `metrics`, `operate` | adoption.md | Usage measured; Feedback loop |

### Legacy Migration (`legacy-migration`, v2.0.0)

**Domain:** software  
**Purpose:** Replace a legacy system with controlled cutover and rollback.

**Outcomes:** Inventory and risks; Dual-run evidence; Cutover and decommission

**Parameters:** `legacy` — Legacy system, scope and consumers?; `target` — Target architecture and cutover constraint?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Inventory | `analyze`, `assess-intake` | inventory.md | Consumers mapped; Unknowns owned |
| 2 | Migration plan | `plan`, `checklist` | migration-plan.md | Slice order; Rollback path; Success metrics |
| 3 | Migrate slices | `implement`, `converge` | code; tests | Slice parity tests; No consumer breakage |
| 4 | Verify dual-run | `bug-test`, `deploy` | dual-run-report.md | Reconciliation clean; Latency acceptable |
| 5 | Cut over and decommission | `deploy`, `postmortem` | cutover.md | Cutover rehearsal; Decommission approved |

### Compliance Readiness (`compliance-readiness`, v2.0.0)

**Domain:** security  
**Purpose:** Prepare auditable evidence for SOC 2, ISO 27001 or GDPR without pretending to certify.

**Outcomes:** Scope and control map; Evidence register; Gap remediation plan

**Parameters:** `framework` — Framework (SOC 2, ISO 27001, GDPR) and scope?; `deadline` — Audit or customer deadline?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Scope and criteria | `security-review`, `checklist` | scope.md | Boundary written; Criteria justified |
| 2 | Control map | `security-review` | control-map.md | Every criterion mapped; Owners named |
| 3 | Gap assessment | `checklist`, `analyze` | gap-plan.md | Gaps prioritized; Remediation dated |
| 4 | Evidence system | `operate`, `doc` | evidence-register.md | Evidence reproducible; Retention policy |
| 5 | Internal test | `bug-test`, `postmortem` | internal-audit.md | Sample passes; Findings closed or accepted |

### E-commerce Store (`commerce-store`, v2.0.0)

**Domain:** business  
**Purpose:** Launch a store with payments, tax, fulfilment and refunds that survive real volume.

**Outcomes:** Checkout and tax rules; Fulfilment and refunds; PCI-scoped payments

**Parameters:** `products` — Products, markets, currencies and volumes?; `payments` — Payment provider and fulfilment model?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Model the store | `specify`, `assess-shape` | store-spec.md | Tax and shipping rules; Refund policy |
| 2 | Build | `implement`, `converge` | code; tests | Checkout paths; Error and retry |
| 3 | Payments and PCI | `security-review`, `checklist` | pci-scope.md | No card data touches servers; Refund path tested |
| 4 | Fulfilment | `operate`, `doc` | fulfilment.md | Exception queue; Customer notifications |
| 5 | Launch | `deploy`, `publish`, `metrics` | launch-plan.md | Test order end to end; Monitoring and rollback |

### Content Engine (`content-engine`, v2.0.0)

**Domain:** writing  
**Purpose:** Run a repeatable newsletter, podcast, video or social content pipeline.

**Outcomes:** Editorial calendar; Production pipeline; Distribution and measurement

**Parameters:** `channel` — Channel(s), audience and cadence?; `goal` — Goal: audience, leads, revenue, authority?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Strategy | `assess-define`, `assess-research` | content-strategy.md | Audience and goal; Cadence realistic |
| 2 | Calendar | `plan` | calendar.md | Pipeline coverage; Repurposing plan |
| 3 | Produce | `implement`, `editorial-review` | drafts/; review.md | Two-source rule; Edited and accessible |
| 4 | Distribute | `publish` | distribution.md | Links and metadata verified; Tracking |
| 5 | Measure and iterate | `metrics`, `postmortem` | report.md | Metrics reviewed; Next cycle decisions |

### Personal Operations (`personal-operations`, v2.0.0)

**Domain:** plan  
**Purpose:** Run a personal operating system for health, finances admin and relationships without medical or financial advice.

**Outcomes:** Weekly review; Habit and admin systems; Escalation to professionals

**Parameters:** `areas` — Areas: health, money admin, home, relationships, learning?; `constraints` — Time, budget and non-negotiables?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Baseline | `assess-intake`, `metrics` | baseline.md | Baseline recorded; Out-of-scope flagged |
| 2 | Design routines | `plan` | operating-system.md | Routines sustainable; Owners and times |
| 3 | Execute | `today`, `close` | .sdd/daily/ | Actions recorded; Evidence per action |
| 4 | Review | `week`, `month`, `metrics` | reviews/ | Trends reviewed; Adjustments made |
| 5 | Escalate | `bug-assess`, `proposal` | escalation.md | Professional path named; No advice substituted |

### Engine Operations (`engine-operations`, v2.0.0)

**Domain:** automation  
**Purpose:** Set up, customize, extend and retire the SDD engine itself; the meta playbook for full feature reachability.

**Outcomes:** Configured project; Installed components; Audited state and clean exit

**Parameters:** `target` — Project path and intent (setup, customize, retire)?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Provision | `init`, `feature`, `integration`, `doctor` | .specify/state.json; .specify/integration.json | Init clean; Integration recorded; Doctor passes |
| 2 | Compose | `extension`, `preset`, `bundle`, `template`, `artifact` | .specify/extensions.yml; manifests/; artifact list | Components reviewed; Composition resolves; No unread hooks |
| 3 | Automate | `workflow`, `overlay`, `step`, `function`, `hooks` | .specify/workflows/; .specify/steps/; .specify/functions/ | Shell steps approved; Custom code trusted explicitly; Hooks surfaced |
| 4 | Sources and auth | `catalog`, `auth` | .specify/state.json catalogs | Only trusted catalogs; Credentials host-scoped |
| 5 | Author playbooks | `playbook-start`, `playbook-resume`, `playbook-compose` | .specify/playbooks/ | Stages and gates valid; No duplicate ids |
| 6 | Retire | `upgrade`, `uninstall`, `postmortem`, `vault` | upgrade-report.md; vault/ | Modified files preserved; Specs retained or archived; Exit recorded |

