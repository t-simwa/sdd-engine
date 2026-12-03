# 21 — Professional Operations: The World-Class Solo Operating System

*Researched 16 November 2026 via Parallel (6 evidence streams: branching/PR standards, spec-driven tooling, CRM, cross-device tracking, solo PM practice, DORA 2025). Every external claim below carries its source in section 10. Companion file: `22-cli-integration.md` (how Kilo drives all of this).*

---

## 0. What this file is

You asked for one thing: **that every piece of work you do — code, projects, sales, distribution, learning — is conducted with the processes and standards professionals and enterprises use**, simulated solo, tracked on PC and Android, and driven through the Kilo CLI. This file is the operating system. It defines, per discipline, the exact practices, the templates, the tools (free and self-hosted only, per your budget rule), and the daily/weekly rhythms. File 22 wires it into the CLI so the agent executes it with you.

The design constraint that shapes everything: **you are one person playing every role.** The system therefore optimizes for (a) artifacts over meetings — every ceremony a team runs becomes a document you write, (b) enforcement by tooling, not willpower — branch protection, CI gates, and automations play the roles colleagues would play, and (c) honesty about AI — the DORA 2025 finding that AI amplifies whatever system it enters (section 1.2) is the reason the system comes *before* the agent.

---

## 1. Operating principles

### 1.1 The evidence base

Three research findings set the rules:

1. **DORA 2025 (September 2025, ~5,000 respondents):** 90% of technology professionals now use AI at work (median 2 hours/day). AI adoption now correlates *positively* with delivery throughput — a reversal from 2024 — but the correlation with **delivery instability persists**: more change failures, more rework. DORA's own framing: AI is an *amplifier* — it strengthens well-structured teams and magnifies dysfunction. The 2025 report also retired the Elite/High/Medium/Low tiers in favor of seven team archetypes, and found **user-centricity** the strongest predictor of organizational performance (AI adoption without it correlates *negatively* with team performance). The durable elite benchmarks (2024 report): lead time under one day, deployment on demand, change failure rate ~5%, failed-deployment recovery under one hour — with elite-vs-low ratios of 127× lead time, 182× deployment frequency, 8× change-failure rate, 2,293× recovery speed.
2. **The 2026 branching consensus:** for a solo builder, the right model is **GitHub Flow with short-lived branches** — main always deployable, every change on a branch that lives hours (not days), merged through a reviewed PR, branch deleted after. GitFlow earns its weight only for versioned multi-release products, which none of your projects are. DORA's trunk-based definition (≤3 active branches, merge to trunk at least daily) is the discipline ceiling to grow into.
3. **Agents raise the stakes, not change the answer:** an agent can open five branches before lunch, so the rules that keep branches short, isolated, and reviewed matter *more*. The professional pattern (2026): each agent task gets its own short-lived branch from an up-to-date main, in its own worktree when sessions run in parallel; agents open PRs and **never push to main**; branch protection requires a human to approve. A "process:ai-subagent"-style label on AI-delegated issues makes the delegation auditable — the honest position is a visible record of who did what and who checked it.

### 1.2 The five principles

- **P1 — The branch is the unit of work.** Nothing lands on main except through a PR. This is non-negotiable even solo, because the PR is where CI runs, where the self-review happens, and where the audit trail lives.
- **P2 — Enforcement beats intention.** Every rule in this file is enforced by a tool (branch protection, required checks, GitHub Actions automations, WIP limits on the board) wherever a tool can enforce it. A rule nobody enforces is a suggestion.
- **P3 — Every ceremony becomes an artifact.** Standup → yesterday/today/blockers note. Retro → retro doc. Sprint review → status report. Design review → RFC/ADR. The artifacts are the simulation.
- **P4 — One source of truth per concern.** Code and its history: GitHub. Tasks and plan: GitHub Issues/Projects. Decisions: ADRs in `docs/decisions/`. Time: Super Productivity. Passive activity: ActivityWatch. Notes/second brain: Obsidian. Clients and pipeline: Twenty CRM. Personal quick-capture: Microsoft To Do. Nothing important lives only in an app's private memory.
- **P5 — Free and self-hosted, with escape hatches.** The stack below costs US$0/month at the stated usage. Where a free tier is the only blocker to a professional practice, the file says so explicitly rather than silently degrading.

---

## 2. Software engineering workflow

### 2.1 Branching model (GitHub Flow, solo-hardened)

