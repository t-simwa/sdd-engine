# Playbook Catalog 2.0

27 stage-gated end-to-end workflows. Every stage gate requires evidence; every playbook
has setup and closeout. Select via `/sdd-engine` → **Start a playbook**.

## Composition

- **Product Zero-to-One** (`product-zero-to-one`) → launch-gtm, micro-saas, security-hardening, plan-execution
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

### Product Zero-to-One (`product-zero-to-one`, v2.5.0)

**Domain:** software  
**Purpose:** Take a new product from validated problem to a released, measured and operable v1 using a 14-stage industry-standard lifecycle.

**Outcomes:** Validated problem, market and business case; Executable product specification, experience and architecture; Secure, tested and operable v1; Evidence-based launch and post-launch learning

**Parameters:** `product` — What is the product and who is it for?; `stack` — Language, framework, data store, hosting?; `constraints` — Budget, deadline, compliance or platform constraints?; `stage` — Resume from which stage?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Discovery and problem framing | `assess-intake`, `assess-define`, `research` | .specify/playbooks/product-zero-to-one/discovery/decision.md; .specify/playbooks/product-zero-to-one/discovery/brief.md | Outcome and target customer are explicit; Problem story is evidenced, not solution-led; Riskiest desirability, viability, feasibility, usability and ethical assumptions are recorded; Go/continue/kill decision and owner are recorded |
| 2 | Market and user research | `assess-research`, `research`, `analyze` | .specify/playbooks/product-zero-to-one/research/research-plan.md; .specify/playbooks/product-zero-to-one/research/evidence.md | Research questions, sample and method are documented a priori; Evidence includes at least two independent sources per critical claim; Market sizing assumptions are explicit and reproducible; Synthesis separates facts, interpretations and open questions |
| 3 | Business case and product strategy | `assess-shape`, `assess-decide`, `proposal`, `research` | .specify/playbooks/product-zero-to-one/business-case/business-case.md; .specify/playbooks/product-zero-to-one/business-case/model.json | Value proposition and positioning are evidence-based; Revenue, cost and unit economics have explicit assumptions; Alternatives and opportunity cost are compared; Investment decision, owner and guardrails are recorded |
| 4 | Vision, principles and engineering constitution | `constitution`, `assess-define` | .specify/memory/constitution.md; .specify/playbooks/product-zero-to-one/constitution/quality-attributes.md | Vision and target outcome are explicit; Four to six principles are specific and testable; Quality attributes and targets are measurable; Governance, decision rights and exceptions are stated |
| 5 | Requirements and product specification | `specify`, `clarify`, `checklist` | specs/001-*/spec.md; specs/001-*/checklists/requirements.md; .specify/playbooks/product-zero-to-one/requirements/traceability.md | Goals, personas, journeys and scope agree; Acceptance criteria are measurable and testable; Edge cases, errors and non-goals are defined; Requirements trace to evidence, design and tests |
| 6 | Experience and service design | `specify`, `plan`, `checklist` | design/journey-map.md; design/wireframes/; design/usability-report.md; design/content-style.md | Critical journey and information architecture are prototyped; Usability testing covers representative users and tasks; Accessibility requirements are designed and tested; Empty, loading, error and recovery states are specified |
| 7 | Architecture and technical design | `plan`, `analyze`, `research` | plan.md; data-model.md; contracts/; docs/adr/; .specify/playbooks/product-zero-to-one/architecture/design-review.md | Context, containers, components and data flows are documented; Stack and build/buy choices have recorded rationale; Failure modes, capacity and cost are assessed; Security, privacy and operability requirements are designed in |
| 8 | Security, privacy and compliance | `security-review`, `assess-research`, `checklist` | .specify/playbooks/product-zero-to-one/security/threat-model.md; .specify/playbooks/product-zero-to-one/security/security-requirements.md; .specify/playbooks/product-zero-to-one/security/privacy.md | Data classification and lawful basis are documented; Threat model covers assets, actors, abuse cases and mitigations; Security requirements map to ASVS or equivalent; Supply chain, vulnerability and incident controls are owned |
| 9 | Delivery plan and estimation | `plan`, `assess-decide`, `proposal` | plan.md; .specify/playbooks/product-zero-to-one/delivery-plan/plan.md; .specify/playbooks/product-zero-to-one/delivery-plan/risk-register.md | Milestones deliver measurable outcomes, not activity; Estimates include ranges, assumptions and confidence; Dependencies, critical path and capacity are explicit; Release, rollback and contingency plans are approved |
| 10 | Backlog, tasks and acceptance | `tasks`, `checklist`, `plan` | tasks.md; .specify/playbooks/product-zero-to-one/backlog/board.md; .specify/playbooks/product-zero-to-one/backlog/dor-dod.md | Every story has a user outcome and acceptance criteria; Definition of ready and done are applied; Tasks have owners, estimates and dependencies; No orphan tasks or untraceable requirements |
| 11 | Build and continuous integration | `implement`, `converge`, `bug`, `analyze` | src/; tests/; ci/; .specify/playbooks/product-zero-to-one/build/build-log.md | Main branch is releasable and protected; Build, unit tests, lint and security checks are automated; Changes are reviewed and traceable to tasks; Build artifacts are reproducible and provenance is recorded |
| 12 | Quality assurance and evaluation | `converge`, `bug-test`, `checklist`, `metrics` | tests/; .specify/playbooks/product-zero-to-one/qa/test-plan.md; .specify/playbooks/product-zero-to-one/qa/test-report.md | Test strategy covers unit, integration, end-to-end and non-functional risks; Acceptance criteria and accessibility are verified; Defects are triaged with severity and owners; Exit criteria and residual risk are approved |
| 13 | Release and launch readiness | `deploy`, `publish`, `checklist`, `postmortem` | CHANGELOG.md; .specify/playbooks/product-zero-to-one/release/release-plan.md; .specify/playbooks/product-zero-to-one/release/runbook.md; .specify/playbooks/product-zero-to-one/release/go-no-go.md | Production readiness review is complete; Deployment, rollback and backup are rehearsed; Support, monitoring and on-call are ready; Launch messaging, pricing and legal approvals are complete |
| 14 | Operate, measure and learn | `operate`, `metrics`, `postmortem`, `close` | .specify/playbooks/product-zero-to-one/operate/slo.md; .specify/playbooks/product-zero-to-one/operate/post-launch-review.md; CHANGELOG.md | SLIs, SLOs, alerts and error budgets are live; Incident and postmortem process is operating; Outcomes are compared with the business case; Next investment decision and owner are recorded |

