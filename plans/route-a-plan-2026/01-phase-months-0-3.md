# Phase 1 — Months 0–3: Foundation and First Cash

**Phase window:** Week 1 (Monday 16 November 2026) to Week 13 (Sunday 14 February 2027).

---

## 1. Phase purpose and gate

This phase exists to solve one problem: **you have no evidence that you can build anything, and no money.** Everything else — specialisation, foreign clients, US$1m — is blocked behind that.

The phase has two parallel jobs, and they are not sequential:

- **Build:** four small production systems, deployed, public, dated, with a README a stranger can follow.
- **Sell:** from week 6, sell a fifth thing — a small paid engagement — to Kenyan businesses.

You will feel that selling before you are "ready" is premature. It is not. The first sale is the event that converts you from a learner into a practitioner, and it is the only event in this phase that changes how buyers see you.

### The gate

> **Gate 1 passes when all three are true:**
> 1. Four systems are live at public URLs, each with a README, a live link and a dated changelog.
> 2. You have completed at least one paid engagement (any amount ≥ KSh 15,000) **or** accepted a local role at ≥ KSh 150,000/month.
> 3. You have sent at least 60 targeted outreach messages and had at least 12 conversations.

If only (1) is true at week 13, you continue building and selling into Phase 2 with the same targets — you do not advance the income gate but you do not restart. If (1) is not true, something is structurally wrong: go to section 13.

### Why these three and not "get a job"

Because a job is one buyer, and you need to learn to sell to many. The paid engagement can be KSh 15,000 for a two-week website. The point is not the money; it is that a stranger transferred value for work you produced, which changes what you believe about yourself and what a future client sees on your invoice history.

---

## 2. SMART goals

Each goal is written so that a stranger could check it without asking you anything.

| # | Goal | Specific | Measurable | Achievable | Relevant | Time-bound |
| --- | --- | --- | --- | --- | --- | --- |
| G1.1 | Ship four production systems | P1 reconciliation tool, P2 API with tests and CI, P3 M-Pesa integration demo, P4 data/dashboard project (see file 13) | 4 live URLs + 4 READMEs + 4 ADRs | Yes — each is 40–120 hrs at your level with AI assistance | This is the entire evidence base for Phases 2–4 | By end of week 10 |
| G1.2 | Establish public professional presence | GitHub, LinkedIn, one-page portfolio site, one technical write-up | All four live; LinkedIn ≥150 connections in target roles; 1 post/week for 12 weeks | Yes | Foreign buyers check all four | By end of week 4, maintained weekly |
| G1.3 | Generate first paid engagement | One Kenyan SME pays ≥ KSh 15,000 for a delivered system or service | Signed scope + M-Pesa receipt + delivered artefact | Yes — V16/V18/V19 in your prior brief take cash in 14–21 days | Proves you can sell and deliver | By end of week 9 |
| G1.4 | Build the sales habit | 60 targeted outreach messages, 12 conversations | Logged in the tracker with date, channel, target, response | Yes — 5/day from week 6 | Selling is the skill that compounds | By end of week 13 |
| G1.5 | Choose a specialisation on evidence | Written decision memo with the data behind it | 1-page memo, dated, with the probe results | Yes | Wrong niche costs 12 months | Week 12 |
| G1.6 | Zero new debt, positive cash | No borrowing; any income covers costs | Bank/M-Pesa statements show no new credit | Yes | Downside protection | Continuous |
| G1.7 | Working environment | Reliable internet + working laptop + backup power | Speed test ≥10 Mbps down / 3 Mbps up; 4-hr battery or backup | Yes at KSh 0–2,000 if you already have a laptop | Client calls fail without this | Week 1 |

**Note on G1.7:** if you do not have a working laptop, that is the one thing that must be solved before week 1, and it is the only legitimate reason to spend capital. The 2026 Kenyan market: refurbished ThinkPad T14 or HP EliteBook 840 G7 at **KSh 35,000–45,000** is the best value for a developer (Grade A refurbished, backlit keyboard, magnesium frame); a new HP 250 G10 at **KSh 52,000–58,000** is the new-machine floor. Do not buy above KSh 60,000 in Phase 1.

---

## 3. Entry conditions and exit criteria

**Entry (must be true on day 1):**
- You have a working computer and can run a terminal.
- You have at least 45 hours/week available.
- You have an ID and can register for a KRA PIN (free).
- You have a phone number registered in your name (needed for M-Pesa, SHA, eCitizen).

**Exit (gate, restated as a checklist):**
- [ ] 4 systems live, each with README + ADR + live URL
- [ ] Portfolio site live on a real domain
- [ ] GitHub with ≥120 commits across the 13 weeks and 4 pinned repos
- [ ] LinkedIn with a headline, an about section, and 12 posts
- [ ] 60+ outreach messages logged, 12+ conversations
- [ ] 1 paid engagement delivered, invoiced and paid
- [ ] Specialisation memo written and dated
- [ ] No new debt; tracker shows hours and spend
- [ ] Phase 2 plan reviewed and adjusted against what you actually learned

---

## 4. The 13-week schedule

Hours assume 45/week: Mon–Fri 7 hrs (08:00–12:00, 14:00–17:00), Sat 6 hrs (09:00–15:00), Sun 4 hrs (14:00–18:00, review + reading). Adjust the clock times to your household; keep the totals.

### Week 1 — Environment, accounts, and the first commit

**Theme:** remove every excuse and every setup blocker in seven days.

