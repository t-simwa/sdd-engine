# 9. Software playbooks

Every stage is gated. Complete its modes, then pass every mandatory gate item with evidence.

## Product Zero-to-One (`product-zero-to-one`)

**Why it exists:** Take a new product from validated problem to a released, measured and operable v1 using a 14-stage industry-standard lifecycle.

**Outcomes:** Validated problem, market and business case; Executable product specification, experience and architecture; Secure, tested and operable v1; Evidence-based launch and post-launch learning

**Inputs asked for:**

- `product` — What is the product and who is it for?
- `stack` — Language, framework, data store, hosting?
- `constraints` — Budget, deadline, compliance or platform constraints?
- `stage` — Resume from which stage?

**Flow:**

```
Discovery and problem framing -> Market and user research -> Business case and product strategy -> Vision, principles and engineering constitution -> Requirements and product specification -> Experience and service design -> Architecture and technical design -> Security, privacy and compliance -> Delivery plan and estimation -> Backlog, tasks and acceptance -> Build and continuous integration -> Quality assurance and evaluation -> Release and launch readiness -> Operate, measure and learn
```

### Stage 1: Discovery and problem framing

**Goal:** complete discovery and problem framing and prove it.

**Modes:** `assess-intake`, `assess-define`, `research`

**Engine calls:** `frame the outcome before proposing a solution`; `capture the customer story and the job to be done`; `separate observations, assumptions and decisions`; `record the go/continue/kill decision`

**Artifacts:** .specify/playbooks/product-zero-to-one/discovery/decision.md, .specify/playbooks/product-zero-to-one/discovery/brief.md

**Standards:** research, engineering

**Gate checklist:**

- [ ] `c1` Outcome and target customer are explicit — evidence: link, file, output, interview, decision
- [ ] `c2` Problem story is evidenced, not solution-led — evidence: link, file, output, interview, decision
- [ ] `c3` Riskiest desirability, viability, feasibility, usability and ethical assumptions are recorded — evidence: link, file, output, interview, decision
- [ ] `c4` Go/continue/kill decision and owner are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 2: Market and user research

**Goal:** complete market and user research and prove it.

**Modes:** `assess-research`, `research`, `analyze`

**Engine calls:** `design a research protocol before collecting data`; `interview users about past behaviour, not hypothetical intent`; `size the market with explicit assumptions`; `synthesise evidence into opportunities and confidence`

**Artifacts:** .specify/playbooks/product-zero-to-one/research/research-plan.md, .specify/playbooks/product-zero-to-one/research/evidence.md

**Standards:** research, data

**Gate checklist:**

- [ ] `c1` Research questions, sample and method are documented a priori — evidence: link, file, output, interview, decision
- [ ] `c2` Evidence includes at least two independent sources per critical claim — evidence: link, file, output, interview, decision
- [ ] `c3` Market sizing assumptions are explicit and reproducible — evidence: link, file, output, interview, decision
- [ ] `c4` Synthesis separates facts, interpretations and open questions — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 3: Business case and product strategy

**Goal:** complete business case and product strategy and prove it.

**Modes:** `assess-shape`, `assess-decide`, `proposal`, `research`

**Engine calls:** `define value proposition and positioning`; `model revenue, cost and unit economics`; `compare build, buy, partner and defer`; `record investment decision and guardrails`

**Artifacts:** .specify/playbooks/product-zero-to-one/business-case/business-case.md, .specify/playbooks/product-zero-to-one/business-case/model.json

**Standards:** research, consulting

**Gate checklist:**

- [ ] `c1` Value proposition and positioning are evidence-based — evidence: link, file, output, interview, decision
- [ ] `c2` Revenue, cost and unit economics have explicit assumptions — evidence: link, file, output, interview, decision
- [ ] `c3` Alternatives and opportunity cost are compared — evidence: link, file, output, interview, decision
- [ ] `c4` Investment decision, owner and guardrails are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 4: Vision, principles and engineering constitution

**Goal:** complete vision, principles and engineering constitution and prove it.

**Modes:** `constitution`, `assess-define`

**Engine calls:** `write the product vision and non-negotiable principles`; `set measurable quality attributes`; `define decision rights and governance`; `make the constitution enforceable at gates`

**Artifacts:** .specify/memory/constitution.md, .specify/playbooks/product-zero-to-one/constitution/quality-attributes.md

**Standards:** engineering, security

**Gate checklist:**

- [ ] `c1` Vision and target outcome are explicit — evidence: link, file, output, interview, decision
- [ ] `c2` Four to six principles are specific and testable — evidence: link, file, output, interview, decision
- [ ] `c3` Quality attributes and targets are measurable — evidence: link, file, output, interview, decision
- [ ] `c4` Governance, decision rights and exceptions are stated — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 5: Requirements and product specification