### Production Feature (`production-feature`, v2.0.0)

**Domain:** software  
**Purpose:** Ship one significant feature into an existing production codebase safely.

**Outcomes:** Spec-anchored implementation; Tests and CI green; Release and rollback evidence

**Parameters:** `feature` — What feature and which repo?; `risk` — What can break: money, data, auth, availability?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 9 | Baseline and risk | `status`, `analyze` | risk-note.md | Affected paths identified; Risk class recorded |
| 10 | Specify and clarify | `specify`, `clarify` | specs/00N-*/spec.md | Acceptance criteria; Edge cases; Non-goals |
| 11 | Plan, checklist, tasks | `plan`, `checklist`, `tasks`, `analyze` | plan.md; tasks.md; checklists/ | Constitution check; Traceability complete |
| 12 | Implement | `implement` | code; tests | Tests added for new logic; No unrelated changes |
| 13 | Verify | `bug-test`, `converge`, `security-review` | test evidence; converge result | Reproduction passes; No critical findings |
| 14 | Release | `deploy`, `operate` | release notes; rollback plan | CI green; Smoke passes; Rollback ready |
| 15 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 23 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 24 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 25 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 26 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 27 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 28 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 29 | Performance and capacity | `deploy`, `operate` | perf-budget.md; load-test-report.md | Budgets met under peak; Capacity headroom recorded |
| 30 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Micro-SaaS Business (`micro-saas`, v2.0.0)

**Domain:** business  
**Purpose:** Build and launch a small paid product with pricing, distribution and operations.

**Outcomes:** Validated offer and pricing; Working product; Payment path and launch assets

**Parameters:** `idea` — What is the product and who pays?; `price` — Target price and billing model?; `market` — Primary market and acquisition channel?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Validate demand | `assess` | decision.md | Paid signal or strong proxy; Competitor gap named |
| 10 | Define offer and pricing | `assess-shape`, `assess-decide` | offer.md; pricing.md | Unit economics positive; Offer testable in one sentence |
| 11 | Build the product | `constitution`, `specify`, `plan`, `tasks`, `implement`, `converge` | specs/001-*; code; tests | MVP acceptance met; Billing tested |
| 12 | Launch | `publish`, `deploy` | launch-pack.md | Payment works end to end; Support channel live |
| 13 | Operate | `operate`, `metrics` | runbook.md; metrics ledger | Incident path defined; Metrics reviewed weekly |
| 14 | Post-launch review | `postmortem`, `assess-decide` | review.md | Churn and conversion analyzed; Next bet chosen |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Open-Source Tool (`open-source-tool`, v2.0.0)