- **`main` is always deployable.** No direct pushes — ever, including by you, including "just a typo fix" (that's what hotfix branches are: same rules, faster).
- **One branch per task**, branched from up-to-date main, named `type/slug-issue#` — e.g. `feat/eval-harness-42`, `fix/sync-race-57`, `docs/adr-index-13`, `chore/deps-bump`. The type matches Conventional Commit types (section 2.2); the slug is readable; the issue number links branch to issue.
- **Branch lifetime target: hours.** Hard ceiling: 2 days (past that, per the trunk-based guidance, it is becoming a long-lived feature branch — split it or flag it). Unfinished work hides behind feature flags, not long branches.
- **Agent sessions:** one branch per agent task, fresh from main; parallel Kilo sessions get separate worktrees (`git worktree add`) so they never share a checkout; the agent opens a PR and stops. The human (you) merges. This rule is written into AGENTS.md (file 22 section 6) so every Kilo session inherits it.
- **Merge style: squash.** One PR = one commit on main = one reversible unit. The squash commit message is the Conventional Commit summary; the PR body holds the detail.

### 2.2 Commits and versions

- **Conventional Commits 1.0.0** on every commit: `type(scope): description` — types `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`; scope is the module; imperative mood, no trailing period; breaking changes marked `!` or a `BREAKING CHANGE:` footer.
- **Semantic Versioning** on every published artifact. The payoff is automation: `feat` → minor bump, `fix` → patch, breaking → major — computed from history by tooling, not memory.
- **Releases are automated:** [release-please](https://github.com/googleapis/release-please-action) parses Conventional Commits, maintains a release PR (changelog + version bump), and creating a GitHub Release is merging that PR. Rule inherited from the solo-GitFlow analysis: *if any release step requires a human at a keyboard, the temptation to skip it eventually wins* — so no release step does.

### 2.3 Pull requests — the solo review simulation

A PR is where a teammate would review your work. Since there is no teammate, the review is structural + temporal + mechanical:

**Size:** a PR should be reviewable in one sitting — target **≤400 changed lines**; hard ceiling ~1,000 (split beyond that). Small PRs are the single highest-leverage review practice in the industry literature, and they are fully available solo.

**Every PR carries the template** (committed as `.github/pull_request_template.md`):

```markdown
## What
<!-- One paragraph: what changed and why. Link the issue: Closes #N -->

## How
<!-- Key decisions made; link the ADR if one exists -->

## Evidence
<!-- What proves this works: test names, eval numbers, screenshots, demo link -->

## Checklist (self-review — do this AFTER a cooling-off period)
- [ ] Tests pass locally; new logic has tests (mutation-tested if money-path)
- [ ] No secrets, no commented-out code, no TODOs without issues
- [ ] Docs/README updated if behavior changed
- [ ] Conventional Commits used; branch will be squash-merged
- [ ] I re-read the full diff slowly and found nothing to fix
```

**The cooling-off rule (the solo substitute for a second pair of eyes):** open the PR, then review it in a *separate session* — minimum 30 minutes later, ideally the next morning. You are a different reviewer when the code is cold; the checklist runs then, not at PR-creation time. This is the one practice that most reliably catches what the author's brain auto-corrects.

**Branch protection (the mechanical reviewer).** On **public repositories — which every flagship is — the full rule set is free** (section 2.5 explains the private-repo catch). The settings, per the 2026 field checklist:

1. Require a pull request before merging — on.
2. Require approvals — the solo workaround: your own approval doesn't count, so instead rely on **required status checks** as the mechanical gate (a solo builder cannot self-approve; GitHub knows this and the checks carry the gate).
3. Dismiss stale approvals when new commits are pushed — on (matters the day a collaborator arrives).
4. **Require status checks to pass before merging** — on, with `lint`, `typecheck`, `build`, `test` required by name (section 2.4).
5. Require conversation resolution before merging — on.
6. Allow force pushes / deletions — off (default on protected branches).
7. Do not allow bypassing the above settings — on.

### 2.4 CI — the free tier reality

GitHub Actions is **free and unlimited on public repositories** (standard runners). Private repos on the Free plan get $12/month of included compute (≈2,000 standard-Linux minutes; the allowance became dollar-denominated on 28 October 2026), resetting monthly. Since all flagship repos are public, CI is effectively unmetered.

The required-check workflow (`.github/workflows/ci.yml`): on every PR — lint, typecheck, build, test, in parallel jobs; unique job names across workflows (ambiguous check names silently break required-status gating); dependency and secret scanning advisory at first, required later. Budget guard: one 8-minute job ≈ $0.048 on private repos — irrelevant here, but the habit of keeping CI under 10 minutes is a DORA-aligned practice regardless.

### 2.5 The private-repo catch (decided)

Rulesets and branch protection are **refused outright (HTTP 403) on private repositories owned by personal accounts without GitHub Pro** — including reading existing rules. Public repositories get everything free. Decision: **all flagship and client-facing repos are public** (they are open source by strategy anyway — file 13); genuinely private material (client code under NDA, personal notes) lives outside GitHub or in an Obsidian vault, never in a private GitHub repo that would silently lack protection. If a private repo ever becomes necessary, GitHub Pro at $4/month is the honest unlock — a budget decision recorded at that time, not drifted into.

### 2.6 Definition of Done (per task)

An issue is Done when: implementation merged to main via squash PR · tests written and passing in CI · docs updated · the issue auto-closed by `Closes #N` · the Project board moved it to Done (automated) · for flagship work: eval suite run and `failures.md` updated if new failures appeared. "Deployed/verified" is a separate column (section 3.2) because merged ≠ shipped.

---

## 3. Project management — the solo simulation

### 3.1 The backbone: GitHub Issues + Projects

GitHub is the PM backbone (your stated preference, confirmed by the research: issues stay next to the code, stakeholders get visibility, and the tooling is free at every tier). One **organization-level Project per workstream** (e.g., "Route A — Delivery", "Flagships", "Client Work"), holding issues from all repos — Projects live on the profile/org, not inside a repo, so one board spans everything.

**Issue discipline** (from the client-grade solo-PM practice, July 2026):
- Issue bodies are **1–3 lines**: the issue is a signpost, not the document. The spec lives in `docs/` or the feature folder; the issue links to it.
- Every issue starts from a **user story with acceptance criteria** where it is product work: "As a X, I want Y — Acceptance: observable check." The acceptance line is what turns "done?" from a feeling into a check — and what makes delegation to the CLI agent possible (file 22).
- **Sub-issues** break large issues down; **dependencies** (blocked-by/blocks) are explicit; **milestones** group issues into phases; labels carry the taxonomy (`area:app`-style prefixes, `type:` prefixes, `priority:P0-P3`, `process:ai-delegated` for agent-executed work).
- **Commits close issues:** every completing PR ends `Closes #N` — no status meetings with yourself.

### 3.2 The board

Six columns (personal-kanban research, May 2026, adapted): **Backlog → Ready → In Progress → In Review → Done (Merged) → Shipped**. Plus a **Waiting** state via label when blocked (blocked work is *not* active work — treating it as active is the classic failure).

**WIP limits — the part that makes it Kanban:** Doing **1** · Waiting **3** · Review **3** · Ready **5**. If Doing has four cards you are not doing four things; you are switching between four unresolved contexts. When a column hits its limit, stop pulling new work.

**Card sizing:** 15 min (admin/small review) · 25 min (focused bug/small implementation) · 45 min (deeper coding/writing) · 90 min (complex work with a checkpoint). Anything larger splits by next action.

**Custom fields** on each Project: Status, Iteration (GitHub's built-in iteration field, 1-week cycles, filterable with `@current`/`@next`), Priority (P0–P3), Effort (XS–XL), Area, and — for client work — Client and Rate. **Built-in automations** (free, on by default): issue closed → Done; PR merged → Done; PR mentions issue → auto-link; new issue → auto-added to the project. **Views:** Board (the kanban), Table (triage), Roadmap (timeline by iteration — for telling others when things land, not for daily flow), plus a filtered "This week" view.

### 3.3 The weekly rhythm (the sprint simulation)

One-week iterations, 30 minutes of total planning overhead per cycle (the researched solo-sprint number):

- **Monday — plan (10 min).** Fill Ready to 5 from the backlog; pick the week's 1–3 goals; write them at the top of the iteration. Capacity honesty: available hours × focus factor 0.7 (context switching is real); 1 effort point ≈ 4 hours; commit to ~7 points, not 15.
- **Daily — the 3-minute standup artifact.** One line each: shipped yesterday · today's top card · blockers. Written into the iteration's notes or the daily note (section 7.4). This is the standup; it takes 3 minutes and it keeps the DORA "valuable work" question visible.
- **Friday — retro + status report (20 min).** The retro answers three questions in writing: what shipped, what slowed me down, what changes next week. The status report (section 4.4) is the artifact others would receive. Velocity is recorded (committed vs completed) — after 4+ iterations the estimate accuracy data starts steering planning, which is the entire point of the ceremony.
- **Monthly — the checkpoint.** Goals review, board cleanup (Backlog items older than 90 days are closed without guilt — "Opportunities, not obligations"), risk register refresh (section 3.4), metrics snapshot into the tracker (file 14).

### 3.4 The risk register

One `RISK_REGISTER.md` per active project (ISO 21502 section 6.7-style, as practiced in the referenced solo-PM write-up): each risk gets Probability (1–5) × Impact (1–5) = Score, a named mitigation, and an owner (you). Five active risks is a healthy number; the register's value was demonstrated in the source case — when the flagged dependency vulnerability hit, response time was 4 hours because the mitigation was already in place. Reviewed at the monthly checkpoint; any risk scoring ≥12 gets a mitigation *task in the board*, not just a row in the table.

### 3.5 Estimation and the learning loop

Story points (1 = 4h) with velocity tracking is the lightweight professional loop; the alternative — continuous flow with monthly checkpoints — is the fallback if sprint rhythm fights the client-work calendar. The hybrid is the default: continuous flow day-to-day, the weekly iteration as the checkpoint layer. Estimation accuracy is reviewed monthly; systematic underestimation by >30% for two cycles triggers re-sizing the point scale, not self-blame.

---

## 4. Documentation and communications

### 4.1 Architecture Decision Records (MADR)

Every architecturally significant decision — structure, non-functional requirements, dependencies, interfaces, tools — gets an ADR in `docs/decisions/nnnn-title.md`, written in **MADR 4.0.0** format (the maintained standard: title as problem-solution, context and problem statement, decision drivers, considered options **with pros/cons per option**, decision outcome, consequences, confirmation). Two rules from the practice literature carry most of the value: **rejected alternatives are first-class** (the pros/cons of the *losing* options are where future-you learns why), and **ADRs are immutable once accepted** — a changed decision means a new ADR that supersedes the old one, never an edit. A `0000-record-architecture-decisions.md` meta-ADR starts the log. The flagship specs' ADR-1…ADR-5 sections (file 13, file 20) are the seed content — each becomes a numbered ADR in its repo at project start.

### 4.2 RFCs / design docs

Features too large for one ADR get a design doc before implementation: problem, goals/non-goals, proposal, alternatives, roll-out, open questions. The spec-driven tooling (file 22 section 3) generates the skeleton; the human judgment you supply is the goals/non-goals and the alternatives. Rule of thumb: if the PR would exceed ~1,000 lines or the decision would be hard to reverse, the design doc comes first.

### 4.3 Repo documentation floor

Every repo ships: README (the landing page per file 20 section 8.2), CONTRIBUTING.md, CODE_OF_CONDUCT.md, LICENSE, `.github/` templates (PR, issue, bug report), SECURITY.md (how to report vulnerabilities — a professional signal most solo repos omit), CHANGELOG.md (generated by release-please, never hand-written).

### 4.4 The weekly status report (the stakeholder artifact)

One page, every Friday, in the Obsidian journal and (for client work) sent to the client:

```markdown
# Week of YYYY-MM-DD — [workstream]
**Shipped:** 3 bullets with links (PRs, releases, demos)
**Metrics:** velocity X/Y pts · eval pass rate · WIP adherence · DORA-flavored notes (lead time feel, failures)
**Slipped and why:** honest one-liners
**Next week:** the 1–3 goals
**Risks:** any register change
```

The discipline target: this takes 15 minutes *because* the week's artifacts (PRs, board, retro) already contain everything — the report is assembly, not authorship.

---

## 5. Sales and distribution operations

### 5.1 The pipeline (professional stages, solo-run)

Stages: **Lead → Qualified → Discovery booked → Proposal sent → Negotiation → Won → Onboarding → Active → Offboarded** (and Lost, with a reason code — lost-deal reasons are the cheapest market research that exists). Every stage transition is a CRM record update, same day. The pipeline lives in **Twenty CRM, self-hosted** (section 5.5); the discipline matters more than the tool, but the tool makes the discipline cheap.

### 5.2 Discovery calls (the researched structure)

30–45 minutes, structured: **Open (2 min)** — set the agenda, frame it as a mutual check, not a pitch. **Discover (20–25 min)** — the client talks; you ask 11–14 targeted questions (the Gong analysis of 519,291 sales calls: top performers listen ~54% of the time, and question value diminishes past 14). Core questions: what made you look for help *now*; what have you tried and what happened; what does "solved" look like in six months; what is driving the timeline; what is the budget range (asked directly — it saves weeks); who decides and who else must approve. **Clarify (5–10 min)** — say back what you heard; misunderstandings surface here while they are cheap. **Close (5 min)** — honest fit assessment, next step with a date. Ask permission to record; take structured notes into the CRM immediately after. Expect 10–30% discovery-to-close; that is normal, not failure.

### 5.3 Proposals, SOWs, contracts

**Proposal (1–2 pages, sent within 1–2 days of discovery):** their goal in their words → your approach in a few lines → deliverables, specifically → **what is not included** (the most valuable section; it prevents scope creep) → timeline with milestones → price and payment schedule with deposit → terms and a clear way to say yes. Options, if offered, differ structurally (different deliverables/scope), never cosmetically.

**Scope map before the proposal** (the qualification artifact): outcome · deliverables · **acceptance checks** (observable conditions per deliverable) · client dependencies (access, assets, approvals — named before any schedule is promised) · exclusions. "Improve the website" is not a deliverable; "rewrite the homepage and three service pages using approved source material, delivered in agreed format" is estimable and reviewable.

**Contract clauses** (plain language, professionally reviewed once, reused forever): parties and billing contact · scope and deliverables with exclusions · timeline and client dependencies · revision rounds (how many, what counts as one) · fees, deposit (50% is the common standard for project work), payment terms (Net 15/30) · late-payment fee and right to pause work · IP ownership and when it transfers · confidentiality · change control (extra work is priced, not absorbed) · cancellation/kill fee. Never promise outcomes you cannot control (traffic, rankings, revenue).

### 5.4 Onboarding, delivery, offboarding

**Onboarding (the week that sets the tone):** confirm agreement in writing → contract e-signed and filed → deposit invoiced same day → structured intake (only questions that change the work; never passwords in forms — a password-manager share instead) → access collected in one list → kickoff call from a decision agenda (outcome, deliverables/exclusions, timeline and dependencies, communication and approval path, first milestone, every open decision with owner and date) → end by reading back next actions; send a written recap and invite corrections.

**Delivery:** milestones with acceptance criteria on the board; work-in-progress visible (client-grade PM, section 3); invoices issued at the agreed trigger (deposit, milestone, monthly) — the invoice trigger lives in the contract, not in memory; a short progress report per milestone (section 4.4 format). Time tracked per project even on fixed-price work, so the real effective rate is known (section 7.2).

**Offboarding:** final files, access transfer, usage summary, maintenance/handoff note → signoff recorded → closeout entry in the CRM (what was delivered, what was learned, follow-on path) → feedback requested → referral ask where earned. Unpaid balances stay visible after operational closeout.

### 5.5 The CRM decision (researched)

**Primary: Twenty, self-hosted** (AGPL core; ~53k stars; Docker Compose; TypeScript/Postgres). Deciding factors: the most modern open-source CRM; REST + GraphQL APIs; **a first-party MCP server on every plan including self-hosted** — meaning the Kilo CLI can read and update the pipeline directly (file 22 section 2); custom objects via SDK; active development (v2.41.0, September 2026). Watch-outs: enterprise files under a separate license; needs Node + Postgres + Redis (a $12–24/month VPS — shareable with the P7 deployment platform); email campaigns still beta. **Alternative if zero-ops wins:** Odoo One App Free — CRM hosted free, unlimited users, on Odoo's own servers, with a paid path to invoicing/accounting later; the trade is less CLI integration and less modern UX. **EspoCRM** is the lightest self-host (PHP+MySQL, official Docker, easiest install) but its workflow automation is a paid add-on and its MCP story is community-level. Decision: Twenty, revisited at the first client if hosting friction appears.

**Distribution** (OSS launches, channels, the 72-hour rule) is already specified in file 20 section 8 and SOP P78; this file adds only the *commercial* layer: the CRM pipeline, the proposals, the contracts, the invoices.

---

## 6. Security and compliance operations (the ops layer)

File 13 section 4 covers repo-level security (SLSA, SBOM, OpenSSF Scorecard, secret scanning). This section is the **personal operations layer** — the practices enterprises assume and solo builders skip:

- **Secrets:** a password manager (Bitwarden free tier) is the only place credentials live; nothing secret in dotfiles, notes, chats, or the CRM; GitHub push protection enabled on all accounts; per-repo fine-grained PATs with minimum scopes and expiry dates for the GitHub MCP server (file 22 section 2).
- **Backups — 3-2-1 on the parts that matter:** the Obsidian vault (Syncthing between PC and phone *plus* a scheduled git backup to a private... no — to a *second* location that is not a live-sync target, per section 7.3; the rule from the sync research: one primary sync channel per vault, backups separate); the plan folder (already in cloud + local); CRM database (Twenty: scheduled `pg_dump` to the same backup target); phone photos/documents via Google One. A restore is **rehearsed quarterly** — an untested backup is a hope, not a backup.
- **Access hygiene:** 2FA on GitHub, email, cloud, CRM, bank; hardware key where supported; quarterly review of OAuth app grants and PATs (revoke what is stale) — calendar-linked in section 7.5.
- **Device:** full-disk encryption on (BitLocker), phone lock + Find My Device, OS updates never postponed past a week, unsigned APKs only from verified release pages.
- **Incident process (personal-scale):** a one-page `INCIDENT.md` per critical account: what to do first (revoke sessions, rotate credentials from a clean device), who to notify, how to verify recovery. Written once, hopefully never used, rehearsed in the quarterly backup drill.
- **Client data:** client material lives in the client's systems or an encrypted vault, never in personal notes or repos; the contract's confidentiality clause names the handling; access is revoked at offboarding (checklist item, section 5.4).

---

## 7. The cross-device tracking stack (Windows PC + Android)

### 7.1 The stack at a glance

| Concern | Tool | Why this one (evidence) | Mobile |
| --- | --- | --- | --- |
| Code, issues, PRs, PM | GitHub (+ mobile app) | The backbone; notifications and quick actions on the phone | Android app |
| Tasks + time tracking | **Super Productivity** | MIT, local-first, built-in per-task timers + Pomodoro + timeboxing, GitHub/Jira issue sync, 22.2k stars, v19.1.0 (Sept 2026) | Native Android app |
| Passive activity | **ActivityWatch** | MPL-2.0, privacy-first, local; v0.14.0 (Oct 2026) added multi-device sync and a stable Android app (crashes 7.8%→<1%, widget, browser tracking) | Android app |
| Second brain / docs | **Obsidian** | Markdown, local, plugin ecosystem; your Notion/Obsidian preference | Android app |
| Vault sync | **Syncthing** (Syncthing-Fork on Android) | Free, device-to-device, no server; the research consensus for Windows+Android; official Android app discontinued Dec 2024 — the fork is the maintained one | Syncthing-Fork |
| Personal quick-capture | **Microsoft To Do** | Free, Android, My Day, Outlook integration — the personal/life lane only (work tasks live in GitHub) | Android app |
| Client pipeline | **Twenty** (self-hosted) | section 5.5; MCP-server reachable from the CLI | Web (PWA) |
| Calendar | Google Calendar / Outlook | Timeboxing source for Super Productivity | Native |

**Conspicuously absent, deliberately:** Vikunja (official MCP, good self-host — but its mobile app is basic and time tracking is a paid Pro add-on: fails the stack's jobs), Todoist (excellent mobile but the work lane is GitHub and the personal lane is To Do — a third task app would violate P4), Toggl (fine, but Super Productivity's task-timer model fits solo dev better and is open-source), Notion (your stated ecosystem interest — the honest research answer is that GitHub + Obsidian already cover its jobs with better sync economics; Notion remains the fallback if Obsidian's maintenance ever tires you, and its MCP server exists if that day comes).

### 7.2 The time-tracking loop (the professional habit)

**Super Productivity is the task-timer of record.** Every board card that enters Doing gets a running task in Super Productivity (its GitHub integration can import issues directly); the timer runs while you work; the Pomodoro/timeboxing layer enforces the 25/45/90-minute card sizing (section 3.2); the day planner timeboxes the morning plan. **ActivityWatch is the passive witness** — it records where time actually went (apps, windows, browser tabs, editor files) without any manual logging; the pairing matters because task timers capture *intention* while ActivityWatch captures *reality*, and the gap between them is the honest productivity signal (the source comparison's exact framing). Weekly: Super Productivity's worklog exports into the Friday status report; ActivityWatch's merged PC+Android view (its v0.14 device selector) feeds the monthly review with the truth about where the 4-hour maintenance covenant hours actually went.

### 7.3 Obsidian: the second brain and its sync decision

The vault holds: the plan mirror, journals (daily notes = the standup artifact), client notes, research, templates. **Sync: Syncthing, Windows ↔ Android** — the researched consensus for exactly this device pair (free, private, device-to-device; the official Android app is dead since December 2024, so **Syncthing-Fork** is the app; SyncTrayzor v2 fork wraps it on Windows). Non-negotiable rules from the field reports: **one sync service per vault, ever** (never stack git + Syncthing + a cloud drive on the same folder — the Obsidian Git plugin's own README says "I would not recommend using this plugin on mobile"); ignore `.obsidian/` and `.stfolder/` in the sync config; accept the folder-share invitation on *both* ends or nothing syncs (the classic zero-byte trap); a PC that is often on acts as the always-available relay node. **Backup is separate from sync:** a scheduled git commit of the vault to a second remote (or a scheduled folder copy to another disk) runs on the PC — version history without being a live-sync channel.

### 7.4 The daily loop, end to end

**Morning (PC, 10 min):** GitHub Project → fill Ready; pick the Doing card → Super Productivity day plan (timebox the cards) → write the 3-line standup into the daily note → start the timer.
**During the day (anywhere):** phone captures go to Microsoft To Do (personal) or GitHub mobile (work issues/comments); the Doing card's timer keeps running or is paused honestly; Waiting cards get their blocker noted.
**Shutdown (5 min, the researched ritual):** move finished work to Done; note blockers on Waiting cards; pick tomorrow's first card; stop the timer; Syncthing has already moved the journal to the phone.
**Weekly:** Monday plan · Friday retro + status report (section 3.3) · Super Productivity worklog review · ActivityWatch glance.
**Monthly:** checkpoint (section 3.3) · risk register · backup restore drill · access review · metrics into the tracker (file 14).

### 7.5 What lives on the phone (Android, full stack per your answer)

GitHub mobile (notifications, issue triage, PR review-by-comment) · Super Productivity Android (timers, day plan, offline-first) · ActivityWatch Android (passive tracking, widget) · Obsidian + Syncthing-Fork (read and edit the vault anywhere) · Microsoft To Do (capture) · Twenty web/PWA (pipeline updates after client calls) · Google/Outlook calendar. The design intent: **away from the PC you can capture, review, and stay current — but deep work stays on the PC**, so the phone is a satellite of the same sources of truth, not a parallel system (P4).

---

## 8. Setup order (the first week)

1. **Day 1 — GitHub layer:** create the org, the Projects (section 3.1), the label taxonomy, the PR/issue templates, the CI workflow, branch protection on the first public repo (section 2.3–2.5), release-please.
2. **Day 2 — tracking layer:** install Super Productivity (PC + Android, GitHub integration, WebDAV/Syncthing sync target), ActivityWatch (PC + Android 0.14, aw-sync folder via Syncthing), Microsoft To Do.
3. **Day 3 — second brain:** Obsidian vault structure (journal, plan mirror, clients, templates) → Syncthing pairing with the phone (both ends accept the share; ignore `.obsidian/`, `.stfolder/`) → the separate git backup job.
4. **Day 4 — CRM:** Twenty via Docker Compose on the P7 VPS; pipeline stages (section 5.1); first contacts imported; MCP token for the CLI (file 22 section 2).
5. **Day 5 — the CLI:** file 22's integration — AGENTS.md rules, commands, agents, MCP servers; then run the first full simulated cycle (one feature through issue → branch → PR → self-review → merge → release).
6. **Weekend — templates:** proposal, SOW, contract, intake form, status report (section 5.3, section 4.4) — written once, stored in the vault, reused forever.

---

## 9. Integration with the existing plan

| Existing file | Change |
| --- | --- |
| **16 (SOP library)** | +P79 Run the engineering workflow (branch→PR→self-review→merge→release) · +P80 Run the weekly PM cycle (plan/standups/retro/status) · +P81 Run the client pipeline (discovery→proposal→onboarding→delivery→offboarding) · +P82 Run the daily/weekly device sync and shutdown ritual |
| **14 (tracking)** | Tooling section updated: GitHub Projects as PM backbone; Super Productivity + ActivityWatch as the time layer; Obsidian/Syncthing as the second brain; Twenty as CRM; the section 7.4 loops become tracked metrics |
| **13 (projects)** | section 15 pointer: the production bar (section 4) gains its *personal-ops* complement in file 21; flagship repos adopt the section 2 workflow from day one |
| **00 (README)** | Addendum 5 records files 21–22 |
| **05–08 (phase files)** | No hour changes; the weekly rhythm (section 3.3) *is* the existing P31 weekly review, now with artifacts; phase work inherits P79–P82 automatically |
| **22 (new)** | The CLI integration playbook that drives all of the above |

---

## 10. Sources

Retrieved via Parallel, 16 November 2026. **Branching/PR/CI:** fenbs.ai branching-for-small-teams-and-AI-agents (Sept 30, 2026); devtoolhub Git-workflows comparison (Aug 2025, updated Nov 2026); Atlassian trunk-based development; AWS Prescriptive Guidance branching; pineflake Git-workflow best practices (June 2026); OhGoshGit solo-project flow (May 2026); Conventional Commits 1.0.0; googleapis/release-please-action. **GitHub platform:** github.com/pricing and docs.github.com plans (Free: unlimited public repos, Actions free-unlimited on public, $12/mo private compute since the Oct 28, 2026 dollar-based change, 500 MB Packages, 120 Codespace core-hours); docs.github.com branch protection and rulesets; Tobias Krug free-plan private-repo protections (Oct 21, 2026 — the 403 finding); axonbuild branch-protection checklist (Sept 29, 2026); convika and dev.to Actions-billing analyses (Nov 2026). **Solo PM:** docs.github.com Projects best practices (sub-issues, dependencies, milestones, custom fields, iterations); fenbs.ai GitHub-Projects kanban (Sept 28, 2026); "195 Issues, Zero Chaos" (Dec 26, 2025 — risk register ISO 21502 section 6.7, PMBOK sprint capacity, Projects views/fields); Super Productivity personal-kanban guide (May 22, 2026 — WIP limits, sizing, rituals); Mike Zornek issue-status taxonomy (July 3, 2026); VEAI client-grade solo PM (July 16, 2026 — issues-as-source-of-truth, `process:ai-subagent`, agent-never-merges); FlowBoard solo-PM sprints-vs-flow. **Docs/ADRs:** adr.github.io MADR 4.0.0 and templates; Martin Fowler ADR bliki (Mar 24, 2026); AWS Prescriptive Guidance ADR process and best practices; Azure Well-Architected ADR guidance; hidekazu-konishi ADR operational patterns (docs/adr layout, index Action). **Sales:** morethan.one business-of-one onboarding (Oct 8, 2026); delivvo discovery-call guide (May 22, 2026 — Gong 519,291-call analysis: 54% listening, 11–14 questions; 10–30% conversion); fundingforgood SOW guide (Jan 19, 2026); fireproof.studio onboarding (Aug 20, 2026 — scope map, acceptance checks); soloopsguide client-lifecycle workflow (Mar 4, 2026); getflowedge onboarding (Aug 3, 2026 — six steps, 50% deposit); solowos onboarding checklist (Oct 17, 2026). **CRM:** magpiecrm open-source CRM comparison (Sept 27, 2026); getmunin CRM licences-and-agents comparison (July 15, 2026 — Twenty's first-party MCP on all plans incl. self-hosted); shipgarden Twenty-vs-EspoCRM-vs-Odoo (July 17, 2026 — hosting costs); selfhost.dev CRM run-costs (Sept 14, 2026); nodion CRM deploy guide (Oct 16, 2026); siftspace freelancer-CRM picks (Sept 9, 2026). **Tracking stack:** super-productivity.com (product, MIT, integrations) and its comparisons (April 15 / May 4, 2026); opensunsama open-source productivity comparison (Feb 1, 2026 — Super Productivity 22.2k stars, v19.1.0 Sept 2026; Vikunja official MCP, Pro-gated time tracking); activitywatch.net v0.14.0 release notes (Oct 6, 2026 — multi-device sync via Syncthing folder, Android 0.14 stable, 1M+ downloads) and platform table; freeinsteadof Todoist-alternatives comparison. **Obsidian sync:** baalda sync-alternatives (Nov 11, 2026); stephanmiller Android-sync guide (Aug 14, 2026 — official Android app discontinued Dec 2024, Syncthing-Fork successor, SyncTrayzor v2); vaultpicks comparison (July 7, 2026); eltonlabs comparison (June 23, 2026); jotura markdown-sync comparison (Oct 10, 2026); remotely-save README; the Obsidian-Git plugin README ("would not recommend… on mobile"); warpnav decision guide (July 25, 2026 — one-sync-service rule, migration order). **DORA:** dora.dev 2025 year in review (Jan 7, 2026); RedMonk DORA 2025 analysis (Dec 18, 2025); The Register DORA coverage (Sept 24, 2025); Splunk State of DevOps 2025 review (Oct 9, 2025); zbmowrey meta-analysis (Apr 4, 2026 — metric evolution, elite ratios); infrazen DORA benchmarks (Sept 25, 2026); getdx 2025-report guidance (Oct 8, 2025).