**Goal:** complete requirements and product specification and prove it.

**Modes:** `specify`, `clarify`, `checklist`

**Engine calls:** `write the product goal and user journeys`; `define scope, non-goals and edge cases`; `write measurable acceptance criteria`; `trace requirements to evidence and tests`

**Artifacts:** specs/001-*/spec.md, specs/001-*/checklists/requirements.md, .specify/playbooks/product-zero-to-one/requirements/traceability.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Goals, personas, journeys and scope agree — evidence: link, file, output, interview, decision
- [ ] `c2` Acceptance criteria are measurable and testable — evidence: link, file, output, interview, decision
- [ ] `c3` Edge cases, errors and non-goals are defined — evidence: link, file, output, interview, decision
- [ ] `c4` Requirements trace to evidence, design and tests — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 6: Experience and service design

**Goal:** complete experience and service design and prove it.

**Modes:** `specify`, `plan`, `checklist`

**Engine calls:** `map the end-to-end service and information architecture`; `prototype the critical journey before build`; `test usability and accessibility with representative users`; `define content, error and onboarding states`

**Artifacts:** design/journey-map.md, design/wireframes/, design/usability-report.md, design/content-style.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Critical journey and information architecture are prototyped — evidence: link, file, output, interview, decision
- [ ] `c2` Usability testing covers representative users and tasks — evidence: link, file, output, interview, decision
- [ ] `c3` Accessibility requirements are designed and tested — evidence: link, file, output, interview, decision
- [ ] `c4` Empty, loading, error and recovery states are specified — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 7: Architecture and technical design

**Goal:** complete architecture and technical design and prove it.

**Modes:** `plan`, `analyze`, `research`

**Engine calls:** `define system context, containers and components`; `choose stack and build/buy options with trade-offs`; `model data, APIs, failure modes and scale`; `record architecture decisions and technical risks`

**Artifacts:** plan.md, data-model.md, contracts/, docs/adr/, .specify/playbooks/product-zero-to-one/architecture/design-review.md

**Standards:** engineering, security, operability

**Gate checklist:**

- [ ] `c1` Context, containers, components and data flows are documented — evidence: link, file, output, interview, decision
- [ ] `c2` Stack and build/buy choices have recorded rationale — evidence: link, file, output, interview, decision
- [ ] `c3` Failure modes, capacity and cost are assessed — evidence: link, file, output, interview, decision
- [ ] `c4` Security, privacy and operability requirements are designed in — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 8: Security, privacy and compliance

**Goal:** complete security, privacy and compliance and prove it.

**Modes:** `security-review`, `assess-research`, `checklist`

**Engine calls:** `classify data and map privacy obligations`; `threat model assets, actors and abuse cases`; `define verifiable security requirements`; `plan supply-chain, vulnerability and incident controls`

**Artifacts:** .specify/playbooks/product-zero-to-one/security/threat-model.md, .specify/playbooks/product-zero-to-one/security/security-requirements.md, .specify/playbooks/product-zero-to-one/security/privacy.md

**Standards:** security, engineering

**Gate checklist:**

- [ ] `c1` Data classification and lawful basis are documented — evidence: link, file, output, interview, decision
- [ ] `c2` Threat model covers assets, actors, abuse cases and mitigations — evidence: link, file, output, interview, decision
- [ ] `c3` Security requirements map to ASVS or equivalent — evidence: link, file, output, interview, decision
- [ ] `c4` Supply chain, vulnerability and incident controls are owned — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 9: Delivery plan and estimation

**Goal:** complete delivery plan and estimation and prove it.

**Modes:** `plan`, `assess-decide`, `proposal`

**Engine calls:** `sequence the minimum outcome into milestones`; `estimate with ranges and explicit assumptions`; `define team, dependencies and decision cadence`; `set release strategy and contingency`

**Artifacts:** plan.md, .specify/playbooks/product-zero-to-one/delivery-plan/plan.md, .specify/playbooks/product-zero-to-one/delivery-plan/risk-register.md

**Standards:** engineering, consulting, release

**Gate checklist:**

- [ ] `c1` Milestones deliver measurable outcomes, not activity — evidence: link, file, output, interview, decision
- [ ] `c2` Estimates include ranges, assumptions and confidence — evidence: link, file, output, interview, decision
- [ ] `c3` Dependencies, critical path and capacity are explicit — evidence: link, file, output, interview, decision
- [ ] `c4` Release, rollback and contingency plans are approved — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 10: Backlog, tasks and acceptance

**Goal:** complete backlog, tasks and acceptance and prove it.

**Modes:** `tasks`, `checklist`, `plan`

**Engine calls:** `break outcomes into independently valuable stories`; `apply definition of ready and done`; `map tasks, owners, dependencies and tests`; `trace every task to a requirement and gate`

