# 22. Appendices

## A. Mode index

- `analyze` — Analyze
- `artifact` — Artifact
- `assess` — Assess (router)
- `assess-decide` — Assess Decide
- `assess-define` — Assess Define
- `assess-intake` — Assess Intake
- `assess-research` — Assess Research
- `assess-shape` — Assess Shape
- `auth` — Auth
- `bug` — Bug (router)
- `bug-assess` — Bug Assess
- `bug-fix` — Bug Fix
- `bug-test` — Bug Test
- `bundle` — Bundle
- `case-study` — Case Study / Evidence Story
- `catalog` — Catalog
- `checklist` — Checklist
- `clarify` — Clarify
- `close` — Close Day
- `constitution` — Constitution
- `converge` — Converge
- `deploy` — Deploy
- `doc` — Plan Documents
- `doctor` — Doctor
- `editorial-review` — Editorial Review
- `extension` — Extension
- `feature` — Feature
- `function` — Function
- `gate` — Gate Review
- `hooks` — Hooks
- `implement` — Implement
- `init` — Init
- `integration` — Integration
- `metrics` — Metrics
- `month` — Monthly Checkpoint
- `operate` — Operate
- `overlay` — Overlay
- `plan` — Plan
- `plan-import` — Plan Import
- `plan-init` — Plan Init
- `plan-status` — Plan Status
- `playbook-compose` — Playbook Compose
- `playbook-resume` — Playbook Resume
- `playbook-start` — Playbook Start
- `portfolio` — Portfolio
- `postmortem` — Postmortem
- `preset` — Preset
- `proposal` — Proposal / SOW
- `publish` — Publish
- `research` — Research
- `security-review` — Security Review
- `specify` — Specify
- `status` — Status
- `step` — Step
- `tasks` — Tasks
- `template` — Template
- `today` — Today
- `uninstall` — Uninstall
- `upgrade` — Upgrade
- `vault` — Vault Export
- `week` — Weekly Review
- `workflow` — Workflow

## B. Playbook and stage matrix

| Domain | Playbook | Stages | Stage names |
|---|---|---|---|
| software | `product-zero-to-one` | 9 | Set up the workspace; Validate the problem; Set engineering constitution; Specify v1; Plan and shape tasks; Build and converge; Harden for production; Release and operate; Close out and hand over |
| software | `production-feature` | 9 | Set up the workspace; Baseline and risk; Specify and clarify; Plan, checklist, tasks; Implement; Verify; Release; Performance and capacity; Close out and hand over |
| business | `micro-saas` | 8 | Set up the workspace; Validate demand; Define offer and pricing; Build the product; Launch; Operate; Post-launch review; Close out and hand over |
| software | `open-source-tool` | 9 | Set up the workspace; Specify the interface; Build and test; Document; Release; Community surface; Maintain; Community and DevRel; Close out and hand over |
| automation | `automation-internal-tool` | 8 | Set up the workspace; Measure the process; Specify; Build; Verify; Handover; Maintain; Close out and hand over |
| data | `data-ml-system` | 8 | Set up the workspace; Frame and baseline; Data and splits; Experiment; Evaluate; Deploy; Monitor; Close out and hand over |
| security | `security-hardening` | 7 | Set up the workspace; Threat model; Assess; Remediate; Verify; Operate; Close out and hand over |
| security | `incident-remediation` | 7 | Set up the workspace; Assess; Contain; Fix; Verify; Postmortem; Close out and hand over |
| research | `research-brief` | 8 | Set up the workspace; Question and protocol; Search; Screen and appraise; Synthesize; Editorial review; Publish; Close out and hand over |
| writing | `longform-guide` | 8 | Set up the workspace; Frame; Outline; Draft; Edit; Design; Publish; Close out and hand over |
| business | `consulting-engagement` | 9 | Set up the workspace; Discovery; Proposal; Contract; Mobilize; Deliver; Handover; Close; Close out and hand over |
| business | `proposal-tender` | 8 | Set up the workspace; Parse requirements; Shape solution; Price; Risk and compliance; Submit; Grant and funder compliance; Close out and hand over |
| career | `career-evidence-pack` | 8 | Set up the workspace; Inventory evidence; Write case studies; Portfolio; CV and profiles; Applications; Interview; Close out and hand over |
| plan | `plan-execution` | 9 | Set up the plan workspace; Import plan; Generate day packs; Execute days; Weekly review; Monthly checkpoint; Phase gate; Refresh and portfolio; Close out and hand over |
| business | `launch-gtm` | 8 | Set up the workspace; Position; Assets; Channels; Launch; Measure; Post-launch review; Close out and hand over |
| business | `venture-validation` | 7 | Set up the workspace; Intake; Market evidence; Unit economics; Decision; Handoff; Close out and hand over |
| software | `mobile-app` | 6 | Specify; Build; Device and accessibility QA; Privacy and store compliance; Release; Operate |
| data | `ai-llm-product` | 5 | Frame risk; Specify and design; Evaluate and red team; Deploy with controls; Monitor and improve |
| software | `api-platform` | 5 | Design the contract; Build and test; Document and publish SDK; Release and deprecate; Operate |
| software | `frontend-accessibility` | 5 | Design system and flows; Build; Accessibility audit; Performance; Release |
| data | `data-product` | 5 | Define metrics; Build pipeline; Validate; Publish; Adoption and review |
| software | `legacy-migration` | 5 | Inventory; Migration plan; Migrate slices; Verify dual-run; Cut over and decommission |
| security | `compliance-readiness` | 5 | Scope and criteria; Control map; Gap assessment; Evidence system; Internal test |
| business | `commerce-store` | 5 | Model the store; Build; Payments and PCI; Fulfilment; Launch |
| writing | `content-engine` | 5 | Strategy; Calendar; Produce; Distribute; Measure and iterate |
| plan | `personal-operations` | 5 | Baseline; Design routines; Execute; Review; Escalate |
| automation | `engine-operations` | 6 | Provision; Compose; Automate; Sources and auth; Author playbooks; Retire |

## C. Cheat sheet

```powershell
$sdd = python "$env:USERPROFILE\.config\kilo\skills\sdd-engine\scripts\sdd.py"

$sdd init . --here --integration kilocode --script ps
$sdd feature new "Build X" --slug x
$sdd template resolve spec-template --raw

$sdd extension add bug
$sdd preset add lean
$sdd bundle install bugfix
$sdd workflow run speckit --input spec="Build X"

$sdd playbook list --domain software
$sdd playbook start product-zero-to-one --path . --param product="X" --param stack="Python"
$sdd playbook gate product-zero-to-one --item c1="proof"
$sdd playbook next product-zero-to-one

$sdd plan "$env:SDD_PLANS\route-a-plan-2026" init --vault "$env:SDD_PLANS\career"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" today
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" tick p01-w01-t1 --evidence "proof"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" close --shipped "done"
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" week
$sdd plan "$env:SDD_PLANS\route-a-plan-2026" gate 1

$sdd artifact list
$sdd doctor
```
