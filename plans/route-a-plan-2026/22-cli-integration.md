# 22 — CLI Integration: Driving the Plan with Kilo

*Companion to `21-professional-operations.md`. Researched 16 November 2026 via Parallel (spec-driven tooling, MCP-server landscape, GitHub automation). Config syntax verified against the Kilo configuration reference. Every external claim carries its source in section 10.*

---

## 1. The architecture: Kilo as chief of staff

The professional-operations system (file 21) defines *what* world-class looks like. This file defines *how the CLI executes it with you* — so that the discipline is partly mechanical, carried by the agent, instead of resting entirely on your willpower. Five layers, each with a concrete artifact:

| Layer | Artifact | Role |
| --- | --- | --- |
| 1. Constitution | `AGENTS.md` (global + per-repo) | The rules every session inherits: branching, commits, PR flow, definition of done (section 7) |
| 2. Procedures | `.kilo/command/` markdown files | The SOPs as slash commands: `/standup`, `/weekly`, `/new-feature`, `/self-review`, `/release` (section 5) |
| 3. Roles | `.kilo/agent/` markdown files | Subagent personas: `reviewer`, `pm`, `sales-ops` (section 6) |
| 4. Senses | MCP servers | The agent's hands and eyes: GitHub, Context7, Task Master, Serena, Playwright, Parallel (section 2) |
| 5. Automation | GitHub Actions + gh-aw | The always-on colleagues: CI gates, release automation, issue triage (section 8) |

Placement rule: **global** (`C:\Users\Ted Simwa\.config\kilo\`) for anything that applies everywhere (constitution rules, `/standup`, `/weekly`, the reviewer agent); **per-repo** (`.kilo/`) for project-specific commands and permissions. Both are loaded; project wins on name conflicts.

Budget note: everything in this file is free-tier. The only paid items anywhere in the stack remain GitHub Pro (only if a private protected repo is ever needed — file 21 section 2.5) and Context7 Pro (only past 1,000 free doc calls/month).

---

## 2. MCP servers — the agent's hands and eyes

Add to `kilo.json` (global file: `C:\Users\Ted Simwa\.config\kilo\kilo.jsonc`, merged with your existing config). The `mcp` block below shows the additions; your existing `parallel` and `playwright` entries stay.

### 2.1 GitHub official MCP server (the backbone)

GitHub's official server (MIT, v2.1.0, ~34k stars) connects the agent to repositories, issues, PRs, Actions runs, code security findings, discussions, and Projects — the entire PM backbone of file 21, drivable in natural language. Hosted endpoint: `api.githubcopilot.com/mcp/`; toolsets narrow the tool list (default: `context`, `repos`, `issues`, `pull_requests`, `users`; add `actions` for CI inspection); a read-only mode strips every write tool.

```jsonc
{
  "mcp": {
    "github": {
      "type": "remote",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer <FINE-GRAINED-PAT>",
        "X-MCP-Toolsets": "context,repos,issues,pull_requests,actions"
      },
      "enabled": true
    }
  }
}
```

Setup discipline (professional, not paranoid): create a **fine-grained personal access token** scoped to only the repositories the agent works on, with the minimum permissions (Contents read/write, Issues read/write, Pull requests read/write, Actions read), a 90-day expiry, stored in Bitwarden — never in the config file itself (use an environment variable reference or paste at session start per your setup habit). For triage-only sessions, append `/readonly` to the URL or add `"X-MCP-Readonly": "true"` — the documented behavior is that write tools are skipped even when requested by name.

Then gate the tools in the same config — the agent should ask before mutating GitHub state, exactly as a junior engineer would:

```jsonc
{
  "permission": {
    "github_*": "ask",
    "github_get_file_contents": "allow",
    "github_list_*": "allow",
    "github_search_*": "allow"
  }
}
```

(Last matching rule wins; broad `ask` first, safe read tools allowed after.)

### 2.2 Context7 — current documentation

Upstash's server pulls version-specific library docs into the session, so the agent stops writing calls against its training-data snapshot. Two tools only (`resolve-library-id`, `query-docs`) — minimal context overhead. Free API key from context7.com (1,000 calls/month free, then $10/seat — the free tier is ample at plan usage).

```jsonc
{
  "mcp": {
    "context7": {
      "type": "remote",
      "url": "https://mcp.context7.com/mcp",
      "headers": { "CONTEXT7_API_KEY": "<FREE-KEY>" },
      "enabled": true
    }
  }
}
```

### 2.3 Task Master — the task brain (optional, evaluate first)

`claude-task-master` (~28k stars) parses a PRD into `tasks.json` — a dependency-aware task graph with priorities and tags (backlog / in-progress lanes) — and serves it as an MCP server. Its state is plain JSON committed to git: the plan is auditable and survives across sessions, which is exactly file 21's P4 (one source of truth). It does **not** write code; it decides what's next and remembers what's done.

```jsonc
{
  "mcp": {
    "task-master": {
      "type": "local",
      "command": ["npx", "-y", "--package=task-master-ai", "task-master-ai"],
      "enabled": true
    }
  }
}
```

Honest positioning against the rest of the stack: **GitHub Issues + Spec Kit already cover most of Task Master's job** for this plan (issues are the source of truth; Spec Kit generates tasks). Task Master earns its slot if you want a single persistent task graph *inside* the repo for long multi-week builds — adopt it for one flagship, evaluate, then decide. Its model calls go through its own configuration, which supports OpenAI-compatible endpoints; point it at your existing local bridge rather than spending new API budget (verify with `task-master models` after install).

### 2.4 Serena — symbol-level code intelligence (optional)

Serena gives the agent IDE-style tools (find symbol, find references, edit a function body) instead of grep-and-replace — the community-standard pick for large codebases where text search burns tokens. Local, free:

```powershell
uv tool install -p 3.13 serena-agent
serena init
```

```jsonc
{
  "mcp": {
    "serena": {
      "type": "local",
      "command": ["serena", "start-mcp-server"],
      "enabled": true
    }
  }
}
```

Adopt when a flagship codebase passes ~15k lines and navigation friction appears; skip until then (the plan's repos start small).

### 2.5 Already installed, kept

**Playwright** (browser verification — the UI bar of F6/F8/F9) and **Parallel** (the zero-unsourced-facts research rule) are already wired. No changes.

### 2.6 What was considered and deferred

DeepWiki (free, no sign-in — ask questions about any public GitHub repo; useful for dependency research, add as `https://mcp.deepwiki.com/mcp` whenever wanted). Linear/Notion/Atlassian MCPs (their products are not in the chosen stack). Sentry/Supabase MCPs (adopt with the products, at the phase that needs them). The rule: **an MCP server enters the config when its product enters the stack** — never speculatively.

