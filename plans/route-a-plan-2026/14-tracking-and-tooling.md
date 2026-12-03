# 14 — Tracking and Tooling

A plan you cannot measure is a wish. This file defines the system of record, the views, the rituals, and the exact definitions of every metric used in the phase files. It is deliberately small: five tools, four rituals, twelve metrics.

---

## 1. The system of record

**One file per week, one board per phase, one dashboard per month.** Everything else is optional.

| Layer | Tool | Cost | Purpose |
| --- | --- | --- | --- |
| Notes and logs | Obsidian (or plain Markdown in a folder) | Free | Daily log, weekly reviews, decisions |
| Board | Notion (or Trello/Linear free) | Free | Tasks by phase, one card per deliverable |
| Calendar | Google Calendar | Free | Time blocks; the day-level scripts live here |
| Time | Toggl Track or Clockify | Free | Billable vs product vs sales hours |
| Money | Google Sheets (or a spreadsheet in the vault) | Free | Income, expenses, portfolio, net worth |
| Code | GitHub | Free | Projects, CI, issues |
| Writing | Your own blog (Hugo/Astro on Cloudflare Pages) | Free | Case studies, posts |

**Why not one app for everything.** Because you will spend more time configuring it than using it. The board answers "what now", the vault answers "why", the sheet answers "how much", the calendar answers "when". Four questions, four places.

---

## 2. The vault structure

```text
career/
├── 00-inbox/
├── 01-daily/                 YYYY-MM-DD.md
├── 02-weekly/                2026-W46.md
├── 03-monthly/               2026-11.md
├── 04-quarters/              2026-Q4.md
├── 05-phases/                one note per phase, linked to this plan
├── 06-clients/               one note per client: contacts, scope, invoices, notes
├── 07-projects/              one note per shipped project
├── 08-pipeline/              leads, proposals, outcomes
├── 09-learning/              notes, ADRs, post-mortems
├── 10-money/                 income, expenses, portfolio, tax
└── 11-decisions/             one ADR-style note per significant decision
```

**Naming:** dates are ISO (`2026-11-15`), weeks are ISO (`2026-W46`). This sorts correctly and never needs a folder for a year.

**Linking:** every client note links to its invoices and projects; every project links to its case study; every decision links to the phase it affected. The vault should answer "why did I do this" in two clicks.

---

## 3. The daily log (5 minutes)

Template:

```text
## 2026-11-15
**Focus:** [one sentence]
**Touches:** outreach 10 | replies 2 | calls 0
**Build:** 2.5 h | **Delivery:** 3 h | **Sales:** 1.5 h
**Shipped:** [what exists now that did not yesterday]
**Blocked:** [what needs a decision]
**Money:** invoiced 0 | received 0 | pipeline 2,400
```

Rules:
- Written at the end of the day, not the start.
- "Shipped" must be true. "Worked on" is not a ship.
- If three days in a row have an empty "Shipped", the week is failing; stop and fix the plan.

---

## 4. The weekly review (30 minutes, Sunday)

| Step | Question | Output |
| --- | --- | --- |
| 1 | What shipped? | List of shipped items, with links |
| 2 | What did the numbers do? | Income, pipeline, hours, product metrics |
| 3 | What did I learn? | One sentence, written down |
| 4 | What is the constraint this week? | One constraint, named |
| 5 | What are the three tasks for next week? | Three tasks, scheduled |
| 6 | What am I avoiding? | One honest sentence |

The review is not a diary. If it takes more than 30 minutes, you are writing too much.

---

## 5. The monthly review (60 minutes)

| Section | Contents |
| --- | --- |
| Scorecard | Twelve metrics (below), this month vs last vs target |
| Money | Income, expenses, savings rate, tax set-aside, net worth |
| Pipeline | Leads, proposals, wins, losses, reasons |
| Product | Signups, activation, MRR, churn, support load |
| Time | Hours by category; effective hourly rate |
| Health | Sleep, exercise, one sentence on mood |
| Decision | One decision made or deferred, with a date |

---

## 6. The twelve metrics