**Domain:** software  
**Purpose:** Ship a CLI, library or dev tool with docs, releases and community surface.

**Outcomes:** Stable public API; Docs and examples; Versioned release and issue templates

**Parameters:** `tool` — What tool and who is the user?; `license` — License and governance model?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 9 | Specify the interface | `specify`, `plan` | spec.md; plan.md | Public surface named; Compatibility policy |
| 10 | Build and test | `implement`, `converge` | code; tests | Tests cover failure paths; Cross-platform check |
| 11 | Document | `editorial-review`, `doc` | README.md; docs/ | Stranger can install and run; Examples tested |
| 12 | Release | `deploy`, `publish` | CHANGELOG.md; release notes | Tag and artifacts verified; Install path tested |
| 13 | Community surface | `publish`, `case-study` | CONTRIBUTING.md; SECURITY.md | Contribution path documented; Triage policy |
| 14 | Maintain | `operate`, `postmortem` | MAINTENANCE.md | Owner named; Upgrade policy written |
| 15 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 23 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 24 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 25 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 26 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 27 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 28 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 29 | Community and DevRel | `publish`, `case-study` | COMMUNITY.md | Contribution path tested; Response commitments stated |
| 30 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Automation / Internal Tool (`automation-internal-tool`, v2.0.0)

**Domain:** automation  
**Purpose:** Replace a manual process with a reliable, documented automation.

**Outcomes:** Automated flow; Failure handling; Handover and maintenance notes

**Parameters:** `process` — Which manual process, how often, how long?; `inputs` — Inputs, outputs, systems and owners?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Measure the process | `status`, `assess-intake` | baseline.md | Baseline measured; Success metric agreed |
| 10 | Specify | `specify`, `plan` | spec.md; plan.md | Idempotency defined; Failure handling specified |
| 11 | Build | `implement` | code; logs | Dry run works; Logs structured |
| 12 | Verify | `bug-test`, `converge` | test evidence | Real cases pass; Edge cases handled |
| 13 | Handover | `editorial-review`, `doc` | runbook.md | Owner can run it without you; Restore/rollback steps |
| 14 | Maintain | `operate`, `postmortem` | maintenance.md | Review cadence; Deprecation path |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Data / ML System (`data-ml-system`, v2.0.0)

**Domain:** data  
**Purpose:** Move a model or analysis pipeline from experiment to monitored production.

**Outcomes:** Reproducible data and experiments; Evaluation suite and thresholds; Model card and monitoring

**Parameters:** `task` — Prediction/analysis task and decision it supports?; `data` — Data sources, labels, volume and permission?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Frame and baseline | `assess-define`, `specify` | problem.md; spec.md | Metric and threshold fixed; Baseline exists |
| 10 | Data and splits | `plan`, `implement` | data-card.md | Leakage checked; Splits reproducible |
| 11 | Experiment | `implement` | experiments.md | Every run tracked; Eval routine fixed |
| 12 | Evaluate | `checklist`, `analyze`, `bug-test` | evaluation.md | Thresholds met on holdout; Slice analysis done |
| 13 | Deploy | `deploy`, `security-review` | model-card.md; release-plan.md | Staging parity; Rollback ready |
| 14 | Monitor | `operate`, `postmortem` | monitoring.md | Drift alerts; Retraining path |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Security Hardening (`security-hardening`, v2.0.0)

**Domain:** security  
**Purpose:** Review and harden an existing system against recognized baselines.

**Outcomes:** Threat model; ASVS/supply-chain findings; Remediation and verification

**Parameters:** `system` — Which system and what data does it handle?; `level` — ASVS level and threat sensitivity?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Threat model | `security-review` | threat-model.md | Assets and actors listed; Top risks ranked |
| 10 | Assess | `security-review` | security-review.md | Baseline controls checked; Findings severity-rated |
| 11 | Remediate | `implement`, `bug` | code; tests | Critical/high fixed or accepted; Tests added |
| 12 | Verify | `bug-test`, `security-review` | verification.md | Findings retested; No regressions |
| 13 | Operate | `operate`, `doc` | runbook.md | Incident path tested; Rotation policy |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Incident / Bug Remediation (`incident-remediation`, v2.0.0)