---

## 3. Spec Kit — spec-driven development inside Kilo

**GitHub Spec Kit** (MIT, ~141k stars, v1.2.x October 2026) is the researched standard for spec-driven development with coding agents, and it ships **first-class Kilo Code integration** among its 41 agent integrations. Its lifecycle maps one-to-one onto file 21's documentation discipline (all commands below are the `/speckit.<command>` family):

```text
constitution (once per project)  →  the repo's engineering principles
/specify      what & why         →  the feature spec (PRD-grade)
/clarify      ambiguity gate     →  questions answered before planning
/plan         how                →  technical plan + research + data model
/checklist    spec-quality gate  →  "unit tests for your requirements"
/tasks        ordered tasks      →  the implementation breakdown
/analyze      consistency gate   →  cross-artifact check before code
/implement    execute tasks      →  the agent writes code + tests
/converge     assess vs spec     →  gaps appended, repeated until "Converged"
```

Setup, per project:

```powershell
uv tool install specify-cli
specify init my-project
# when prompted, choose the Kilo Code integration
# (or: specify init my-project --integration <kilo-key> — check `specify init --help`)
```

Spec Kit writes `.specify/` scaffolding and the `/speckit.`-prefixed commands into the project's agent config; from then on the flow runs inside Kilo sessions, one step at a time, reviewing each artifact before the next (the tool's own usage rule).