| # | Metric | Definition | Target by phase |
| --- | --- | --- | --- |
| 1 | Monthly income | Cash received, not invoiced | P1: KSh 20k; P4: US$2k; P8: US$5k; P10: US$10k |
| 2 | Foreign income share | USD/EUR receipts ÷ total | 0 until m6; >80% by m18 |
| 3 | Pipeline value | Weighted by stage probability | ≥3× monthly target |
| 4 | Touches | Emails + DMs + proposals + calls | 50/wk (P1), 75/wk (P4), 40/wk (P8+) |
| 5 | Reply rate | Replies ÷ touches | ≥10% (cold), ≥30% (warm) |
| 6 | Proposal win rate | Wins ÷ proposals sent | ≥15% (P4), ≥25% (P8) |
| 7 | Effective hourly rate | Income ÷ all tracked hours | Rising every month; ≥US$35 by m24 |
| 8 | Shipped items | Projects with a user, a README and a walkthrough | 1 per 4 weeks (P1–4) |
| 9 | Portfolio | Investments at market value | KSh 300k (m12), US$25k (m24), US$100k (m48) |
| 10 | Net worth | Assets − liabilities, same method each time | See phase gates |
| 11 | Savings rate | (Income − expenses) ÷ income | ≥40% from m12; ≥45% from m24 |
| 12 | Buffer months | Liquid cash ÷ monthly essential costs | 3 (m9), 6 (m18), 6 permanently |

**Effective hourly rate is the metric most people ignore and the one that matters most.** Income can rise while your rate falls, because you are working more hours for the same money. Track both.

**Owner earnings** (from Phase 10): profit + your salary − the market rate to replace you. If it is negative, the business is paying you with your own time.

---

## 7. The evidence log

Every claim you make publicly — on a CV, a proposal, a case study, a post — goes in one file with a source. This is the difference between a credible professional and someone who repeats numbers they heard.

Template:

```text
### Claim
M-Pesa processes X transactions per day.
Source: [title](url), published YYYY-MM-DD, accessed YYYY-MM-DD.
Confidence: high/medium/low. Conflict: none / [other source].
```

Use it for rates, market sizes, tool costs and any statistic you put in a proposal. When a client asks "where did you get that", you answer in ten seconds.

---

## 8. The decision log

Every significant decision gets a one-page note:

```text
# 2026-11-15 — Choose Postgres over SQLite for the reconciliation engine
Context: multi-user, concurrent writes, reporting queries.
Options: SQLite (simple, single file), Postgres (concurrency, extensions).
Decision: Postgres.
Why: concurrent accountants; row-level security later; managed backups.
Cost: US$0 on Neon free tier, ~US$19/mo at scale.
Revisit: if usage stays single-user at month 6.
```

Six months later, this file is worth more than any tutorial you watched. It is also the single best interview artefact you own: "here is how I make decisions."

---

## 9. The public-facing track

| Asset | Updated | Why |
| --- | --- | --- |
| GitHub profile README | Monthly | The first thing a technical reviewer sees |
| Personal site with 3 case studies | Per project | The only marketing that compounds |
| LinkedIn headline and about | Quarterly | Recruiters and clients search here |
| CV (one page, PDF) | Per role change | Still required by 60% of clients |
| Upwork profile | Per skill added | Conversion depends on specialisation |
| Testimonials file | Per happy client | Ask within 48 hours, every time |

**Ask for the testimonial in the same message where you deliver the result.** The best moment is the moment of relief, not a week later.

---

## 10. Tool costs, consolidated

| Tool | Free tier | Paid |
| --- | --- | --- |
| Obsidian | Yes | US$0 (sync optional) |
| Notion | Yes | US$10/mo |
| Toggl | Yes | US$9/mo |
| GitHub | Yes | US$4/mo (Copilot) |
| Sentry | Yes (5k errors) | US$26/mo |
| Neon/Supabase | Yes | US$19–25/mo |
| Cloudflare Pages | Yes | US$0 |
| PostHog | Yes (1M events) | US$0–20/mo |
| Vercel/Fly/Render | Yes | US$5–20/mo |
| **Total** | **US$0** | **US$0–100/mo** |

Everything in Phase 1 runs on free tiers. The first paid upgrade is a domain (US$10–12/year) and hosting when a real user needs it.