| Day | Block | Task | Proof |
| --- | --- | --- | --- |
| Mon | AM | Install VS Code, Git, Node 22 LTS, Python 3.12, Docker Desktop, Windows Terminal, PowerShell 7. Create GitHub account under your real name. | `git --version`, `node -v`, `python --version` all succeed |
| Mon | PM | Install an AI coding agent. **Choice: GitHub Copilot Free** over Claude Pro/Cursor because it costs US$0, includes CLI and agent mode, and 2,000 completions/month is enough for Phase 1. Upgrade decision deferred to Phase 3. | Copilot responds in the editor |
| Tue | AM | Set up SSH keys, commit signing, and a `.gitignore` template. Create the `dotfiles` repo. | First signed commit pushed |
| Tue | PM | Create accounts: LinkedIn (headline + photo), X, Dev.to or Hashnode, a free Vercel account, a free Neon or Supabase Postgres, a free Cloudflare account. | All six accounts exist |
| Wed | AM | Write the LinkedIn headline and About section (see section 9 for the exact text). | Profile published |
| Wed | PM | Buy a domain (~US$10–12/yr for `.com`; `.co.ke` is also available in KES from Kenyan registrars). Point it at Cloudflare. | `dig` resolves; DNS managed in Cloudflare |
| Thu | AM | Set up the portfolio scaffold: Astro or plain HTML + Tailwind, deployed to Vercel on the custom domain. | Site live at `yourdomain.com` |
| Thu | PM | Write the portfolio's first page: one paragraph on who you are, one on what you build, links to GitHub and LinkedIn. No fake projects. | Page live |
| Fri | AM | Set up the tracker (Notion free): board, calendar, metrics table. Import the phase task list from this file. | Board shows Phase 1 tasks |
| Fri | PM | Set up the daily journal file and the weekly review template. Book recurring calendar blocks for the next 13 weeks. | Calendar shows 13 weeks of blocks |
| Sat | AM | **Skill block:** complete the first 4 hours of CS50x (free, Harvard, via edX) or The Odin Project's Foundations if you already know C. | Notes committed to `learning-log` repo |
| Sat | PM | Read the Daraja "Getting Started" page end to end and write a 1-page summary of what an STK push actually does. | Summary committed |
| Sun | PM | Weekly review #1. Set week 2 tasks. | Metrics row 1 filled |

**Week 1 hard rule:** if you have not pushed a commit by Tuesday 18:00, stop reading and push something. The first commit is the psychological gate.

**Security baseline — mandatory Week 1 additions (gap closure, November 2026; procedures P02–P04 in file 16):**