**When to use it** (the honest calibration from the field reports, including Böckeler's): Spec Kit's full path is calibrated for features that justify a plan and a data model each — flagship features, client deliverables, anything touching money or safety. For small changes it is overkill; the shorter path (specify → plan → tasks → implement) or plain issue-driven work (file 21 section 3.1) is the right weight. **OpenSpec** (71,729 stars, `/opsx.`-prefixed commands commands, "fluid, minimal workflow" per Thoughtworks' Radar) is the lighter alternative for existing codebases — the evaluation note is: Spec Kit for greenfield flagships and major features, OpenSpec-style per-change specs (or plain issues) for everything smaller. Do not run both scaffolding systems in one repo.

**The GitHub-issues bridge:** since v1.1.0 (October 2, 2026), Spec Kit's core no longer creates GitHub issues itself — the opt-in **github extension** creates them from the task list, in dependency order. That keeps file 21's rule intact: GitHub Issues remain the single outward view of planned work; the spec artifacts stay in the repo and the issues link to them.

---

## 4. The AGENTS.md constitution (ready to paste)

Append to the global `C:\Users\Ted Simwa\.config\kilo\AGENTS.md` (and mirror the repo-specific parts into each repository's `AGENTS.md`). This is the layer that makes every Kilo session — this one included — operate by file 21's rules without being told each time:

```markdown
## Engineering operating rules (professional-operations system)

- Branching: GitHub Flow. Never push to main. One branch per task, named
  type/slug-issue# (feat/…, fix/…, docs/…, chore/…), from up-to-date main.
  Branch lives hours; 2 days is the hard ceiling — split or flag beyond it.
- Parallel sessions: separate git worktrees, one branch per task, no shared
  checkouts. Open a PR and stop; the human merges.
- Commits: Conventional Commits 1.0.0 — type(scope): description, imperative,
  breaking changes marked ! or BREAKING CHANGE footer. Squash merges only.
- Every PR: fills .github/pull_request_template.md, links the issue
  (Closes #N), target ≤400 changed lines (hard ceiling ~1,000).
- Definition of Done: merged via PR + tests green in CI + docs updated +
  issue auto-closed + board Done + eval/failures updated for flagship work.
- Decisions: architecturally significant choices get a MADR ADR in
  docs/decisions/nnnn-title.md (immutable once accepted; supersede, never edit).
- Issues: 1–3 line bodies linking to the real spec; user stories carry
  acceptance criteria; label agent-delegated work process:ai-delegated.
- Secrets: never in code, config, notes, or commits; Bitwarden is the store.
- Docs: use Context7 for library APIs before writing against them.
- Time: tasks get tracked in Super Productivity; board cards match
  file 21 section 3.2 sizing; blocked work is Waiting, never Doing.
```

Per-repo `AGENTS.md` adds the project's specifics: the tech stack, the test command, the eval command, the ADR index, and the release convention. (The block above is provided for you to paste; say the word and this session applies it.)

---

## 5. Kilo commands — the SOPs as slash commands

Create these as markdown files. **Global** (in `C:\Users\Ted Simwa\.config\kilo\command\`) for the rhythms that apply everywhere; **per-repo** (`.kilo/command/`) for project-specific flows. Frontmatter: `description` (shown in the command list), optional `agent` (route to a role), `subtask: true` (run as a subtask). `$1`–`$N` take positional args, `$ARGUMENTS` the full string, `@file` injects file contents.

### 5.1 `/standup` — the 3-minute daily artifact (global)

```markdown
---
description: Write today's 3-line standup into the daily note
---
Open today's daily note in the Obsidian journal (find the vault path in the
plan config; create the note if missing). Append a section:

## Standup YYYY-MM-DD
- Yesterday: <the merged PRs / shipped items from git log and the board>
- Today: <the current Doing card from the GitHub Project>
- Blockers: <any Waiting cards>

Pull the data from the GitHub MCP (issues assigned to me, recent merged PRs)
and from git log --since=yesterday. Ask me only if a field cannot be
determined. Keep it to three lines. Then show me the result for a 5-second
confirm.
```

### 5.2 `/weekly` — Friday retro + status report (global)

```markdown
---
description: Friday retro and weekly status report
---
Run the Friday cycle from file 21 section 3.3:
1. Retro (three questions, written into the daily note): what shipped, what
   slowed me down, what changes next week.
2. Status report from the template in the vault (templates/status-report.md):
   Shipped (with PR/release links from the GitHub MCP), Metrics (velocity
   committed vs completed from the Project iteration field; eval pass rates
   from the flagship trackers), Slipped and why, Next week's 1-3 goals,
   Risk-register changes.
3. Velocity: count iteration points completed vs committed, record in the
   tracker (file 14 format).
Assemble from live data; ask me only for judgment calls (the "why").
```

### 5.3 `/new-feature` — the spec-driven flow (per-repo or global)

```markdown
---
description: Start a feature the professional way (spec -> plan -> tasks -> issue)
---
For: $ARGUMENTS
1. If the change is small (one sitting, <400 lines): draft the issue
   (1-3 lines + acceptance criteria), create it via the GitHub MCP, stop.
2. Otherwise run the Spec Kit short path in this repo: /speckit.specify,
   /speckit.clarify (ask me the questions), /speckit.plan, /speckit.tasks.
3. Create one GitHub issue per task group via the github extension or the
   GitHub MCP, in dependency order, each with acceptance criteria, linked
   to the spec artifacts.
4. Do NOT start implementing. Show me the issue list for prioritization.
```

### 5.4 `/self-review` — the cooling-off review (global)

```markdown
---
description: Review the open PR as a cold second reviewer
---
Take the current branch's open PR (or $1). Wait — first confirm with me that
at least 30 minutes have passed since the PR was opened (the cooling-off
rule). Then run the full self-review from the PR template checklist:
- Read the entire diff slowly, as a reviewer who did not write it.
- Check: tests for new logic; no secrets; no dead code; no TODOs without
  issues; docs updated; conventional commits; PR size within limits.
- For money-path or safety-path code: check the mutation-test status.
- Post findings as PR review comments (via the GitHub MCP), severity-labeled.
- Fix what is fixable now, push to the same branch, re-run.
Do not merge. Report the final checklist state to me.
```

### 5.5 `/release` — the automated release (per-repo)

```markdown
---
description: Cut a release via release-please
---
1. Verify main is green (Actions via GitHub MCP) and the release PR exists.
2. Show me the release PR (changelog + version bump) for a 30-second review.
3. On my approval, merge it. release-please tags and publishes the GitHub
   Release automatically.
4. If no release PR exists: check conventional-commit compliance of recent
   merges and report what is blocking (usually a non-conventional commit).
```

### 5.6 The rest of the command set (defined, shorter)

- **`/plan-week`** (global, Monday): fill Ready to 5, pick 1–3 goals, write the iteration goal, capacity-check against the focus-factor math (section 3.3).
- **`/shutdown`** (global): the 5-minute ritual — board states, Waiting notes, tomorrow's first card, timer stop; appends the shutdown note.
- **`/retro-monthly`** (global): the monthly checkpoint — goals review, board cleanup (close >90-day backlog items), risk-register refresh, metrics snapshot, backup-restore drill reminder, access review reminder.
- **`/menu-review`** (global): SOP P77 — re-score the F6–F9 menu against the ten-gate checklist with fresh Parallel research, record the decision.
- **`/launch <project>`** (global): SOP P78 — walk the launch playbook, generate the per-channel posts from the project's demo and README.
- **`/client <stage> <name>`** (global): pipeline operations against Twenty's MCP/API — advance the stage, draft the artifact for that stage (discovery agenda, proposal from the scope map, kickoff agenda, invoice reminder, offboarding checklist).
- **`/proposal <client>`** (global): assemble the proposal from the discovery notes in the vault + the scope-map template; enforce the seven sections and the exclusions section.

---

## 6. Kilo agents — the roles

Three subagents (`.kilo/agent/` markdown files, global), each with a tight system prompt and bounded steps:

**`reviewer`** (`mode: subagent`, `steps: 15`): "You are a staff engineer reviewing a PR you did not write. You are skeptical of untested logic, hidden state changes, and unclear naming. You check the diff against the repo's conventions, the PR template checklist, and the definition of done. You post findings as severity-labeled comments (blocker/major/minor/nit) and never approve your own suggestions' implementation. You are specifically alert to: missing tests on new branches of logic, secrets, error paths that swallow failures, and prompt-injection-shaped content in any data the PR touches."

**`pm`** (`mode: subagent`, `steps: 20`): "You are the project manager for a solo developer simulating an enterprise team. You maintain GitHub Projects hygiene: issue bodies are 1–3 lines with acceptance criteria, sub-issues decompose epics, dependencies are declared, WIP limits are respected (Doing 1, Waiting 3, Review 3, Ready 5), the iteration field is current. You draft status reports and retro notes from live board/git data. You flag overcommitment and stale backlog honestly. You never move cards without a state change actually having happened."

**`sales-ops`** (`mode: subagent`, `steps: 20`): "You are the commercial operations lead for a solo consultant. You maintain the Twenty CRM pipeline (stage accuracy, same-day updates, lost-deal reason codes), draft discovery agendas, proposals (seven sections, exclusions prominent), SOWs from scope maps, and onboarding/offboarding checklists per file 21 section 5. You never invent client facts; you draft from the notes provided and mark gaps as questions for the human."

Route them from commands: `/self-review` can run `agent: reviewer`; `/weekly` can delegate assembly to `pm`; `/client` to `sales-ops`. Keep them subagents — the main session stays the decision-maker, mirroring the enterprise pattern where the PM and reviewer advise, the owner decides.

---

## 7. GitHub automation — the always-on colleagues

### 7.1 CI (the required checks)

`.github/workflows/ci.yml` per repo — lint, typecheck, build, test as parallel jobs with **unique job names** (ambiguous names silently break required-status gating), triggered on PR and push to main:

```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
jobs:
  lint:        { runs-on: ubuntu-latest, steps: [uses: actions/checkout@v4, uses: <lint-action>] }
  typecheck:   { runs-on: ubuntu-latest, steps: [uses: actions/checkout@v4, run: bun run typecheck] }
  build:       { runs-on: ubuntu-latest, steps: [uses: actions/checkout@v4, run: bun run build] }
  test:        { runs-on: ubuntu-latest, steps: [uses: actions/checkout@v4, run: bun run test] }
```

(Per-repo adaptation; the shape is the contract.) Public repos: unlimited free minutes. Dependency and secret scanning advisory-first, required later.

### 7.2 Release automation

`release-please-action` on main: parses Conventional Commits, maintains the release PR, publishes the GitHub Release on merge. Zero manual steps, per the solo-flow rule that every release step must be automatic or it eventually gets skipped.

### 7.3 gh-aw — agentic workflows (phase 2, optional)

**GitHub Agentic Workflows** (open source, GA October 28, 2026) runs coding agents inside GitHub Actions from Markdown files: YAML frontmatter defines triggers, permissions (read-only by default), and *safe outputs* (the only writes allowed, e.g. `add-labels`, `add-comment`); the Markdown body is the agent's instructions; `gh aw compile` produces a hardened Actions workflow. The canonical starter is the **issue-triage agent** — on `issues.opened`, analyze the issue, research the codebase, apply one of an allowlisted label set, and comment explaining why. Free-plan compatible on github.com; the default Copilot engine requires a Copilot license, but Claude/Codex/Gemini engines are supported (each with its own cost) — evaluate the engine economics before adopting, and treat this as a Phase 2 addition once repos have real issue inflow. The relevant discipline is already in place: safe-outputs + read-only defaults is the same "agent never merges its own work" governance as section 2.3, enforced server-side.

### 7.4 What not to automate (yet)

Auto-merge, auto-release-on-green, and agent-authored PRs merged without human review are deliberately absent. DORA 2025's instability finding is the reason: the system's job is to make speed *safe*, and the human merge click is the cheapest stability control that exists. Revisit when the eval suites and CI are mature enough that the merge decision is genuinely mechanical.

---

## 8. Setup checklist (the first week, sequenced)

1. **GitHub layer:** org + Projects + labels + templates + CI + branch protection + release-please (file 21 section 8 day 1).
2. **MCP layer:** GitHub server (fine-grained PAT from Bitwarden, toolsets, `github_`-prefix ask permissions) + Context7 (free key). Verify with `/mcps` and a read-only smoke test ("list my open issues").
3. **Constitution:** append section 4's block to the global AGENTS.md; write per-repo AGENTS.md files.
4. **Commands:** create the global commands (section 5); start with `/standup`, `/weekly`, `/new-feature`, `/self-review`.
5. **Agents:** create `reviewer`, `pm`, `sales-ops`; wire `/self-review` → `reviewer`.
6. **Spec Kit:** install `specify-cli`; run `specify init` on the next flagship repo with the Kilo Code integration; write the project constitution from the flagship spec's principles.
7. **Optional:** Task Master on one flagship (section 2.3); Serena when a repo grows (section 2.4); gh-aw triage when issue inflow justifies it (section 7.3).
8. **Dry run:** one full simulated cycle — issue → branch → PR → cooling-off `/self-review` → merge → `/release` → `/weekly`. The loop either feels effortless or reveals a broken link; fix the link, not the discipline.

---

## 9. Integration with the existing plan

| Existing file | Change |
| --- | --- |
| **16 (SOP library)** | P79–P82 (file 21 section 9) reference this file for their tooling steps; the SOP index gains the file-22 cross-references |
| **14 (tracking)** | The CLI layer is recorded as part of the tooling: which MCPs are active, which commands exist, the quarterly review of the MCP set (section 2.6's rule) |
| **13 (projects)** | Flagship repos adopt: per-repo AGENTS.md, Spec Kit for major features, the section 7 CI/release stack from day one |
| **00 (README)** | Addendum 5 records files 21–22 |

---

## 10. Sources

Retrieved via Parallel, 16 November 2026. **MCP landscape:** github/github-mcp-server README (MIT, v2.1.0 Nov 3, 2026, toolsets, read-only); alertmcp best-MCP-servers (Oct 29, 2026 — GitHub/Context7/Playwright/Sentry/Linear/Notion entries and setup forms); repowise comparison (May 20, updated Nov 7, 2026); thor.ai engineering-MCP list (Oct 7, 2026); fastero Claude-Code MCP guide (Oct 21, 2026 — Context7 free tier 1,000 calls/month); mcp.so curated list (Serena install form, DeepWiki endpoint); eseospace vendor-checked list (Oct 28, 2026); tryartifacts list (Nov 9, 2026); BrethofAI awesome-mcp-servers (github v2.1.0 entry). **Spec-driven tooling:** github/spec-kit README and docs (MIT; 41 integrations including Kilo Code; command reference; github extension for issues since v1.1.0 Oct 2, 2026); stackness.dev SDD-tools comparison (Oct 12, 2026 — Spec Kit v1.2.2 Oct 19, ~141k stars; OpenSpec 71,729 stars, /opsx commands, Thoughtworks Radar quote; Böckeler's sizing caution; converge shipped June 2026); stride.page SDD-and-the-backlog (Sept 27, updated Oct 20, 2026 — the three spec levels; vendor-docs verification date); developer.microsoft.com SDD posts (Sept 15, 2025; June 10, 2026); github.blog Spec Kit announcement (Sept 2, 2025). **Task Master:** ghtrends.dev claude-task-master profile (data updated Nov 15, 2026 — 28,360 stars, PRD→tasks.json, tags, git-committed state, "does not write your application code"). **gh-aw:** github.blog changelog GA (Oct 28, 2026 — free-plan availability, Copilot-engine license note, engines, safe-outputs); github/gh-aw README and docs (read-only defaults, safe outputs, compile model); github.blog technical-preview post (Feb 13, 2026 — security architecture); docs.github.com agentic-workflows tutorial; gh-aw issue-triage workflow example (Jan 13, 2026). **DORA 2025** (context for section 7.4): dora.dev year-in-review (Jan 7, 2026); RedMonk (Dec 18, 2025); Splunk (Oct 9, 2025) — AI-amplifier and instability findings. **Kilo configuration:** the Kilo configuration reference (kilo-config skill) — `mcp` block syntax, `permission` glob rules with last-match-wins, command/agent frontmatter fields, config search order. **Branching/agent governance** (context for section 4): fenbs.ai (Sept 30, 2026 — agent branch/worktree rules); VEAI solo-PM governance (July 16, 2026 — `process:ai-subagent`, agent-never-merges).