---

## 11. The anti-tracking rule

Three things are deliberately not tracked: hours spent learning (it becomes a vanity metric), number of courses completed (nobody cares), and follower counts. Track money, shipped things, and the constraint. That is all.

---

## 12. Sources

| Claim | Figure | Source | Date |
| --- | --- | --- | --- |
| Upwork conversion benchmark | 11.98% average proposal view/reply | [Upleadator](https://upleadator.com/blog/upwork-proposal-statistics/) | 2026-09-22 |
| LinkedIn reply rate | 10.3% DM reply | [Salesforge](https://www.salesforge.ai/blog/linkedin-outreach-statistics) | 2026-09-22 |
| AI tool pricing | Claude Pro US$20; Copilot Pro US$10; Cursor US$8–30 | Vendor pages | checked 2026-11 |
| Kenyan freelancer tax | TOT 1.5% excludes professional fees | [KRA](https://www.kra.go.ke/individual/filing-paying/types-of-taxes/turnover-tax-tot) | checked 2026-11 |

## 13. SOP index — procedures used in this file

| Activity in this file | Procedures (file 16) |
| --- | --- |
| The system of record (section 1) | P06 |
| The daily log (section 3) | P06 |
| The weekly review (section 4) | P07 |
| The monthly review (section 5) | P65 |
| The twelve metrics (section 6) | P57, P65 |
| The evidence log (section 7) | P06, P13 |
| The decision log (section 8) | P65 |
| The public-facing track (section 9) | P13 |
| Tool costs (section 10) | P38, P40 |
| Vault backup | P04 |

---

Addendum (16 November 2026): flagship project tracking

From file 13 v2, the five flagship projects (F1 mcp-manifest, F2 agent-provenance, F3 pesa-settle, F4 biashara, F5 agent-settle) add three tracked lines:

- **Weekly:** the maintenance covenant check (file 13 section 4.7) - 4 hours/week per active flagship post-v1.0 for triage, dependency updates, and release cadence. A flagship that misses two consecutive weeks gets a decision: co-maintainer, maintenance mode, or deschedule. Silent drift is the failure mode the covenant exists to prevent.
- **Monthly review:** per-flagship metrics - stars, contributors, downloads/installs, real deployments/users, eval-suite pass rate, OpenSSF Scorecard score, DORA metrics from the repo's own pipeline.
- **Gate reviews:** each flagship's kill criteria (file 13 sections 5.11, 6.11, 8.10, 9.10) are evaluated explicitly at the phase gates - decided, not drifted.

**Wave-2 menu tracking (file 20):** the four additional flagship projects (F6–F9) are a menu, not a schedule. Track: (1) the quarterly re-score — every project re-scored against the ten-gate checklist (file 20 section 2) with current evidence, scores recorded in the decision log; (2) the selection decision — 0–2 projects selected onto the OSS-track hours per period, with the scores that justified it; (3) for any active wave-2 project, the same covenant metrics as wave 1 (weekly 4-hour maintenance check, monthly stars/contributors/installs/deployments/eval-pass-rate/Scorecard/DORA, gate-review kill-criteria evaluation).

**Professional-operations tooling (files 21-22):** the tracking layer is now specified end to end. PM backbone: GitHub Issues + Projects (org-level, six columns, WIP limits Doing 1 / Waiting 3 / Review 3 / Ready 5, iteration field, custom fields, built-in automations). Time layer: Super Productivity (task timers, day plan, GitHub issue sync, Android) + ActivityWatch (passive, Android, multi-device sync via Syncthing since v0.14.0). Second brain: Obsidian vault synced PC<->Android via Syncthing-Fork (one sync service per vault; separate git backup). Personal capture: Microsoft To Do. Client pipeline: Twenty CRM self-hosted (first-party MCP server). CLI layer: GitHub + Context7 MCP servers in kilo.json, Spec Kit for spec-driven features, commands /standup /weekly /plan-week /shutdown /new-feature /self-review /release /retro-monthly /menu-review /launch /client, agents reviewer/pm/sales-ops, and the AGENTS.md engineering constitution. Quarterly review of the MCP set: a server enters only when its product enters the stack.