**Artifacts:** tasks.md, .specify/playbooks/product-zero-to-one/backlog/board.md, .specify/playbooks/product-zero-to-one/backlog/dor-dod.md

**Standards:** engineering, research

**Gate checklist:**

- [ ] `c1` Every story has a user outcome and acceptance criteria — evidence: link, file, output, interview, decision
- [ ] `c2` Definition of ready and done are applied — evidence: link, file, output, interview, decision
- [ ] `c3` Tasks have owners, estimates and dependencies — evidence: link, file, output, interview, decision
- [ ] `c4` No orphan tasks or untraceable requirements — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 11: Build and continuous integration

**Goal:** complete build and continuous integration and prove it.

**Modes:** `implement`, `converge`, `bug`, `analyze`

**Engine calls:** `establish repository, environments and development loop`; `implement in small vertical slices`; `automate build, test and security checks`; `keep main releasable and record evidence`

**Artifacts:** src/, tests/, ci/, .specify/playbooks/product-zero-to-one/build/build-log.md

**Standards:** engineering, security, release

**Gate checklist:**

- [ ] `c1` Main branch is releasable and protected — evidence: link, file, output, interview, decision
- [ ] `c2` Build, unit tests, lint and security checks are automated — evidence: link, file, output, interview, decision
- [ ] `c3` Changes are reviewed and traceable to tasks — evidence: link, file, output, interview, decision
- [ ] `c4` Build artifacts are reproducible and provenance is recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 12: Quality assurance and evaluation

**Goal:** complete quality assurance and evaluation and prove it.

**Modes:** `converge`, `bug-test`, `checklist`, `metrics`

**Engine calls:** `define the test strategy and coverage model`; `run functional, accessibility, performance and security tests`; `validate with users and acceptance criteria`; `record defects, risks and exit decision`

**Artifacts:** tests/, .specify/playbooks/product-zero-to-one/qa/test-plan.md, .specify/playbooks/product-zero-to-one/qa/test-report.md

**Standards:** engineering, security, operability

**Gate checklist:**

- [ ] `c1` Test strategy covers unit, integration, end-to-end and non-functional risks — evidence: link, file, output, interview, decision
- [ ] `c2` Acceptance criteria and accessibility are verified — evidence: link, file, output, interview, decision
- [ ] `c3` Defects are triaged with severity and owners — evidence: link, file, output, interview, decision
- [ ] `c4` Exit criteria and residual risk are approved — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 13: Release and launch readiness

**Goal:** complete release and launch readiness and prove it.

**Modes:** `deploy`, `publish`, `checklist`, `postmortem`

**Engine calls:** `confirm production readiness across product, security and operations`; `prepare deployment, rollback and support`; `align launch, pricing, messaging and legal`; `run go/no-go and record the decision`

**Artifacts:** CHANGELOG.md, .specify/playbooks/product-zero-to-one/release/release-plan.md, .specify/playbooks/product-zero-to-one/release/runbook.md, .specify/playbooks/product-zero-to-one/release/go-no-go.md

**Standards:** release, operability, security

**Gate checklist:**

- [ ] `c1` Production readiness review is complete — evidence: link, file, output, interview, decision
- [ ] `c2` Deployment, rollback and backup are rehearsed — evidence: link, file, output, interview, decision
- [ ] `c3` Support, monitoring and on-call are ready — evidence: link, file, output, interview, decision
- [ ] `c4` Launch messaging, pricing and legal approvals are complete — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

### Stage 14: Operate, measure and learn

**Goal:** complete operate, measure and learn and prove it.

**Modes:** `operate`, `metrics`, `postmortem`, `close`

**Engine calls:** `monitor customer, reliability and cost outcomes`; `run incidents and retrospectives`; `compare outcomes with the business case`; `decide to scale, iterate, pause or retire`

**Artifacts:** .specify/playbooks/product-zero-to-one/operate/slo.md, .specify/playbooks/product-zero-to-one/operate/post-launch-review.md, CHANGELOG.md

**Standards:** operability, maintenance, data

**Gate checklist:**

- [ ] `c1` SLIs, SLOs, alerts and error budgets are live — evidence: link, file, output, interview, decision
- [ ] `c2` Incident and postmortem process is operating — evidence: link, file, output, interview, decision
- [ ] `c3` Outcomes are compared with the business case — evidence: link, file, output, interview, decision
- [ ] `c4` Next investment decision and owner are recorded — evidence: link, file, output, interview, decision

**How to complete:** run the modes in order, produce the artifacts, then pass
each mandatory item with a link, path or command output. Do not skip ahead.

**Next:** launch-gtm, micro-saas, security-hardening, plan-execution

## Production Feature (`production-feature`)

