"""Build catalog 2.0: structured gates, setup/closeout, new domains, full feature reachability."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "playbooks"
CAT = ASSETS / "catalog.json"
old = json.loads(CAT.read_text(encoding="utf-8"))

STD = old["standards"]


def gate(*criteria, evidence=("link", "file", "output")):
    return {
        "items": [
            {"id": f"c{i}", "criterion": c, "evidence": list(evidence), "mandatory": True}
            for i, c in enumerate(criteria, 1)
        ]
    }


def st(sid, name, modes, engine, artifacts, gate_obj, standards, features=None, note=""):
    return {
        "id": sid,
        "name": name,
        "modes": modes,
        "engine": engine,
        "artifacts": artifacts,
        "gate": gate_obj,
        "standards": standards,
        "engine_features": features or [],
        "note": note,
    }


SETUP = {
    "software": st(
        "setup",
        "Set up the workspace",
        ["init", "feature", "status", "template"],
        ["init . --script ps", "feature new <name>", "template resolve plan-template"],
        [".specify/state.json", ".specify/templates/", "specs/"],
        gate("Project initialized", "Active feature recorded", "Template stack resolves"),
        ["engineering"],
        ["init", "integration", "template", "artifact"],
    ),
    "plan": st(
        "setup",
        "Set up the plan workspace",
        ["plan-init", "plan-status", "portfolio"],
        ["plan init <folder> --vault <path>", "plan status", "portfolio list"],
        [".sdd/plan.json", ".sdd/state.json"],
        gate("Plan imported", "Cursor and projects recorded"),
        ["career"],
        ["plan-init", "plan-status", "portfolio"],
    ),
    "other": st(
        "setup",
        "Set up the workspace",
        ["status", "assess-intake", "doc"],
        ["confirm environment and constraints"],
        ["workspace notes"],
        gate("Inputs and constraints recorded", "Owner and deadline named"),
        ["consulting"],
    ),
}

CLOSEOUT = st(
    "closeout",
    "Close out and hand over",
    ["doc", "artifact", "upgrade", "postmortem"],
    ["write runbook/changelog/decision log", "artifact list", "upgrade if managed"],
    ["README.md", "CHANGELOG.md", "decision-log.md", "artifact inventory"],
    gate("Documentation current", "Artifacts inventoried", "Lessons and follow-ups owned"),
    ["documentation", "maintenance", "release"],
    ["doc", "artifact", "upgrade", "uninstall", "postmortem"],
)


def transform(pb):
    domain = pb["domain"]
    setup = json.loads(json.dumps(SETUP.get(domain, SETUP["other"])))
    stages = [setup] + pb["stages"] + [json.loads(json.dumps(CLOSEOUT))]
    for stage in stages:
        if isinstance(stage["gate"], dict) and "criteria" in stage["gate"]:
            stage["gate"] = gate(*stage["gate"]["criteria"])
        stage["engine_features"] = list(
            dict.fromkeys(
                stage.get("engine_features", [])
                + [
                    m
                    for m in stage["modes"]
                    if m
                    in (
                        "extension",
                        "preset",
                        "bundle",
                        "catalog",
                        "auth",
                        "workflow",
                        "overlay",
                        "step",
                        "function",
                        "hooks",
                        "artifact",
                        "template",
                        "init",
                        "integration",
                        "upgrade",
                        "uninstall",
                        "doc",
                        "vault",
                        "portfolio",
                    )
                ]
            )
        )
    pb["stages"] = stages
    pb["version"] = "2.0.0"
    return pb


PLAYBOOKS = [transform(p) for p in old["playbooks"]]
_product = json.loads((ASSETS / "product-zero-to-one.json").read_text(encoding="utf-8"))
PLAYBOOKS = [p for p in PLAYBOOKS if p["id"] != _product["id"]]
PLAYBOOKS.insert(0, _product)
by_id = {p["id"]: p for p in PLAYBOOKS}


def add_stage(pid, stage, position=None):
    pb = by_id[pid]
    if position is None:
        pb["stages"].insert(len(pb["stages"]) - 1, stage)
    else:
        pb["stages"].insert(position, stage)


add_stage(
    "production-feature",
    st(
        "performance",
        "Performance and capacity",
        ["deploy", "operate"],
        ["define latency/throughput budgets", "load test", "capacity plan"],
        ["perf-budget.md", "load-test-report.md"],
        gate("Budgets met under peak", "Capacity headroom recorded"),
        ["operability"],
        ["deploy", "operate"],
    ),
)

add_stage(
    "open-source-tool",
    st(
        "community-growth",
        "Community and DevRel",
        ["publish", "case-study"],
        ["contribution funnel, events, advocacy"],
        ["COMMUNITY.md"],
        gate("Contribution path tested", "Response commitments stated"),
        ["maintenance"],
        ["publish"],
    ),
)

add_stage(
    "proposal-tender",
    st(
        "funder",
        "Grant and funder compliance",
        ["checklist", "proposal"],
        ["map funder criteria to evidence", "eligibility and co-funding"],
        ["funder-matrix.md"],
        gate("Eligibility proven", "Every criterion mapped"),
        ["consulting"],
        ["checklist"],
    ),
)

NEW = []

NEW.append(
    {
        "id": "mobile-app",
        "domain": "software",
        "name": "Mobile App Delivery",
        "purpose": "Ship a mobile app through store review with privacy, accessibility and release discipline.",
        "outcomes": [
            "Store-compliant build",
            "Device and accessibility evidence",
            "Staged rollout",
        ],
        "parameters": [
            {
                "key": "app",
                "question": "App, audience, platforms and monetisation?",
                "required": True,
            },
            {"key": "stores", "question": "Target stores and markets?", "required": True},
        ],
        "stages": [
            st(
                "specify",
                "Specify",
                ["specify", "plan"],
                ["scope, platforms, permissions"],
                ["spec.md", "plan.md"],
                gate("Platform scope fixed", "Permissions justified"),
                ["engineering"],
            ),
            st(
                "build",
                "Build",
                ["implement", "converge"],
                ["screens, offline/error states"],
                ["code", "tests"],
                gate("Core journeys work offline", "Tests pass"),
                ["engineering"],
            ),
            st(
                "quality",
                "Device and accessibility QA",
                ["bug-test", "editorial-review"],
                ["device matrix, VoiceOver/TalkBack, text scaling"],
                ["device-matrix.md", "a11y-report.md"],
                gate(
                    "Oldest and newest OS tested",
                    "Screen reader journeys pass",
                    "Touch targets and contrast pass",
                ),
                ["engineering", "editorial"],
            ),
            st(
                "privacy",
                "Privacy and store compliance",
                ["security-review"],
                ["privacy manifest, data safety, account deletion"],
                ["privacy-review.md"],
                gate("Declarations match collection", "Deletion path exists"),
                ["security"],
            ),
            st(
                "release",
                "Release",
                ["deploy", "publish"],
                ["signing, staged rollout, crash symbols"],
                ["release-plan.md"],
                gate(
                    "Signed and versioned", "Staged rollout set", "Crash reporting symbols uploaded"
                ),
                ["release"],
            ),
            st(
                "operate",
                "Operate",
                ["operate", "metrics"],
                ["crash/ANR budgets, reviews, updates"],
                ["SLO.md"],
                gate("Crash/ANR thresholds", "Update cadence owned"),
                ["operability"],
            ),
        ],
        "next": ["launch-gtm", "production-feature"],
    }
)

NEW.append(
    {
        "id": "ai-llm-product",
        "domain": "data",
        "name": "AI / LLM Product",
        "purpose": "Ship an AI feature or agent with evaluations, red teaming, safety and cost controls.",
        "outcomes": ["Evaluation suite", "Risk assessment", "Monitored deployment"],
        "parameters": [
            {
                "key": "use_case",
                "question": "User task and decision the AI supports?",
                "required": True,
            },
            {
                "key": "model",
                "question": "Model/provider, data sources and constraints?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "frame",
                "Frame risk",
                ["assess-define", "assess-research"],
                ["NIST AI RMF map, misuse cases, alternatives"],
                ["ai-risk.md"],
                gate("Intended use and limits", "Non-AI alternative considered"),
                ["research", "security"],
            ),
            st(
                "specify",
                "Specify and design",
                ["specify", "plan"],
                ["prompts, tools, retrieval, human oversight"],
                ["spec.md", "plan.md"],
                gate("Evaluation criteria defined", "Human override path"),
                ["engineering"],
            ),
            st(
                "evaluate",
                "Evaluate and red team",
                ["implement", "bug-test", "security-review"],
                ["golden set, adversarial cases, OWASP LLM checks"],
                ["eval-report.md", "red-team.md"],
                gate(
                    "Quality thresholds met",
                    "Injection and data-leak tests pass",
                    "Safety failures triaged",
                ),
                ["data", "security"],
            ),
            st(
                "deploy",
                "Deploy with controls",
                ["deploy", "operate"],
                ["rate/cost limits, logging, fallbacks"],
                ["release-plan.md", "SLO.md"],
                gate("Cost and latency budgets", "Fallback and rollback"),
                ["release", "operability"],
            ),
            st(
                "monitor",
                "Monitor and improve",
                ["operate", "metrics", "postmortem"],
                ["drift, quality sampling, incident path"],
                ["monitoring.md"],
                gate("Quality and drift alerts", "Review cadence"),
                ["operability", "maintenance"],
            ),
        ],
        "next": ["data-ml-system", "security-hardening", "launch-gtm"],
    }
)

NEW.append(
    {
        "id": "api-platform",
        "domain": "software",
        "name": "API / SDK Platform",
        "purpose": "Design, document and release a public API or SDK with versioning and deprecation.",
        "outcomes": ["OpenAPI contract", "SDK/docs", "Versioning and deprecation policy"],
        "parameters": [
            {"key": "surface", "question": "API/SDK surface and consumers?", "required": True},
            {"key": "versioning", "question": "Versioning and support window?", "required": True},
        ],
        "stages": [
            st(
                "design",
                "Design the contract",
                ["specify", "plan"],
                ["OpenAPI-first, resources, errors, pagination"],
                ["openapi.yaml", "plan.md"],
                gate("Contract reviewed", "Error model defined", "Versioning chosen"),
                ["engineering"],
            ),
            st(
                "build",
                "Build and test",
                ["implement", "converge"],
                ["server, SDK, contract tests"],
                ["code", "tests"],
                gate("Contract tests pass", "Backward compatibility checked"),
                ["engineering"],
            ),
            st(
                "docs",
                "Document and publish SDK",
                ["editorial-review", "doc", "publish"],
                ["reference, guides, examples, changelog"],
                ["docs/", "CHANGELOG.md"],
                gate("Every endpoint documented", "Examples tested"),
                ["documentation", "editorial"],
            ),
            st(
                "release",
                "Release and deprecate",
                ["deploy", "publish"],
                ["versioned release, deprecation headers, migration guide"],
                ["release-plan.md", "deprecation.md"],
                gate("Migration guide", "Deprecation timeline", "Rollback"),
                ["release"],
            ),
            st(
                "operate",
                "Operate",
                ["operate", "metrics"],
                ["usage analytics, rate limits, support"],
                ["SLO.md"],
                gate("Usage and error budgets", "Support path"),
                ["operability"],
            ),
        ],
        "next": ["open-source-tool", "security-hardening"],
    }
)

NEW.append(
    {
        "id": "frontend-accessibility",
        "domain": "software",
        "name": "Frontend & Accessibility",
        "purpose": "Deliver an accessible, fast web frontend or design system to WCAG 2.2 AA.",
        "outcomes": [
            "Design tokens/components",
            "Accessibility evidence",
            "Performance budgets met",
        ],
        "parameters": [
            {
                "key": "product",
                "question": "Pages/components and target browsers?",
                "required": True,
            },
            {"key": "level", "question": "WCAG level and performance budgets?", "required": True},
        ],
        "stages": [
            st(
                "design",
                "Design system and flows",
                ["specify", "plan"],
                ["tokens, components, states, responsive rules"],
                ["design-system.md", "plan.md"],
                gate("States defined", "Responsive rules"),
                ["engineering"],
            ),
            st(
                "build",
                "Build",
                ["implement"],
                ["components, semantics, focus management"],
                ["code", "tests"],
                gate("Keyboard paths work", "Semantics correct"),
                ["engineering"],
            ),
            st(
                "a11y",
                "Accessibility audit",
                ["editorial-review", "bug-test"],
                ["WCAG 2.2 AA checks, screen reader, zoom"],
                ["a11y-report.md"],
                gate(
                    "No critical violations",
                    "Screen reader flows pass",
                    "Focus and target size pass",
                ),
                ["editorial", "engineering"],
            ),
            st(
                "performance",
                "Performance",
                ["deploy", "operate"],
                ["LCP ≤2.5s, INP ≤200ms, CLS ≤0.1 at p75"],
                ["perf-report.md"],
                gate("Core Web Vitals budgets", "Bundle budget"),
                ["operability"],
            ),
            st(
                "release",
                "Release",
                ["deploy", "publish"],
                ["staged rollout, monitoring"],
                ["release-plan.md"],
                gate("Smoke and rollback", "RUM enabled"),
                ["release"],
            ),
        ],
        "next": ["launch-gtm", "production-feature"],
    }
)

NEW.append(
    {
        "id": "data-product",
        "domain": "data",
        "name": "Analytics / Data Product",
        "purpose": "Ship a dashboard or internal data product with trustworthy metric definitions.",
        "outcomes": ["Metric definitions", "Validated pipeline", "Adoption and QA"],
        "parameters": [
            {
                "key": "decision",
                "question": "Which decisions will this data product support?",
                "required": True,
            },
            {
                "key": "sources",
                "question": "Data sources, freshness and ownership?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "define",
                "Define metrics",
                ["assess-define", "specify"],
                ["metric contracts, grain, ownership"],
                ["metrics-spec.md"],
                gate("Definitions unambiguous", "Owners named"),
                ["data"],
            ),
            st(
                "pipeline",
                "Build pipeline",
                ["implement", "converge"],
                ["ingestion, transforms, tests"],
                ["code", "tests"],
                gate("Freshness and schema tests", "Idempotent loads"),
                ["engineering", "data"],
            ),
            st(
                "validate",
                "Validate",
                ["bug-test", "checklist"],
                ["reconciliation, edge cases, row counts"],
                ["validation.md"],
                gate("Reconciles to source", "Null/duplicate handling"),
                ["data"],
            ),
            st(
                "publish",
                "Publish",
                ["doc", "publish"],
                ["dashboard, definitions, access"],
                ["dashboard.md"],
                gate("Access and permissions", "Definitions visible"),
                ["documentation"],
            ),
            st(
                "adopt",
                "Adoption and review",
                ["metrics", "operate"],
                ["usage, trust feedback, iteration"],
                ["adoption.md"],
                gate("Usage measured", "Feedback loop"),
                ["operability"],
            ),
        ],
        "next": ["data-ml-system", "automation-internal-tool"],
    }
)

NEW.append(
    {
        "id": "legacy-migration",
        "domain": "software",
        "name": "Legacy Migration",
        "purpose": "Replace a legacy system with controlled cutover and rollback.",
        "outcomes": ["Inventory and risks", "Dual-run evidence", "Cutover and decommission"],
        "parameters": [
            {"key": "legacy", "question": "Legacy system, scope and consumers?", "required": True},
            {
                "key": "target",
                "question": "Target architecture and cutover constraint?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "inventory",
                "Inventory",
                ["analyze", "assess-intake"],
                ["data flows, integrations, owners, unknowns"],
                ["inventory.md"],
                gate("Consumers mapped", "Unknowns owned"),
                ["engineering"],
            ),
            st(
                "plan",
                "Migration plan",
                ["plan", "checklist"],
                ["strangler slices, dual-run, rollback"],
                ["migration-plan.md"],
                gate("Slice order", "Rollback path", "Success metrics"),
                ["engineering"],
            ),
            st(
                "build",
                "Migrate slices",
                ["implement", "converge"],
                ["adapters, data migration, parity"],
                ["code", "tests"],
                gate("Slice parity tests", "No consumer breakage"),
                ["engineering"],
            ),
            st(
                "dualmig",
                "Verify dual-run",
                ["bug-test", "deploy"],
                ["shadow traffic, reconciliation"],
                ["dual-run-report.md"],
                gate("Reconciliation clean", "Latency acceptable"),
                ["operability"],
            ),
            st(
                "cutover",
                "Cut over and decommission",
                ["deploy", "postmortem"],
                ["cutover runbook, rollback, retire"],
                ["cutover.md"],
                gate("Cutover rehearsal", "Decommission approved"),
                ["release", "maintenance"],
            ),
        ],
        "next": ["security-hardening", "production-feature"],
    }
)

NEW.append(
    {
        "id": "compliance-readiness",
        "domain": "security",
        "name": "Compliance Readiness",
        "purpose": "Prepare auditable evidence for SOC 2, ISO 27001 or GDPR without pretending to certify.",
        "outcomes": ["Scope and control map", "Evidence register", "Gap remediation plan"],
        "parameters": [
            {
                "key": "framework",
                "question": "Framework (SOC 2, ISO 27001, GDPR) and scope?",
                "required": True,
            },
            {"key": "deadline", "question": "Audit or customer deadline?", "required": True},
        ],
        "stages": [
            st(
                "scope",
                "Scope and criteria",
                ["security-review", "checklist"],
                ["boundary, systems, criteria selection"],
                ["scope.md"],
                gate("Boundary written", "Criteria justified"),
                ["security"],
            ),
            st(
                "controls",
                "Control map",
                ["security-review"],
                ["map controls to criteria, owners, evidence"],
                ["control-map.md"],
                gate("Every criterion mapped", "Owners named"),
                ["security"],
            ),
            st(
                "gaps",
                "Gap assessment",
                ["checklist", "analyze"],
                ["gaps, severity, remediation"],
                ["gap-plan.md"],
                gate("Gaps prioritized", "Remediation dated"),
                ["security"],
            ),
            st(
                "evidence",
                "Evidence system",
                ["operate", "doc"],
                ["automated evidence, retention, sampling"],
                ["evidence-register.md"],
                gate("Evidence reproducible", "Retention policy"),
                ["operability"],
            ),
            st(
                "internal",
                "Internal test",
                ["bug-test", "postmortem"],
                ["dry-run sampling, findings"],
                ["internal-audit.md"],
                gate("Sample passes", "Findings closed or accepted"),
                ["security"],
            ),
        ],
        "next": ["security-hardening", "consulting-engagement"],
    }
)

NEW.append(
    {
        "id": "commerce-store",
        "domain": "business",
        "name": "E-commerce Store",
        "purpose": "Launch a store with payments, tax, fulfilment and refunds that survive real volume.",
        "outcomes": ["Checkout and tax rules", "Fulfilment and refunds", "PCI-scoped payments"],
        "parameters": [
            {
                "key": "products",
                "question": "Products, markets, currencies and volumes?",
                "required": True,
            },
            {
                "key": "payments",
                "question": "Payment provider and fulfilment model?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "model",
                "Model the store",
                ["specify", "assess-shape"],
                ["catalogue, pricing, tax, shipping"],
                ["store-spec.md"],
                gate("Tax and shipping rules", "Refund policy"),
                ["consulting"],
            ),
            st(
                "build",
                "Build",
                ["implement", "converge"],
                ["catalogue, cart, checkout"],
                ["code", "tests"],
                gate("Checkout paths", "Error and retry"),
                ["engineering"],
            ),
            st(
                "payments",
                "Payments and PCI",
                ["security-review", "checklist"],
                ["provider integration, scope reduction, 3DS"],
                ["pci-scope.md"],
                gate("No card data touches servers", "Refund path tested"),
                ["security"],
            ),
            st(
                "fulfil",
                "Fulfilment",
                ["operate", "doc"],
                ["orders, exceptions, notifications"],
                ["fulfilment.md"],
                gate("Exception queue", "Customer notifications"),
                ["operability"],
            ),
            st(
                "launch",
                "Launch",
                ["deploy", "publish", "metrics"],
                ["staged launch, monitoring, conversion"],
                ["launch-plan.md"],
                gate("Test order end to end", "Monitoring and rollback"),
                ["release"],
            ),
        ],
        "next": ["launch-gtm", "micro-saas"],
    }
)

NEW.append(
    {
        "id": "content-engine",
        "domain": "writing",
        "name": "Content Engine",
        "purpose": "Run a repeatable newsletter, podcast, video or social content pipeline.",
        "outcomes": ["Editorial calendar", "Production pipeline", "Distribution and measurement"],
        "parameters": [
            {"key": "channel", "question": "Channel(s), audience and cadence?", "required": True},
            {
                "key": "goal",
                "question": "Goal: audience, leads, revenue, authority?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "strategy",
                "Strategy",
                ["assess-define", "assess-research"],
                ["audience, pillars, cadence, measurement"],
                ["content-strategy.md"],
                gate("Audience and goal", "Cadence realistic"),
                ["editorial"],
            ),
            st(
                "calendar",
                "Calendar",
                ["plan"],
                ["themes, formats, owners"],
                ["calendar.md"],
                gate("Pipeline coverage", "Repurposing plan"),
                ["editorial"],
            ),
            st(
                "produce",
                "Produce",
                ["implement", "editorial-review"],
                ["drafts, fact-check, accessibility"],
                ["drafts/", "review.md"],
                gate("Two-source rule", "Edited and accessible"),
                ["editorial"],
            ),
            st(
                "distribute",
                "Distribute",
                ["publish"],
                ["channels, metadata, scheduling"],
                ["distribution.md"],
                gate("Links and metadata verified", "Tracking"),
                ["release"],
            ),
            st(
                "measure",
                "Measure and iterate",
                ["metrics", "postmortem"],
                ["reach, engagement, conversion, lessons"],
                ["report.md"],
                gate("Metrics reviewed", "Next cycle decisions"),
                ["maintenance"],
            ),
        ],
        "next": ["launch-gtm", "career-evidence-pack"],
    }
)

NEW.append(
    {
        "id": "personal-operations",
        "domain": "plan",
        "name": "Personal Operations",
        "purpose": "Run a personal operating system for health, finances admin and relationships without medical or financial advice.",
        "outcomes": ["Weekly review", "Habit and admin systems", "Escalation to professionals"],
        "parameters": [
            {
                "key": "areas",
                "question": "Areas: health, money admin, home, relationships, learning?",
                "required": True,
            },
            {
                "key": "constraints",
                "question": "Time, budget and non-negotiables?",
                "required": True,
            },
        ],
        "stages": [
            st(
                "baseline",
                "Baseline",
                ["assess-intake", "metrics"],
                ["current state, constraints, professional support"],
                ["baseline.md"],
                gate("Baseline recorded", "Out-of-scope flagged"),
                ["career"],
            ),
            st(
                "design",
                "Design routines",
                ["plan"],
                ["weekly review, habits, admin cadence"],
                ["operating-system.md"],
                gate("Routines sustainable", "Owners and times"),
                ["career"],
            ),
            st(
                "execute",
                "Execute",
                ["today", "close"],
                ["daily/weekly actions with evidence"],
                [".sdd/daily/"],
                gate("Actions recorded", "Evidence per action"),
                ["career"],
            ),
            st(
                "review",
                "Review",
                ["week", "month", "metrics"],
                ["trends, blockers, adjustments"],
                ["reviews/"],
                gate("Trends reviewed", "Adjustments made"),
                ["career"],
            ),
            st(
                "escalate",
                "Escalate",
                ["bug-assess", "proposal"],
                ["professional referrals for health/legal/financial issues"],
                ["escalation.md"],
                gate("Professional path named", "No advice substituted"),
                ["consulting"],
            ),
        ],
        "next": ["plan-execution", "career-evidence-pack"],
    }
)

NEW.append(
    {
        "id": "engine-operations",
        "domain": "automation",
        "name": "Engine Operations",
        "purpose": "Set up, customize, extend and retire the SDD engine itself; the meta playbook for full feature reachability.",
        "outcomes": ["Configured project", "Installed components", "Audited state and clean exit"],
        "parameters": [
            {
                "key": "target",
                "question": "Project path and intent (setup, customize, retire)?",
                "required": True,
            }
        ],
        "stages": [
            st(
                "provision",
                "Provision",
                ["init", "feature", "integration", "doctor"],
                ["init, feature new/switch, integration status, doctor"],
                [".specify/state.json", ".specify/integration.json"],
                gate("Init clean", "Integration recorded", "Doctor passes"),
                ["engineering"],
                ["init", "feature", "integration", "doctor"],
            ),
            st(
                "compose",
                "Compose",
                ["extension", "preset", "bundle", "template", "artifact"],
                ["install components, resolve templates, inspect provenance"],
                [".specify/extensions.yml", "manifests/", "artifact list"],
                gate("Components reviewed", "Composition resolves", "No unread hooks"),
                ["engineering"],
                ["extension", "preset", "bundle", "template", "artifact"],
            ),
            st(
                "automate",
                "Automate",
                ["workflow", "overlay", "step", "function", "hooks"],
                ["install workflows/overlays/steps/functions; inspect hooks"],
                [".specify/workflows/", ".specify/steps/", ".specify/functions/"],
                gate("Shell steps approved", "Custom code trusted explicitly", "Hooks surfaced"),
                ["operability"],
                ["workflow", "overlay", "step", "function", "hooks"],
            ),
            st(
                "sources",
                "Sources and auth",
                ["catalog", "auth"],
                ["manage catalogs, test host credentials"],
                [".specify/state.json catalogs"],
                gate("Only trusted catalogs", "Credentials host-scoped"),
                ["security"],
                ["catalog", "auth"],
            ),
            st(
                "author",
                "Author playbooks",
                ["playbook-start", "playbook-resume", "playbook-compose"],
                ["start/resume/compose playbooks"],
                [".specify/playbooks/"],
                gate("Stages and gates valid", "No duplicate ids"),
                ["maintenance"],
                ["playbook-start", "playbook-resume", "playbook-compose"],
            ),
            st(
                "retire",
                "Retire",
                ["upgrade", "uninstall", "postmortem", "vault"],
                ["upgrade, export, uninstall, lessons"],
                ["upgrade-report.md", "vault/"],
                gate("Modified files preserved", "Specs retained or archived", "Exit recorded"),
                ["maintenance"],
                ["upgrade", "uninstall", "vault"],
            ),
        ],
        "next": ["product-zero-to-one", "production-feature"],
    }
)

PLAYBOOKS.extend(NEW)
_seen = set()
_merged = []
for _pb in PLAYBOOKS:
    if _pb["id"] in _seen:
        continue
    _seen.add(_pb["id"])
    _merged.append(_pb)
PLAYBOOKS = _merged
by_id = {p["id"]: p for p in PLAYBOOKS}
for _pb in PLAYBOOKS:
    _pb.setdefault("version", "2.0.0")

# Add plan lifecycle modes to plan-execution for reachability
pe = by_id["plan-execution"]
pe["stages"].insert(
    -1,
    st(
        "refresh",
        "Refresh and portfolio",
        ["plan-import", "plan-status", "portfolio", "vault"],
        ["plan import", "plan status", "portfolio list", "vault export"],
        [".sdd/plan.json", "career/"],
        gate("Model refreshed", "Progress preserved", "Vault exported"),
        ["career"],
        ["plan-import", "plan-status", "portfolio", "vault"],
    ),
)

catalog = {
    "schema_version": "2.0",
    "engine_version": "1.0.0",
    "standards": STD,
    "playbooks": PLAYBOOKS,
}
CAT.write_text(json.dumps(catalog, indent=2), encoding="utf-8")

# stage library for the composer
stages = {}
for pb in PLAYBOOKS:
    for s in pb["stages"]:
        stages.setdefault(s["id"], s)
(ASSETS / "stages.json").write_text(json.dumps({"stages": stages}, indent=2), encoding="utf-8")

# markdown reference
lines = [
    "# Playbook Catalog 2.0",
    "",
    "27 stage-gated end-to-end workflows. Every stage gate requires evidence; every playbook",
    "has setup and closeout. Select via `/sdd-engine` → **Start a playbook**.",
    "",
    "## Composition",
    "",
]
for pb in PLAYBOOKS:
    lines.append(f"- **{pb['name']}** (`{pb['id']}`) → {', '.join(pb.get('next', [])) or 'end'}")
lines += ["", "## Playbooks", ""]
for pb in PLAYBOOKS:
    lines += [
        f"### {pb['name']} (`{pb['id']}`, v{pb['version']})",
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
            + "; ".join(f"`{p['key']}` — {p['question']}" for p in pb["parameters"])
        )
        lines.append("")
    lines.append("| # | Stage | Modes | Artifacts | Gate criteria |")
    lines.append("| --- | --- | --- | --- | --- |")
    for i, s in enumerate(pb["stages"], 1):
        crit = "; ".join(x["criterion"] for x in s["gate"]["items"])
        lines.append(
            f"| {i} | {s['name']} | {', '.join('`'+m+'`' for m in s['modes'])} | "
            f"{'; '.join(s['artifacts'])} | {crit} |"
        )
    lines.append("")
(ROOT / "references" / "playbooks.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

# YAML workflows
WF = ROOT / "assets" / "workflows"
for pb in PLAYBOOKS:
    d = WF / f"pb-{pb['id']}"
    d.mkdir(parents=True, exist_ok=True)
    steps = []
    for i, s in enumerate(pb["stages"], 1):
        steps.append(
            f"  - id: \"{s['id']}\"\n    command: \"sdd.{s['modes'][0]}\"\n"
            f"    input:\n      args: \"complete stage {s['name']} for {pb['name']}\""
        )
        steps.append(
            f"  - id: \"gate-{s['id']}\"\n    type: gate\n"
            f"    verdict_input: \"{pb['id'].replace('-', '_')}_{s['id']}_verdict\"\n"
            f"    message: \"Gate {i}: {s['name']}. Evidence: "
            f"{'; '.join(x['criterion'] for x in s['gate']['items'])}\"\n"
            f"    options: [approve, reject]\n    on_reject: abort"
        )
    (d / "workflow.yml").write_text(
        f"schema_version: \"1.0\"\nworkflow:\n  id: \"pb-{pb['id']}\"\n"
        f"  name: \"Playbook: {pb['name']}\"\n  version: \"2.0.0\"\n"
        f"  description: \"{pb['purpose']}\"\nsteps:\n" + "\n".join(steps) + "\n",
        encoding="utf-8",
    )

print(f"playbooks={len(PLAYBOOKS)} stages={sum(len(p['stages']) for p in PLAYBOOKS)}")