**Domain:** security  
**Purpose:** Resolve a production incident or serious bug with evidence and a postmortem.

**Outcomes:** Scoped fix; Verified symptom; Regression test and postmortem

**Parameters:** `report` — Paste the incident/bug report and impact; `slug` — Short kebab-case slug

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Assess | `bug-assess` | .specify/bugs/<slug>/assessment.md | Reproduction recorded; Severity assigned |
| 10 | Contain | `deploy` | containment.md | Impact stopped or bounded; Decision recorded |
| 11 | Fix | `bug-fix` | fix.md; code | Scope matches assessment; Regression test added |
| 12 | Verify | `bug-test` | test.md | Reproduction passes; No new failures |
| 13 | Postmortem | `postmortem` | postmortem.md | Contributing causes named; Actions owned and dated |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Research Brief (`research-brief`, v2.0.0)

**Domain:** research  
**Purpose:** Produce a defensible, cited evidence brief for a decision.

**Outcomes:** Protocol and search log; Screened evidence; Synthesis with confidence

**Parameters:** `question` — Exact decision question and audience?; `depth` — Quick scan, standard brief, or deep review?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Question and protocol | `assess-define` | protocol.md | Question testable; Inclusion criteria fixed |
| 10 | Search | `research` | search-log.md | Search reproducible; At least two source types |
| 11 | Screen and appraise | `assess-research` | evidence-table.md | Exclusion reasons recorded; Quality appraised |
| 12 | Synthesize | `assess-shape`, `assess-decide` | brief.md | Claims cited; Conflicts and gaps stated |
| 13 | Editorial review | `editorial-review` | review.md | Two-source rule met; Independent review pass |
| 14 | Publish | `publish`, `doc` | final.md; final.pdf | Version and date recorded; Sources archived |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Long-form Guide / Course (`longform-guide`, v2.0.0)

**Domain:** writing  
**Purpose:** Produce a substantial teaching document or course with editorial and accessibility gates.

**Outcomes:** Audience and outline; Draft with examples; Edited, accessible final

**Parameters:** `topic` — Topic, audience, outcome and length?; `format` — Markdown, PDF, course modules, or all?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Frame | `assess-define` | brief.md | Outcome testable; Non-goals stated |
| 10 | Outline | `plan` | outline.md | One idea per section; Exercises mapped |
| 11 | Draft | `implement` | draft.md | Every claim sourced or labelled; Examples run |
| 12 | Edit | `editorial-review` | review.md | Plain language pass; Two-source rule; Accessibility checked |
| 13 | Design | `doc` | final.md; final.pdf | Renders correctly; Alt text present |
| 14 | Publish | `publish`, `case-study` | published.md | Version and changelog; Distribution links verified |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Consulting Engagement (`consulting-engagement`, v2.0.0)

**Domain:** business  
**Purpose:** Run a paid engagement from discovery to handover without scope or payment surprises.

**Outcomes:** Signed scope with exclusions; Delivery artifacts; Handover and closure

**Parameters:** `client` — Client, sponsor and decision-maker?; `problem` — Problem, outcome and constraints?; `fee` — Fee model, payment terms and start date?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Discovery | `assess-intake`, `assess-research` | discovery.md | Problem and success metric agreed; Decision-maker named |
| 10 | Proposal | `proposal` | proposal.md | Acceptance criteria per deliverable; Exclusions explicit |
| 11 | Contract | `proposal` | sow.md | Signed before work; Change and termination process |
| 12 | Mobilize | `doc` | charter.md; raid.md | Roles and cadence agreed; Access and data rules |
| 13 | Deliver | `implement`, `checklist` | deliverables/; status-reports/ | Acceptance per deliverable; Risks current |
| 14 | Handover | `editorial-review`, `doc` | handover.md | Client can operate it; Open items owned |
| 15 | Close | `postmortem`, `case-study` | closure.md; case-study.md | Final payment; Lessons recorded |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 23 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Proposal / Tender Response (`proposal-tender`, v2.0.0)

**Domain:** business  
**Purpose:** Respond to an RFP or write a high-win proposal with pricing and risk.

