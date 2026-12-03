"""Generate the extra modes the playbooks need."""

from pathlib import Path

MODES = Path(__file__).resolve().parent.parent / "modes"
MODES.mkdir(exist_ok=True)
ENGINE = 'python "$env:USERPROFILE\\.config\\kilo\\skills\\sdd-engine\\scripts\\sdd.py"'


def page(name, title, purpose, steps, standards, calls, outputs, verify):
    (MODES / f"{name}.md").write_text(
        f"""# Mode: {title}

**Authority:** ART/SRC — writes only the named artifacts and reviewed code.

## Purpose

{purpose}

## Steps

{steps}

## Standards to enforce

{standards}

## Engine calls

```powershell
$sdd = {ENGINE}
{calls}
```

## Outputs

{outputs}

## Verify

{verify}

## Rules

- Ask with the `question` tool for anything missing; never invent findings or results.
- Every finding or check needs evidence (file path, command output, URL).
- Do not claim a standard is met without a check you actually ran.
- Record residual risks explicitly; they are allowed, silent gaps are not.
""",
        encoding="utf-8",
    )


page(
    "security-review",
    "Security Review",
    "Threat-model a system and assess it against recognized baselines, with severity-rated findings.",
    """1. Identify the system, data classes, actors and trust boundaries; ask if unclear.
2. Write a threat model: assets, entry points, abuse cases, top risks.
3. Assess against OWASP ASVS controls relevant to the level, dependency and supply-chain checks
   (SBOM, lockfiles, provenance), secrets handling, and OpenSSF Scorecard-style repo checks.
4. Severity-rate findings (critical/high/medium/low) with evidence for each.
5. Propose remediation and retest criteria. Do not silently accept high findings.""",
    "- OWASP ASVS; SLSA; OpenSSF Scorecard/OSPS; SBOM; least privilege; secrets never in repo",
    """$sdd check --root .
$sdd artifact list --root .""",
    "- `security-review.md` (or `threat-model.md` + findings)",
    "- Each finding has a location, evidence, severity and remediation; retest status recorded.",
)

page(
    "deploy",
    "Deploy",
    "Prepare and execute a release with migrations, rollout, smoke tests and rollback.",
    """1. Confirm target environment, version and change window.
2. Write the release plan: migrations, config/secrets, feature flags, rollout stages, smoke tests,
   rollback, monitoring window, owner.
3. Ask before any destructive step; run builds/tests first.
4. Execute or prepare commands; record outputs.
5. Update changelog and release notes with SemVer.""",
    "- SemVer; changelog; staged rollout; rollback rehearsed; health and smoke checks; audit trail",
    """$sdd check --root .
$sdd workflow list --root .""",
    "- `release-plan.md`, `CHANGELOG.md` entry, release command log",
    "- Rollback steps exist and were dry-run; smoke tests listed with expected results.",
)

page(
    "operate",
    "Operate",
    "Make the system operable: SLIs/SLOs, dashboards, alerts, runbooks and on-call path.",
    """1. Define user-facing SLIs and SLO targets; ask for tolerance.
2. Specify logs, metrics and traces needed to observe them.
3. Write alerts with thresholds and owners; write runbooks for the top failure modes.
4. Define the incident path (who, how, escalation, comms).
5. Run a production-readiness review checklist and record gaps.""",
    "- Google SRE production readiness; 12-factor config/logs; SLO error budgets; runbooks",
    """$sdd check --root .""",
    "- `SLO.md`, `runbook.md`, dashboard/alert definitions",
    "- Each SLO has a measurement source; each alert names an owner and action.",
)

page(
    "publish",
    "Publish",
    "Distribute an artifact (product, document, repo, profile) with correct metadata and tracking.",
    """1. Identify artifact, audience and canonical location.
2. Check metadata: title, description, version, licence, canonical URL, author, date.
3. Check accessibility and links; test on mobile where relevant.
4. Publish/announce; record the exact URLs and the distribution list.
5. Define what success looks like and where it will be measured.""",
    "- Accurate metadata; live links verified; accessibility (WCAG basics); versioning; attribution",
    """$sdd check --root .""",
    "- `launch-log.md` or `published.md` with URLs, dates and channel list",
    "- Every link opened and working; metadata matches the artifact.",
)

page(
    "postmortem",
    "Postmortem",
    "Run a blameless incident review with contributing causes and owned actions.",
    """1. Build a timeline from evidence (logs, commits, messages), not memory.
2. Identify contributing causes and the detection/response gaps.
3. Separate trigger from underlying causes; avoid single-cause stories.
4. Write actions with owner and due date; mark which prevent, detect, or mitigate.
5. Record residual risk and what will be checked at the next review.""",
    "- Blameless review; evidence-based timeline; owned actions; follow-up date",
    """$sdd check --root .""",
    "- `postmortem.md`",
    "- Every action has an owner and date; the timeline cites evidence.",
)

page(
    "editorial-review",
    "Editorial Review",
    "Review a document for structure, sources, clarity, consistency and accessibility.",
    """1. Check structure: one idea per section, headings in order, summaries front-loaded.
2. Apply the two-source rule to material claims; verify quotes and links.
3. Run a plain-language pass: active voice, short sentences, defined acronyms.
4. Check accessibility: alt text, heading order, descriptive links, tables have headers.
5. Record findings and require a second reviewer pass before publish.""",
    "- Two-source rule; fact-check; plain language; WCAG basics; independent 2i review",
    """$sdd check --root .""",
    "- `review.md` with blocking and non-blocking findings",
    "- Blocking findings resolved or explicitly accepted; sources listed.",
)

page(
    "proposal",
    "Proposal / SOW",
    "Write a scoped, priced proposal with acceptance criteria and exclusions.",
    """1. Restate the problem, outcome and decision-maker.
2. Define deliverables with purpose, format, acceptance criteria, reviewer and due window.
3. State exclusions, assumptions, dependencies and client responsibilities.
4. Price with a cost model and margin; list payment terms and change process.
5. List risks and mitigations; end with a decision section and next step.""",
    "- Engagement charter; scope/exclusions; acceptance criteria; RAID; payment and change terms",
    """$sdd check --root .""",
    "- `proposal.md` or `sow.md`",
    "- Every deliverable has acceptance criteria; exclusions and payment terms are explicit.",
)

page(
    "case-study",
    "Case Study / Evidence Story",
    "Turn shipped work into a credible case study with measurable outcomes.",
    """1. State the real problem and who had it.
2. Describe the meaningful decision and trade-off, not the tutorial steps.
3. Show what shipped and how a reviewer can verify it (demo, repo, live URL).
4. Quantify outcomes where possible; otherwise state qualitative evidence.
5. Add a reflection: what you would change.
6. Produce a short version (3 sentences) and a long version.""",
    "- Problem / decision / shipped / documented; measurable outcome; verifiable links",
    """$sdd check --root .""",
    "- `case-study.md` (short + long forms)",
    "- A stranger can verify the work and understand your specific contribution.",
)
print("extra modes written")
