"""Generate the playbook catalog (JSON) and reference document."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "playbooks"
ASSETS.mkdir(parents=True, exist_ok=True)

STANDARDS = {
    "engineering": "Tests, CI, lint, type checks, coverage thresholds, reproducible builds",
    "security": "OWASP ASVS, SLSA, OpenSSF Scorecard/OSPS, SBOM, secrets hygiene",
    "operability": "SLI/SLO, structured logs, metrics, traces, health checks, runbooks, PRR",
    "documentation": "README, ADRs, runbook, changelog, user guide",
    "release": "SemVer, changelog, staged rollout, rollback, smoke tests",
    "maintenance": "Owner, upgrade policy, deprecation, post-launch review",
    "editorial": "Two-source rule, fact-check pass, plain language, accessibility, 2i review",
    "research": "A-priori protocol, search log, inclusion criteria, count flow, confidence",
    "consulting": "Charter, scope/exclusions, acceptance criteria, RAID, handover test",
    "data": "Reproducible splits, baseline, evaluation suite, model card, drift monitoring",
    "career": "3-5 projects with problem/decision/shipped/docs; STAR evidence",
}


def G(*criteria, evidence=("link", "artifact")):
    return {"criteria": list(criteria), "evidence": list(evidence)}


def stage(sid, name, modes, engine, artifacts, gate, standards, note=""):
    return {
        "id": sid,
        "name": name,
        "modes": modes,
        "engine": engine,
        "artifacts": artifacts,
        "gate": gate,
        "standards": standards,
        "note": note,
    }


P = []

P.append(
    {
        "id": "product-zero-to-one",
        "domain": "software",
        "name": "Product Zero-to-One",
        "purpose": "Take a new product from validated problem to a released, operable v1.",
        "outcomes": [
            "Spec and plan committed",
            "Working v1 with tests and CI",
            "Release with rollback and runbook",
        ],
        "parameters": [
            {
                "key": "product",
                "question": "What is the product and who is it for?",
                "required": True,
            },
            {
                "key": "stack",
                "question": "Language, framework, data store, hosting?",
                "required": True,
            },
            {
                "key": "constraints",
                "question": "Budget, deadline, compliance or platform constraints?",
                "required": False,
            },
        ],
        "stages": [
            stage(
                "validate",
                "Validate the problem",
                ["assess-intake", "assess-research", "assess-decide"],
                ["design research with citations", "record go/kill"],
                [".specify/assessments/<slug>/decision.md"],
                G(
                    "Problem is evidenced, not assumed",
                    "At least two independent sources",
                    "Go/kill recorded",
                ),
                ["research"],
            ),
            stage(
                "constitution",
                "Set engineering constitution",
                ["constitution"],
                ["write principles: quality, security, ops, docs"],
                [".specify/memory/constitution.md"],
                G("4-6 specific principles", "Governance stated"),
                ["engineering", "security"],
            ),
            stage(
                "specify",
                "Specify v1",
                ["specify", "clarify"],
                ["feature new <product>", "answer ambiguity questions"],
                ["specs/001-*/spec.md", "checklists/requirements.md"],
                G(
                    "Acceptance criteria measurable",
                    "Edge cases defined",
                    "No unresolved ambiguity",
                ),
                ["engineering"],
            ),
            stage(
                "design",
                "Plan and shape tasks",
                ["plan", "checklist", "tasks", "analyze"],
                ["plan template", "custom checklists", "task breakdown"],
                ["plan.md", "data-model.md", "contracts/", "tasks.md"],
                G(
                    "Architecture and stack approved",
                    "Constitution check passes",
                    "No orphan tasks",
                ),
                ["engineering", "security"],
            ),
            stage(
                "build",
                "Build and converge",
                ["implement", "converge", "bug"],
                ["phase-scoped implementation", "convergence loop"],
                ["code", "tests", "tasks.md convergence block"],
                G("All tasks complete", "Tests pass", "Converged with no appended tasks"),
                ["engineering"],
            ),
            stage(
                "harden",
                "Harden for production",
                ["security-review", "deploy"],
                ["ASVS/SLSA review", "SBOM", "deployment plan", "rollback"],
                ["security-review.md", "release-plan.md", "runbook.md"],
                G("No unresolved high findings", "Rollback rehearsed", "Secrets and deps reviewed"),
                ["security", "operability"],
            ),
            stage(
                "release",
                "Release and operate",
                ["deploy", "operate", "postmortem"],
                ["release checklist", "SLOs and alerts", "post-launch review"],
                ["CHANGELOG.md", "SLO.md", "post-launch-review.md"],
                G("Smoke tests pass", "SLOs and alerts live", "Rollback tested"),
                ["release", "operability", "maintenance"],
            ),
        ],
        "next": ["launch-gtm", "micro-saas", "security-hardening"],
    }
)

P.append(
    {
        "id": "production-feature",
        "domain": "software",
        "name": "Production Feature",
        "purpose": "Ship one significant feature into an existing production codebase safely.",
        "outcomes": [
            "Spec-anchored implementation",
            "Tests and CI green",
            "Release and rollback evidence",
        ],
        "parameters": [
            {"key": "feature", "question": "What feature and which repo?", "required": True},
            {
                "key": "risk",
                "question": "What can break: money, data, auth, availability?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "baseline",
                "Baseline and risk",
                ["status", "analyze"],
                ["read repo state", "risk note"],
                ["risk-note.md"],
                G("Affected paths identified", "Risk class recorded"),
                ["engineering"],
            ),
            stage(
                "specify",
                "Specify and clarify",
                ["specify", "clarify"],
                ["write spec", "resolve ambiguity"],
                ["specs/00N-*/spec.md"],
                G("Acceptance criteria", "Edge cases", "Non-goals"),
                ["engineering"],
            ),
            stage(
                "plan",
                "Plan, checklist, tasks",
                ["plan", "checklist", "tasks", "analyze"],
                ["design", "task breakdown", "consistency pass"],
                ["plan.md", "tasks.md", "checklists/"],
                G("Constitution check", "Traceability complete"),
                ["engineering", "security"],
            ),
            stage(
                "build",
                "Implement",
                ["implement"],
                ["phase-scoped work", "tests"],
                ["code", "tests"],
                G("Tests added for new logic", "No unrelated changes"),
                ["engineering"],
            ),
            stage(
                "verify",
                "Verify",
                ["bug-test", "converge", "security-review"],
                ["regression tests", "convergence", "focused security review"],
                ["test evidence", "converge result"],
                G("Reproduction passes", "No critical findings"),
                ["engineering", "security"],
            ),
            stage(
                "release",
                "Release",
                ["deploy", "operate"],
                ["staged rollout", "smoke", "rollback"],
                ["release notes", "rollback plan"],
                G("CI green", "Smoke passes", "Rollback ready"),
                ["release", "operability"],
            ),
        ],
        "next": ["incident-remediation", "launch-gtm"],
    }
)

P.append(
    {
        "id": "micro-saas",
        "domain": "business",
        "name": "Micro-SaaS Business",
        "purpose": "Build and launch a small paid product with pricing, distribution and operations.",
        "outcomes": [
            "Validated offer and pricing",
            "Working product",
            "Payment path and launch assets",
        ],
        "parameters": [
            {"key": "idea", "question": "What is the product and who pays?", "required": True},
            {"key": "price", "question": "Target price and billing model?", "required": True},
            {
                "key": "market",
                "question": "Primary market and acquisition channel?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "validate",
                "Validate demand",
                ["assess"],
                ["research buyers, alternatives, willingness to pay"],
                ["decision.md"],
                G("Paid signal or strong proxy", "Competitor gap named"),
                ["research"],
            ),
            stage(
                "offer",
                "Define offer and pricing",
                ["assess-shape", "assess-decide"],
                ["positioning, tiers, guarantees, costs"],
                ["offer.md", "pricing.md"],
                G("Unit economics positive", "Offer testable in one sentence"),
                ["consulting"],
            ),
            stage(
                "build",
                "Build the product",
                ["constitution", "specify", "plan", "tasks", "implement", "converge"],
                ["scoped MVP"],
                ["specs/001-*", "code", "tests"],
                G("MVP acceptance met", "Billing tested"),
                ["engineering", "security"],
            ),
            stage(
                "launch",
                "Launch",
                ["publish", "deploy"],
                ["landing page, demo, onboarding, terms"],
                ["launch-pack.md"],
                G("Payment works end to end", "Support channel live"),
                ["release"],
            ),
            stage(
                "operate",
                "Operate",
                ["operate", "metrics"],
                ["SLOs, alerts, support, churn metrics"],
                ["runbook.md", "metrics ledger"],
                G("Incident path defined", "Metrics reviewed weekly"),
                ["operability", "maintenance"],
            ),
            stage(
                "review",
                "Post-launch review",
                ["postmortem", "assess-decide"],
                ["retro, pricing review, roadmap"],
                ["review.md"],
                G("Churn and conversion analyzed", "Next bet chosen"),
                ["maintenance"],
            ),
        ],
        "next": ["launch-gtm", "data-ml-system"],
    }
)

P.append(
    {
        "id": "open-source-tool",
        "domain": "software",
        "name": "Open-Source Tool",
        "purpose": "Ship a CLI, library or dev tool with docs, releases and community surface.",
        "outcomes": [
            "Stable public API",
            "Docs and examples",
            "Versioned release and issue templates",
        ],
        "parameters": [
            {"key": "tool", "question": "What tool and who is the user?", "required": True},
            {"key": "license", "question": "License and governance model?", "required": True},
        ],
        "stages": [
            stage(
                "specify",
                "Specify the interface",
                ["specify", "plan"],
                ["CLI/API contract, non-goals"],
                ["spec.md", "plan.md"],
                G("Public surface named", "Compatibility policy"),
                ["engineering"],
            ),
            stage(
                "build",
                "Build and test",
                ["implement", "converge"],
                ["implementation, fixtures, tests"],
                ["code", "tests"],
                G("Tests cover failure paths", "Cross-platform check"),
                ["engineering"],
            ),
            stage(
                "docs",
                "Document",
                ["editorial-review", "doc"],
                ["README, usage, examples, ADR"],
                ["README.md", "docs/"],
                G("Stranger can install and run", "Examples tested"),
                ["documentation", "editorial"],
            ),
            stage(
                "release",
                "Release",
                ["deploy", "publish"],
                ["SemVer, changelog, artifacts, provenance"],
                ["CHANGELOG.md", "release notes"],
                G("Tag and artifacts verified", "Install path tested"),
                ["release", "security"],
            ),
            stage(
                "community",
                "Community surface",
                ["publish", "case-study"],
                ["issue templates, contributing, security policy"],
                ["CONTRIBUTING.md", "SECURITY.md"],
                G("Contribution path documented", "Triage policy"),
                ["maintenance"],
            ),
            stage(
                "maintain",
                "Maintain",
                ["operate", "postmortem"],
                ["release cadence, deprecation, upgrade notes"],
                ["MAINTENANCE.md"],
                G("Owner named", "Upgrade policy written"),
                ["maintenance"],
            ),
        ],
        "next": ["launch-gtm", "security-hardening"],
    }
)

P.append(
    {
        "id": "automation-internal-tool",
        "domain": "automation",
        "name": "Automation / Internal Tool",
        "purpose": "Replace a manual process with a reliable, documented automation.",
        "outcomes": ["Automated flow", "Failure handling", "Handover and maintenance notes"],
        "parameters": [
            {
                "key": "process",
                "question": "Which manual process, how often, how long?",
                "required": True,
            },
            {"key": "inputs", "question": "Inputs, outputs, systems and owners?", "required": True},
        ],
        "stages": [
            stage(
                "baseline",
                "Measure the process",
                ["status", "assess-intake"],
                ["time, errors, volume"],
                ["baseline.md"],
                G("Baseline measured", "Success metric agreed"),
                ["engineering"],
            ),
            stage(
                "specify",
                "Specify",
                ["specify", "plan"],
                ["inputs, outputs, failure modes"],
                ["spec.md", "plan.md"],
                G("Idempotency defined", "Failure handling specified"),
                ["engineering"],
            ),
            stage(
                "build",
                "Build",
                ["implement"],
                ["script/pipeline, logging"],
                ["code", "logs"],
                G("Dry run works", "Logs structured"),
                ["engineering", "operability"],
            ),
            stage(
                "verify",
                "Verify",
                ["bug-test", "converge"],
                ["replay real cases, edge cases"],
                ["test evidence"],
                G("Real cases pass", "Edge cases handled"),
                ["engineering"],
            ),
            stage(
                "handover",
                "Handover",
                ["editorial-review", "doc"],
                ["runbook, ownership, alerts"],
                ["runbook.md"],
                G("Owner can run it without you", "Restore/rollback steps"),
                ["documentation", "operability"],
            ),
            stage(
                "maintain",
                "Maintain",
                ["operate", "postmortem"],
                ["review failures, drift, cost"],
                ["maintenance.md"],
                G("Review cadence", "Deprecation path"),
                ["maintenance"],
            ),
        ],
        "next": ["data-ml-system", "production-feature"],
    }
)

P.append(
    {
        "id": "data-ml-system",
        "domain": "data",
        "name": "Data / ML System",
        "purpose": "Move a model or analysis pipeline from experiment to monitored production.",
        "outcomes": [
            "Reproducible data and experiments",
            "Evaluation suite and thresholds",
            "Model card and monitoring",
        ],
        "parameters": [
            {
                "key": "task",
                "question": "Prediction/analysis task and decision it supports?",
                "required": True,
            },
            {
                "key": "data",
                "question": "Data sources, labels, volume and permission?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "frame",
                "Frame and baseline",
                ["assess-define", "specify"],
                ["decision, metric, baseline"],
                ["problem.md", "spec.md"],
                G("Metric and threshold fixed", "Baseline exists"),
                ["data"],
            ),
            stage(
                "data",
                "Data and splits",
                ["plan", "implement"],
                ["provenance, schema, train/val/test"],
                ["data-card.md"],
                G("Leakage checked", "Splits reproducible"),
                ["data"],
            ),
            stage(
                "experiment",
                "Experiment",
                ["implement"],
                ["tracked runs, evaluation routine"],
                ["experiments.md"],
                G("Every run tracked", "Eval routine fixed"),
                ["data"],
            ),
            stage(
                "evaluate",
                "Evaluate",
                ["checklist", "analyze", "bug-test"],
                ["holdout, slices, bias, robustness"],
                ["evaluation.md"],
                G("Thresholds met on holdout", "Slice analysis done"),
                ["data", "security"],
            ),
            stage(
                "deploy",
                "Deploy",
                ["deploy", "security-review"],
                ["serving, latency, rollback, model card"],
                ["model-card.md", "release-plan.md"],
                G("Staging parity", "Rollback ready"),
                ["release", "security"],
            ),
            stage(
                "monitor",
                "Monitor",
                ["operate", "postmortem"],
                ["drift, quality, alerts, retraining"],
                ["monitoring.md"],
                G("Drift alerts", "Retraining path"),
                ["operability", "maintenance"],
            ),
        ],
        "next": ["production-feature", "launch-gtm"],
    }
)

P.append(
    {
        "id": "security-hardening",
        "domain": "security",
        "name": "Security Hardening",
        "purpose": "Review and harden an existing system against recognized baselines.",
        "outcomes": ["Threat model", "ASVS/supply-chain findings", "Remediation and verification"],
        "parameters": [
            {
                "key": "system",
                "question": "Which system and what data does it handle?",
                "required": True,
            },
            {"key": "level", "question": "ASVS level and threat sensitivity?", "required": True},
        ],
        "stages": [
            stage(
                "model",
                "Threat model",
                ["security-review"],
                ["assets, actors, trust boundaries, abuse cases"],
                ["threat-model.md"],
                G("Assets and actors listed", "Top risks ranked"),
                ["security"],
            ),
            stage(
                "assess",
                "Assess",
                ["security-review"],
                ["ASVS, secrets, deps, SBOM, scorecard"],
                ["security-review.md"],
                G("Baseline controls checked", "Findings severity-rated"),
                ["security"],
            ),
            stage(
                "remediate",
                "Remediate",
                ["implement", "bug"],
                ["fixes with tests"],
                ["code", "tests"],
                G("Critical/high fixed or accepted", "Tests added"),
                ["engineering", "security"],
            ),
            stage(
                "verify",
                "Verify",
                ["bug-test", "security-review"],
                ["retest, regression"],
                ["verification.md"],
                G("Findings retested", "No regressions"),
                ["security"],
            ),
            stage(
                "operate",
                "Operate",
                ["operate", "doc"],
                ["monitoring, rotation, incident runbook"],
                ["runbook.md"],
                G("Incident path tested", "Rotation policy"),
                ["operability", "maintenance"],
            ),
        ],
        "next": ["incident-remediation", "production-feature"],
    }
)

P.append(
    {
        "id": "incident-remediation",
        "domain": "security",
        "name": "Incident / Bug Remediation",
        "purpose": "Resolve a production incident or serious bug with evidence and a postmortem.",
        "outcomes": ["Scoped fix", "Verified symptom", "Regression test and postmortem"],
        "parameters": [
            {
                "key": "report",
                "question": "Paste the incident/bug report and impact",
                "required": True,
            },
            {"key": "slug", "question": "Short kebab-case slug", "required": True},
        ],
        "stages": [
            stage(
                "assess",
                "Assess",
                ["bug-assess"],
                ["cause hypothesis, blast radius, repro"],
                [".specify/bugs/<slug>/assessment.md"],
                G("Reproduction recorded", "Severity assigned"),
                ["engineering"],
            ),
            stage(
                "contain",
                "Contain",
                ["deploy"],
                ["feature flag, rollback or mitigation"],
                ["containment.md"],
                G("Impact stopped or bounded", "Decision recorded"),
                ["operability"],
            ),
            stage(
                "fix",
                "Fix",
                ["bug-fix"],
                ["minimal change, regression test"],
                ["fix.md", "code"],
                G("Scope matches assessment", "Regression test added"),
                ["engineering"],
            ),
            stage(
                "verify",
                "Verify",
                ["bug-test"],
                ["reproduction + tests"],
                ["test.md"],
                G("Reproduction passes", "No new failures"),
                ["engineering"],
            ),
            stage(
                "postmortem",
                "Postmortem",
                ["postmortem"],
                ["timeline, causes, actions"],
                ["postmortem.md"],
                G("Contributing causes named", "Actions owned and dated"),
                ["maintenance"],
            ),
        ],
        "next": ["security-hardening", "operate"],
    }
)

P.append(
    {
        "id": "research-brief",
        "domain": "research",
        "name": "Research Brief",
        "purpose": "Produce a defensible, cited evidence brief for a decision.",
        "outcomes": ["Protocol and search log", "Screened evidence", "Synthesis with confidence"],
        "parameters": [
            {
                "key": "question",
                "question": "Exact decision question and audience?",
                "required": True,
            },
            {
                "key": "depth",
                "question": "Quick scan, standard brief, or deep review?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "protocol",
                "Question and protocol",
                ["assess-define"],
                ["PICO-style question, scope, inclusion"],
                ["protocol.md"],
                G("Question testable", "Inclusion criteria fixed"),
                ["research"],
            ),
            stage(
                "search",
                "Search",
                ["research"],
                ["queries, sources, dates, counts"],
                ["search-log.md"],
                G("Search reproducible", "At least two source types"),
                ["research"],
            ),
            stage(
                "screen",
                "Screen and appraise",
                ["assess-research"],
                ["include/exclude, quality"],
                ["evidence-table.md"],
                G("Exclusion reasons recorded", "Quality appraised"),
                ["research"],
            ),
            stage(
                "synthesize",
                "Synthesize",
                ["assess-shape", "assess-decide"],
                ["findings, conflicts, confidence"],
                ["brief.md"],
                G("Claims cited", "Conflicts and gaps stated"),
                ["research", "editorial"],
            ),
            stage(
                "review",
                "Editorial review",
                ["editorial-review"],
                ["fact-check, plain language"],
                ["review.md"],
                G("Two-source rule met", "Independent review pass"),
                ["editorial"],
            ),
            stage(
                "publish",
                "Publish",
                ["publish", "doc"],
                ["formatted deliverable and archive"],
                ["final.md", "final.pdf"],
                G("Version and date recorded", "Sources archived"),
                ["editorial"],
            ),
        ],
        "next": ["longform-guide", "consulting-engagement", "launch-gtm"],
    }
)

P.append(
    {
        "id": "longform-guide",
        "domain": "writing",
        "name": "Long-form Guide / Course",
        "purpose": "Produce a substantial teaching document or course with editorial and accessibility gates.",
        "outcomes": ["Audience and outline", "Draft with examples", "Edited, accessible final"],
        "parameters": [
            {"key": "topic", "question": "Topic, audience, outcome and length?", "required": True},
            {
                "key": "format",
                "question": "Markdown, PDF, course modules, or all?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "frame",
                "Frame",
                ["assess-define"],
                ["audience, outcome, prerequisites, scope"],
                ["brief.md"],
                G("Outcome testable", "Non-goals stated"),
                ["editorial"],
            ),
            stage(
                "outline",
                "Outline",
                ["plan"],
                ["sections, exercises, examples"],
                ["outline.md"],
                G("One idea per section", "Exercises mapped"),
                ["editorial"],
            ),
            stage(
                "draft",
                "Draft",
                ["implement"],
                ["sections with examples"],
                ["draft.md"],
                G("Every claim sourced or labelled", "Examples run"),
                ["editorial", "research"],
            ),
            stage(
                "edit",
                "Edit",
                ["editorial-review"],
                ["structure, clarity, consistency"],
                ["review.md"],
                G("Plain language pass", "Two-source rule", "Accessibility checked"),
                ["editorial"],
            ),
            stage(
                "design",
                "Design",
                ["doc"],
                ["tables, diagrams, PDF"],
                ["final.md", "final.pdf"],
                G("Renders correctly", "Alt text present"),
                ["editorial"],
            ),
            stage(
                "publish",
                "Publish",
                ["publish", "case-study"],
                ["release and distribution"],
                ["published.md"],
                G("Version and changelog", "Distribution links verified"),
                ["release"],
            ),
        ],
        "next": ["launch-gtm", "open-source-tool"],
    }
)

P.append(
    {
        "id": "consulting-engagement",
        "domain": "business",
        "name": "Consulting Engagement",
        "purpose": "Run a paid engagement from discovery to handover without scope or payment surprises.",
        "outcomes": ["Signed scope with exclusions", "Delivery artifacts", "Handover and closure"],
        "parameters": [
            {"key": "client", "question": "Client, sponsor and decision-maker?", "required": True},
            {"key": "problem", "question": "Problem, outcome and constraints?", "required": True},
            {
                "key": "fee",
                "question": "Fee model, payment terms and start date?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "discovery",
                "Discovery",
                ["assess-intake", "assess-research"],
                ["stakeholders, baseline, constraints"],
                ["discovery.md"],
                G("Problem and success metric agreed", "Decision-maker named"),
                ["consulting"],
            ),
            stage(
                "proposal",
                "Proposal",
                ["proposal"],
                ["scope, exclusions, deliverables, price, risks"],
                ["proposal.md"],
                G("Acceptance criteria per deliverable", "Exclusions explicit"),
                ["consulting"],
            ),
            stage(
                "contract",
                "Contract",
                ["proposal"],
                ["SOW, payment terms, change process"],
                ["sow.md"],
                G("Signed before work", "Change and termination process"),
                ["consulting"],
            ),
            stage(
                "mobilize",
                "Mobilize",
                ["doc"],
                ["charter, RAID, cadence, access"],
                ["charter.md", "raid.md"],
                G("Roles and cadence agreed", "Access and data rules"),
                ["consulting"],
            ),
            stage(
                "deliver",
                "Deliver",
                ["implement", "checklist"],
                ["work products, reviews, status"],
                ["deliverables/", "status-reports/"],
                G("Acceptance per deliverable", "Risks current"),
                ["consulting"],
            ),
            stage(
                "handover",
                "Handover",
                ["editorial-review", "doc"],
                ["files, training, open actions"],
                ["handover.md"],
                G("Client can operate it", "Open items owned"),
                ["consulting", "maintenance"],
            ),
            stage(
                "close",
                "Close",
                ["postmortem", "case-study"],
                ["retro, invoice, case study"],
                ["closure.md", "case-study.md"],
                G("Final payment", "Lessons recorded"),
                ["consulting"],
            ),
        ],
        "next": ["proposal-tender", "case-study", "launch-gtm"],
    }
)

P.append(
    {
        "id": "proposal-tender",
        "domain": "business",
        "name": "Proposal / Tender Response",
        "purpose": "Respond to an RFP or write a high-win proposal with pricing and risk.",
        "outcomes": ["Requirement matrix", "Solution and price", "Submission-ready proposal"],
        "parameters": [
            {
                "key": "buyer",
                "question": "Who is the buyer and what is the deadline?",
                "required": True,
            },
            {
                "key": "requirements",
                "question": "Where are the requirements/scope?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "parse",
                "Parse requirements",
                ["assess-intake"],
                ["requirement matrix, evaluation criteria"],
                ["matrix.md"],
                G("Every requirement mapped", "Scoring criteria known"),
                ["consulting"],
            ),
            stage(
                "solution",
                "Shape solution",
                ["assess-shape"],
                ["approach, team, timeline"],
                ["solution.md"],
                G("Approach answers criteria", "Assumptions listed"),
                ["consulting"],
            ),
            stage(
                "price",
                "Price",
                ["proposal"],
                ["cost model, margin, options"],
                ["pricing.md"],
                G("Margin acceptable", "Options priced"),
                ["consulting"],
            ),
            stage(
                "risk",
                "Risk and compliance",
                ["security-review", "checklist"],
                ["risks, dependencies, compliance"],
                ["risk.md"],
                G("Knock-out risks addressed", "Compliance evidence"),
                ["consulting", "security"],
            ),
            stage(
                "submit",
                "Submit",
                ["editorial-review", "doc"],
                ["final proposal and appendix"],
                ["proposal.pdf"],
                G("Requirement coverage complete", "Editorial pass"),
                ["editorial"],
            ),
        ],
        "next": ["consulting-engagement", "production-feature"],
    }
)

P.append(
    {
        "id": "career-evidence-pack",
        "domain": "career",
        "name": "Career Evidence Pack",
        "purpose": "Turn shipped work into a portfolio, case studies, CV and interview evidence.",
        "outcomes": [
            "3-5 strong project stories",
            "Portfolio and CV",
            "Application and interview kit",
        ],
        "parameters": [
            {
                "key": "target",
                "question": "Target roles, market and salary band?",
                "required": True,
            },
            {
                "key": "assets",
                "question": "What shipped work exists to draw from?",
                "required": True,
            },
        ],
        "stages": [
            stage(
                "inventory",
                "Inventory evidence",
                ["assess-intake"],
                ["projects, metrics, references"],
                ["inventory.md"],
                G("Every claim has proof", "Gaps named"),
                ["career"],
            ),
            stage(
                "stories",
                "Write case studies",
                ["case-study"],
                ["problem, decision, build, outcome"],
                ["case-studies/"],
                G("Four signals present", "Measured outcome"),
                ["career", "editorial"],
            ),
            stage(
                "portfolio",
                "Portfolio",
                ["publish", "doc"],
                ["site or PDF, 3-5 projects"],
                ["portfolio.md"],
                G("Loads on mobile", "Links live"),
                ["career", "editorial"],
            ),
            stage(
                "cv",
                "CV and profiles",
                ["doc"],
                ["CV, LinkedIn, GitHub README"],
                ["cv.md"],
                G("Tailored to target", "Consistent dates"),
                ["career"],
            ),
            stage(
                "apply",
                "Applications",
                ["research", "doc"],
                ["pipeline, tailored letters"],
                ["pipeline.md"],
                G("Volume and quality targets", "Conversion tracked"),
                ["career"],
            ),
            stage(
                "interview",
                "Interview",
                ["case-study"],
                ["STAR stories, questions, drills"],
                ["interview-prep.md"],
                G("Stories rehearsed", "Evidence at hand"),
                ["career"],
            ),
        ],
        "next": ["launch-gtm", "consulting-engagement"],
    }
)

P.append(
    {
        "id": "plan-execution",
        "domain": "plan",
        "name": "Long-Horizon Plan Execution",
        "purpose": "Execute a phased plan (Route A / Pathway / Wealth) day by day with gates and reviews.",
        "outcomes": [
            "Imported plan state",
            "Daily execution with evidence",
            "Phase gates and reviews",
        ],
        "parameters": [
            {"key": "folder", "question": "Plan folder path", "required": True},
            {
                "key": "vault",
                "question": "Vault path (default career-research\\career)",
                "required": False,
            },
        ],
        "stages": [
            stage(
                "import",
                "Import plan",
                ["plan-init"],
                ["plan init <folder> --vault <path>"],
                [".sdd/plan.json", ".sdd/state.json"],
                G("Phases/weeks/tasks parsed", "Checkboxes and projects found"),
                ["career"],
            ),
            stage(
                "days",
                "Generate day packs",
                ["today"],
                ["plan days --phase 1"],
                [".sdd/days/", ".sdd/context/current.md"],
                G("Day packs exist", "Context under 2 KB"),
                ["career"],
            ),
            stage(
                "execute",
                "Execute days",
                ["today", "close"],
                ["plan today", "tick with evidence", "close"],
                [".sdd/daily/"],
                G("Every tick has evidence", "Daily log written"),
                ["career"],
            ),
            stage(
                "week",
                "Weekly review",
                ["week", "metrics"],
                ["plan week", "metrics set"],
                [".sdd/weeks/"],
                G("Metrics recorded", "Next week set"),
                ["career"],
            ),
            stage(
                "month",
                "Monthly checkpoint",
                ["month"],
                ["plan month"],
                [".sdd/months/"],
                G("Progress and decisions reviewed", "Constraints named"),
                ["career"],
            ),
            stage(
                "gate",
                "Phase gate",
                ["gate"],
                ["plan gate <n> with evidence"],
                [".sdd/gates/"],
                G("Criteria evidenced", "Decision recorded"),
                ["career"],
            ),
        ],
        "next": ["career-evidence-pack", "plan-execution"],
    }
)

P.append(
    {
        "id": "launch-gtm",
        "domain": "business",
        "name": "Launch / Go-to-Market",
        "purpose": "Launch a product, service or profile with assets, channels and measurement.",
        "outcomes": ["Positioning and assets", "Channel plan", "Launch and post-launch review"],
        "parameters": [
            {"key": "thing", "question": "What is launching and for whom?", "required": True},
            {"key": "channel", "question": "Primary channels and budget?", "required": True},
        ],
        "stages": [
            stage(
                "position",
                "Position",
                ["assess-define", "assess-shape"],
                ["audience, promise, proof, objections"],
                ["positioning.md"],
                G("One-sentence promise", "Proof assets named"),
                ["consulting"],
            ),
            stage(
                "assets",
                "Assets",
                ["publish", "doc"],
                ["landing page, demo, posts, emails"],
                ["launch-pack.md"],
                G("Claims evidence-backed", "Links tested"),
                ["editorial"],
            ),
            stage(
                "channels",
                "Channels",
                ["plan"],
                ["channel plan, cadence, owners"],
                ["channel-plan.md"],
                G("Channel-specific asset per channel", "Effort budget"),
                ["consulting"],
            ),
            stage(
                "launch",
                "Launch",
                ["publish"],
                ["publish, announce, respond"],
                ["launch-log.md"],
                G("All links verified", "Support path live"),
                ["release"],
            ),
            stage(
                "measure",
                "Measure",
                ["metrics", "operate"],
                ["traffic, conversion, revenue, churn"],
                ["metrics.md"],
                G("Baseline and target", "Instrumentation working"),
                ["operability"],
            ),
            stage(
                "review",
                "Post-launch review",
                ["postmortem", "assess-decide"],
                ["what worked, what next"],
                ["review.md"],
                G("Decision on next bet", "Lessons recorded"),
                ["maintenance"],
            ),
        ],
        "next": ["micro-saas", "career-evidence-pack"],
    }
)

P.append(
    {
        "id": "venture-validation",
        "domain": "business",
        "name": "Venture Validation",
        "purpose": "Decide whether an idea deserves build investment, with evidence and a kill option.",
        "outcomes": ["Market evidence", "Unit economics", "Go / pivot / kill decision"],
        "parameters": [
            {"key": "idea", "question": "The idea, customer and why now?", "required": True},
            {"key": "budget", "question": "Time and money you would risk?", "required": True},
        ],
        "stages": [
            stage(
                "intake",
                "Intake",
                ["assess-intake"],
                ["claim, audience, success test"],
                ["intake.md"],
                G("Claim falsifiable", "Audience named"),
                ["research"],
            ),
            stage(
                "market",
                "Market evidence",
                ["assess-research", "research"],
                ["demand, competitors, pricing"],
                ["research.md"],
                G("Two independent sources per claim", "Against-case included"),
                ["research"],
            ),
            stage(
                "economics",
                "Unit economics",
                ["assess-shape"],
                ["CAC, price, margin, payback"],
                ["economics.md"],
                G("Assumptions explicit", "Sensitivity checked"),
                ["consulting"],
            ),
            stage(
                "decision",
                "Decision",
                ["assess-decide"],
                ["scorecard and verdict"],
                ["decision.md"],
                G("Go/kill with reasons", "Kill criteria pre-written"),
                ["consulting"],
            ),
            stage(
                "handoff",
                "Handoff",
                ["plan"],
                ["next playbook and first milestone"],
                ["handoff.md"],
                G("Chosen playbook", "First gate criteria"),
                ["consulting"],
            ),
        ],
        "next": ["product-zero-to-one", "micro-saas", "consulting-engagement"],
    }
)

catalog = {
    "schema_version": "1.0",
    "engine_version": "1.0.0",
    "standards": STANDARDS,
    "playbooks": P,
}
(ASSETS / "catalog.json").write_text(json.dumps(catalog, indent=2), encoding="utf-8")

# markdown reference
lines = [
    "# Playbook Catalog",
    "",
    "End-to-end, stage-gated workflows. Every stage ends with a gate; no stage starts until the",
    "previous gate is passed with evidence. Select via `/sdd-engine` → **Start a playbook**.",
    "",
    "## Composition",
    "",
    "Canonical chains:",
    "",
]
for pb in P:
    if pb.get("next"):
        lines.append(f"- **{pb['name']}** → {', '.join(pb['next'])}")
lines += ["", "## Playbooks", ""]
for pb in P:
    lines += [
        f"### {pb['name']} (`{pb['id']}`)",
        "",
        f"**Domain:** {pb['domain']}  ",
        f"**Purpose:** {pb['purpose']}",
        "",
        f"**Outcomes:** {'; '.join(pb['outcomes'])}",
        "",
    ]
    if pb["parameters"]:
        lines.append(
            "**Parameters:** "
            + "; ".join(f"`{x['key']}` — {x['question']}" for x in pb["parameters"])
        )
        lines.append("")
    lines.append("| # | Stage | Modes | Artifacts | Gate |")
    lines.append("| --- | --- | --- | --- | --- |")
    for i, s in enumerate(pb["stages"], 1):
        lines.append(
            f"| {i} | {s['name']} | {', '.join('`'+m+'`' for m in s['modes'])} | "
            f"{'; '.join(s['artifacts'])} | {'; '.join(s['gate']['criteria'])} |"
        )
    lines.append("")
(ROOT / "references" / "playbooks.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

# workflow YAMLs
WF = ROOT / "assets" / "workflows"
for pb in P:
    d = WF / f"pb-{pb['id']}"
    d.mkdir(parents=True, exist_ok=True)
    steps = []
    for i, s in enumerate(pb["stages"], 1):
        steps.append(
            f"  - id: \"{s['id']}\"\n    command: \"sdd.{s['modes'][0]}\"\n"
            f"    input:\n      args: \"complete stage {s['name']} for the {pb['name']} playbook\""
        )
        steps.append(
            f"  - id: \"gate-{s['id']}\"\n    type: gate\n"
            f"    verdict_input: \"{pb['id'].replace('-', '_')}_{s['id']}_verdict\"\n"
            f"    message: \"Gate {i}: {s['name']}. Check evidence: {'; '.join(s['gate']['criteria'])}\"\n"
            f"    options: [approve, reject]\n    on_reject: abort"
        )
    yml = (
        f"schema_version: \"1.0\"\nworkflow:\n  id: \"pb-{pb['id']}\"\n"
        f"  name: \"Playbook: {pb['name']}\"\n  version: \"1.0.0\"\n"
        f"  description: \"{pb['purpose']}\"\nsteps:\n" + "\n".join(steps) + "\n"
    )
    (d / "workflow.yml").write_text(yml, encoding="utf-8")

print(f"playbooks={len(P)} stages={sum(len(p['stages']) for p in P)}")