**Outcomes:** Requirement matrix; Solution and price; Submission-ready proposal

**Parameters:** `buyer` — Who is the buyer and what is the deadline?; `requirements` — Where are the requirements/scope?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Parse requirements | `assess-intake` | matrix.md | Every requirement mapped; Scoring criteria known |
| 10 | Shape solution | `assess-shape` | solution.md | Approach answers criteria; Assumptions listed |
| 11 | Price | `proposal` | pricing.md | Margin acceptable; Options priced |
| 12 | Risk and compliance | `security-review`, `checklist` | risk.md | Knock-out risks addressed; Compliance evidence |
| 13 | Submit | `editorial-review`, `doc` | proposal.pdf | Requirement coverage complete; Editorial pass |
| 14 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 23 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 24 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 25 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 26 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 27 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 28 | Grant and funder compliance | `checklist`, `proposal` | funder-matrix.md | Eligibility proven; Every criterion mapped |
| 29 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Career Evidence Pack (`career-evidence-pack`, v2.0.0)

**Domain:** career  
**Purpose:** Turn shipped work into a portfolio, case studies, CV and interview evidence.

**Outcomes:** 3-5 strong project stories; Portfolio and CV; Application and interview kit

**Parameters:** `target` — Target roles, market and salary band?; `assets` — What shipped work exists to draw from?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Inventory evidence | `assess-intake` | inventory.md | Every claim has proof; Gaps named |
| 10 | Write case studies | `case-study` | case-studies/ | Four signals present; Measured outcome |
| 11 | Portfolio | `publish`, `doc` | portfolio.md | Loads on mobile; Links live |
| 12 | CV and profiles | `doc` | cv.md | Tailored to target; Consistent dates |
| 13 | Applications | `research`, `doc` | pipeline.md | Volume and quality targets; Conversion tracked |
| 14 | Interview | `case-study` | interview-prep.md | Stories rehearsed; Evidence at hand |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Long-Horizon Plan Execution (`plan-execution`, v2.0.0)

**Domain:** plan  
**Purpose:** Execute a phased plan (Route A / Pathway / Wealth) day by day with gates and reviews.

**Outcomes:** Imported plan state; Daily execution with evidence; Phase gates and reviews

**Parameters:** `folder` — Plan folder path; `vault` — Vault path (default career-research\career)

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 2 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 3 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 4 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 5 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 6 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 7 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 8 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 9 | Import plan | `plan-init` | .sdd/plan.json; .sdd/state.json | Phases/weeks/tasks parsed; Checkboxes and projects found |
| 10 | Generate day packs | `today` | .sdd/days/; .sdd/context/current.md | Day packs exist; Context under 2 KB |
| 11 | Execute days | `today`, `close` | .sdd/daily/ | Every tick has evidence; Daily log written |
| 12 | Weekly review | `week`, `metrics` | .sdd/weeks/ | Metrics recorded; Next week set |
| 13 | Monthly checkpoint | `month` | .sdd/months/ | Progress and decisions reviewed; Constraints named |
| 14 | Phase gate | `gate` | .sdd/gates/ | Criteria evidenced; Decision recorded |
| 15 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 23 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 24 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 25 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 26 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 27 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 28 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 29 | Refresh and portfolio | `plan-import`, `plan-status`, `portfolio`, `vault` | .sdd/plan.json; career/ | Model refreshed; Progress preserved; Vault exported |
| 30 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Launch / Go-to-Market (`launch-gtm`, v2.0.0)

**Domain:** business  
**Purpose:** Launch a product, service or profile with assets, channels and measurement.

**Outcomes:** Positioning and assets; Channel plan; Launch and post-launch review

**Parameters:** `thing` — What is launching and for whom?; `channel` — Primary channels and budget?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Position | `assess-define`, `assess-shape` | positioning.md | One-sentence promise; Proof assets named |
| 10 | Assets | `publish`, `doc` | launch-pack.md | Claims evidence-backed; Links tested |
| 11 | Channels | `plan` | channel-plan.md | Channel-specific asset per channel; Effort budget |
| 12 | Launch | `publish` | launch-log.md | All links verified; Support path live |
| 13 | Measure | `metrics`, `operate` | metrics.md | Baseline and target; Instrumentation working |
| 14 | Post-launch review | `postmortem`, `assess-decide` | review.md | Decision on next bet; Lessons recorded |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 22 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Venture Validation (`venture-validation`, v2.0.0)