**Why it exists:** Ship one significant feature into an existing production codebase safely.

**Outcomes:** Spec-anchored implementation; Tests and CI green; Release and rollback evidence

**Inputs asked for:**

- `feature` — What feature and which repo?
- `risk` — What can break: money, data, auth, availability?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Baseline and risk -> Specify and clarify -> Plan, checklist, tasks -> Implement -> Verify -> Release -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over -> Performance and capacity -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Set up the workspace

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

### Stage 7: Baseline and risk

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

### Stage 8: Specify and clarify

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

### Stage 9: Plan, checklist, tasks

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

### Stage 10: Implement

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

### Stage 11: Verify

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

### Stage 12: Release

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

### Stage 13: Performance and capacity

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

### Stage 15: Performance and capacity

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

### Stage 17: Performance and capacity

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

### Stage 19: Performance and capacity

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

### Stage 21: Performance and capacity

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

### Stage 23: Performance and capacity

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

**Next:** incident-remediation, launch-gtm

## Open-Source Tool (`open-source-tool`)

**Why it exists:** Ship a CLI, library or dev tool with docs, releases and community surface.

**Outcomes:** Stable public API; Docs and examples; Versioned release and issue templates

**Inputs asked for:**

- `tool` — What tool and who is the user?
- `license` — License and governance model?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Specify the interface -> Build and test -> Document -> Release -> Community surface -> Maintain -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over -> Community and DevRel -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Set up the workspace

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

### Stage 7: Specify the interface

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

### Stage 8: Build and test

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

### Stage 9: Document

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

### Stage 10: Release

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

### Stage 11: Community surface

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

### Stage 12: Maintain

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

### Stage 13: Community and DevRel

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

### Stage 15: Community and DevRel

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

### Stage 17: Community and DevRel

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

### Stage 19: Community and DevRel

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

### Stage 21: Community and DevRel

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

### Stage 23: Community and DevRel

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

**Next:** launch-gtm, security-hardening

## Mobile App Delivery (`mobile-app`)

**Why it exists:** Ship a mobile app through store review with privacy, accessibility and release discipline.

**Outcomes:** Store-compliant build; Device and accessibility evidence; Staged rollout

**Inputs asked for:**

- `app` — App, audience, platforms and monetisation?
- `stores` — Target stores and markets?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Specify -> Build -> Device and accessibility QA -> Privacy and store compliance -> Release -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Specify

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

### Stage 7: Build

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

### Stage 8: Device and accessibility QA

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

### Stage 9: Privacy and store compliance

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

### Stage 10: Release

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

### Stage 11: Operate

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

**Next:** launch-gtm, production-feature

## API / SDK Platform (`api-platform`)

**Why it exists:** Design, document and release a public API or SDK with versioning and deprecation.

**Outcomes:** OpenAPI contract; SDK/docs; Versioning and deprecation policy

**Inputs asked for:**

- `surface` — API/SDK surface and consumers?
- `versioning` — Versioning and support window?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Design the contract -> Build and test -> Document and publish SDK -> Release and deprecate -> Operate -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Design the contract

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

### Stage 7: Build and test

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

### Stage 8: Document and publish SDK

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

### Stage 9: Release and deprecate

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

### Stage 10: Operate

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

**Next:** open-source-tool, security-hardening

## Frontend & Accessibility (`frontend-accessibility`)

**Why it exists:** Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.

**Outcomes:** Design tokens/components; Accessibility evidence; Performance budgets met

**Inputs asked for:**

- `product` — Pages/components and target browsers?
- `level` — WCAG level and performance budgets?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Design system and flows -> Build -> Accessibility audit -> Performance -> Release -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Design system and flows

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

### Stage 7: Build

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

### Stage 8: Accessibility audit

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

### Stage 9: Performance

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

### Stage 10: Release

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

**Next:** launch-gtm, production-feature

## Legacy Migration (`legacy-migration`)

**Why it exists:** Replace a legacy system with controlled cutover and rollback.

**Outcomes:** Inventory and risks; Dual-run evidence; Cutover and decommission

**Inputs asked for:**

- `legacy` — Legacy system, scope and consumers?
- `target` — Target architecture and cutover constraint?

**Flow:**

```
Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Set up the workspace -> Inventory -> Migration plan -> Migrate slices -> Verify dual-run -> Cut over and decommission -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over -> Close out and hand over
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

### Stage 2: Set up the workspace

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

### Stage 3: Set up the workspace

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

### Stage 4: Set up the workspace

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

### Stage 5: Set up the workspace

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

### Stage 6: Inventory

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

### Stage 7: Migration plan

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

### Stage 8: Migrate slices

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

### Stage 9: Verify dual-run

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

### Stage 10: Cut over and decommission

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

**Next:** security-hardening, production-feature