| When | Task | Proof |
| --- | --- | --- |
| Mon PM (with accounts) | Install a password manager (Bitwarden free); every account created this week gets a generated 20+ character password and app-based 2FA at creation — never SMS where avoidable | Manager's vault has 10+ entries, zero reused |
| Tue PM | Buy the domain with registrar lock + 2FA enabled immediately; recovery codes for every account printed and stored offline (paper, not screenshots) | Recovery kit in the physical vault |
| Wed PM | Hard-en the primary email: passkey or authenticator app, forwarding rules checked, signed-in devices reviewed | Email = the account that resets everything, protected accordingly |
| Thu PM | 3-2-1 backup skeleton: cloud sync configured, external drive encrypted, first offline copy taken and disconnected | Backup exists before there is much to back up |
| Fri AM | Restore test: create a test file, delete locally, restore from cloud copy. Write the disaster card v1 (what's backed up where, restore order: credentials → code → client data) | Restore proven; card printed |
| Weekly from now on | 15-minute credential audit (P03 step 6): reused-password report, stale tokens revoked, no secrets in plain text anywhere | Audit row in the weekly review |

This block exists because the original plan had no personal security baseline at all — the largest unpriced risk in a plan that handles client payment infrastructure. File 17 (Gap 1) documents the evidence; file 16 (P02–P04, P39, P72) holds the full procedures.

### Week 2 — Project 1 begins: the reconciliation engine

**Theme:** build the thing that Kenyan SMEs will pay for first.

Project 1 (P1 in file 13) is an **M-Pesa statement → invoice reconciliation tool**: upload an M-Pesa statement PDF/CSV and a list of invoices, get a matched ledger, a list of unmatched receipts, an ageing report of who owes what, and a one-page summary.

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Write the spec: inputs, outputs, edge cases (reversals, charges, Fuliza, multiple payers, partial payments). One page. Commit as `docs/spec.md`. |
| Mon | PM | Design the data model on paper: `transactions`, `invoices`, `matches`, `customers`. Draw the ERD. Commit as `docs/erd.md`. |
| Tue | AM | Scaffold: Next.js (or plain React + Vite) + FastAPI or Node/Express + Postgres. Pick one stack and do not change it for 13 weeks. |
| Tue | PM | Implement CSV ingest with validation and error reporting. Write 5 unit tests. |
| Wed | AM | Implement the matching algorithm: exact amount + reference, then fuzzy amount + date window, then manual queue. |
| Wed | PM | Build the unmatched-receipts view and the ageing report. |
| Thu | AM | Add the one-page summary (money in, money out, outstanding, top 5 debtors). |
| Thu | PM | Deploy to Vercel + a managed Postgres free tier. Fix the deployment issues (there will be several). |
| Fri | AM | Write the README: what it does, who it is for, how to run it, screenshots, known limitations. |
| Fri | PM | Write ADR-001: why this stack, why this matching order, what you would reverse. |
| Sat | AM | Seed with synthetic data: generate 400 realistic M-Pesa lines and 180 invoices, including 12 deliberately unmatched. |
| Sat | PM | Record a 90-second Loom walkthrough. Upload unlisted. |
| Sun | PM | Weekly review #2. |

**Week 2 proof:** a live URL where a stranger can upload a sample statement and see a reconciled ledger.

### Week 3 — Project 1 finished and published

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Fix everything the Loom exposed. Add empty states, loading states, error messages a non-technical person can read. |
| Mon | PM | Add auth (email + password with a proper hash, or magic link). Multi-tenancy if you plan to sell it as SaaS later. |
| Tue | AM | Write the case study: the problem, the approach, the before/after numbers, what you learned. 800 words. |
| Tue | PM | Publish the case study on your site and cross-post to Dev.to/Hashnode. |
| Wed | AM | LinkedIn post #1: "I built a tool that reconciles M-Pesa statements against invoices. Here is what I found in 400 real-format transactions." |
| Wed | PM | Start the outreach list: 40 Kenyan businesses in one category (start with wholesale/hardware distributors). Name, owner, phone, address, source. |
| Thu | AM | Skill block: SQL joins, window functions, and indexing. Do 10 exercises. |
| Thu | PM | Skill block: write 10 more tests, including one that fails and then passes. |
| Fri | AM | Polish P1: performance on 5,000 rows, pagination, export to CSV/Excel. |
| Fri | PM | Update the portfolio homepage with P1 as the lead project. |
| Sat | AM | Begin Project 2 (P2): the API with tests, CI and observability. Write the spec. |
| Sat | PM | Build the skeleton: FastAPI or Express, OpenAPI docs, health endpoint, structured logging. |
| Sun | PM | Weekly review #3. |

### Week 4 — Project 2: the engineering-maturity signal

P2 exists to prove you can do what employers call "engineering": tests, CI, migrations, logs, and a deploy you can roll back.

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Implement 3 endpoints with validation, error contracts, and pagination. |
| Mon | PM | Add Postgres with migrations (Alembic or Prisma). Seed script. |
| Tue | AM | Write the test suite: unit + integration, ≥70% coverage on the service layer. |
| Tue | PM | Add GitHub Actions: lint → typecheck → test → build → deploy. Make it green. |
| Wed | AM | Add structured logging, request IDs, and a `/health` and `/metrics` endpoint. |
| Wed | PM | Deploy to a real host (Fly.io, Railway, Render, or AWS free tier). Add a staging environment. |
| Thu | AM | Write the runbook: "if X happens, do Y" for 5 failure modes. |
| Thu | PM | Write ADR-002. |
| Fri | AM | Break it deliberately: kill the DB, exceed rate limits, send malformed input. Document what happened. |
| Fri | PM | LinkedIn post #2: "What I learned breaking my own API on purpose." |
| Sat | AM | Outreach: send the first 10 messages (script in section 9). |
| Sat | PM | Follow up on week 3 list; book 2 calls for next week. |
| Sun | PM | Weekly review #4. |

**Week 4 proof:** a green CI badge, a staging URL, and 10 outreach messages sent.

### Week 5 — Project 3: M-Pesa Daraja integration

This is the Kenyan moat. It is also the fastest-selling service in your prior brief (V17: KSh 25,000 per integration, 18 days to first cash).

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Register on the Safaricom Developer Portal. Create a sandbox app. Get consumer key/secret and passkey. |
| Mon | PM | Implement STK Push (Lipa na M-Pesa Online) against sandbox short code 174379. |
| Tue | AM | Implement the callback handler: idempotency, retries, signature/validation, and reconciliation against your own order record. |
| Tue | PM | Implement C2B confirmation and validation URLs. Handle the failure paths. |
| Wed | AM | Build a demo storefront: one product, "pay KSh 1", and a page that shows the payment landing and matching to the order. |
| Wed | PM | Write the integration guide: a 2-page document explaining the flow, the gotchas, and the timeline. This becomes your sales asset. |
| Thu | AM | Deploy the demo. Test with sandbox test numbers. |
| Thu | PM | Write ADR-003: why idempotency is the whole problem, and how you solved it. |
| Fri | AM | LinkedIn post #3 with a 60-second video of a real sandbox payment completing. |
| Fri | PM | Send 10 outreach messages to **web design studios** (they sell sites and cannot do payments well — this is the highest-conversion target in your position). |
| Sat | AM | Skill block: HTTP, webhooks, retries, and idempotency in depth. |
| Sat | PM | Begin Project 4 spec: the data/dashboard project. |
| Sun | PM | Weekly review #5. |

**Week 5 proof:** a public demo URL where a payment completes and reconciles, plus a 2-page integration guide.

### Week 6 — Project 4 and the first real selling week

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | P4: pick a real Kenyan public dataset (KNBS, data.go.ke, World Bank). Ingest and clean it. Document every cleaning decision. |
| Mon | PM | Build the analysis: 5 questions, 5 answers, 5 charts. Not a dashboard yet. |
| Tue | AM | Build the dashboard (Streamlit or Metabase or a simple React page). Deploy. |
| Tue | PM | Write the findings post: "What 10 years of [dataset] actually shows about [question]." |
| Wed | AM | Publish. LinkedIn post #4. |
| Wed | PM | **Selling block:** 10 messages to SMEs. |
| Thu | AM | **Selling block:** 10 messages to web studios. |
| Thu | PM | **Selling block:** 10 messages to schools/NGOs for data cleanup. |
| Fri | AM | Follow up on all 40 prior messages. Book calls. |
| Fri | PM | Prepare the sales kit: one-page offer, price list, 3 screenshots, 2-minute Loom. |
| Sat | AM | Take the first sales call. Use the script in section 9. |
| Sat | PM | Send the first proposal. |
| Sun | PM | Weekly review #6. |

### Week 7 — First proposal, first negotiation, first "no"

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Follow up on the proposal. Ask for a decision date. |
| Mon | PM | 10 new outreach messages. |
| Tue | AM | Improve P1 based on anything a prospect said. Real feedback beats your assumptions. |
| Tue | PM | 10 new outreach messages. |
| Wed | AM | Write the second case study (P2 or P3). |
| Wed | PM | 10 new outreach messages. |
| Thu | AM | Skill block: pricing and scoping. Read one book chapter or long article on value-based pricing. Write your own pricing rules. |
| Thu | PM | 10 new outreach messages. |
| Fri | AM | Take 2 calls. |
| Fri | PM | Send 2 proposals. |
| Sat | AM | Build the "concierge" version of P1: do the reconciliation by hand for a prospect, for free, once. This is the highest-conversion sales move available to you. |
| Sat | PM | Deliver it and ask for the paid version. |
| Sun | PM | Weekly review #7. |

### Week 8 — Close the first deal

| Day | Block | Task |
| --- | --- | --- |
| Mon–Fri | AM | 5 outreach messages/day, every day, no exceptions. |
| Mon–Fri | PM | Deliver whatever you have sold. If nothing is sold, deliver the free concierge reconciliation to two more prospects. |
| Wed | AM | LinkedIn post #5: a specific, useful technical post (not a life update). |
| Sat | AM | Take calls. |
| Sat | PM | Follow up on every open proposal with a specific question, not "just checking in". |
| Sun | PM | Weekly review #8. |

**Week 8 rule:** if you have taken 8+ calls and no one has paid, the problem is the offer, not the market. Change the offer (lower scope, fixed price, faster delivery), not the effort.

### Week 9 — Deliver and invoice

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Deliver the engagement. Ship early if you can. |
| Mon | PM | Write the handover doc: what it does, how to use it, what to do if it breaks. |
| Tue | AM | Invoice. Use a proper invoice with your PIN, a number, a date, a description, and payment details. |
| Tue | PM | Ask for a testimonial and a referral, in writing, on the day you deliver. |
| Wed | AM | Register for a KRA PIN if you do not have one (free, on iTax; target 1 working day for residents). |
| Wed | PM | Register a business name (KSh 950, ~1 day) if you intend to invoice repeatedly. A sole proprietorship uses your individual PIN. |
| Thu | AM | Set up eTIMS onboarding (free from KRA) — required for all persons in business, VAT-registered or not. |
| Thu | PM | Open a separate bank or M-Pesa account for business money. Never mix. |
| Fri | AM | Write case study #3 with the real client result (with permission; anonymise if not). |
| Fri | PM | LinkedIn post #6: the client result, with numbers. |
| Sat | AM | 10 outreach messages. |
| Sat | PM | Update the price list upward based on what you learned. |
| Sun | PM | Weekly review #9. |

### Week 10 — Systems complete, selling compounds

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Final polish on all four systems. Every README must pass the "10-minute clean-machine test". |
| Mon | PM | Add a `/uses` or `/stack` page to the portfolio — buyers want to know what you work with. |
| Tue | AM | Write the specialisation probe results: which project got the most interest, which conversations were easiest, which work you did fastest. |
| Tue | PM | 10 outreach messages. |
| Wed | AM | Second paid engagement attempt: go back to everyone who said "not now". |
| Wed | PM | 10 outreach messages. |
| Thu | AM | Skill block: read your own code cold and write down 10 things you would do differently. |
| Thu | PM | Fix the top 3. |
| Fri | AM | Take calls. |
| Fri | PM | Send proposals. |
| Sat | AM | Start the specialisation memo (G1.5). |
| Sat | PM | 10 outreach messages. |
| Sun | PM | Weekly review #10. |

### Week 11 — Specialisation decision

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Write the decision memo: two candidate niches, the evidence for each, the cost of being wrong, the decision. |
| Mon | PM | 10 outreach messages. |
| Tue | AM | Update the portfolio to lead with the chosen niche. |
| Tue | PM | 10 outreach messages. |
| Wed | AM | Write a deep technical post in the chosen niche. This is the post that gets you found. |
| Wed | PM | 10 outreach messages. |
| Thu | AM | Prepare for Phase 2: read `02-phase-months-3-6.md`. |
| Thu | PM | 10 outreach messages. |
| Fri | AM | Take calls. |
| Fri | PM | Send proposals. |
| Sat | AM | Update the tracker with the Phase 2 task list. |
| Sat | PM | Rest. You have earned one half-day. |
| Sun | PM | Weekly review #11. |

### Week 12 — Consolidate and raise prices

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Raise prices by 30% on the next proposal. Note what happens. |
| Mon | PM | 10 outreach messages. |
| Tue | AM | Write the "what I learned in 90 days" post. This post will outperform every technical post you write, because it is a story. |
| Tue | PM | 10 outreach messages. |
| Wed | AM | Audit: is every claim on your portfolio true and dated? Remove anything you cannot defend. |
| Wed | PM | 10 outreach messages. |
| Thu | AM | Prepare the Phase 2 pipeline: 100 target companies, categorised. |
| Thu | PM | 10 outreach messages. |
| Fri | AM | Take calls. |
| Fri | PM | Send proposals. |
| Sat | AM | Gate self-assessment against section 3. |
| Sat | PM | Write the Phase 2 adjustment note. |
| Sun | PM | Monthly review + Phase 1 gate review. |

### Week 13 — Gate review and transition

| Day | Block | Task |
| --- | --- | --- |
| Mon | AM | Formal gate check. Pass/fail each of the three gate conditions, with evidence. |
| Mon | PM | If passed: start Phase 2 week 1. If failed on income: continue selling at double volume into Phase 2 while building the next system. If failed on systems: finish them before anything else. |
| Tue–Fri | — | Phase 2 week 1 as written. |
| Sat | AM | Rest. |
| Sun | PM | Weekly review #13. |

---

## 5. Day-level script for the first two weeks

The first 14 days decide whether the other 350 happen. Here is the hour-by-hour version. Times are a template; shift them, keep the sequence.

### Day 1 (Monday)

| Time | Action | Done when |
| --- | --- | --- |
| 07:30 | Wake, water, 10 minutes outside, no phone | — |
| 08:00 | Write down, on paper, the three things that would make today a success | Paper exists |
| 08:10 | Install VS Code, Git, Node 22, Python 3.12, Windows Terminal | All four run |
| 09:30 | Create GitHub account with your real name; add a professional photo and a one-line bio | Profile URL exists |
| 10:00 | Generate SSH key, add to GitHub, test with `ssh -T git@github.com` | "successfully authenticated" |
| 10:30 | Create `learning-log` repo, push a README with today's date and what you installed | Commit pushed |
| 12:00 | Lunch, 20-minute walk, no screens | — |
| 14:00 | Install GitHub Copilot Free in VS Code; sign in | Copilot suggests code |
| 14:30 | Create LinkedIn account; upload a clean headshot; set headline (see section 9) | Profile published |
| 15:30 | Write the About section (150 words, see section 9) | Published |
| 16:15 | Follow 20 people in your target niche; send 5 connection requests with no note | 5 sent |
| 17:00 | Stop. Write tomorrow's three tasks. | Journal entry |
| 18:00 | Off. Sleep by 22:30. | — |

### Day 2 (Tuesday)

| Time | Action | Done when |
| --- | --- | --- |
| 08:00 | Set up commit signing (GPG or SSH signing) | Signed commit verified on GitHub |
| 09:00 | Create `dotfiles` repo with `.gitignore`, editor settings, shell profile | Pushed |
| 10:00 | Create accounts: Vercel, Neon or Supabase, Cloudflare, X, Dev.to | 5 accounts |
| 11:30 | Write a 300-word note on what each account is for and what it costs (all zero) | Committed |
| 14:00 | Buy a domain; configure Cloudflare DNS | `dig` resolves |
| 15:00 | Scaffold the portfolio site (Astro or HTML+Tailwind); deploy to Vercel | Live URL |
| 16:30 | Point the domain at Vercel; verify HTTPS | `https://yourdomain.com` loads |
| 17:00 | Journal. Tomorrow's three tasks. | — |

### Day 3 (Wednesday)

| Time | Action | Done when |
| --- | --- | --- |
| 08:00 | Write the portfolio homepage copy: who you are, what you build, what you are learning, contact | Live |
| 10:00 | Create the Notion tracker: board, calendar, metrics table | Board shows Phase 1 |
| 11:30 | Import this phase's tasks into the board with dates | ≥60 cards |
| 14:00 | Book recurring calendar blocks for 13 weeks (Mon–Fri 08–12, 14–17; Sat 09–15; Sun 14–18) | Calendar full |
| 15:00 | Write the daily journal template and the weekly review template | Both exist |
| 16:00 | Read the Daraja Getting Started page; write a 1-page summary | Committed |
| 17:00 | Journal | — |

### Day 4 (Thursday)

| Time | Action | Done when |
| --- | --- | --- |
| 08:00 | CS50x lecture 0 (or Odin Foundations equivalent) | Notes |
| 10:30 | Do the first problem set, partially. Do not chase perfection. | Something runs |
| 14:00 | Write `docs/` skeleton for P1: spec, ERD, ADR template | Committed |
| 15:30 | Draw the P1 data model by hand, photograph it, commit the photo | Committed |
| 16:30 | Journal | — |

### Day 5 (Friday)

| Time | Action | Done when |
| --- | --- | --- |
| 08:00 | Scaffold P1: repo, framework, database connection, first page | Runs locally |
| 11:00 | Deploy the empty shell to Vercel | Live URL |
| 14:00 | Write the first failing test for CSV ingest | Test fails |
| 15:00 | Make it pass | Test passes |
| 16:00 | Commit, push, write a changelog entry | Pushed |
| 17:00 | Journal. Weekly review tomorrow. | — |

### Day 6 (Saturday)

| Time | Action | Done when |
| --- | --- | --- |
| 09:00 | Weekly review #1 (30 min): what shipped, what slipped, what to stop | Metrics row 1 |
| 09:45 | Build CSV ingest properly: validation, error rows, summary | Works on real-format data |
| 13:00 | Lunch | — |
| 14:00 | Generate synthetic data (400 transactions, 180 invoices, 12 unmatched) | Script committed |
| 15:30 | Write the README skeleton | Committed |

### Day 7 (Sunday)

| Time | Action | Done when |
| --- | --- | --- |
| 14:00 | Read one long technical article in your niche; write 5 bullet takeaways | Committed |
| 15:00 | Plan week 2 in detail: every day's three tasks | Board updated |
| 16:00 | Off. No screens after 18:00. | — |

### Days 8–14

Follow the week 2 table in section 4. The pattern is fixed and repeats all phase:

- **Morning (08:00–12:00):** build. One feature, finished, committed.
- **Afternoon (14:00–17:00):** build, test, deploy, or (from week 6) sell.
- **Last 20 minutes:** commit, changelog, journal, tomorrow's three tasks.

Do not work past 17:00 on weekdays. The marginal hour after 17:00 is worth less than the first hour tomorrow, and it is the hour that burns you out by week 8.

---

## 6. Skills to learn, in order

**Roadmap sources for this phase (exact structures in file 18):** git-github groups 01–19 and 26 completed nearly end-to-end (everything stands on it); python groups 01–09, 11, 13 completed end-to-end (FastAPI chosen at group 09); nodejs group 01 as orientation; leetcode group 01 for the study method; vibe-coding groups 01, 05, 08 (the AI-assisted working method from day one); claude-code group 02's CLAUDE.md and session basics. Build targets per group are annotated in file 18.

You said to assume you know nothing. Here is the sequence, with the free resource, the time budget and the test.

| # | Skill | Resource (free) | Hours | Test that proves it |
| --- | --- | --- | --- | --- |
| 1 | Terminal and Git | The Odin Project "Foundations" or CS50x weeks 0–1 | 12 | You can create a branch, commit, rebase, resolve a conflict, and open a PR without looking anything up |
| 2 | One language deeply | Python (recommended) via CS50P or the official tutorial | 40 | You can write a 300-line program with tests, no copy-paste |
| 3 | HTTP and APIs | MDN "HTTP" + official FastAPI/Express docs | 10 | You can explain status codes, idempotency, and pagination to a non-technical person in 90 seconds |
| 4 | SQL and data modelling | SQLBolt + Postgres docs | 20 | You can design a 5-table schema with foreign keys and write a window-function query |
| 5 | One frontend | React via the official tutorial, or plain HTML+HTMX | 30 | You can build a form that posts to your API and shows validation errors |
| 6 | Deployment and CI | GitHub Actions docs + your host's docs | 12 | Your pipeline goes red when a test fails and green when it passes |
| 7 | Testing | pytest or Vitest docs | 10 | You have written a test that caught a real bug |
| 8 | Payments (Daraja) | Safaricom Developer Portal docs | 20 | A sandbox payment completes and reconciles to an order |
| 9 | Written communication | "On Writing Well" (library) or Strunk & White | 10 | A stranger reads your README and sets up the project in under 10 minutes |
| 10 | Selling basics | One long article on consultative selling; your own call recordings | 10 | You can run a 20-minute discovery call without pitching |

**Total: ~174 hours.** At 45 hrs/week that is under four weeks of learning, spread across 13 weeks alongside building. That is why the plan works: learning is 30% of the time, building and selling are 70%.

**What not to learn in Phase 1:** Kubernetes, blockchain, any second language, prompt-engineering courses, LeetCode grinding, system-design interview prep, a master's. Each is a way to feel productive without earning.

---

## 7. Tools and costs

### Install (all free)

| Tool | Why | Cost |
| --- | --- | --- |
| VS Code | Editor | 0 |
| Git + GitHub Free | Version control, CI minutes | 0 |
| Node 22 LTS, Python 3.12 | Runtimes | 0 |
| Docker Desktop (personal) | Local Postgres and reproducibility | 0 |
| Windows Terminal + PowerShell 7 | Shell | 0 |
| GitHub Copilot Free | 2,000 completions + limited agent/chat | 0 |
| Postman or the VS Code REST client | API testing | 0 |
| DBeaver Community | Database client | 0 |
| Loom free tier | 25 videos, 5 min each — enough for 90-second walkthroughs | 0 |
| Cloudflare free | DNS, CDN, basic WAF | 0 |
| Vercel Hobby | Hosting | 0 |
| Neon or Supabase free | Postgres | 0 |
| Notion free | Tracker | 0 |
| Google Calendar | Time blocking | 0 |
| Obsidian (optional) | Local journal | 0 |
| Gemini CLI (optional) | 1,000 requests/day free with a Google account | 0 |

### Pay for (the whole Phase 1 budget)

| Item | Cost | Why |
| --- | --- | --- |
| Domain | US$10–12/year | Non-negotiable. A portfolio on a free subdomain reads as temporary. |
| Total | **~US$12** | Well inside your US$25–100/month budget; the rest stays unspent. |

### Deliberately refuse to pay for in Phase 1

- Claude Pro (US$20), Cursor (US$8–30), Copilot Pro (US$10). Copilot Free is sufficient. Revisit in Phase 3 when income exists.
- Any course above US$20. Everything in section 6 has a free path.
- Any certificate. See section 8.
- Paid lead generation, ads, or "freelance course" memberships.
- A new laptop above KSh 60,000.

### Infrastructure reality check

You do not need Starlink. A 40 Mbps Safaricom Home Fibre line is **KSh 2,999/month** (KSh 29,000 for 12 months on bulk pay), and a Fibre Lite 15 Mbps line is **KSh 1,500**. If fibre does not reach you, an Airtel 5G router plan is **KSh 1,999/month with 1,000 GB**. For calls, a phone hotspot is an adequate backup. Budget KSh 1,500–3,000/month for connectivity and treat it as a cost of business, not a tool.

---

## 8. Certifications

**Phase 1 certification budget: US$0.** This is a deliberate departure from the `brave-research.txt` plan, which proposed ~US$600 in month 1–3.

**Why:** certificates are a filter-passer for employers. In Phase 1 you are not applying to employers who filter on certificates; you are selling to SMEs who filter on "does it work". A certificate you cannot demonstrate on a live system is worth less than a working demo, and at zero savings the US$100–404 is better spent on connectivity and a domain.

**The one exception:** if a specific job you are applying for in Phase 2 lists AWS Cloud Practitioner as a requirement, take it then (US$100, 2026 price). Not before.

**What Phase 1 does instead:** builds the artefacts that certificates are a proxy for. A live system with CI, tests and a runbook is a stronger signal than a badge, and it costs nothing.

---

## 9. Scripts and templates

### LinkedIn headline

> CS Graduate (Nairobi) | Building payment and reconciliation systems for Kenyan SMEs | Python · Postgres · M-Pesa Daraja | Open to junior backend and integration work

### LinkedIn About (150 words)

> I am a computer science graduate in Nairobi building small, working systems for Kenyan businesses — the kind that reconcile M-Pesa statements against invoices, take payments on a website, or turn a messy spreadsheet into a number an owner can trust.
>
> I am early in my career and I say so. What I can offer right now is speed, honesty about what I do not know, and a working demo before you pay anything. What I am building toward is fintech-grade backend work for clients in Kenya and abroad.
>
> Currently: four public projects, all deployed, all documented. If you run a business and something in your money workflow is done by hand, message me — I will tell you honestly whether I can help, and I will not charge you to find out.
>
> Nairobi (GMT+3), fluent English, available full-time.

### Cold outreach message (WhatsApp/SMS to a Kenyan SME owner)

> Good morning [Name]. I am [Your name], a developer in Nairobi. I built a small tool that takes an M-Pesa statement and a list of invoices and shows you exactly who owes you money and for how long — the thing most people do by hand at month end.
>
> I am not selling anything today. If you send me last month's statement (you can blur the names), I will run it and send you the result free, so you can see whether it is useful. If it is, we can talk. If not, you have lost nothing.
>
> Here is a 90-second video of it working: [link]

**Why this works:** it asks for no money, offers a specific artefact, and gives the owner a reason to reply that is not politeness.

### Cold email to a Nairobi web design studio

> Subject: Payments integration for your client sites
>
> Hi [Name],
>
> You sell websites. I do the part most studios avoid: live M-Pesa collection with proper callback handling and a reconciliation report that matches every payment to an order, delivered in 5 working days.
>
> Demo: [link] — pay KSh 1 and watch it match to the order.
>
> I work white-label at KSh 18,000 per integration, so you keep the client relationship and the margin. If you have a project stuck on payments, I can take it this week.
>
> [Your name] · [phone] · [portfolio]

### Discovery call script (20 minutes)

1. **(2 min) Frame:** "I want to understand how you do this today, and then I will tell you honestly whether I can help. I will not pitch you."
2. **(8 min) Questions:** How do you currently know who owes you money? Walk me through last month end. How long did it take? What went wrong? Who else touches this? What happens if it is wrong?
3. **(3 min) Reflect back:** "So the problem is not the software, it is that [X] takes [Y] hours and produces a number you do not fully trust. Is that right?"
4. **(4 min) Offer:** one scope, one price, one date. "KSh 25,000 to set up your records and KSh 6,000/month to keep them current. First version in 10 days. If it does not do what I said, you do not pay."
5. **(3 min) Close:** "Does that sound useful? If yes, I will send a one-page scope today and we start Monday."

### Proposal template (one page)

> **Scope:** [3 bullets, specific]
> **Deliverable:** [what they receive, with a date]
> **Price:** KSh [X] — 50% on start, 50% on delivery
> **Timeline:** [N] working days from acceptance
> **What I need from you:** [2 items, specific]
> **What is not included:** [2 items, specific]
> **Guarantee:** if the deliverable does not do what this page says, you do not pay the balance
> **Acceptance:** reply "approved" to this email

### Weekly review template

```text
Week: __  Phase: __  Dates: __ to __
Hours worked: __ / 45
Systems shipped this week: __
Outreach sent: __   Replies: __   Calls: __   Proposals: __   Closed: __
Income invoiced: KSh __   Received: KSh __   Spent: KSh __
Savings rate (this month): __%
What I shipped that a stranger can see:
What I avoided because it was uncomfortable:
One thing to stop doing next week:
Next week's three priorities: 1) __ 2) __ 3) __
```

---

## 10. Projects to ship

Full specs, acceptance tests and implementation plans are in `13-projects-and-shipped-systems.md`. Summary:

| ID | Project | Weeks | Hours | Why it matters |
| --- | --- | --- | --- | --- |
| P1 | M-Pesa statement → invoice reconciliation engine | 2–3 | 80–100 | The fastest-selling Kenyan service; the lead portfolio piece |
| P2 | Production API with tests, CI, observability, runbook | 4 | 60–80 | Proves engineering maturity, not tutorial-following |
| P3 | M-Pesa Daraja integration demo + integration guide | 5 | 60–80 | The Kenyan moat; sells to web studios white-label |
| P4 | Kenyan public-data analysis + deployed dashboard | 6 | 40–60 | Opens data/AI conversations; shows you can find a story in data |

---

## 11. Money and tax actions

Do these in this order. None costs money except the business name.

| Week | Action | Cost | Why |
| --- | --- | --- | --- |
| 1 | Get a KRA PIN if you do not have one (iTax, individual) | 0 | Required for invoicing, banking, and every government transaction |
| 9 | Register a business name on eCitizen/BRS | KSh 950 | Lets you invoice as a business; a sole proprietorship uses your individual PIN |
| 9 | Onboard to eTIMS | 0 | Required for all persons in business, VAT-registered or not. From 1 January 2026 iTax validates expenses against eTIMS data |
| 9 | Open a separate business bank or M-Pesa account | 0 | Never mix personal and business money; it destroys your ability to see profit |
| 9 | Set up an invoicing template with your PIN and a sequential number | 0 | An invoice without your PIN is not a valid tax invoice |
| 10 | Register with SHA for SHIF (2.75% of declared income, minimum KSh 300/month) | 0 | Mandatory; also an allowable deduction |
| 13 | First turnover tax decision | 0 | Turnover tax (1.5% of gross) applies to turnover KSh 1m–25m but **excludes professional and management fees**. Software services may or may not fall inside; confirm with KRA or an adviser before your first return. Below KSh 1m you file a nil/annual return instead. |

**The VAT line to watch:** registration is required at **KSh 5 million of taxable supplies in any 12 months**. At KSh 150,000/month you are at KSh 1.8m/year, comfortably below. Note it and move on; do not register voluntarily in Phase 1.

**The savings rule from day one of income:** 40% of every payment received goes to a separate account before you spend anything. Not "whatever is left". The rate is the plan. In Phase 1 this is a buffer, not an investment.

---

## 12. Milestones

### Daily

- [ ] 3 tasks chosen the night before, completed or explicitly rescheduled
- [ ] At least one commit
- [ ] Changelog entry
- [ ] Journal line (3 sentences)
- [ ] 5 outreach messages (from week 6)

### Weekly

- [ ] 45 hours logged
- [ ] One thing shipped that a stranger can see
- [ ] One LinkedIn post
- [ ] 25 outreach messages (from week 6)
- [ ] Weekly review completed Sunday
- [ ] One skill block of ≥4 hours

### Monthly

- [ ] Phase progress vs gate, written
- [ ] Income, spend and savings rate updated
- [ ] Price list reviewed
- [ ] One new case study or technical post
- [ ] One conversation with someone further ahead than you (30 min)

### Quarterly (end of phase)

- [ ] Gate pass/fail with evidence
- [ ] Kill criteria reviewed
- [ ] Next phase plan adjusted
- [ ] One week of rest scheduled somewhere in the next quarter

### Annual (Phase 1 → Phase 5 boundary)

- [ ] Net worth calculated and recorded
- [ ] Effective hourly rate calculated
- [ ] Career decision reviewed: services, employment, or product

---

## 13. Kill criteria and pivot rules

Written now, so that in week 9 you do not have to decide under stress.

| Situation | Rule |
| --- | --- |
| No paid engagement by week 10 | Do not restart. Double outreach volume and cut scope to a KSh 8,000–15,000 fixed-price job. If still nothing by week 13, take any tech-adjacent job (IT support, QA, technical writing) and continue building on evenings. |
| No conversations from 60 messages | The message is wrong, not the market. Rewrite it, test 3 variants, 10 messages each. |
| Conversations but no closes | The offer is wrong. Cut scope by half, halve the price, add a "you don't pay if it doesn't work" guarantee. |
| You are building but not selling | You are hiding. Set a rule: no new feature until 5 messages are sent that day. |
| You are selling but not building | You will have nothing to sell in Phase 2. Cap selling at 2 hours/day until P1–P4 are live. |
| You miss 2 consecutive weeks of 45 hours | Something structural is wrong (health, household, motivation). Stop, diagnose for one day, write it down, adjust the plan at the next gate. Do not silently drift. |
| You take on debt | Stop. Reverse it if possible. Re-read the ground rules. |
| A client asks for something you cannot do | Say so on the call, then learn it or refer it. Never bluff on a technical commitment; it is the fastest way to lose the referral network you are building. |

---

## 14. Evidence and sources

Every external figure in this file, with date and URL.

| Claim | Figure | Source | Date |
| --- | --- | --- | --- |
| Kenya remote developer rates by tier | Junior US$1,000–1,800; mid US$2,200–4,000; senior US$4,000–6,500; lead US$6,500–10,000 per month | [Cadence](https://cadence.withremote.ai/blog/hire-remote-developers-africa) | 2026-05-07 |
| Kenya senior contract median | US$32/hr; strong senior US$39/hr; 325 active contracts | [Lemon.io](https://lemon.io/rate-calculator/kenya/) | Q3 2026 |
| East Africa remote developer average | US$51,274/yr | [CareerCraft citing Arc.dev](https://www.careercraftuganda.com/blog/remote-developer-salaries-in-east-africa-2026-51k-data-urs8oe) | 2026-08-24 |
| Kenyan local developer salaries | Junior US$5,600–14,000; mid US$14,000–27,900; senior US$26,000–46,500; lead US$41,900–65,100 | [Betternship](https://www.betternship.com/software-developer-salaries-across-africa/) | 2026-10-08 |
| Graduate time to first job | 11.6 months average; 25.3% within 6 months; 40% over a year | [CUE via Education News](https://educationnews.co.ke/cue-report-kenyan-graduates-take-11-6-months-to-land-first-job-as-employers-flag-skills-gaps) | 2026-09-15 |
| Formal job creation | 105,300 formal of 822,100 total in 2025 (87% informal) | [The Star citing FKE](https://www.the-star.co.ke/news/2026-08-31-permanent-hustle-millions-trapped-in-kenyas-job-hunt) | 2026-08-31 |
| TVET digital-economy absorption | 68% employed within 6 months | [KIPPRA via The Star](https://upgrade.the-star.co.ke/business/2026-10-13-hospitality-digital-space-offer-best-career-chances-for-jobs-says-report) | 2026-10-13 |
| KRA PIN | Free; 1 working day target for residents | [Biashara Guide](https://biasharaguide.co.ke/articles/kra-pin-registration/) | 2026-05-14 |
| Business name registration | KSh 950; ~1 day | [OLM Law citing BRS](https://olmllp.com/company-registration-cost-kenya) | 2026-08-04 |
| Private limited company | KSh 10,650; 3–5 days | [OLM Law citing BRS](https://olmllp.com/company-registration-cost-kenya) | 2026-08-04 |
| eTIMS | Mandatory for all persons in business, VAT-registered or not; free from KRA | [KRA](https://www.kra.go.ke/business/etims-electronic-tax-invoice-management-system/learn-about-etims/what-is-etims) | checked 2026-11 |
| Turnover tax | 1.5% of gross, KSh 1m–25m band; excludes management/professional/training fees | [KRA](https://www.kra.go.ke/individual/filing-paying/types-of-taxes/turnover-tax-tot); [Income Tax Act s.12C](https://www.kra.go.ke/images/publications/Income-Tax-Act-2026.pdf) | 2026 |
| VAT threshold | KSh 5m taxable supplies/12 months; 16% | [KRA](https://www.kra.go.ke/individual/filing-paying/types-of-taxes/value-added-tax) | checked 2026-11 |
| SHIF | 2.75% of gross, min KSh 300, no cap | [SHA](https://www.sha.go.ke/premium-rates/) | 2026 |
| AWS exam prices | US$100 foundational / US$150 associate / US$300 professional | [Smenode](https://smenode-labs.com/blog/aws-certification-exam-cost/) | 2026-10-14 |
| Copilot Free | 2,000 completions/month, limited chat and agent | [ByteReviewer](https://www.bytereviewer.com/ai-coding-tools-cost) | 2026-11-08 |
| Gemini CLI free tier | 1,000 requests/day | [AgentKoji](https://agentkoji.com/en/guides/comparison/) | 2026-11-01 |
| Safaricom Home Fibre | 40 Mbps KSh 2,999/mo; 12-month bulk KSh 29,000 | [Safaricom](https://www.safaricom.co.ke/media-center-landing/frequently-asked-questions/safaricom-home-fibres) | checked 2026-11 |
| Airtel 5G | KSh 1,999/mo, 1,000 GB | [iNet Africa](https://inet.africa/affordable-internet-packages-kenya) | 2026-10-12 |
| Refurbished laptop prices | ThinkPad T14 / EliteBook 840 G7 KSh 35,000–45,000; HP 250 G10 KSh 52,000–58,000 | [Dealfish](https://dealfish.co.ke/2026/04/best-budget-laptops-for-coding-in-kenya-2026-a-developers-hands-on-review.html) | 2026-04-07 |
| Daraja sandbox | Test short code 174379 for Lipa na M-Pesa Online; app approval within 24 working hours | [Safaricom Developer Portal](https://developer.safaricom.co.ke/faqs) | checked 2026-11 |
| Andela eligibility | ≥4 years professional experience | [OctogleHire citing Andela](https://www.octoglehire.com/answers/andela-developer-hiring) | 2026-10-27 |
| Microsoft Nairobi ADC | Closing; <10 of ~400 staff expected to remain | [TechCabal](https://techcabal.com/2026/10/13/mircosoft-close-adc-nairobi-kenya) | 2026-10-13 |
| AWS re/Start Kenya | 3,000+ certified, 45% placement; one cohort 250 of 6,000+ applicants | [TechAfrica News](https://techafricanews.com/2026/08/13/kenya-and-aws-deepen-partnership-to-build-globally-competitive-digital-talent); [eMobilis](https://linkedin.com/company/emobilis-aws-community) | 2026-08-13 |

## 15. SOP index — procedures used in this file

| Activity in this file | Procedures (file 16) |
| --- | --- |
| Week 1 environment, accounts, first commit | P01, P02, P03, P04 |
| KRA registration and tax calendar (section 11) | P05, P35 |
| Tracking vault and daily log | P06 |
| Projects 1–4 shipped (section 10) | P09, P10 |
| Learning blocks (section 6) | P11 |
| Certifications (section 8) | P12 |
| LinkedIn/outreach scripts (section 9) | P13, P16 |
| First proposal, negotiation, close (Weeks 7–8) | P18, P19, P22, P23 |
| Deliver and invoice (Week 9) | P25–P33, P39, P40 |
| Specialisation decision (Week 11) | P49 |
| Weekly review template (section 9) | P07 |
| Milestones (section 12) | P07, P65 |
| Kill criteria and pivot rules (section 13) | P66, P67 |
| AI-assisted build work | P14 |