**Domain:** business  
**Purpose:** Decide whether an idea deserves build investment, with evidence and a kill option.

**Outcomes:** Market evidence; Unit economics; Go / pivot / kill decision

**Parameters:** `idea` — The idea, customer and why now?; `budget` — Time and money you would risk?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 9 | Intake | `assess-intake` | intake.md | Claim falsifiable; Audience named |
| 10 | Market evidence | `assess-research`, `research` | research.md | Two independent sources per claim; Against-case included |
| 11 | Unit economics | `assess-shape` | economics.md | Assumptions explicit; Sensitivity checked |
| 12 | Decision | `assess-decide` | decision.md | Go/kill with reasons; Kill criteria pre-written |
| 13 | Handoff | `plan` | handoff.md | Chosen playbook; First gate criteria |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 21 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Mobile App Delivery (`mobile-app`, v2.0.0)

**Domain:** software  
**Purpose:** Ship a mobile app through store review with privacy, accessibility and release discipline.

**Outcomes:** Store-compliant build; Device and accessibility evidence; Staged rollout

**Parameters:** `app` — App, audience, platforms and monetisation?; `stores` — Target stores and markets?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Specify | `specify`, `plan` | spec.md; plan.md | Platform scope fixed; Permissions justified |
| 9 | Build | `implement`, `converge` | code; tests | Core journeys work offline; Tests pass |
| 10 | Device and accessibility QA | `bug-test`, `editorial-review` | device-matrix.md; a11y-report.md | Oldest and newest OS tested; Screen reader journeys pass; Touch targets and contrast pass |
| 11 | Privacy and store compliance | `security-review` | privacy-review.md | Declarations match collection; Deletion path exists |
| 12 | Release | `deploy`, `publish` | release-plan.md | Signed and versioned; Staged rollout set; Crash reporting symbols uploaded |
| 13 | Operate | `operate`, `metrics` | SLO.md | Crash/ANR thresholds; Update cadence owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### AI / LLM Product (`ai-llm-product`, v2.0.0)

**Domain:** data  
**Purpose:** Ship an AI feature or agent with evaluations, red teaming, safety and cost controls.

**Outcomes:** Evaluation suite; Risk assessment; Monitored deployment

**Parameters:** `use_case` — User task and decision the AI supports?; `model` — Model/provider, data sources and constraints?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Frame risk | `assess-define`, `assess-research` | ai-risk.md | Intended use and limits; Non-AI alternative considered |
| 9 | Specify and design | `specify`, `plan` | spec.md; plan.md | Evaluation criteria defined; Human override path |
| 10 | Evaluate and red team | `implement`, `bug-test`, `security-review` | eval-report.md; red-team.md | Quality thresholds met; Injection and data-leak tests pass; Safety failures triaged |
| 11 | Deploy with controls | `deploy`, `operate` | release-plan.md; SLO.md | Cost and latency budgets; Fallback and rollback |
| 12 | Monitor and improve | `operate`, `metrics`, `postmortem` | monitoring.md | Quality and drift alerts; Review cadence |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### API / SDK Platform (`api-platform`, v2.0.0)

**Domain:** software  
**Purpose:** Design, document and release a public API or SDK with versioning and deprecation.

**Outcomes:** OpenAPI contract; SDK/docs; Versioning and deprecation policy

**Parameters:** `surface` — API/SDK surface and consumers?; `versioning` — Versioning and support window?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Design the contract | `specify`, `plan` | openapi.yaml; plan.md | Contract reviewed; Error model defined; Versioning chosen |
| 9 | Build and test | `implement`, `converge` | code; tests | Contract tests pass; Backward compatibility checked |
| 10 | Document and publish SDK | `editorial-review`, `doc`, `publish` | docs/; CHANGELOG.md | Every endpoint documented; Examples tested |
| 11 | Release and deprecate | `deploy`, `publish` | release-plan.md; deprecation.md | Migration guide; Deprecation timeline; Rollback |
| 12 | Operate | `operate`, `metrics` | SLO.md | Usage and error budgets; Support path |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Frontend & Accessibility (`frontend-accessibility`, v2.0.0)

**Domain:** software  
**Purpose:** Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.

**Outcomes:** Design tokens/components; Accessibility evidence; Performance budgets met

**Parameters:** `product` — Pages/components and target browsers?; `level` — WCAG level and performance budgets?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Design system and flows | `specify`, `plan` | design-system.md; plan.md | States defined; Responsive rules |
| 9 | Build | `implement` | code; tests | Keyboard paths work; Semantics correct |
| 10 | Accessibility audit | `editorial-review`, `bug-test` | a11y-report.md | No critical violations; Screen reader flows pass; Focus and target size pass |
| 11 | Performance | `deploy`, `operate` | perf-report.md | Core Web Vitals budgets; Bundle budget |
| 12 | Release | `deploy`, `publish` | release-plan.md | Smoke and rollback; RUM enabled |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Analytics / Data Product (`data-product`, v2.0.0)

**Domain:** data  
**Purpose:** Ship a dashboard or internal data product with trustworthy metric definitions.

**Outcomes:** Metric definitions; Validated pipeline; Adoption and QA

**Parameters:** `decision` — Which decisions will this data product support?; `sources` — Data sources, freshness and ownership?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Define metrics | `assess-define`, `specify` | metrics-spec.md | Definitions unambiguous; Owners named |
| 9 | Build pipeline | `implement`, `converge` | code; tests | Freshness and schema tests; Idempotent loads |
| 10 | Validate | `bug-test`, `checklist` | validation.md | Reconciles to source; Null/duplicate handling |
| 11 | Publish | `doc`, `publish` | dashboard.md | Access and permissions; Definitions visible |
| 12 | Adoption and review | `metrics`, `operate` | adoption.md | Usage measured; Feedback loop |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Legacy Migration (`legacy-migration`, v2.0.0)

**Domain:** software  
**Purpose:** Replace a legacy system with controlled cutover and rollback.

**Outcomes:** Inventory and risks; Dual-run evidence; Cutover and decommission

**Parameters:** `legacy` — Legacy system, scope and consumers?; `target` — Target architecture and cutover constraint?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 2 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 3 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 4 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 5 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 6 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 7 | Set up the workspace | `init`, `feature`, `status`, `template` | .specify/state.json; .specify/templates/; specs/ | Project initialized; Active feature recorded; Template stack resolves |
| 8 | Inventory | `analyze`, `assess-intake` | inventory.md | Consumers mapped; Unknowns owned |
| 9 | Migration plan | `plan`, `checklist` | migration-plan.md | Slice order; Rollback path; Success metrics |
| 10 | Migrate slices | `implement`, `converge` | code; tests | Slice parity tests; No consumer breakage |
| 11 | Verify dual-run | `bug-test`, `deploy` | dual-run-report.md | Reconciliation clean; Latency acceptable |
| 12 | Cut over and decommission | `deploy`, `postmortem` | cutover.md | Cutover rehearsal; Decommission approved |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Compliance Readiness (`compliance-readiness`, v2.0.0)

**Domain:** security  
**Purpose:** Prepare auditable evidence for SOC 2, ISO 27001 or GDPR without pretending to certify.

**Outcomes:** Scope and control map; Evidence register; Gap remediation plan

**Parameters:** `framework` — Framework (SOC 2, ISO 27001, GDPR) and scope?; `deadline` — Audit or customer deadline?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Scope and criteria | `security-review`, `checklist` | scope.md | Boundary written; Criteria justified |
| 9 | Control map | `security-review` | control-map.md | Every criterion mapped; Owners named |
| 10 | Gap assessment | `checklist`, `analyze` | gap-plan.md | Gaps prioritized; Remediation dated |
| 11 | Evidence system | `operate`, `doc` | evidence-register.md | Evidence reproducible; Retention policy |
| 12 | Internal test | `bug-test`, `postmortem` | internal-audit.md | Sample passes; Findings closed or accepted |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### E-commerce Store (`commerce-store`, v2.0.0)

**Domain:** business  
**Purpose:** Launch a store with payments, tax, fulfilment and refunds that survive real volume.

**Outcomes:** Checkout and tax rules; Fulfilment and refunds; PCI-scoped payments

**Parameters:** `products` — Products, markets, currencies and volumes?; `payments` — Payment provider and fulfilment model?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Model the store | `specify`, `assess-shape` | store-spec.md | Tax and shipping rules; Refund policy |
| 9 | Build | `implement`, `converge` | code; tests | Checkout paths; Error and retry |
| 10 | Payments and PCI | `security-review`, `checklist` | pci-scope.md | No card data touches servers; Refund path tested |
| 11 | Fulfilment | `operate`, `doc` | fulfilment.md | Exception queue; Customer notifications |
| 12 | Launch | `deploy`, `publish`, `metrics` | launch-plan.md | Test order end to end; Monitoring and rollback |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Content Engine (`content-engine`, v2.0.0)

**Domain:** writing  
**Purpose:** Run a repeatable newsletter, podcast, video or social content pipeline.

**Outcomes:** Editorial calendar; Production pipeline; Distribution and measurement

**Parameters:** `channel` — Channel(s), audience and cadence?; `goal` — Goal: audience, leads, revenue, authority?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Strategy | `assess-define`, `assess-research` | content-strategy.md | Audience and goal; Cadence realistic |
| 9 | Calendar | `plan` | calendar.md | Pipeline coverage; Repurposing plan |
| 10 | Produce | `implement`, `editorial-review` | drafts/; review.md | Two-source rule; Edited and accessible |
| 11 | Distribute | `publish` | distribution.md | Links and metadata verified; Tracking |
| 12 | Measure and iterate | `metrics`, `postmortem` | report.md | Metrics reviewed; Next cycle decisions |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Personal Operations (`personal-operations`, v2.0.0)

**Domain:** plan  
**Purpose:** Run a personal operating system for health, finances admin and relationships without medical or financial advice.

**Outcomes:** Weekly review; Habit and admin systems; Escalation to professionals

**Parameters:** `areas` — Areas: health, money admin, home, relationships, learning?; `constraints` — Time, budget and non-negotiables?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 2 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 3 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 4 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 5 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 6 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 7 | Set up the plan workspace | `plan-init`, `plan-status`, `portfolio` | .sdd/plan.json; .sdd/state.json | Plan imported; Cursor and projects recorded |
| 8 | Baseline | `assess-intake`, `metrics` | baseline.md | Baseline recorded; Out-of-scope flagged |
| 9 | Design routines | `plan` | operating-system.md | Routines sustainable; Owners and times |
| 10 | Execute | `today`, `close` | .sdd/daily/ | Actions recorded; Evidence per action |
| 11 | Review | `week`, `month`, `metrics` | reviews/ | Trends reviewed; Adjustments made |
| 12 | Escalate | `bug-assess`, `proposal` | escalation.md | Professional path named; No advice substituted |
| 13 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

### Engine Operations (`engine-operations`, v2.0.0)

**Domain:** automation  
**Purpose:** Set up, customize, extend and retire the SDD engine itself; the meta playbook for full feature reachability.

**Outcomes:** Configured project; Installed components; Audited state and clean exit

**Parameters:** `target` — Project path and intent (setup, customize, retire)?

| # | Stage | Modes | Artifacts | Gate criteria |
| --- | --- | --- | --- | --- |
| 1 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 2 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 3 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 4 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 5 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 6 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 7 | Set up the workspace | `status`, `assess-intake`, `doc` | workspace notes | Inputs and constraints recorded; Owner and deadline named |
| 8 | Provision | `init`, `feature`, `integration`, `doctor` | .specify/state.json; .specify/integration.json | Init clean; Integration recorded; Doctor passes |
| 9 | Compose | `extension`, `preset`, `bundle`, `template`, `artifact` | .specify/extensions.yml; manifests/; artifact list | Components reviewed; Composition resolves; No unread hooks |
| 10 | Automate | `workflow`, `overlay`, `step`, `function`, `hooks` | .specify/workflows/; .specify/steps/; .specify/functions/ | Shell steps approved; Custom code trusted explicitly; Hooks surfaced |
| 11 | Sources and auth | `catalog`, `auth` | .specify/state.json catalogs | Only trusted catalogs; Credentials host-scoped |
| 12 | Author playbooks | `playbook-start`, `playbook-resume`, `playbook-compose` | .specify/playbooks/ | Stages and gates valid; No duplicate ids |
| 13 | Retire | `upgrade`, `uninstall`, `postmortem`, `vault` | upgrade-report.md; vault/ | Modified files preserved; Specs retained or archived; Exit recorded |
| 14 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 15 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 16 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 17 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 18 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 19 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |
| 20 | Close out and hand over | `doc`, `artifact`, `upgrade`, `postmortem` | README.md; CHANGELOG.md; decision-log.md; artifact inventory | Documentation current; Artifacts inventoried; Lessons and follow-ups owned |

