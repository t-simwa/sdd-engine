# 16 — The SOP library: 82 procedures for Route A

## Direct answer

This file is the operating manual for the Route A plan. Every recurring activity in files 01–15 — setting up accounts, running outreach, delivering work, invoicing, filing tax, hiring, reviewing, investing — is written here as a numbered standard operating procedure (SOP) with explicit trigger conditions, step-by-step instructions, a quality bar, and named failure modes. Files 01–15 tell you *what* to do in each phase and *when*; this file tells you *exactly how*, at the level of keystrokes and sentences, so that no activity stalls because you have never done it before. The gap-closure file (17) lists what the plan was missing and why these 82 procedures close it. Each of files 01–15 now carries an SOP index table mapping its activities to the procedure numbers below.

## How to use this library

1. **Find the procedure by number, not by memory.** Every index table in files 01–15 points here. When a phase file says "run outreach" or "do the monthly close", open the referenced procedure and follow the steps literally the first three times you run it.
2. **Follow steps literally until you have earned deviation.** Run each procedure as written at least three times. After the third run, adapt it — but write the adaptation into this file (or your personal copy) so the procedure stays the single source of truth.
3. **Every procedure has four fixed parts.** *Trigger* (the condition that starts it), *Steps* (the exact sequence), *Quality bar* (the observable condition that ends it), and *Failure modes* (the known ways it breaks, with the counter-move). If a run does not reach the quality bar, the procedure is not complete — log it in the decision log (P65) and re-run.
4. **Time estimates are budgets, not padding.** Each procedure carries a time cost. The weekly schedule in files 01–12 already reserves these hours. If a procedure consistently overruns its budget by more than 50%, that is a signal to systemise or delegate it, not to skip it.
5. **Procedures compose.** Most phase activities are chains: P15 (prospect list) → P16 (outreach) → P18 (discovery call) → P19 (proposal) → P23 (close) → P25 (onboarding) → P27 (scope) → P30 (ship) → P31 (handover) → P21 (referral). Learn the chain, then the links.
6. **The numbering is stable.** Procedures are never renumbered; deprecated ones are marked as such and replaced by a new number. Index tables in files 01–15 always point to the current procedure.

## The 82 procedures at a glance

| Domain | Procedures | Covers |
| --- | --- | --- |
| A — Foundation and environment | P01–P08 | Machine, accounts, security baseline, backups, KRA, vault, reviews, money rails |
| B — Portfolio and skills | P09–P14 | Building and publishing proof projects, learning, certifications |
| C — Sales and client acquisition | P15–P24 | Lists, outreach, calls, proposals, follow-up, referrals, negotiation, pipeline |
| D — Delivery | P25–P32 | Onboarding, kickoff, scoping, change control, updates, shipping, handover, post-mortem |
| E — Money and compliance | P33–P44 | Invoicing, reconciliation, tax set-aside, filings, rails, fraud defence, incorporation, VAT, payroll, data protection |
| F — Pricing and positioning | P45–P50 | Rates, productisation, offer pricing, proof pack, niche, hours audit |
| G — Product | P51–P58 | Discovery, synthesis, scoping, pre-selling, launch, churn interviews, metrics, gate decision |
| H — People and operations | P59–P66 | Subcontractors, employees, delegation, reviews, closes, gate reviews |
| I — Risk, health, longevity | P67–P72 | Risk register, buffer, health, net worth, investing, incident response |
| J — Operating system and professional practice | P73–P82 | Quote anatomy, AI answer, release gate, standards play, portfolio menu, launch playbook, engineering workflow, weekly PM cycle, client pipeline, device sync |

---

## Domain A — Foundation and environment (P01–P08)

### P01 — Set up and verify the development environment

**Used in:** 01 (Week 1), 13 (every project start)
**Trigger:** Day 1 of the plan; again whenever you start a new project or move machines.
**Time:** 3–4 hours first run; 45 minutes for the verification pass.

**Steps.**

1. **Install the toolchain in this order:** a terminal (Windows Terminal or the platform default), Git, a runtime (Node LTS and/or Python 3.12+), a code editor (VS Code or Neovim), Docker Desktop or Podman, and a database client. Install one at a time and verify each before the next — a broken install found early costs minutes, found late costs a day.
2. **Verify each install with a real command, not by opening the app.** `git --version`, `node --version`, `python --version`, `docker run hello-world`. Write the versions into a `SETUP.md` file in your vault. If a version check fails, fix it before moving on; never "come back to it".
3. **Configure Git identity and defaults:** name, email (the business email from P02, not a personal one), `init.defaultBranch main`, and a global `.gitignore` covering OS junk and secrets.
4. **Set up SSH keys for the code host:** generate an ed25519 key (`ssh-keygen -t ed25519`), add a passphrase, register the public key with GitHub/GitLab, and test with `ssh -T git@github.com`. Store the passphrase in the password manager (P03), never in the shell.
5. **Create the project scaffold template:** a folder with `README.md`, `.gitignore`, `LICENSE`, a `src/` tree, a test folder, and a minimal CI file. Save it as a GitHub template repository. Every future project starts by importing it — this is the difference between a 40-minute setup and a 4-minute one.
6. **Configure the editor for the work you will actually do:** formatter on save, linting, the AI assistant plugin (see P14 and the AI-leverage policy in 17), and a theme you can read for six hours.
7. **Run the verification pass:** clone your template, create a branch, commit, push, open a pull request, merge it. If that loop works end to end, the environment is real. Time it — it should take under 15 minutes.
8. **Record the environment** in `SETUP.md`: every tool, version, and the exact commands to reinstall. This file is what makes a machine death an afternoon instead of a week.

**Quality bar:** the clone→branch→commit→push→PR→merge loop completes in under 15 minutes on a clean clone, and `SETUP.md` is current.

**Failure modes.** (a) *Skipping verification* — the tool "installs" but the first real use fails. Counter: never mark a tool installed until its version check passes. (b) *Customising before shipping* — a day lost configuring plugins instead of committing. Counter: default settings for the first month; customise only when a specific friction recurs three times. (c) *No passphrase on the SSH key* — a stolen laptop becomes a stolen code identity. Counter: passphrase mandatory; the manager types it for you.

### P02 — Create and secure the core account set

**Used in:** 01 (Week 1, Day 1–2)
**Trigger:** Day 1; again when adding any account that can spend money, send mail as you, or hold client data.
**Time:** 2–3 hours first run; 20 minutes per new account after.

**Steps.**

1. **Create the business identity first:** one email address used for nothing but work (e.g. `firstnamelastname@domain`), on a domain you own. A personal inbox compromised should not cascade into client relationships — this separation is the foundation every other control builds on.
2. **Buy the domain and lock it down:** the domain registrar is one of the highest-stakes accounts you will ever own — lose the domain and you lose the email that recovers everything else. Enable registrar lock and 2FA on the registrar immediately, and point renewal notices at an inbox you actually read.
3. **Create accounts in dependency order:** domain → email → password manager → code host → cloud provider → payment rails (P08) → invoicing tool → everything else. Each account gets a unique password from the manager (P03) and app-based 2FA at creation, not "later".
4. **Use app-based 2FA or passkeys, never SMS where avoidable, and prefer code-entry authenticator apps over push approvals** — push-only approval is vulnerable to prompt-bombing, where an attacker spams approval requests until you tap approve out of fatigue. Save recovery codes offline (printed, in the vault), not as screenshots in your phone gallery.
5. **Secure the primary email hardest of all.** Password resets for nearly everything arrive there; it is the account that can reset every other account. Passkey or authenticator app, recovery codes offline, and a monthly check of forwarding rules and signed-in devices — a silent forwarding rule is the classic mailbox compromise.
6. **Record the account inventory** in the vault: for each account — owner, purpose, recovery method, 2FA method, and the date 2FA was enabled. This inventory is the input to the quarterly access review (P70 of file 14's cadence; see also P72).
7. **Separate personal and business completely:** separate email, separate password-manager vault or folder, and where possible separate browser profiles. The point is that a compromise in one world cannot reach the other.

**Quality bar:** every account in the inventory has unique credentials, app-based 2FA, an offline recovery code copy, and a named owner (you).

**Failure modes.** (a) *SMS 2FA on the bank because "it's the only option"* — accept it there, but compensate with transaction alerts and the verification habit in P39. (b) *Recovery codes saved as phone screenshots* — gallery sync leaks them. Counter: paper, in the physical vault. (c) *One personal email for everything* — a single breach becomes a business extinction event. Counter: the separation in step 1 is non-negotiable.

### P03 — Configure the password manager and credential discipline

**Used in:** 01 (Week 1); ongoing maintenance monthly
**Trigger:** immediately after P02 step 3; re-audited monthly.
**Time:** 1 hour setup; 15 minutes monthly audit.

**Steps.**

1. **Choose one manager and commit:** Bitwarden (open source, generous free tier, self-hostable), 1Password (polished, the secret key adds a second factor to the vault itself), KeePassXC (local file, you own sync and backup), or Proton Pass. Do not evaluate for a week — pick in 30 minutes and move.
2. **Protect the vault itself:** a long unique passphrase (four random words minimum) plus a second factor on the vault login. Print the recovery kit and store it in the physical vault. The manager holds every other credential, so it is the single most valuable account you own.
3. **Migrate and generate:** every existing password either replaced by a generated 20+ character random string or flagged for replacement at next login. The discipline that matters: you should not know most of your passwords. If you can type one from memory, it is too weak or too reused.
4. **Never store secrets in plain text** — no passwords or API keys in notes files, chat messages, or email. Shared credentials live only in the manager; client API keys go in environment variables or the platform's secret store, never in source control.
5. **Label secrets with owner and rotation date** in the notes field: what it accesses, when it was created, when it should be rotated. API keys and integration tokens are the classic forgotten backdoor — audit the code host's personal access tokens and OAuth app grants monthly and revoke what is stale.
6. **Set the monthly audit ritual (15 minutes):** check for reused passwords (the manager's report), rotate any credential older than its rotation date, review OAuth grants on the code host and email, and confirm no credentials exist outside the manager.
7. **Handle client credentials by sharing feature, not by chat:** when a client must hand you a secret, ask them to use the manager's secure-share link or a one-time secret service; if they email it anyway, rotate it at first login and tell them why — this builds trust rather than eroding it.

**Quality bar:** the manager's security report shows zero reused passwords across work accounts; no credential exists in plain text anywhere; every API key has an owner and rotation date.

**Failure modes.** (a) *The "temporary" plain-text note* — it becomes permanent. Counter: the monthly audit exists precisely to catch this. (b) *Vault password written down next to the vault* — the recovery kit goes in the physical vault, not the desk drawer. (c) *Never rotating tokens* — a leaked token from year one still opening doors in year three. Counter: rotation dates are mandatory fields.

### P04 — Build the 3-2-1 backup system and prove a restore

**Used in:** 01 (Week 1); restore test quarterly
**Trigger:** Week 1; test restore every quarter and after any major data change.
**Time:** 2 hours setup; 30 minutes per quarterly test.

**Steps.**

1. **Apply the rule: three copies of anything you cannot recreate, on two different kinds of media, one of them off-site.** In practice for a solo developer: the working copy on your machine, a versioned cloud copy (the code host plus a cloud drive), and one offline copy on an external drive that stays disconnected when not in use.
2. **Classify your data first:** code (already on the code host — but include private repos in the offline copy), client deliverables and contracts, invoices and tax records, the vault of notes, browser bookmarks, and configuration. Client work gets the strictest treatment: it is contractual, not sentimental.
3. **Automate the cloud copy:** scheduled sync for documents; push-driven for code (every push is a backup); encrypted cloud backup for the offline-drive categories. Encryption on the cloud copy is mandatory for anything containing client data.
4. **Make the offline copy weekly:** an external SSD, disconnected and stored away from the machine after the copy completes. A drive left connected dies with the machine in ransomware, theft, fire, or surge.
5. **Test a restore, not a backup.** A backup only helps if it restores. Each quarter: pick three files of different types (a document, a code repo, an invoice PDF), delete the working copies in a sandbox folder, restore from the offline drive and from the cloud copy, and open them. Record the test date and result in the vault.
6. **Write the disaster card:** one page — what is backed up where, the restore commands, the order to restore in (credentials first, then code, then client data), and who to call. Print it. In a real incident you will not remember; the card will.
7. **Encrypt everything that leaves your control:** the offline drive encrypted (BitLocker/FileVault/LUKS), cloud backups encrypted client-side where possible. A stolen backup drive must not become a data-protection incident (see P44).

**Quality bar:** a quarterly restore of three real files succeeds from both the offline and cloud copies, and the disaster card is printed and current.

**Failure modes.** (a) *The backup that has never been restored* — untested backups fail exactly when needed. Counter: the quarterly test is the procedure, not an optional extra. (b) *The offline drive left plugged in* — convenience kills the whole point. Counter: copy, verify, unplug, store. (c) *Client data outside the classification* — a folder on the desktop that no job covers. Counter: the classification in step 2 is re-checked whenever a new client starts (P25).

### P05 — Register with KRA and establish the tax calendar

**Used in:** 01 (Money and tax actions), 03 (Week 36 tax sprint), 04 (tax calendar), 16-sop E-domain
**Trigger:** before the first invoice; revisited at every phase gate.
**Time:** 2 hours initial; 30 minutes per filing after.

**Steps.**

1. **Confirm the KRA PIN exists and iTax access works.** A KRA PIN creates an annual filing obligation whether or not you had income — holding the PIN means you file every year. Log into iTax, reset the password if stale, and confirm the email and phone on file are current.
2. **Decide the regime deliberately, with an accountant's hour if needed:** turnover between KSh 1M and KSh 25M falls in the Turnover Tax band — but KRA's own guidance excludes management and professional fees from TOT. Whether consultancy invoices are caught is a facts-and-circumstances question that determines which return you file. Get this answered in writing before the first six-figure month, not after.
3. **Build the tax calendar into the vault** (see file 04's Kenyan tax calendar section): monthly obligations by the 9th where applicable, the annual return by 30 June, and the record-keeping cadence (P40). Each entry gets a reminder three days early.
4. **Open the tax sub-account and wire the set-aside rule** (P35): every payment received triggers an automatic transfer of the tax fraction to a separate account. The rule is mechanical so that no month depends on discipline or mood.
5. **File the first return even if income is zero** — the nil return establishes the filing habit and avoids penalties for non-filing. Diary the date; never let the first filing be the complicated one.
6. **Keep the accountant's hour quarterly:** one paid hour every quarter to check regime choice, deductible expenses, and any law changes. This is the cheapest compliance insurance available; the cost of getting the regime wrong compounds.

**Quality bar:** iTax access verified, regime decision recorded with its reasoning, tax calendar loaded with reminders, first nil return filed on time.

**Failure modes.** (a) *Guessing the regime* — TOT vs income tax confusion surfaces at audit time, with interest. Counter: the written accountant answer in step 2. (b) *The PIN that exists but never files* — non-filing penalties accrue silently. Counter: the nil-return habit. (c) *Tax calendar only in your head* — the vault calendar with reminders is the deliverable.

### P06 — Set up the tracking vault (the system of record)

**Used in:** 01 (Week 1), 14 (the whole file)
**Trigger:** Week 1, before any client work; restructured only at phase gates.
**Time:** 2 hours setup; 5 minutes daily thereafter.

**Steps.**

1. **Create the structure from file 14:** vault → `daily/` (one note per day), `weekly/`, `monthly/`, `clients/` (one folder per client), `projects/`, `evidence/` (the claim → source log), `decisions/` (the decision log), `finance/` (invoices, receipts, exports). File 14 is the specification; this procedure is the build.
2. **Create the daily note template:** date, the three planned blocks, what actually happened, money in/out, one line of learning. Five minutes to fill, and it is the raw material for every review (P07, P65).
3. **Create the evidence log template:** a table of *Claim | Source | Date checked | Confidence*. Every factual claim you rely on in decisions — a rate, a market figure, a tool price — gets a row. This is the habit that keeps the plan honest and is inherited directly from the research briefs that preceded this plan.
4. **Create the decision log template:** date, decision, options considered, deciding factor, expected outcome, review date. Reversed decisions are logged too — a decision log without reversals is a diary, not a log.
5. **Set the capture rule:** everything lands in the vault the moment it happens — the client reply, the invoice sent, the price quoted. Memory is not a system; the five-minute daily note is the minimum viable capture.
6. **Back the vault up** under P04's classification (it is irreplaceable data) and keep it out of any service that trains on your content — check the data-retention settings of whatever tool you choose.
7. **Resist tool-hopping:** the vault tool (Obsidian, Notion, plain markdown files) matters far less than the capture discipline. Choose in 30 minutes, commit for a year, and only revisit at a phase gate if a specific friction has recurred three times.

**Quality bar:** the structure exists with all templates; the daily note has been filled five days out of the first five working days; the vault is in the backup rotation.

**Failure modes.** (a) *Two weeks of enthusiasm then silence* — the system dies of perfectionism. Counter: the five-minute floor; a bad note beats no note. (b) *Tracking as procrastination* — hours spent beautifying the vault instead of prospecting. Counter: file 14's anti-tracking rule; timebox any vault work to the budgeted slots. (c) *Secrets in the vault* — client credentials pasted into notes. Counter: P03; the vault holds references to the manager, never the secrets.

### P07 — Run the weekly review (the 30-minute Sunday ritual)

**Used in:** 01 (Weekly review template), 14 (section 4), every phase file's weekly cadence
**Trigger:** every Sunday, calendar-blocked, non-negotiable.
**Time:** 30 minutes.

**Steps.**

1. **Block it and defend it:** Sunday evening, 30 minutes, recurring calendar event with a reminder. The review is the mechanism that turns a plan into feedback; skipping it once makes skipping it twice easy.
2. **Collect, don't think (5 minutes):** open the seven daily notes from the week, the invoice list, the pipeline list, and the metrics from file 14's twelve metrics. Everything you need should already be captured — if it is not, that is a finding about the capture habit, not a reason to skip.
3. **Score the week against the phase's one metric (5 minutes):** each phase has exactly one metric that decides it (file 15, Rule 2). Write the number. A week without a number is an unmanaged week.
4. **Answer the three weekly questions from file 15 (10 minutes):** what moved the metric, what blocked it, what will I do differently in the first block of Monday. Write answers in the weekly note — full sentences, not fragments; the difference is whether future-you can act on them.
5. **Plan the coming week (10 minutes):** assign the three most important blocks first — selling, building, learning per the phase's weighting — then let the rest fill in. The week is planned against the phase's 13-week schedule, not against whatever feels urgent.
6. **Update the pipeline and money rows (5 minutes):** deals moved, invoices sent/paid, hours billed vs worked. Discrepancies between expected and actual income are flagged here first, feeding the monthly close (P65).
7. **End with one written commitment:** a single sentence — "Next Sunday I will have ___". It is the thread that connects 52 reviews into a year.

**Quality bar:** the weekly note exists for every week; the phase metric has a number every week; next week's blocks are assigned before Monday starts.

**Failure modes.** (a) *Review becomes planning fantasy* — 90 minutes of dreaming. Counter: the 30-minute budget and the template. (b) *Skipping when the week was bad* — the bad weeks need the review most. Counter: the rule that a missed review is made up within 48 hours, logged in the decision log. (c) *No metric number* — feelings replace data. Counter: step 3 is not optional; no number, no close.

### P08 — Set up the money rails: M-Pesa, bank, and the USD-receiving account

**Used in:** 01 (Week 1), 03 (FX and cash timing), 17 (Gap 4)
**Trigger:** Week 1 for local rails; before the first foreign invoice for the USD rail.
**Time:** 3 hours local; 2 hours the USD rail.

**Steps.**

1. **Open the local rails:** M-Pesa line registered in your own name, a bank account for business inflows (choose one with cheap P2P-to-M-Pesa and low USD-receive fees — compare Equity, KCB, NCBA, Co-op on their published inbound-wire schedules), and the two separated: personal spending money never mixes with business inflows.
2. **Choose the USD rail on fee math, not habit.** As of 2026 the practical order for a Kenyan freelancer: Wise (receive USD by ACH free, convert at mid-market plus roughly 0.35–2% all-in — the cheapest for direct client payments), Payoneer (the default if a marketplace pays you — but count its 1% non-local receive, 2–2.5% conversion, $1.50 withdrawal, and the $29.95 annual inactivity fee if less than $6,000 arrives in 12 months), Deel (only when the client runs contractor management — the $49/month is theirs, withdrawal to Wise costs you $0), and SWIFT wire (only for single transfers above ~$2,000; Kenyan banks charge KES 2,500–4,500 to receive plus 1–2% spread). PayPal is the last resort at roughly 7–8% all-in.
3. **Set up the rail in the client's terms:** for Wise, share the USD account details (routing + account number) so the client pays a domestic transfer; for Payoneer, request payment through the platform; for Deel, accept the contract in the platform. The client should never pay international wire fees on your behalf's account — that is what the receiving details are for.
4. **Wire the conversion rule:** USD balances convert to KES on a schedule (monthly, or when the rate crosses a trigger you set), not emotionally. Holding USD when the shilling is weak is a feature — Wise's multi-currency balance exists for exactly this.
5. **Know the reporting reality:** Kenya taxes residents on worldwide income, and Wise/Payoneer balances above thresholds are reportable to KRA under the Common Reporting Standard. The rail choice changes cost, never tax liability. Monthly CSV exports from the rail feed the KRA evidence pack (P40).
6. **Test the full loop with a small amount:** have a real (or self-sent) payment traverse rail → conversion → bank → M-Pesa, and time each hop. The first real client payment should not be the first test of the plumbing.
7. **Record the fee stack in the vault:** a one-row-per-rail table of fees verified with dates. Fees change; the table gets re-verified quarterly and before any rail decision.

**Quality bar:** a test payment has traversed the full loop; the fee table exists with verified numbers and dates; the conversion rule is written down.

**Failure modes.** (a) *Defaulting to PayPal because it's familiar* — 7–8% all-in versus 1–2% is a rate cut you chose. Counter: the fee table. (b) *M-Pesa-only thinking* — M-Pesa holds KES only; every USD must land in a USD-capable account first. Counter: step 1's separation. (c) *Converting emotionally at bad rates* — the schedule or trigger rule removes the decision from the moment.

---

## Domain B — Portfolio and skills (P09–P14)

### P09 — Scope and ship a portfolio project (the P-project lifecycle)

**Used in:** 01 (Projects to ship), 13 (the whole file)
**Trigger:** the start of every project P1–P9; reused for any future proof asset.
**Time:** the project's own budget (2–4 weeks each in Phases 1–3).

**Steps.**

1. **Write the one-paragraph brief before any code:** what it does, for whom, what problem it proves you can solve, and what it deliberately does not do. File 13's project specs are the source; if the paragraph cannot be written, the project is not scoped.
2. **Cut scope with the "what it does not do" page** (borrowed from file 07's product method): list the features you are refusing to build. A portfolio project that tries to do everything proves nothing; one that does one thing end-to-end — with tests, CI, and observability — proves engineering maturity.
3. **Timebox in working days, not weeks:** file 13's Part D gives the time budget per project (typically 10 working days for P7/P8-class builds). Break the budget into 10 one-day milestones written down before starting. A milestone missed by two days triggers a scope cut, not a deadline move.
4. **Build in the shipping order:** skeleton → core path working end-to-end → tests → error handling and logging → deployment → README. The core path gets real before any polish; polish is the last 20%, never the first.
5. **Instrument as you build:** structured logging, a health endpoint, error tracking. A project with no observability is a demo; with it, it is an engineering signal — and it is what the runbook (P18 of file 06's method) will document.
6. **Write the README as a sales document:** the problem, a screenshot or 30-second demo, the architecture in one diagram, how to run it, what you would do next. The README is what a foreign client actually reads (see P48); write it for them, not for other developers.
7. **Publish with a real URL:** deployed, HTTPS, a custom domain where sensible. A localhost screenshot is worth a fraction of a live URL a buyer can click.
8. **Close the project formally:** a post-mortem (P32's method, applied to yourself), the evidence log updated (claim → link), and the portfolio entry written. An unclosed project lingers as guilt; a closed one compounds as proof.

**Quality bar:** live URL, tests passing in CI, README in buyer language, post-mortem written, evidence log updated.

**Failure modes.** (a) *Scope creep into a product* — the portfolio project becomes a startup by accident. Counter: the "does not do" page and the timebox. (b) *Perpetual polishing* — week three of a one-week project. Counter: day-milestones with the two-day scope-cut rule. (c) *Building without deploying* — "it works on my machine" is not a portfolio. Counter: deployment is milestone 8 of 10, not an afterthought.

### P10 — Write the README and case study that sell

**Used in:** 01 (section 9 scripts), 02 (case study template), 13
**Trigger:** every project completion; every client engagement completion.
**Time:** 90 minutes per document.

**Steps.**

1. **Open with the problem in the buyer's words,** not the technology. "Reconciling M-Pesa collections against the ledger took 6 hours a week and caught errors late" beats "A Node.js reconciliation engine". The first sentence decides whether the second is read.
2. **Show the outcome with a number wherever one exists:** hours saved, errors caught, latency reduced, revenue protected. Even a portfolio project can carry honest numbers — "processes 10,000 transactions in 40 seconds on a $5 VPS" is a real claim with a real measurement behind it.
3. **Structure the case study on file 02's template:** context → problem → what I did (decisions, not just tasks) → result → what I learned. The "decisions" section is what separates an engineer's case study from a student's — why Postgres over Mongo, why a queue, why that trade-off.
4. **Keep the technology list honest and specific:** "React, Node, PostgreSQL, deployed on Fly.io with GitHub Actions CI" — not a wall of buzzwords. Buyers pattern-match on specificity; a precise stack reads as experience, a vague one as decoration.
5. **Include the artefacts a buyer checks:** link to the repo (or a sanitised extract if client work), the live URL, a 90-second Loom walkthrough (P48's script), and one architecture diagram. Different buyers check different artefacts; provide all four.
6. **Get one external validation per case study:** a client sentence, a GitHub star count, a user count, a test-coverage badge. Even one quoted sentence from a real person outperforms any amount of self-description.
7. **Version and date every case study:** the market and your skill change; an undated case study reads as either ancient or fake. Add "written [month year], technologies current as of then".

**Quality bar:** problem-first opening, at least one measured number, four artefacts linked, one external validation, dated.

**Failure modes.** (a) *Technology-first writing* — the reader never reaches the value. Counter: the first sentence rule. (b) *Unverifiable claims* — "highly scalable" with nothing behind it. Counter: every claim carries a number or a link, per the evidence-log habit. (c) *Client confidentiality breaches* — naming a client or leaking their data in a screenshot. Counter: anonymise by default; written permission before any name appears.

### P11 — Run a structured learning week

**Used in:** every phase file's "Skills to learn, in order" section
**Trigger:** each learning block in the 13-week schedules; weekly learning slot.
**Time:** 5–8 hours per week per the phase schedule.

**Steps.**

1. **Learn build-first, not course-first:** for each skill in the phase list, define the smallest thing you can build that forces the skill to be used. A course watched is not a skill; a thing built and broken and fixed is. The phase files order the skills — trust that order rather than your own enthusiasm, which will pull toward the fun and away from the needed.
2. **Timebox learning to the scheduled slot** and put it late in the day, after shipping work. Learning expands to fill the time you give it; shipping work has external deadlines, learning does not, so learning must yield.
3. **Take notes in the vault in your own words** — one page per topic: what it is, when to use it, when not to, the one gotcha that cost you time. Notes in your own words are retrieval practice; copy-pasted documentation is not.
4. **Verify the skill with output, not feeling:** the week ends with a commit, a small deployed thing, or a solved problem set. "I feel like I understand Kubernetes now" is not a completion condition; "the cluster is running my app with a health check and I can explain why the probe path matters" is.
5. **Spaced repetition for the retention layer:** anything memorisable (CLI flags, API shapes, exam material) goes into a spaced-repetition deck reviewed 10 minutes daily. Anything conceptual gets re-derived by explaining it — the weekly review's "one line of learning" is where you practise that explanation.
6. **Cut losses deliberately:** if a skill refuses to stick after two honest weeks, note it, defer it, and move to the next in the phase's order — the plan's sequence exists because every skill is used by a later phase; a stalled skill blocks a chain, so note where you stopped and what the blocker was.
7. **Close the loop in the weekly review:** the learning block reports into P07 step 5 — what was built, what was learned, what is next. Learning without reporting drifts into entertainment.

**Quality bar:** every learning week ends with a verifiable output committed to the vault or a repo; notes exist in your own words.

**Failure modes.** (a) *Tutorial hell* — endless courses, zero artefacts. Counter: the build-first rule and the output completion condition. (b) *Learning what is fun instead of what is sequenced* — the phase order is a contract with your later self. (c) *Notes never reviewed* — write them, then run the 10-minute daily review; unreviewed notes are decoration.

### P12 — Prepare and pass a certification exam (the four-week sprint)

**Used in:** 01 (section 8), 05 (section 19 AWS SAA plan), 08 (certifications)
**Trigger:** a certification with a conditional business case (the phase files state the condition); never as procrastination from selling.
**Time:** 4 weeks × 8–10 hours per the phase plan.

**Steps.**

1. **Confirm the business case before booking:** file 05 is explicit — certification is conditional. The exam is bought because a named buyer segment discounts its absence, or a gate requires it. Write the sentence: "This certification is worth 4 weeks because ___." No sentence, no exam.
2. **Book the exam date first:** a paid date 4 weeks out is the forcing function. Unbooked study plans stretch to infinity; booked ones compress to fit.
3. **Week 1 — map the domain list to your existing knowledge:** download the exam's official domain outline, rate yourself 1–5 per domain, and allocate study hours proportional to the gaps weighted by exam coverage. Study what is weak and heavily weighted, not what is comfortable.
4. **Weeks 1–3 — practice questions as the primary activity:** the ratio that works is roughly 60% practice questions, 30% targeted reading on missed topics, 10% review. Every missed question gets a one-line note in the vault on *why* the wrong answer was wrong — distractor analysis is where exam points live.
5. **Week 3 — the hands-on layer:** for infrastructure exams especially, do the lab tasks in a real account (free tier). Exam scenarios are written by people who do the work; hands-on time is what makes the scenario questions readable.
6. **Week 4 — two full timed mocks, then patch:** simulate exam conditions (timed, no notes). Below pass mark on mock one: identify the two weakest domains and drill only those. Passing mock two by margin: stop studying heavy, switch to light review and sleep.
7. **Pass, then harvest immediately:** update the LinkedIn headline, the proposal template's credibility line, and the evidence log within 48 hours. A certification that is not woven into the sales materials within two days is a certificate in a drawer.

**Quality bar:** booked date, mock two passed with margin, harvest complete within 48 hours of the result.

**Failure modes.** (a) *Certification as procrastination* — studying feels productive and sells nothing. Counter: the written business-case sentence and the conditional trigger. (b) *Reading-first studying* — passive reading produces familiarity, not recall. Counter: the 60% practice-question ratio. (c) *No harvest* — the credential never enters the sales system. Counter: step 7's 48-hour rule.

### P13 — Maintain the public evidence trail

**Used in:** 02 (Week 21 foreign-facing profile), 03 (section 14 proof pack), 14 (section 9 public track)
**Trigger:** weekly publishing slot; any completed project or engagement.
**Time:** 2 hours weekly per the phase schedule.

**Steps.**

1. **Publish one artefact per week minimum:** a case study, a technical note, a repo release, a talk, or a detailed answer in a relevant community. One per week for a year is 52 artefacts — a body of evidence no CV can match. The weekly slot is in the phase schedules; treat it as a client meeting with the market.
2. **Write for the buyer, in the buyer's channel:** Kenyan SME buyers read WhatsApp forwards and LinkedIn; foreign buyers read technical blogs and GitHub. Match the artefact to the segment you are selling into that phase (file 02's channel ranking and file 03's proof pack specify which).
3. **Anchor every artefact to work:** "how I built X" beats "thoughts on X". The evidence trail's purpose is to let a stranger verify competence without meeting you — every post is a proof exhibit, not a diary entry.
4. **Repurpose ruthlessly:** one project yields a README, a technical note, a LinkedIn post, and a community answer. Write once, publish four times, adapted per channel. The bottleneck is projects, not prose.
5. **Keep the trail consistent:** same name, same photo, same handle everywhere a buyer might look. The stranger test (file 06's method): could someone who found one artefact find all the others in under two minutes?
6. **Log every artefact in the evidence log** with its URL and date, and note which client conversations it later appeared in. After a quarter you will see which artefacts actually sell — double down on that kind.
7. **Never publish what breaks confidentiality:** client names, data, code, or internals without written permission; and check P44's data-protection obligations before posting anything derived from client work.

**Quality bar:** ≥1 artefact per week in the log; the stranger test passes; zero confidentiality breaches.

**Failure modes.** (a) *Publishing in bursts then silence* — consistency is the signal; a dead blog reads as abandonment. Counter: the weekly slot, protected like billable time. (b) *Writing for peers instead of buyers* — upvotes are not invoices. Counter: step 2's channel matching. (c) *The unpublished pile* — three "almost done" posts. Counter: ship at 80%; a published imperfect artefact outperforms a perfect draft.

### P14 — Run the AI-assistant working agreement

**Used in:** all phases' build work; 17 (Gap 7)
**Trigger:** every working session that uses an AI coding assistant; reviewed quarterly.
**Time:** 0 setup; the agreement is a discipline, not a tool install.

**Steps.**

1. **Adopt the leverage position explicitly:** AI assistants are force multipliers for the work you can already evaluate, and hazard multipliers for the work you cannot. The evidence base is genuinely mixed — a 2026 systematic review found productivity effects often positive but stronger in perceived than objectively measured results, and the Stack Overflow 2025 survey found ~70% of agent users reporting time saved on specific tasks while only 17% reported team-collaboration gains. Practical translation: use AI heavily on well-specified, verifiable work; use it carefully on the edge of your competence.
2. **Assign the assistant the roles it earns:** boilerplate, test scaffolding, migrations, documentation drafts, "explain this error", first-draft refactors. Keep for yourself: architecture decisions, security-sensitive code, anything touching client money or data, and the final read of every line you ship.
3. **Run the review rule:** no AI-generated code merges unread. Read the diff as if a junior wrote it — because functionally, one did. The review is where the leverage is captured and the hazard is caught; skipping it converts a productivity tool into a liability generator.
4. **Verify claims against reality:** AI-suggested APIs, library versions, and "facts" get checked against documentation before use — hallucinated APIs compile in examples and fail in production. The evidence-log habit (P06 step 3) applies: a claim from a model is a claim, not a source.
5. **Protect client data in prompts:** no client code, data, credentials, or internals pasted into tools whose retention and training settings you have not checked. The NIST-aligned solo-security guidance is explicit that AI tools and agents belong on the account inventory with their access listed and revoked when unused.
6. **Measure your own numbers:** track delivery speed and rework rate for a month with and without heavy assistant use on comparable tasks. Your measured numbers beat any study; if a tool is not visibly faster on your work after honest use, drop it without sentimentality.
7. **Re-approve the tool list quarterly:** which assistants are in use, what access they have, what their retention settings are, what they cost. The quarterly access review (P70 of the cadence) includes this row.

**Quality bar:** no unreviewed AI code in any repo; no client data in unchecked tools; a measured speed/rework comparison exists after the first month.

**Failure modes.** (a) *Blind acceptance* — the merge-without-reading habit, which fails exactly on the code that matters. Counter: step 3 is absolute. (b) *Skill atrophy* — outsourcing the thinking you are supposed to be learning (P11). Counter: learning work is done unassisted; production work is assisted. (c) *Data leakage into training pipelines* — the client-trust catastrophe. Counter: step 5's retention check before any client context enters a tool.

---

## Domain C — Sales and client acquisition (P15–P24)

### P15 — Build the prospect list

**Used in:** 01 (Week 6), 02 (section 10 channels), 03 (section 10)
**Trigger:** the list rebuild at each phase start; topped up whenever the pipeline drops below the phase's floor.
**Time:** 3 hours for a 100-name list.

**Steps.**

1. **Define the segment in one sentence before searching:** "Kenyan SMEs in [industry] in [region] that [trigger condition]" or "European startups using [technology] without a [capability]". The sentence is the filter for every subsequent judgement — a list without a segment is a phone book.
2. **Choose the three source types that match the phase:** file 02 ranks channels by expected return for your position — for Phase 1–2 Kenya, that is Google Maps by industry, local business directories and associations, and the visible client lists of other agencies (who buys from them buys from you). Foreign phases (03+) add job boards, tech-community member lists, and platforms.
3. **Collect to a strict schema:** name, decision-maker name (a person, not "info@"), phone, email, website, one line on why they fit the segment, and date added. Fifty rows with decision-maker names beat two hundred rows of company names — outreach to a named person converts an order of magnitude better.
4. **Find the decision-maker by name:** LinkedIn, the website's team page, or a call to the business ("who handles your website/systems?"). Ten minutes per name is the right price; skipping this step is the most common cause of dead outreach.
5. **Enrich with the trigger signal:** what recently happened that makes now the right time — a new branch, a hiring spree, a broken booking form, a funding round. One line. The outreach message (P16) opens with this signal; without it, every message is generic.
6. **Score and order the list:** A = warm (referral, met them, responded before), B = perfect fit + trigger signal, C = fit only. Work the list in order; A-row first. The volume rules in the phase files (e.g. 30 touches/week) apply to the ordered list, not to a random sample of it.
7. **Store the list in the vault's pipeline sheet** with status columns (to contact, contacted, replied, call booked, proposal, won, lost — with a one-line reason for every loss). The list and the pipeline are one artifact, updated in place.

**Quality bar:** ≥100 rows matching the segment sentence, ≥60% with a named decision-maker, every row carries a trigger line or is explicitly C-grade.

**Failure modes.** (a) *List-building as procrastination* — a beautiful spreadsheet, zero messages sent. Counter: the list is built inside the same week as the first outreach block. (b) *Spray across segments* — three industries, no relevance anywhere. Counter: the segment sentence. (c) *Stale list reuse* — six-month-old contacts re-messaged as if fresh. Counter: status columns; only `to contact` gets first-touch messages.

### P16 — Run a cold outreach block (WhatsApp, email, LinkedIn)

**Used in:** 01 (Week 6+), 02 (section 15.1–15.3), 03 (section 10 cold email)
**Trigger:** the scheduled outreach slots (daily in Phase 1, per phase cadence after); a list with A/B rows waiting.
**Time:** 60–90 minutes per block of 10–15 sends.

**Steps.**

1. **Prepare the block:** open the ordered list, the message templates (file 01 section 9 / file 02 section 15), and the vault log. The templates are written — this procedure is about running them well, not composing from scratch each time.
2. **Personalise the first line per recipient** (60–90 seconds each): reference the trigger signal from P15 — "I saw your Mombasa branch opened last month" — then the template takes over. The personal line is the only part that changes; a message that could be sent to anyone converts like the nothing it is.
3. **Send WhatsApp/SMS first for Kenyan SMEs** (the highest-volume channel), email for companies with a website and a named person, LinkedIn for foreign and corporate targets — per the channel ranking in the phase file. Match the channel to the buyer, not to your preference.
4. **Keep the message under 90 words with one ask:** the template structure is signal → one sentence of relevant proof → the ask ("15 minutes this week?"). One ask, one channel, one message. No attachments on first contact; no links except the portfolio when asked.
5. **Log every send immediately:** date, channel, template variant, prospect row. The log is what makes week 4's conversion analysis possible — without per-send data, channel decisions are astrology.
6. **Handle replies within the hour when possible:** a reply is a live lead with a decay clock. The discovery-call offer (P18) goes out in the same thread; speed of response is one of the few variables a solo operator fully controls.
7. **Respect the follow-up cap:** three touches then stop (P20's sequence). The block ends when the send budget is done — volume comes from consistency across weeks, not from marathon days that burn you out and read as spam.

**Quality bar:** the block's sends are logged with variant and channel; first lines are personalised; replies get a response within one working hour.

**Failure modes.** (a) *Copy-paste blasts* — same message to 50 people. Counter: the 60–90 second personalisation per send is the procedure. (b) *No logging* — sends vanish into the ether, no learning accumulates. Counter: log-then-next is the unit of work. (c) *Arguing with non-responders* — silence after three touches is an answer; move to the next row.

### P17 — Run the in-person visit round

**Used in:** 02 (section 10.4 — "the highest-converting channel")
**Trigger:** the weekly in-person slot in Phases 1–2; revived whenever local pipeline thins.
**Time:** half a day per round of 8–10 visits.

**Steps.**

1. **Plan the route the night before:** 8–10 businesses from the A/B rows clustered geographically, ordered by walking route. Dress one level above the street's norm; carry the phone with the portfolio open in the browser and printed one-pagers (the proposal template, P19) as leave-behinds.
2. **Open with the owner's time, not your pitch:** "Are you the person who handles [website/systems]? I'll take two minutes." The permission question filters non-decision-makers in seconds and respects the gatekeeper.
3. **Run the 90-second version of the discovery question:** what the business does → what system or website it runs on → what breaks or costs time. You are listening for the pain that maps to your offer; the pitch comes after the pain, in their words, not before.
4. **Make one concrete observation about their visible systems** — the menu PDF that isn't mobile-friendly, the booking form that errors, the Instagram with no way to buy. Specificity is what separates a professional visit from a flyer drop; it is also instantly verifiable, so it must be true.
5. **Close for the next step, not the sale:** "Can I send you a one-page proposal on fixing exactly this? What's the best WhatsApp number?" The visit's conversion target is a permissioned follow-up, which then enters the standard pipeline (P19, P20).
6. **Log the visit before leaving the premises:** row, what was seen, who decided, what was promised. Promises made in person are debts; the log is how they get paid.
7. **Send the follow-up within two hours** while the face is still remembered — the WhatsApp with the one-pager, referencing the exact thing you looked at together. The in-person advantage decays in hours, not days.

**Quality bar:** 8+ visits per round, each logged with a named decision-maker and a promised next step, follow-ups sent same day.

**Failure modes.** (a) *Turning visits into social calls* — 40 pleasant minutes, no next step. Counter: the two-minute opener and the close-for-permission rule. (b) *Pitching before listening* — the owner's actual pain never surfaces. Counter: the 90-second discovery questions come first. (c) *No same-day follow-up* — the visit's warmth halves by the next morning. Counter: two-hour rule.

### P18 — Book and run the discovery call

**Used in:** 01 (section 9 discovery script), 02 (section 15.5), 03 (section 16)
**Trigger:** a prospect replies with interest; a referral accepts.
**Time:** 20 minutes call + 10 minutes preparation and logging.

**Steps.**

1. **Prepare in 10 minutes:** their website, the trigger signal, and two hypotheses about their pain written down. The call's quality is set before it starts — you are testing hypotheses, not conducting a survey.
2. **Open with the frame (2 minutes):** who you are in one sentence, what you noticed about their situation (the trigger), and the agenda — "I'd like to understand how X works for you today, then I'll tell you if I can help; total 20 minutes." The frame buys attention honestly.
3. **Ask the sequence, and listen (10 minutes):** how does it work today → what does that cost you in time or money → what have you tried → what happens if nothing changes → who decides and what budget range is real. Write answers verbatim where possible; their exact words become your proposal's words (P19).
4. **Quantify the pain in their numbers:** "So the reconciliation takes ~6 hours a week of your manager's time — what is that worth monthly?" The number you agree on here becomes the value anchor the price (P47) is set against. A proposal without a quantified pain is a guess wrapped in a PDF.
5. **Qualify honestly (2 minutes):** budget range confirmed, decision process named (who signs), timeline real. If any of the three is absent, say so and either shrink the first engagement or part politely — unqualified proposals are the most expensive kind of work.
6. **Close the call with the exact next step:** "I'll send a one-page proposal by Thursday; if it fits, we start Monday." Silence on next steps is how deals die of ambiguity.
7. **Log within 10 minutes:** the pains in their words, the quantified number, the decision process, the commitment. The proposal is written from this log the same day (P19) while the language is fresh.

**Quality bar:** quantified pain number captured, decision process named, explicit next step with a date, log written same day.

**Failure modes.** (a) *Pitching through the discovery* — you learn nothing and the buyer feels sold to. Counter: the 10-minute listen block is protected; your pitch is 3 sentences. (b) *No quantification* — "it's annoying" is not a number. Counter: step 4's question. (c) *Ending on vibes* — "great talking!" with no next step. Counter: step 6's scripted close.

### P19 — Write the one-page proposal

**Used in:** 01 (section 9 proposal template), 02 (section 16.1), 03 (section 15)
**Trigger:** within 24 hours of a qualified discovery call.
**Time:** 45 minutes.

**Steps.**

1. **Use the template, fill it from the call log:** the phase files' one-page structure — their situation in their words, the objective, the scope (three to five bullets), the price, the timeline, and the next step. One page is a feature: it forces decisions and gets read.
2. **Mirror the buyer's language:** if they said "the till doesn't talk to the till system", the proposal says that, not "POS-to-ERP integration sync layer". The proposal should read as if they dictated it — that is the trust signal.
3. **Scope as outcomes, not tasks:** "Online bookings working end-to-end, tested on phone and desktop, staff trained" — not "20 hours of development". Outcomes are what they buy; tasks invite hourly scrutiny you do not want.
4. **State the price plainly with the payment schedule:** total, deposit percentage (Phase 1 standard: 50% upfront), and when the balance falls due. No ranges, no "starting from", no apologies. The price line is where the discovery-call value anchor does its work — price against the quantified pain, never against your hours.
5. **Include exactly one proof element:** the most relevant case study link or portfolio URL (P10's artefacts). One is confidence; three is insecurity.
6. **Set the expiry honestly:** "I hold capacity for this start date for 7 days" — a real scheduling constraint stated as one. Fake urgency smells; real capacity is true and does the same work.
7. **Send it in the buyer's channel** (WhatsApp for Kenyan SMEs, email for corporates/foreign), as text or PDF — whichever renders best on their phone — and log the send with a follow-up date (P20 touch one is +2 days).

**Quality bar:** one page, buyer's language, outcome scope, plain price with schedule, one proof, expiry, sent within 24 hours.

**Failure modes.** (a) *The five-page proposal* — unread past page one. Counter: the one-page limit is the discipline. (b) *Task-based scope* — invites hour-by-hour renegotiation. Counter: outcome bullets. (c) *Apologetic pricing* — "I know this might be a lot…" Counter: the price line states the number and stops.

### P20 — Run the follow-up sequence (three touches, then stop)

**Used in:** 02 (section 15.6), 03 (section 15)
**Trigger:** every proposal sent; every outreach that got silence.
**Time:** 10 minutes per touch.

**Steps.**

1. **Touch 1 (+2 days after the proposal):** a value-add, not a nudge — "One thing I didn't mention: [specific relevant insight]". The message must be worth opening on its own merits; "just checking in" is noise and trains the buyer to ignore you.
2. **Touch 2 (+5 days):** the objection surface — "Is the price the issue, the timing, or is this not a priority right now? Any of the three is a useful answer." Naming the three real reasons for silence converts more deals than any cleverness, because it makes answering easy.
3. **Touch 3 (+10 days):** the polite close-out — "I'll stop here so I'm not pestering. If [problem] moves up the list, message me — the proposal stands until [expiry]." The close-out often triggers the reply; the buyer needed an exit from their own silence.
4. **Then stop.** Three touches is the cap. The prospect returns to the list as `no reply` with a re-contact date 90 days out — markets shift, and the 90-day re-touch occasionally revives; weekly messaging never does, it only burns the number.
5. **Log every touch and every outcome state** — replied, no reply, declined (with reason), ghosted after call. The loss reasons are the raw material for the monthly review's conversion analysis (P65) and for template revision.
6. **Escalate channel once:** if touch 1 on WhatsApp gets nothing and the prospect is email-reachable, touch 2 moves channels. One channel change maximum — cross-channel pestering is how you get blocked rather than ignored.
7. **Keep the tone service, never wounded:** every touch is written as if the silence were busyness, not rejection. The buyer owes you nothing; the sequence exists because sometimes they were drowning.

**Quality bar:** every proposal gets touches on schedule, logged with outcomes; no prospect receives a fourth touch; loss reasons recorded.

**Failure modes.** (a) *The infinite follow-up* — eight messages of escalating neediness. Counter: the cap of three is the respect that keeps the door open. (b) *Valueless nudges* — "just bumping this". Counter: every touch must carry new value or a real question. (c) *Taking silence personally* — the log says `no reply`, not `you are bad`; the next send deserves full quality.

### P21 — Ask for the referral on delivery day

**Used in:** 02 (section 15.7), 03 (section 10), 05 (section 20 referral engineering)
**Trigger:** the moment a client confirms satisfaction with a delivery.
**Time:** 10 minutes.

**Steps.**

1. **Trigger on the satisfaction signal, not the calendar:** the handover accepted, the "this is great" message, the invoice paid without a query. Asking at peak satisfaction converts; asking at invoice time — when the relationship is transactional — does not.
2. **Ask while the result is visible:** "I'm glad it's working. Do you know one or two other [business type] owners who'd want the same fix? A WhatsApp introduction is perfect." The specificity ("one or two", the channel, the exact ask) is what makes it easy to say yes to — vague "let me know if you hear of anyone" requests produce nothing.
3. **Make the introduction effortless for them:** offer to draft the forwardable message they can send in one tap — two sentences describing what you did for them, written so they barely edit. The referral's friction should be zero on their side.
4. **Give the referred prospect a bridge:** when the introduction lands, open by referencing the mutual — "Sarah suggested I show you what we did with her bookings" — the borrowed trust is the entire advantage; use it in the first line.
5. **Reciprocate visibly:** refer business back when you can (their suppliers, complementary services), and report back on the outcome of their referral — "the person you introduced closed with me last week, thank you" — which converts the one-off ask into a standing engine.
6. **Track referrals as a pipeline source** with its own column: referred leads convert at multiples of cold outreach in every honest dataset, and the phase files' referral engineering (file 05 section 20) builds the systematised version. The day-one ask is the seed of that system.
7. **Never pay for referrals in cash in Phase 1–3** — a discount on the referrer's next engagement or a small gift is relationship-appropriate; cash commissions change the referral from a favour into a transaction and can create tax and expectation tangles. Revisit commission structures at Phase 5+ if referral volume justifies it.

**Quality bar:** every satisfied delivery gets the ask within 24 hours; drafted forwardable message provided; referral outcomes reported back.

**Failure modes.** (a) *Never asking* — the most common referral failure is silence, not rejection. Counter: the trigger rule makes asking automatic. (b) *Asking vaguely* — "let me know!" Counter: the one-or-two, one-tap specificity. (c) *Neglecting the referrer* — no report back, no reciprocity; the well dries. Counter: step 5.

### P22 — Handle the price objection

**Used in:** 02 (section 17), 05 (section 17.3, section 26), 06 (section 20)
**Trigger:** any "it's too expensive", "can you do it cheaper", or silence-after-quote.
**Time:** 5–15 minutes per exchange.

**Steps.**

1. **Classify the objection first:** price (no budget), value (doesn't see the return), timing (money later), or authority (someone else decides). The responses differ; treating every objection as price is how discounts get given to people who would have paid full rate.
2. **For genuine price/budget gaps, shrink the scope, never the rate:** "The full build is KSh 150k. A first phase that fixes the booking flow alone is KSh 60k — same rate, smaller scope." Rate integrity survives; scope flexes. A discounted rate is permanent and public (they will tell others); a reduced scope is private and forgettable.
3. **Re-anchor on the quantified pain from P18:** "You said the reconciliation costs your manager six hours a week — that's roughly KSh 30k monthly. The fix is KSh 90k once. It pays for itself in three months." The comparison the buyer should be making is fix-vs-pain, never fee-vs-nothing.
4. **For value objections, add proof, not words:** the case study of the similar business (P10), the specific mechanism of the return. A second concrete proof point converts more doubters than a 10% discount — and costs nothing tomorrow.
5. **For timing, offer the scheduled start, not the discount:** "Understood — let's book the slot for the 1st; the quote holds until then." A scheduled future start beats a cheap immediate one: it keeps the rate, tests seriousness, and often converts on the date.
6. **For authority objections, ask to join the conversation:** "What will [decider] need to see to say yes?" — then produce exactly that (a one-pager for the spouse-partner, an ROI line for the manager). Selling past the person in front of you is a process, not a trick.
7. **Know the walk-away floor before the negotiation starts** (the phase files set minimum rates per phase): below the floor, decline politely and refer them to a cheaper option — "This one isn't a fit for my rates; [name] does good work at lower rates." The walk-away is what makes the floor real, and the referral keeps the door open.

**Quality bar:** objection classified before response; no rate discounts in Phases 1–4 (scope shrinks instead); walk-away floor honoured; outcome logged.

**Failure modes.** (a) *Instant discounting* — trains every future buyer to open with "too expensive". Counter: the classification step is mandatory. (b) *Arguing* — winning the argument and losing the sale. Counter: re-anchor on their numbers, not your worth. (c) *No floor* — rates erode engagement by engagement. Counter: the floor is written in the phase file and honoured in step 7.

### P23 — Close: terms, deposit, and the signed agreement

**Used in:** 01 (Week 8), 02 (section 18.1), 03 (section 18)
**Trigger:** verbal or written acceptance of a proposal.
**Time:** 60–90 minutes including contract send.

**Steps.**

1. **Confirm the win explicitly and restate scope in writing the same day:** "Confirmed — bookings system, KSh 90k, start Monday, two weeks. Sending the agreement now." The restatement is the last chance to catch scope drift before it is contractual.
2. **Send the agreement within hours, not days** — momentum decays; a same-day contract with the deposit invoice attached converts acceptance into cash while enthusiasm is high. Use the phase file's contract template (file 03 section 18's terms checklist for foreign work).
3. **The contract's non-negotiables, per the phase files:** scope and change-request process (P28), payment schedule with the deposit, IP transfer on final payment, confidentiality both ways, and a termination clause. Foreign contracts add: currency and FX responsibility, tax indemnification, and governing law — read file 03 section 18 clause by clause before signing anything a foreign buyer drafted.
4. **Collect the deposit before work starts — no exceptions in Phases 1–3.** The 50% deposit is not distrust; it is the mutual commitment mechanism that filters serious buyers and funds the work. Work on promises is how freelancers finance other people's businesses.
5. **Set up the delivery infrastructure on signature day:** the shared folder, the project channel, the kickoff meeting invite (P26), and the onboarding checklist (P25) triggered. The operational handoff should be frictionless because it was rehearsed.
6. **Log the closed deal with its economics:** value, expected hours (your estimate, to be compared against actuals in the post-mortem P32), channel of origin, referral status. This row is the input to rate-rise evidence (P45) and channel decisions.
7. **Diary the milestones:** balance invoice date, delivery date, the weekly update slot (P29). The client should never be the one reminding you of a date.

**Quality bar:** written scope restatement, signed agreement, deposit received before work, kickoff scheduled, deal logged.

**Failure modes.** (a) *Starting on a handshake* — the deposit skipped "just this once" for a nice person; the nice person pays late or never. Counter: no deposit, no work, however pleasant the buyer. (b) *Their contract, unread* — foreign buyers send drafted agreements with IP grabs and liability transfers. Counter: the clause checklist is read line by line; an hour of lawyer time at Phase 3+ is cheap. (c) *The gap between yes and invoice* — acceptance on Friday, contract on Wednesday, momentum gone. Counter: same-day send.

### P24 — Run the weekly pipeline review

**Used in:** 02 (section 18), 03 (section 20 scorecard), 04–12 weekly cadences
**Trigger:** weekly, inside the Sunday review (P07) or the phase's sales slot.
**Time:** 20 minutes.

**Steps.**

1. **Walk every open row top to bottom:** each prospect gets a status (to contact / contacted / replied / call booked / proposal sent / negotiating / won / lost), a next action, and a date. A row without a next action is a stalled deal — stalled deals are the pipeline's silent killer.
2. **Count the funnel numbers for the week:** touches sent, replies, calls held, proposals sent, closes. The phase files set the expected ratios (file 02's volume rule); your actual ratios per channel are the dataset that decides where next week's hours go.
3. **Compare against the phase's pipeline floor:** each phase file defines a minimum (e.g. Phase 2: three live conversations at all times). Below the floor, next week's plan adds outreach blocks before anything else — selling is the constraint that decides the week (file 15, Rule 3).
4. **Age the pipeline:** any row older than 21 days without movement is either re-activated with a specific new reason to talk, or closed as lost. Zombie rows make the pipeline look healthier than it is and quietly absorb the emotional energy you need for fresh sends.
5. **Pick the week's three priority deals** and write the one action that moves each forward. A pipeline review that does not change next week's calendar was decoration.
6. **Check the money view:** proposals outstanding by value, deposits expected, invoices aging (P33). Cash flow is a pipeline property, not just a bank balance — a full pipeline with old invoices is a different problem than an empty one, and needs a different fix.
7. **Write the one-line pipeline health sentence in the weekly note:** "Pipeline: 14 rows, 3 proposals out (KSh 210k), floor met, 2 zombies closed." One sentence forces clarity; paragraphs permit fog.

**Quality bar:** every row has status + next action + date; funnel counts recorded; floor checked; zombies closed; three priorities written.

**Failure modes.** (a) *The review that reviews nothing* — reading the list without deciding actions. Counter: step 5's calendar-changing test. (b) *Optimism accounting* — "should close any day" counted as revenue. Counter: only signed+deposit rows are money; everything else is probability zero for planning purposes. (c) *Skipping in busy weeks* — the busy weeks are when the pipeline quietly empties for three weeks ahead. Counter: the review is 20 minutes and happens inside P07.

---

## Domain D — Delivery (P25–P32)

### P25 — Run client onboarding (the day-one checklist)

**Used in:** 02 (section 18.1), 06 (section 15.2 first 30 days for roles)
**Trigger:** contract signed and deposit received.
**Time:** 60–90 minutes, mostly the client's time.

**Steps.**

1. **Send the onboarding checklist before the kickoff** so the client arrives with the inputs: access list (hosting, domain, analytics, payment dashboards), brand assets, existing documentation, named decision-maker, and the first deliverable's definition of done. Waiting is billable — every input missing on day one is an hour you pay for later.
2. **Request access through their accounts, as a named user:** repository invites, hosting logins for your own user, API keys via secure share (P03 step 7). Never accept "here's my password" — it is a security liability for both sides and a dependency trap at handover. Where client-owned infrastructure is involved, production stays under client-controlled accounts.
3. **Confirm the communication contract:** one channel (WhatsApp or email, their choice), your response window (same working day), the weekly update slot (P29), and the one decision-maker who can settle questions. One channel and one decision-maker beat five channels and a committee every time.
4. **Agree the staging environment and test data rule:** changes are proven on staging with test or anonymised data before production; a live-database copy is requested only with written client approval. This single rule prevents the classic first-month disaster.
5. **Record the baseline:** what the current system does, current metrics (load time, error rate, manual hours), and screenshots. The baseline is what makes your improvement provable at handover — and what protects you if "it was always like this" arguments appear.
6. **Set the milestone calendar with acceptance criteria** for each: what will be shown, what "working" means, who confirms. Ambiguous acceptance is the root of most payment disputes; five minutes of criteria now saves weeks later.
7. **File the engagement folder in the vault:** contract, onboarding checklist responses, baseline, milestone calendar, and the running decision log for this client. Everything about the engagement lives in one place that P04 backs up.

**Quality bar:** all access granted as named user, communication contract confirmed, baseline recorded, milestone acceptance criteria agreed in writing.

**Failure modes.** (a) *Starting without inputs* — "we'll get you access this week" becomes three weeks. Counter: the checklist goes out before kickoff; work that depends on missing inputs is explicitly scheduled behind them. (b) *Shared admin logins* — unrecoverable at handover and a security incident waiting. Counter: named-user rule, no exceptions. (c) *No baseline* — improvements become unaugmentable opinions. Counter: step 5 before any code.

### P26 — Run the kickoff meeting (60 minutes)

**Used in:** 02 (section 18.1), every engagement start
**Trigger:** within 3 days of signature.
**Time:** 60 minutes.

**Steps.**

1. **Send the agenda with the invite:** goals for the engagement, scope walk-through, milestones and acceptance, communication rhythm, and what you need from them by when. A kickoff without an agenda becomes a pleasant chat with no operational residue.
2. **Walk the scope aloud, then read back the exclusions:** what is included (five bullets) and — more important — what is not ("logo redesign, content writing, and ongoing hosting are out; we can quote them separately"). The exclusions read-back prevents the 80% of scope disputes before they exist.
3. **Confirm the success measure in the client's words:** "In six weeks, success is: bookings happen online without calling you, and your staff update prices themselves." Write their sentence down verbatim; it returns in every milestone review and in the case study (P10).
4. **Introduce the rhythm:** the weekly Wednesday update (P29), the change-request rule (P28), the invoice schedule, and the single decision-maker rule. Five minutes of process now is the difference between a professional engagement and an improvised one.
5. **Collect the remaining inputs live:** screen-share and tick through the access list from P25; anything missing gets a named owner and a date, in the meeting notes.
6. **End with the first milestone demo date** already on both calendars, and the note that the demo will take 15 minutes of their time. Clients who know when they will see work are calm clients; calm clients pay on time.
7. **Send the written summary within an hour:** decisions, exclusions, dates, owners. The summary is the engagement's constitution — when memories differ in week six, the summary wins.

**Quality bar:** exclusions read back and acknowledged, success measure captured verbatim, first demo date booked, summary sent within the hour.

**Failure modes.** (a) *The skipped kickoff* — "let's just start" engagements accumulate every misunderstanding the kickoff would have prevented. (b) *Scope ambiguity left warm* — "we'll figure out the details later" is where overruns are born. Counter: the read-back and the exclusions. (c) *No summary* — verbal agreements rot in a week. Counter: the one-hour rule.

### P27 — Scope and estimate the work

**Used in:** every engagement; 07 (section 15 product scoping reuses this)
**Trigger:** after kickoff, before build; again for any significant change request.
**Time:** 2–4 hours for a small engagement.

**Steps.**

1. **Decompose the outcome into work packages of ≤1 day each:** a work package is a unit you could hand to someone else with a clear done-state. Packages bigger than a day hide unknowns; the estimate's error scales with package size.
2. **Estimate each package twice — optimistic and realistic — and price on the realistic:** the gap between the two is your unknown reserve. If the gap is huge (>2×), the package is not understood: spike it (timebox 2 hours of investigation) before estimating, not after.
3. **Add the explicit contingency line (15–25% for known-client work, 30%+ for new domains)** and show it in the internal math, never in the client proposal — the proposal prices outcomes (P19), the internal sheet knows the reserve exists.
4. **Identify the dependencies and their owners:** client inputs, third-party APIs, approvals. Each dependency gets a date and a plan B, because dependency slippage — not your coding speed — is the most common cause of missed delivery dates.
5. **Compare against the phase file's price menu** (file 02 section 16.2): your estimate in hours × your rate should land inside the menu's band for that outcome. Below the band: you under-estimated or under-priced — fix the estimate first, then the price. Above it: check scope against the discovery call.
6. **Write the delivery plan as weekly milestones** mapped to the milestone calendar from P25, each with its acceptance criteria. The client sees milestones; you see work packages; the two views must reconcile.
7. **Log the estimate vs actuals at completion (P32):** the estimate-to-actual ratio per work-package type is how your estimation skill compounds — after ten engagements you will know your true hourly cost of "a simple CRUD screen" better than any industry survey.

**Quality bar:** work packages ≤1 day, realistic estimates with contingency, dependencies owned and dated, estimate reconciled against the price menu.

**Failure modes.** (a) *Estimating by feel in the meeting* — the number given before the decomposition. Counter: no price quote in the call; the estimate follows the decomposition. (b) *The 3-day package* — the blob that is really 8 days. Counter: the ≤1-day rule forces the unknowns into view. (c) *Contingency spent by week one* — the reserve is consumed by early optimism. Counter: the reserve is tracked in the internal sheet and visibly depletes.

### P28 — Manage scope change (the change-request rule)

**Used in:** 02 (section 18.3), every engagement
**Trigger:** every time scope moves — in either direction.
**Time:** 15 minutes per change.

**Steps.**

1. **Apply the trigger honestly:** "every time scope moves" includes the small favours — the "quick add" that is 90 minutes. Small unbilled favours compound into the 20% of unpaid work that quietly destroys effective hourly rates (see P50's hours audit).
2. **Acknowledge, then classify:** is it in the signed scope? If yes — no charge, no drama, just do it. If no — it is a change request, however small, and gets the process.
3. **Write the three-line change request:** what changes, the price (or the scope trade — "this replaces the admin export from milestone 2"), and the schedule impact. WhatsApp is a fine medium; a written record is the point. For Phase 3+ foreign clients, the CR goes into the shared doc with an approval checkbox.
4. **Offer the trade, not just the upsell:** "We can add the SMS notifications — it replaces the report export, or it's KSh 15k on top." Trades teach clients that scope is a budget, which is the education that keeps future engagements profitable.
5. **Get explicit approval before the work:** "yes" in writing (a WhatsApp "ok go ahead" qualifies). Work done on implied approval is a donation with extra steps.
6. **Update the scope document and the milestone calendar the same day,** and re-issue the affected acceptance criteria. The living scope document is the single reference for the final invoice — keeping it current is what makes the final invoice boring instead of contested.
7. **Review the CR pattern at the post-mortem (P32):** which client, which phase of the engagement, which kind of ask. The pattern tells you what your proposal template keeps leaving ambiguous — each post-mortem should sharpen the next proposal's exclusions.

**Quality bar:** zero unlogged scope movements; every out-of-scope item has a written, approved CR; the scope doc is current at all times.

**Failure modes.** (a) *The nice-client exception* — the client you like gets the free work, and resentment accrues invisibly until it detonates. Counter: the trigger is scope movement, not client likeability. (b) *CRs as confrontation* — framed as bureaucracy, they poison the relationship. Counter: the three-line lightness and the trade framing. (c) *The stale scope doc* — final invoice surprises nobody more than you. Counter: same-day updates.

### P29 — Send the weekly update (five lines, Wednesday)

**Used in:** 02 (section 18.2), every engagement
**Trigger:** every Wednesday (or the agreed slot), every active engagement.
**Time:** 10 minutes.

**Steps.**

1. **Use the five-line format:** done this week → next week → blockers/needs from you → money status (milestone reached? invoice due?) → confidence (green/amber/red on the delivery date). Five lines forces signal; the update's value is its reliability, not its length.
2. **Send it whether or not there is news** — the update's real product is predictability. A client who hears from you every Wednesday at 10am stops worrying about the project entirely; a client who hears when there is news worries always.
3. **Flag amber and red early, with the fix attached:** "Red on the M-Pesa sandbox — their approvals are slow; workaround: build against the mock, switch when approved; delivery date holds." Bad news early is a professional event; bad news late is a betrayal. The difference in client reaction is enormous and permanent.
4. **Include the "needs from you" line every week,** even when it is "nothing this week" — it keeps their obligations visible and prevents the end-of-project input avalanche.
5. **Keep the money line factual and unemotional:** "Milestone 2 accepted Tuesday; balance invoice scheduled for the 15th." Money mentioned routinely is administration; money mentioned only when due is pressure.
6. **Log the update in the engagement folder** — the weekly updates are the engagement's history and the raw material for the case study and the post-mortem.
7. **For retainer clients, the update carries the retainer's specific numbers:** tickets handled, uptime, improvements shipped (file 04's retainer economics section). The update is what justifies next month's invoice before it arrives.

**Quality bar:** sent every week without exception; five lines; amber/red flagged with fixes; logged.

**Failure modes.** (a) *The silent good week* — no problems, no update; the client's anxiety fills the silence. Counter: step 2. (b) *The essay* — 600 words nobody reads. Counter: five lines is the format. (c) *Surprise at the end* — the first red flag in week 6 of a 6-week project. Counter: the confidence line makes trajectory visible from week 1.

### P30 — Run QA and ship to production

**Used in:** every delivery milestone; 13 (project shipping)
**Trigger:** a work package or milestone reaches its done-state.
**Time:** 1–3 hours depending on scope.

**Steps.**

1. **Run the checklist against the acceptance criteria, not against your intentions:** open the milestone's criteria from P25 step 6 and test each one as the client would — on their device class, on their data shape, on their connection quality. "Works on my machine" is not a state; criteria met is.
2. **Test the failure paths explicitly:** what happens on timeout, on double-submit, on a payment that fails halfway, on an empty database? The happy path is what the demo shows; the failure paths are what the client's first week reveals. Budget one-third of QA time to failure paths.
3. **Cross-browser and cross-device minimum for user-facing work:** the client's actual phone (ask which), one Android Chrome, one desktop browser. Kenyan SME users are overwhelmingly mobile — desktop-only QA is a category error in this market.
4. **Verify the money paths twice:** any flow that moves, charges, or reconciles money gets a second pass with test credentials and then a small real transaction where the client approves. A payments consultant whose first delivery loses a transaction has lost the specialisation story that justifies the rates.
5. **Deploy via the documented path:** CI pipeline or the runbook steps (P18 of file 06), never ad-hoc console changes. If the deploy requires manual steps, they go in the runbook as they are discovered, not after.
6. **Watch the first hour post-deploy:** error logs, the health endpoint, one real user flow. The hour after deploy is when deploy bugs surface; catching your own error in minute four is competence, in day four it is a client support ticket.
7. **Announce the ship with the demo invite:** "Milestone 2 is live — 15 minutes Thursday to walk you through it?" The demo converts work into perceived value and triggers the acceptance that unblocks the next invoice (P33).

**Quality bar:** all acceptance criteria tested as the client would, failure paths exercised, money paths double-verified, deploy via documented path, first hour watched.

**Failure modes.** (a) *Shipping on Friday evening* — the client's first weekend with your bug. Counter: ship early in the day, early in the week. (b) *Unverified money flows* — the one error category that ends engagements. Counter: step 4 is absolute. (c) *Ad-hoc hotfixes* — the production change not in any repo, discovered at handover. Counter: every change through the documented path.

### P31 — Write the handover package

**Used in:** 02 (section 18.4), every engagement end
**Trigger:** final milestone accepted.
**Time:** 2–3 hours.

**Steps.**

1. **Assemble the package:** the final scope document with all CRs applied, the credentials and access list (transferred to client-owned accounts per P25), the runbook (how to deploy, restart, back up), the admin guide (how the client uses what you built), and the warranty terms (what bugs you fix free, for how long — the phase files' standard is 30 days).
2. **Transfer every account to client ownership:** the domain, hosting, payment dashboards, and service accounts move to credentials the client controls. The handover that leaves the client dependent on your personal accounts is not a handover — it is a hostage arrangement, and clients know it even when they don't say it.
3. **Write the runbook for a competent stranger:** deploy steps from clean checkout, environment variables and where they live, backup and restore procedure, common failures and their fixes. The stranger test: could a developer you have never met take this over with only this document? (File 06's stranger test is the standard.)
4. **Record the 30-day warranty scope precisely:** "Bugs in the delivered scope fixed free for 30 days; new requests are quoted separately." The warranty is a trust builder with a boundary — without the boundary it becomes free maintenance; without the trust it reads as abandonment.
5. **Walk the client through the package in 30 minutes:** where everything is, how to deploy, whom to call for what. The walkthrough meeting is where the client's confidence in the handover is built — a package sent and never explained generates anxious emails for weeks.
6. **Get written acceptance of the handover:** "received and complete" — the sentence that closes the delivery contractually and starts the warranty clock. Unaccepted handovers keep the engagement spiritually open and the final invoice negotiable.
7. **Archive the engagement folder:** complete, backed up (P04), with the post-mortem (P32) attached. In two years, when this client returns or a similar prospect appears, the archive is the memory.

**Quality bar:** client owns every account, stranger-test runbook, written acceptance, warranty terms dated, archive complete.

**Failure modes.** (a) *The lingering admin access* — "I'll keep the hosting login in case" — which keeps the client dependent and you liable. Counter: full transfer, stated as standard practice. (b) *The code-only handover* — a repo link is not a handover; the client cannot read code. Counter: the admin guide in their language. (c) *Infinite warranty creep* — "small fix" requests at day 45. Counter: the dated boundary, restated politely with the quote for new work.

### P32 — Run the post-mortem and update the case study

**Used in:** 02 (section 18.5), 01 (section 12 weekly reviews), every engagement and project end
**Trigger:** within 3 days of handover acceptance.
**Time:** 15 minutes (post-mortem) + 60 minutes (case study).

**Steps.**

1. **Answer the five questions in writing, alone, in the vault:** What was the estimate vs actual hours? What went wrong? What went right that should be repeated? What will I change in the next engagement? What did the client value most (in their words)? Fifteen minutes, no more — the value is in the regularity, not the depth.
2. **Compare estimate to actuals by work-package type** (from P27's sheet): the ratio is your personal estimation dataset. A consistent 1.5× overrun on "integration" packages is not bad luck — it is a pricing input for the next quote of that type.
3. **Extract the reusable asset:** the script that worked, the checklist gap revealed, the template improvement. Every post-mortem should change at least one template in the vault — the sales scripts, the proposal, the onboarding checklist, or the runbook skeleton. A post-mortem that changes nothing was a mood, not a review.
4. **Write the case study while the details are warm** (P10's structure): the client's problem in their words, the decisions, the measured outcome, their quote if granted. The case study written 3 days after delivery is specific; the one written 3 months later is generic.
5. **Request the testimonial in the same window:** satisfaction is highest at handover. Offer to draft it for their approval (two sentences, their voice), which converts the ask from homework into an edit task.
6. **Update the evidence chain:** portfolio entry live, evidence log row added, LinkedIn updated if the work warrants it, and the sales scripts' proof lines refreshed with the newest number.
7. **Close the engagement financially:** final invoice reconciled against the scope doc (P28's living record), payment confirmed, and the client moved to the nurture list (90-day re-touch cadence, P20 step 4) — past clients are the cheapest future revenue in the system.

**Quality bar:** five answers written, at least one template changed, case study live within 7 days, engagement financially closed and archived.

**Failure modes.** (a) *The skipped post-mortem* — the engagement ends and the next starts with identical mistakes. Counter: the 15-minute floor makes it cheaper to do than to skip. (b) *Post-mortems as self-criticism* — the point is the template change, not the mood. Counter: step 3's output requirement. (c) *The case study deferred* — "later" becomes never, and the proof asset is lost. Counter: the 7-day deadline.

---

## Domain E — Money and compliance (P33–P44)

### P33 — Invoice and chase payment

**Used in:** 01 (Week 9), 02 (section 16.3), 03 (section 19), 04 (section 20)
**Trigger:** milestone acceptance, delivery acceptance, or the retainer billing date.
**Time:** 15 minutes per invoice; 10 minutes per chase.

**Steps.**

1. **Invoice on the trigger event, same day:** acceptance received → invoice sent. The gap between acceptance and invoice is where late payments are born — the client's payment cycle starts when your invoice arrives, and every day of delay is a day added to the end.
2. **Use the standard invoice fields:** your name/trading name, KRA PIN, the client's details, invoice number (sequential, from the vault), date, the milestone described in the contract's language, amount, currency, payment method (M-Pesa till/paybill for Kenyan clients; the rail details from P08 for foreign), and the due date (Kenyan standard: 7–14 days; foreign: per contract, typically 14–30).
3. **Make paying easy:** the M-Pesa number in the message body, copy-pasteable; a payment link where the rail supports one. Every friction point in paying is a delay multiplier.
4. **Diary the due date with a +1 reminder:** the chase sequence is polite, scheduled, and boring: due date +1 — a friendly reminder assuming an oversight; +7 — a firmer note restating the agreement; +14 — work pauses on new requests for this client until the account is current (stated calmly, in writing, as standard policy). The pause is the enforcement mechanism that makes the earlier steps rarely necessary.
5. **Never chase emotionally:** the tone of every chase is administrative — "invoice #12 fell due yesterday; here it is again" — not wounded. Clients pay invoices that are easy to pay and awkward to ignore; they delay invoices that arrive wrapped in emotion.
6. **Track aging in the vault:** current / 1–7 / 8–14 / 15+ days. The 15+ bucket gets the pause policy; the 30+ bucket gets a written payment plan or the small-claims conversation. Aging visibility is what prevents the slow bleed that kills freelance cash flow.
7. **Reconcile on receipt:** payment lands → the invoice row closes → the tax set-aside (P35) triggers → the client's payment behaviour updates (a client who pays in 40 days consistently gets quoted with that knowledge). The loop closes in the same session.

**Quality bar:** zero invoices sent late relative to their trigger; aging tracked; chase sequence executed on schedule; every receipt reconciled same day.

**Failure modes.** (a) *The awkward invoice* — delayed because asking for money feels uncomfortable; the discomfort compounds with delay. Counter: same-day rule removes the decision. (b) *Chasing without a policy* — ad-hoc nagging that damages relationships without recovering cash. Counter: the scheduled, escalating, written sequence. (c) *Working for non-payers* — new deliverables to a 30-day-overdue client. Counter: the pause policy, stated as standard.

### P34 — Reconcile the money monthly (M-Pesa, bank, rails)

**Used in:** 04 (section 20 monthly close), 09 (section 13.1), every month-end
**Trigger:** first Monday of the month (Phase 1–4, 60 minutes); the 90-minute version from year three.
**Time:** 60–90 minutes.

**Steps.**

1. **Export everything before you start:** M-Pesa statement (full month), bank statement, Wise/Payoneer CSV exports (P40's evidence pack), invoicing tool report. The close is reconciliation, and reconciliation needs the raw records, not memory.
2. **Match invoices to receipts:** every invoice row gets its payment (or its aging status); every bank credit gets its invoice. Unmatched items on either side are the month's exceptions — an unmatched credit is often an un-invoiced receipt (a client paid without your invoice — chase the paperwork, and invoice properly going forward).
3. **Categorise the month's flows into the five buckets:** income (by client and channel), business costs (tools, transport, subcontractors), tax set-aside movements (P35), personal draw, and savings/investment transfers (P71). The buckets are the phase files' budget categories; the close is where actuals meet them.
4. **Compute the four numbers** (file 04 section 25): income total, effective hourly rate (income ÷ hours worked, from the hours audit P50), savings rate, and runway (buffer ÷ current monthly cost). These four numbers are the dashboard the whole plan runs on; the close is where they get their monthly value.
5. **Check the fee leakage:** sum the month's conversion and transfer fees from the rails (P08's table) — fees should sit in the 1–2% of inflows range; a month at 5% means a wrong rail was used somewhere and the fee table needs re-verification.
6. **Flag anomalies for investigation, not for panic:** a client paying 20 days late twice running, a tool subscription that doubled, a category 40% over budget. Each anomaly gets one line in the decision log with a next action or an accepted reason.
7. **Write the one-page month close** (file 09 section 28.1's format): the four numbers, three anomalies, one decision. The close that produces no decision was a data-entry exercise; the close is a decision meeting with yourself.

**Quality bar:** every invoice matched, four numbers computed, fee leakage checked, one-page close written with at least one decision.

**Failure modes.** (a) *The skipped close* — three months of drift discovered at tax time. Counter: the 60-minute budget makes it cheaper than the drift. (b) *Reconciling from memory* — the M-Pesa statement is the truth; memory is a rough draft. Counter: exports first, always. (c) *No decisions* — numbers recorded, nothing changed. Counter: step 7's decision requirement.

### P35 — Run the tax set-aside rule

**Used in:** 01 (section 11), 03 (Week 36), 04 (section 16 tax calendar)
**Trigger:** every payment received.
**Time:** 2 minutes per payment; the rule is mechanical.

**Steps.**

1. **Fix the set-aside fraction deliberately:** as a sole trader, roughly 25–30% of every payment is a safe starting set-aside (PAYE-equivalent bands on annualised income plus a margin); once incorporated, the fraction covers corporation tax and your personal PAYE on salary. The exact number is confirmed with the quarterly accountant hour (P05 step 6); the habit matters more than the precision.
2. **Make the transfer automatic and immediate:** payment received → the fraction moves to the tax sub-account before anything else. The transfer happens at receipt, not at month-end — money that sits in the main account gets spent; the rule exists because willpower is not a system.
3. **Never pay bills from the tax account:** the sub-account has exactly one outgoing — the tax payment. The account's balance at any moment is your true tax liability estimate, which turns filing season from a crisis into an arithmetic exercise.
4. **Adjust the fraction at the annual return:** the return tells you the real effective rate; if the set-aside was over, the surplus rolls into investments (P71) — never into spending. If under, the fraction rises immediately.
5. **Handle FX receipts correctly:** set aside on the KES-equivalent value at receipt (the conversion-day rate), so a weakening shilling between receipt and filing does not silently shrink the tax fund.
6. **Keep the set-aside visible in the close (P34):** the tax bucket's monthly movement is one of the five flows; a month where the set-aside didn't happen is a red-flagged anomaly, not a rounding note.
7. **For incorporated phases, run payroll withholdings through the same discipline:** PAYE, SHIF, NSSF, and Housing Levy withheld from staff move to the tax account on payday and remit by the 9th (P43). The same separation logic — withheld money is never operating money — applies at every scale.

**Quality bar:** 100% of receipts trigger the transfer within 24 hours; the tax account has no non-tax outflows; the fraction is reviewed at each annual return.

**Failure modes.** (a) *Set-aside at month-end* — the money is gone by then. Counter: at-receipt transfer. (b) *Borrowing from the tax account* — "just until Friday" becomes the filing-season crisis. Counter: one outgoing rule; if borrowing is ever unavoidable it is logged, repaid first, and counts as the anomaly it is. (c) *Set-aside on net instead of gross* — the fraction applies to the full receipt, fees included in the base; under-setting aside is how filing season creates debt.

### P36 — File monthly obligations (when applicable)

**Used in:** 03 (Week 36), 04 (section 16), 08 (VAT), 16-sop E-domain
**Trigger:** the tax calendar's monthly entries (by the 9th where applicable).
**Time:** 30 minutes per month once set up.

**Steps.**

1. **Know which obligations actually apply to you this month:** as a sole trader below the thresholds, monthly filing may be minimal (some months it is only the record-keeping); once incorporated or VAT-registered, the monthly cycle is real: PAYE (if payroll), VAT returns, withholding taxes on applicable payments, and the levies through payroll (P43). The calendar (P05 step 3) lists what applies; this procedure runs it.
2. **Prepare the data the day before:** the close (P34) already reconciled the money; the filing pulls from the same reconciled numbers. Filing from unreconciled data is how amendments and penalties happen.
3. **File on iTax early in the window** — the 9th is the deadline, the 5th is the habit. Portal congestion, password resets, and system maintenance are all real; filing early converts them from emergencies into non-events.
4. **Pay the same session:** a filed return unpaid still accrues penalties on the unpaid amount. File → pay → download the receipt → into the vault's `finance/tax/` folder. The receipt is the audit artefact; the payment confirmation alone is not.
5. **Reconcile the payment against the tax sub-account:** the outflow from P35's account should match the obligation; a mismatch means the set-aside fraction needs adjustment (P35 step 4) or a payment was missed.
6. **Diary the next month's entry before closing the session:** the calendar entry with the reminder is created while the current one is fresh; the tax calendar must never depend on remembering.
7. **Log every filing in the decision log's compliance section:** date, obligation, amount, receipt reference. Two years of this log is the difference between a one-hour audit response and a two-week panic.

**Quality bar:** every applicable monthly obligation filed and paid by the 5th; receipts archived same session; next entry diarised.

**Failure modes.** (a) *Filing on the 9th at 11pm* — the deadline habit eventually fails on a portal outage. Counter: the 5th rule. (b) *Filed but unpaid* — the half-done obligation that still costs penalties. Counter: file→pay→receipt is one atomic session. (c) *Receipts lost* — the audit without artefacts. Counter: the `finance/tax/` folder, backed up by P04.

### P37 — File the annual KRA return

**Used in:** 01 (section 11), every June
**Trigger:** annually, by 30 June (started in May, never June's last week).
**Time:** 2–4 hours first time; 1 hour after.

**Steps.**

1. **Start in May:** the return needs the year's reconciled records — twelve monthly closes (P34), the invoice list, the expense receipts, the rail exports (P40). Starting in May converts the filing from an archaeology project into a summary task.
2. **Assemble the return inputs:** total gross income by source (Kenyan and foreign — residents declare worldwide income), deductible expenses (business costs with receipts; the accountant hour validates the claimable set), the tax paid already (withheld or instalment), and the tax sub-account's final balance as the cross-check.
3. **Decide the regime line with the accountant's answer in hand** (P05 step 2): TOT-excluded professional fees vs individual income tax changes the form. The written answer from the quarterly hour is the reference; if the income mix changed materially during the year, re-ask.
4. **File on iTax with the cross-check:** the declared income should reconcile to the bank/rail deposits within the tolerance of personal vs business mixing — if the return says KSh 1.4M and the accounts received KSh 2.1M, the gap needs a documented explanation (personal transfers, refunds, timing) before submission, not after an enquiry.
5. **Pay any balance from the tax sub-account** — this is the account's annual purpose; its balance should cover the liability by construction. A shortfall means the set-aside fraction was wrong: fix the fraction the same week.
6. **Download and archive the acknowledgment and receipts** into `finance/tax/` with the year's folder. The archive is what makes next year's start-in-May possible.
7. **Run the annual tax retrospective in the same session:** effective rate paid, set-aside accuracy (target: within 10% of liability), penalties avoided, and the one change for next year. The retrospective is what makes the system improve instead of merely repeat.

**Quality bar:** filed and paid before June's third week; income cross-checked against deposits; archive complete; set-aside fraction adjusted if variance >10%.

**Failure modes.** (a) *The June 29 filing* — errors made in haste live for years. Counter: the May start. (b) *Unexplained income gaps* — the return-to-deposits mismatch that invites enquiry. Counter: the cross-check with documented explanations. (c) *The fraction never corrected* — every year repeats the same over/under. Counter: step 7's retrospective.

### P38 — Operate the USD rail by the fee table

**Used in:** 03 (section 19 FX timing), 04 (section 12), 17 (Gap 4)
**Trigger:** every foreign payment; quarterly fee-table re-verification.
**Time:** 5 minutes per payment; 30 minutes quarterly.

**Steps.**

1. **Keep the fee table current** (P08 step 7): one row per rail with verified fees and the verification date. As of the 2026 research: Wise receives USD ACH free and converts at mid-market plus ~0.35–2% all-in; Payoneer charges ~1% to receive non-local currency, 2–2.5% conversion, $1.50 withdrawal, and a $29.95 annual inactivity fee when under $6,000/year arrives; Deel's contractor plan is employer-paid with $0 withdrawal to Wise or local bank; SWIFT wires cost KES 2,500–4,500 to receive plus 1–2% spread; PayPal runs ~7–8% all-in.
2. **Route each payment by the decision rules, not by habit:** direct client payments → Wise; marketplace payouts (Upwork etc.) → the platform's rail (Payoneer where Wise isn't supported); contractor-management clients → Deel; single transfers >$2,000 where the client insists → SWIFT; PayPal only when nothing else is possible, and factor its ~7–8% into the quoted rate.
3. **Compute the net before quoting:** when a new foreign client asks your rate, the fee stack is part of the cost of delivery — a client who will only pay via PayPal at 7–8% is effectively a 6–7% rate cut, and the quote says so (either the rate reflects it, or the client picks a cheaper rail). The quote's net, not the gross, is the number P45's rate logic works with.
4. **Convert on the schedule or trigger, never emotionally** (P08 step 4): monthly conversion, or when the KES/USD rate crosses your written trigger. Holding USD through a weak-shilling month is the feature that makes the multi-currency balance worth having; panic-converting at the worst rate is the failure it prevents.
5. **Keep the CRS reality in the operating picture:** Wise and Payoneer balances above thresholds are reportable to KRA under the Common Reporting Standard — the rails are not an invisibility cloak, and the plan has never assumed otherwise (P05, P37 declare the income regardless of rail).
6. **Watch the inactivity and account-review traps:** Payoneer's $29.95 annual fee triggers when 12 months pass without $6,000 received — relevant in a slow quarter; and platform account reviews can freeze balances without warning, which is why the conversion schedule (step 4) doubles as a balance-minimising discipline: the rails hold transit money, not savings.
7. **Re-verify quarterly and at any rail news:** fees change; the table's dates are the audit. The 30-minute quarterly check compares the table against the providers' current pricing pages and the month's actual fee leakage from P34 step 5.

**Quality bar:** every foreign payment routed by the decision rules; quotes computed net of fees; conversion by schedule/trigger only; table re-verified quarterly with dates.

**Failure modes.** (a) *The PayPal default* — the familiar rail silently costing 5–6 points against Wise. Counter: the decision rules. (b) *Savings parked in rail balances* — a frozen-account review then strands working capital. Counter: rails are transit, not storage; savings live in P71's allocation. (c) *Stale fee table* — quoting against last year's fees. Counter: the verification dates on every row.

### P39 — Verify payment-detail changes (the BEC protocol)

**Used in:** all phases with foreign or invoice-based clients; 17 (Gap 5)
**Trigger:** ANY message requesting a change to payment details, bank accounts, or invoice routing — yours or a vendor's.
**Time:** 5 minutes per verification.

**Steps.**

1. **Treat every payment-change request as an attack until verified.** Business email compromise — an attacker impersonating a client or vendor to redirect a payment — is one of the most damaging and common attacks on freelancers precisely because freelancers manage invoices and payment details alone, over email and WhatsApp, where impersonation is cheap.
2. **Never verify through the channel that made the request:** the rule is a second, already-established channel — call the phone number you already have (not one from the suspicious message), or message the thread you have used with this client for months. Contact details inside the suspicious message are the attacker's; they verify nothing.
3. **Apply the protocol to both directions:** incoming (a "client" rerouting their payment to you — actually an attempt to make you pay a fraudster or misroute funds) and outgoing (an "accountant" or "supplier" of yours rerouting your payments). The symmetric rule removes the ambiguity that social engineers exploit.
4. **Watch the pressure markers:** urgency ("pay today or the project stalls"), secrecy ("don't mention this to anyone yet"), and a plausible reason for the change (new bank, "auditor says"). Any two of the three together is a near-certain attack even when the request appears to come from the real inbox — mailbox takeover makes the sender line worthless.
5. **Freeze and confirm on any doubt:** if the second-channel confirmation cannot be reached, the payment waits. A delayed legitimate payment costs an apology; a wire sent to a fraudster is usually unrecoverable. The asymmetry decides the default.
6. **Harden the surrounding surface:** the email account (P02 step 5's forwarding-rule and device check), transaction alerts on bank and rails, and app-based 2FA rather than push approval (prompt-bombing resistance) — the protocol works best as one layer of a stack, not as a lone rule.
7. **Brief clients once, politely:** "Standard policy: any payment-detail change gets confirmed by phone before I act — protects both of us." Said at onboarding (P25), it makes the verification call routine instead of insulting, and it tells legitimate clients you take their money seriously.

**Quality bar:** zero payment changes acted on without second-channel verification; the policy stated at onboarding; markers recognised and logged.

**Failure modes.** (a) *The plausible exception* — "but it's really their email" — takeover makes sender identity meaningless; the channel rule has no exceptions. (b) *Verifying via the reply* — replying to the same thread verifies nothing. Counter: step 2's second-channel definition. (c) *Shame-driven silence after a near-miss* — the attempted fraud not logged or reported. Counter: log it; the pattern data protects the next invoice.

### P40 — Maintain the KRA evidence pack

**Used in:** 03 (Week 36), 04 (section 16), 05 (section 13.3), 37
**Trigger:** monthly, inside the close (P34); audited annually before the return.
**Time:** 15 minutes monthly.

**Steps.**

1. **Define the pack:** the folder structure in the vault's `finance/` — `invoices/` (issued, numbered), `receipts/` (expenses, photographed same day), `rail-exports/` (Wise/Payoneer CSVs, monthly), `bank/` and `mpesa/` (statements), `tax/` (filings and payment receipts), `contracts/`. The structure is the audit answer; a folder per year per category.
2. **Capture expense receipts the day they happen:** the fare, the software subscription, the client lunch — photographed or PDF'd into the month's folder the same day. Receipt archaeology in May (P37 step 1) is the tax system's most common self-inflicted wound; same-day capture eliminates it.
3. **Export rail CSVs monthly** and file them by month: the exports are the foreign-income evidence, and they double as the fee-leakage input for P34 step 5. Wise Business and Deel generate particularly clean histories; Wise Personal exports too — save them regardless.
4. **Number and log invoices in one register:** sequential numbers, date, client, amount, status. The register is the income side's spine; the exports and statements corroborate it. Gaps in invoice numbering are the classic audit question — never reuse or skip numbers, even for cancelled invoices (mark them cancelled, keep the number).
5. **Keep business and personal visibly separate:** the business account's statements should tell the business's story without cross-explanation. Where mixing happened (a personal expense on the business card), annotate it in the register the month it happens — annotation is defensible; silence is not.
6. **Run the 15-minute monthly pack check inside the close:** this month's folder has all statements, all receipts, the invoice register updated, the rail exports filed. A gap found in month N costs minutes; found in May it costs the weekend.
7. **Retain for the full period:** Kenyan tax record-keeping expectations run to years, not months — keep everything for at least five years (the vault backup in P04 covers the digital copies; the physical receipts live in the box file by year).

**Quality bar:** monthly folder complete at each close; invoice register unbroken; five-year retention in place; zero same-day receipt gaps.

**Failure modes.** (a) *The May archaeology* — reconstructing a year from bank statements. Counter: the monthly 15-minute check. (b) *Invoice number gaps* — the register that restarts or skips. Counter: sequential forever, cancellations marked. (c) *Mixed accounts with no annotation* — every personal swipe on the business card is an audit conversation. Counter: annotate in-month.

### P41 — Incorporate the company (the sequence)

**Used in:** 08 (section 14.3 incorporation sequence)
**Trigger:** the structure decision rules in file 08 section 14.2 are met (revenue level, client mix, liability exposure).
**Time:** 2–4 weeks elapsed; ~6 hours of your time.

**Steps.**

1. **Confirm the decision with numbers, not vibes:** file 08 section 14.1's three options (sole trader, limited company, partnership) are compared on tax at your projected revenue, liability exposure, and client requirements (some foreign and corporate buyers prefer contracting with a limited company). The decision rules in section 14.2 name the thresholds; the accountant's hour validates the tax arithmetic before any filing.
2. **Reserve and register the name** on the eCitizen/BRS portal: search first (conflicts waste weeks), then reserve. The name should survive a decade — "Payments Reliability Ltd" ages better than a pun.
3. **Prepare the incorporation pack:** the Memorandum (objects clause covering software services and products — write it broad enough to cover the decade's pivots), the Articles, director details, KRA PINs, the registered office address, and the nominal share structure (ordinary shares; keep the cap table trivially simple — one shareholder, or the split you actually mean).
4. **File and pay through the portal, then collect the certificate:** the certificate of incorporation and the company KRA PIN are the keys everything else needs. Timeframes vary; the portal's current guidance is the source — do not plan a client contract around a promised date until the certificate exists.
5. **Open the company's financial identity in order:** company KRA PIN on iTax → company bank account (shop the USD-receive fees against P08's table) → the new rails under the company name where needed → the accounting system (even a disciplined spreadsheet register; the monthly close P34 continues, now with company books).
6. **Move the obligations deliberately:** notify clients of the new contracting entity with new contract templates or amendment letters; move the invoice register to company numbering; transfer or re-issue the rails. The transition month is planned (file 08 schedules it in Week 93) so that no invoice falls between entities.
7. **Close the sole-trader era cleanly:** final personal return covering the transition, the old register archived, and the accountant confirming the cutover has no dangling obligations. The two-entity month is the highest-confusion-risk month of the plan; the sequence exists to compress it.

**Quality bar:** certificate + company PIN in hand, bank and rails operational under the company, client contracts re-papered, sole-trader era closed with the accountant's sign-off.

**Failure modes.** (a) *Incorporating for status* — the company costs money and obligations before revenue justifies it. Counter: Section 14.2's decision rules are the trigger, not ambition. (b) *The narrow objects clause* — the company that cannot legally do next year's business. Counter: step 3's breadth. (c) *The dangling month* — invoices split across entities with neither return capturing them cleanly. Counter: step 6's planned transition and step 7's sign-off.

### P42 — Register for VAT and file VAT returns

**Used in:** 08 (section 15 — "the cliff you must see coming")
**Trigger:** approaching the VAT registration threshold (monitor monthly from ~85% of it); or a client contract that requires a VAT invoice.
**Time:** registration 2 hours; returns 30 minutes monthly.

**Steps.**

1. **Monitor the threshold actively, not passively:** the monthly close (P34) tracks rolling 12-month turnover against the current threshold. File 08's point is that the cliff is discoverable in advance — the register-now decision belongs at ~85% of the threshold, giving a month of margin, not at 101% giving penalties.
2. **Confirm the current threshold and rules before acting:** thresholds and rates change; the KRA portal and the quarterly accountant hour are the sources — never a blog (including this one). The procedure is the discipline; the numbers come from the portal on the day.
3. **Register on iTax when triggered:** the VAT obligation, the certificate, and the invoicing change (VAT number on every invoice from the effective date) all land together. The invoice template gets the VAT line the same day — backdated VAT invoicing is a compliance mess with no upside.
4. **Price the VAT impact into client conversations:** VAT-registered means +VAT on invoices to VAT-registered clients (recoverable by them) but a real cost increase for non-registered Kenyan SMEs — the price menu (file 02 section 16.2) needs the VAT-era version, and foreign clients need the export-of-services treatment confirmed with the accountant (zero-rating rules for exported services are a facts-and-circumstances question — get the written answer).
5. **File the monthly VAT return by the calendar** (P36's early-window discipline applies double — VAT penalties are computed on the declaration): output VAT (what you charged) minus input VAT (what you paid on business purchases, receipts in the evidence pack P40) = the payment. The evidence pack is what makes input claims defensible.
6. **Reconcile VAT against the close monthly:** the VAT account (a sub-ledger of the tax sub-account discipline, P35) accumulates output minus input continuously — the return should confirm a number you already knew, never discover one.
7. **Watch the flat-screen and special-case traps:** certain sectors and items carry special VAT treatments; if your productised offer touches any regulated domain (payments software generally does not, but confirm), the accountant hour covers it before the first invoice under the regime.

**Quality bar:** registration at ~85% of threshold, never after; VAT line on invoices from day one; monthly returns filed and paid by the calendar; VAT ledger reconciled to the close.

**Failure modes.** (a) *The surprise registration* — crossing the threshold unknowingly and owing back-VAT. Counter: the rolling monitor in the close. (b) *Charging VAT to non-registered clients without repricing* — the SME client sees a 16% increase and reads it as a rate hike. Counter: step 4's conversation, held before the first VAT invoice. (c) *Input claims without receipts* — the evidence pack is the difference between a claim and a guess.

### P43 — Run payroll for the first employee

**Used in:** 08 (section 16 first hire), 09 (section 12 second person)
**Trigger:** the first employment contract signed.
**Time:** 3 hours setup; 45 minutes monthly per employee.

**Steps.**

1. **Register as an employer before the first payslip:** NSSF (contributing employer, employees as members), SHA (the SHIF platform), and the iTax payroll obligation. Registration takes days — start it the week the offer is accepted, not the week the salary is due.
2. **Know the 2026 statutory stack cold** (verified rates, re-check against official notices each February): NSSF Year 4 (from February 2026) — 6% employee + 6% employer on pensionable pay up to KES 108,000 (Tier I on the first KES 9,000 = KES 540 each; Tier II on KES 9,001–108,000 up to KES 5,940 each; maximum KES 6,480 each); SHIF — 2.75% of gross, minimum KES 300, no cap, employee-deducted, no employer match; Affordable Housing Levy — 1.5% employee + 1.5% employer, no cap; NITA levy — KES 50/month, employer only; PAYE on taxable pay (gross minus NSSF, SHIF, and AHL — all three deductible before PAYE since December 2024) with KES 2,400 personal relief.
3. **Run the test payslip before the first real one** (the Deefrent worked example is the pattern): gross KES 100,000 → NSSF 6,000 (540 + 5,460) → SHIF 2,750 → AHL 1,500 → taxable 89,750 → PAYE before relief 21,708.35 → less relief 2,400 → PAYE 19,308.35 → net 70,441.65. Employer adds NSSF 6,000 + AHL 1,500 + NITA 50 on top. If your calculation disagrees with this arithmetic, find out why before the pay run — small differences are rounding, large ones are an old rate or a wrong order.
4. **Budget the true cost of employment in the offer:** the employer's additions (NSSF match, AHL match, NITA) add roughly 7.5% on top of gross at these rates — the offer conversation quotes total cost, not gross salary, so the business's unit economics (file 09 section 24) stay honest.
5. **Run the monthly cycle by the calendar:** payroll computed by the 5th → payslips issued → the withheld amounts (PAYE, SHIF, NSSF employee, AHL employee) move to the tax sub-account on payday → all remittances paid by the 9th (NSSF, SHIF, PAYE, AHL by the 9th working day) → receipts archived in the evidence pack. The 9th-of-next-month deadline family is uniform across the obligations; the payroll session schedules all of them at once.
6. **Mind the penalty asymmetries:** SHIF late payment adds 2% of the outstanding per month and — worse — unpaid contributions can block your employee's access to SHIF services; Housing Levy late payment runs 3% per month; KRA penalties apply to late PAYE. The deadlines are not bureaucratic decoration; the SHIF one directly harms the employee.
7. **Keep the payroll register:** per employee per month — gross, each deduction, employer contributions, net, remittance references. The register is the audit answer and the input to the annual P9/return cycle (P9 forms to employees by end of February for their 30 June filings).

**Quality bar:** employer registrations before first payslip; test payslip reconciled to the published arithmetic; all remittances by the 9th every month; register complete.

**Failure modes.** (a) *Old NSSF limits* — payslips still on Year 3 caps (KES 8,000/72,000) underpay and misallocate tiers. Counter: the February re-check ritual. (b) *PAYE on gross* — the most common payroll error; the deduction order (NSSF/SHIF/AHL first) changes the numbers materially. Counter: the test payslip. (c) *Late SHIF* — the employee turned away at the clinic is a trust event no apology fully repairs. Counter: the 5th-of-month payroll session.

### P44 — Register with the ODPC and maintain data-protection compliance

**Used in:** 08 (section 15 legal hygiene adjacency), 10 (section 15 legal and IP hygiene), 17 (Gap 3)
**Trigger:** processing personal data of data subjects in Kenya beyond the exemption; any client contract with data-processing terms.
**Time:** 2 hours registration; 1 hour annual review.

**Steps.**

1. **Determine whether the exemption applies, in writing:** under the Data Protection (Registration of Data Controllers and Data Processors) Regulations, a controller/processor with annual turnover or revenue below KES 5 million AND fewer than 10 employees is exempt from mandatory registration — but registration is mandatory regardless of size for listed purposes including provision of financial services. A payments-focused consultancy sits close to that line: the quarterly accountant hour (P05 step 6) answers whether your processing activities are caught, and the answer is filed in the decision log with its date.
2. **Register when required via the ODPC portal:** the prescribed form, the organisational details, a description of processing purposes (e.g. payroll, invoicing, KYC handling), categories of personal data and data subjects, recipients, and turnover. The certificate issues within 14 days of satisfaction and is valid 24 months — diary the renewal at month 22, not month 24.
3. **Classify your role per engagement honestly:** data controller (you determine purpose and means — e.g. your own client records) vs data processor (you process on a controller's instruction under contract — most client project work). The role determines whose compliance duties attach, and client contracts will ask you to warrant the right one.
4. **Operate the minimum viable compliance set regardless of registration:** collect only what the purpose needs; state the purpose when collecting; secure the data (P03/P04's controls are the technical layer); delete when the purpose ends; and honour access/deletion requests from data subjects (the ODPC's complaint mechanism makes ignoring them expensive).
5. **Write the one-page data-handling policy** once, apply it always: what client data you accept, where it lives (encrypted, per P04), who accesses it (you; subcontractors only under written confidentiality), how long it is kept, and how it is destroyed. The policy is requested in more client security reviews from Phase 3 onward — having it written converts a sales obstacle into a checkbox.
6. **Flow the duties into contracts:** DPAs where the client is a controller and you process for them (file 06 section 15.1's clause list includes it); confidentiality clauses with subcontractors (P59's brief template carries it); and the breach-notification line — who tells whom, in what timeframe, if data is exposed.
7. **Review annually and at every new service line:** the registration scope, the exemption status (turnover crosses KES 5M — re-check), the policy's accuracy, and the subcontractor list. The annual review rides the P66 quarterly gate review that follows the anniversary.

**Quality bar:** exemption-or-register decision documented with date; certificate current (24-month renewal diarised); one-page policy written; DPAs in place where roles require.

**Failure modes.** (a) *The exemption assumed forever* — turnover crosses KES 5M and the registration duty activates silently. Counter: the annual re-check against the threshold. (b) *Controller/processor confusion in contracts* — warranting the wrong role is a breach written by yourself. Counter: the per-engagement classification. (c) *Client data in personal tools* — the personal cloud drive with client spreadsheets, outside every control in this domain. Counter: the policy's "where data lives" line is absolute.

---

## Domain F — Pricing and positioning (P45–P50)

### P45 — Set and raise rates (the repricing arithmetic)

**Used in:** 01 (Week 12), 02 (Week 22), 03 (Week 35), 05 (section 14, section 25–26)
**Trigger:** the phase schedule's rate-review weeks; a consistent estimate-to-actual overrun; or a full pipeline.
**Time:** 2 hours including the audit.

**Steps.**

1. **Compute the effective hourly rate before changing anything:** last month's income ÷ hours actually worked (from P50's audit). This number — not your quoted rate — is the truth. A KSh 3,000/hour quote with 40% unpaid scope, sales time, and admin is really KSh 1,800; the repricing starts from the real number.
2. **Identify the three leaks** (file 05 section 14.2): unbilled scope (the CR discipline P28 fixes it), rework (the QA discipline P30 fixes it), and underpriced engagement types (the estimate-to-actual dataset from P32 fixes it). A rate rise applied on top of unfixed leaks is a tax on the same clients for the same waste.
3. **Set the new rate from evidence:** the phase file's target band (file 05 prices a US$40/hour day), the market data in the plan's source briefs, and your pipeline strength. A full pipeline is permission; an empty one is a instruction to fix delivery first.
4. **Raise for new clients immediately, existing clients on renewal:** the new rate applies to the next new proposal the day it is decided; existing clients move at the next engagement or renewal with 30 days' notice — "From [date], my rate for new work is X; your current engagement is unaffected." Loyalty pricing is a choice you make explicitly, not a drift you fall into.
5. **Announce in value language, never in cost language:** "As my scheduling and payments work now saves clients an average of [measured number], my rate from [date] is X" — the increase is framed by the outcome it delivers, per file 05 section 26's objection answers. An increase justified by your rent reads as a demand; one justified by measured client outcomes reads as information.
6. **Hold the line through the first pushback** (P22's classification): the first "too expensive" after a rise is a test of the new normal. Scope-shrink, don't discount — the discount after a rise un-does the rise and teaches the client the number was never real.
7. **Verify the rise worked with the five signals** (file 05 section 25): win rate holding, revenue per engagement up, effective hourly up, client quality up or equal, and no churn among the clients you wanted to keep. Two signals failing means the rise outran the value story — pause, add proof, retry next quarter.

**Quality bar:** effective hourly computed before and after; leaks fixed before raising; existing clients notified with notice; the five signals checked at 60 days.

**Failure modes.** (a) *Raising on a weak pipeline* — the rise that empties the calendar. Counter: step 3's pipeline-permission rule. (b) *The silent rise* — new rate applied to old clients without notice; the invoice surprise reads as betrayal. Counter: the 30-day notice is the respect that keeps accounts. (c) *Never raising* — the rate set in Phase 1 still operating in Phase 5 while skills multiplied. Counter: the schedule's rate-review weeks are calendar commitments.

### P46 — Productise the offer (from hours to fixed-scope)

**Used in:** 03 (Week 30), 05 (section 15)
**Trigger:** the phase schedule's productisation weeks; a repeated engagement pattern observed twice.
**Time:** 4 hours to design; the pattern's evidence accumulates passively.

**Steps.**

1. **Mine the delivery history for the repeat:** the same problem, solved the same way, for two different clients — that repetition is the product. File 05's example: payments reliability audits, because two clients independently needed the same reconciliation-health check. The vault's post-mortems (P32) are the mine.
2. **Define the product as a fixed scope with a fixed price and a fixed duration:** "The Payments Reliability Audit: 40 checks across your M-Pesa integration, 5 days, KSh X / US$ Y, report and remediation list included." The three fixes (scope, price, duration) are what convert selling from bespoke negotiation into selection.
3. **Write the 40 checks** (file 05 section 15.2's asset): the product's value lives in the checklist — specific, technical, and visibly expert. The checklist is also your delivery quality bar (P30) and your sales artefact (a prospect reading the checklist buys the depth before the call).
4. **Name it for the outcome:** "Payments Reliability Audit", not "Consulting package 3". The name is the product's shelf presence in referrals and proposals — a buyer should be able to repeat the name to a colleague after one hearing.
5. **Keep one bespoke door open:** productised offers cover ~70% of the work; the custom engagement remains available for the client who genuinely doesn't fit. The product is the default, not a cage — and the bespoke work's pricing (P45) benefits from the product's published anchor.
6. **Sell it through the same pipeline** (P15–P24) with one change: the discovery call shortens, because the product page does the explaining — the call confirms fit and starts at the quantified pain. The proposal (P19) becomes a two-paragraph order form.
7. **Iterate on evidence, not boredom:** track take-rate, delivery time, and margin per productised sale. A product that delivers in 3 days but prices 5 is margin found; one that takes 8 days at a 5-day price is a scope error to fix or a price to raise. Review at each phase gate.

**Quality bar:** fixed scope/price/duration written; the checks document exists; sold through the standard pipeline; margin tracked per sale.

**Failure modes.** (a) *Productising a one-off* — packaging an engagement that happened once and never repeats. Counter: step 1's two-client rule. (b) *The product that is secretly bespoke* — "fixed scope" that flexes for every buyer. Counter: the checks document is the scope; changes go through P28 like any engagement. (c) *Underpricing the product* — the fixed price that ignores the delivery data. Counter: step 7's margin tracking.

### P47 — Price the outcome, not the hours

**Used in:** 05 (section 16), 07 (section 18 product pricing)
**Trigger:** every productised offer price; every bespoke quote above the phase's comfort line.
**Time:** 1 hour per pricing decision.

**Steps.**

1. **Price against the quantified pain, always:** the discovery call (P18 step 4) produced the number — the KSh 30k/month of lost manager time, the KES 200k of reconciliation errors. The price anchors to a fraction of the annualised pain (file 05's logic: the audit that saves KSh 360k/year prices at a fraction of that, not at your hours × rate). The buyer's comparison is price-vs-pain; your job is to make the pain visible and the fraction obvious.
2. **Compute the floor from your economics:** the price must clear your effective hourly target on realistic delivery hours (P50's audit data) plus the contingency. Outcome pricing without a floor check produces glamorous numbers that lose money in delivery — the floor is the sanity test under the anchor.
3. **Use tiered options where the buyer's budget is unknown:** three options — the audit only / audit + remediation of the top 10 findings / audit + full remediation retainer. Tiers convert price conversations from yes/no to which-one, and the middle tier's existence makes the top tier feel safe.
4. **State the price once, plainly, and connect it to the outcome in one sentence:** "The audit is US$2,500; clients typically find KSh 500k+ of annual leakage in the 40 checks." No ranges, no "depends", no apology — the sentence does the anchoring work the discovery call prepared.
5. **Handle the "how many hours is that?" question without converting to hourly:** "Fixed price — the outcome is defined, and I carry the delivery risk; that's what the price buys." Hourly framing reintroduces the buyer's scrutiny of your efficiency, which is precisely what outcome pricing removes.
6. **Reprice on delivery data** (P46 step 7): if the product delivers at 60% of budgeted hours twice running, the price holds (margin earned) or the scope grows — but if it overruns twice, the price rises or the scope tightens; an outcome price that loses money repeatedly is a scope definition failure, not a pricing failure.
7. **Log every price decision with its anchor:** the pain number used, the tier structure, the outcome. The log is how the pricing skill compounds — after ten decisions you will see which anchors close and which stall, and the next price starts from evidence.

**Quality bar:** every price traceable to a quantified pain anchor and a floor check; tier structure where budget unknown; no hourly conversion under pressure.

**Failure modes.** (a) *Anchoring to hours anyway* — "that's 20 hours × rate" thinking in outcome clothes. Counter: the anchor is the pain, the floor is the check. (b) *The single-option quote* — one number, one chance. Counter: step 3's tiers. (c) *The glamorous money-loser* — outcome price below delivery cost. Counter: the floor check is mandatory before any quote leaves the building.

### P48 — Build the foreign-facing proof pack

**Used in:** 02 (Week 21), 03 (section 14)
**Trigger:** the phase that opens foreign channels; refreshed quarterly while foreign selling is active.
**Time:** 6 hours initial; 1 hour quarterly refresh.

**Steps.**

1. **Assemble the five artefacts** (file 03 section 14.1): the portfolio (three to five projects with live URLs, P09/P10 quality), the case studies (P10's format with numbers), the technical writing sample (P13's weekly artefacts — the best two), the video walkthrough (step 3 below), and the rate card in the buyer's terms (step 4).
2. **Write the profile paragraph for a European buyer, not a Kenyan one** (file 03 section 14.2): no "aspiring", no paragraphs of adjectives — one paragraph of specifics: what you build, the specialisation, the measurable outcomes, the timezone overlap you can offer. The paragraph is tested on a stranger: could they repeat what you do after one reading?
3. **Record the 90-second Loom** (file 03 section 14.3's script): who you are (10s), the problem you solve (20s), the proof — screen-share the live project, not slides (40s), the working terms (20s). One take, natural voice, decent light and audio. The video converts a name in an inbox into a person a buyer can hire; it outperforms any text improvement you could make instead.
4. **State the rate card in the buyer's terms:** per-project and per-day figures in USD/EUR, what's included, and the payment terms (deposit, milestones, rail — P38's Wise details). Buyers think in project budgets, not hourly conversions; the card speaks their units.
5. **Localise the trust signals:** GitHub with green contribution history, a professional email on your own domain, a Calendly-style booking link, and the timezone statement ("EAT, UTC+3 — I overlap European mornings"). Each removes one objection before it is raised.
6. **Run the stranger test quarterly:** give the pack to someone who doesn't know you (an online community, a friend abroad) and ask: what does this person do, would you hire them, what's missing? The answers are the refresh list. The pack decays as your work outgrows it; the test catches the gap.
7. **Keep one version of the truth:** the pack's components live in the vault, published copies link to canonical URLs, and every proposal (P19) and platform profile pulls from the same source. Divergent versions of your own story across Upwork, LinkedIn, and the PDF is the quiet credibility leak.

**Quality bar:** five artefacts current, stranger test passed quarterly, rate card in buyer units, one canonical source.

**Failure modes.** (a) *The Kenyan-market CV sent to Europe* — adjectives and aspirations where the buyer wants specifics and links. Counter: step 2's paragraph standard. (b) *The stale pack* — portfolio showing year-one work in year three. Counter: the quarterly stranger test. (c) *Story drift* — three platforms, three different positioning statements. Counter: step 7's single source.

### P49 — Position the niche and enforce it

**Used in:** 01 (Week 11), 02 (Week 20), 04 (Week 44), 05 (section 21)
**Trigger:** the specialisation-decision weeks; quarterly positioning review thereafter.
**Time:** 2 hours per decision; 1 hour per review.

**Steps.**

1. **Choose the niche from evidence, not enthusiasm:** the phase files' decision weeks weigh three inputs — where your delivered work clustered (the post-mortem dataset), where the money was (margin by engagement type), and where demand is heading (the plan's source briefs on payments, AI, and Kenya's digital economy). The niche is where all three overlap; enthusiasm alone picks the third without the first two.
2. **Write the positioning sentence and test it:** "I help [buyer type] with [specific problem] through [specific mechanism]." The test: a stranger hearing it once can name a business that needs it. "Software developer" fails; "I help Kenyan SMEs stop losing money to broken M-Pesa integrations" passes.
3. **Enforce the niche in the pipeline:** A-grade prospects are in-niche; out-of-niche enquiries get referred (politely, with a name) or priced at a deliberate premium. Every out-of-niche engagement accepted in Phases 2–5 dilutes the proof asset that makes in-niche sales easy — file 04's niche audit checklist is the enforcement instrument.
4. **Deepen the niche with assets:** the productised offer (P46), the checks document, the case studies in-niche, the technical writing in-niche. Positioning is not a sentence — it is the accumulation of in-niche evidence a buyer can verify. One domain, ten artefacts, beats five domains, two each.
5. **Review quarterly with the four questions** (file 22's annual review, quarterly here): Is the niche still where demand is? Is the margin still the best of my options? Am I becoming more referable in it (do referrals now arrive unprompted)? What adjacent niche is the natural next step when this saturates? The review can change the niche; drift cannot.
6. **Say no in writing when it matters:** the out-of-niche decline that names the niche ("I only take payments-integration work now; for general web, [name] is excellent") is itself a positioning artefact — it circulates, and it teaches the market what to bring you.
7. **Watch for the niche's saturation signal:** referral flow plateauing, win rates rising but deal sizes flat, competitors appearing at your price. The signal triggers step 5's adjacent-niche question deliberately, at a phase gate, with evidence — not in a slow month out of boredom.

**Quality bar:** positioning sentence passes the stranger test; pipeline enforces the niche; in-niche assets accumulate; quarterly review held.

**Failure modes.** (a) *The enthusiasm niche* — chosen for interest, unsupported by delivered proof or margin. Counter: step 1's three-input rule. (b) *The profitable distraction* — the out-of-niche client who pays well and quietly redefines your reputation. Counter: step 3's premium-or-refer rule. (c) *Niching in name only* — the sentence says payments; the portfolio says everything. Counter: step 4's asset rule.

### P50 — Run the hours audit

**Used in:** 05 (section 14), 04 (section 25), monthly close
**Trigger:** monthly, inside the close (P34); the full audit in file 05's Week 53.
**Time:** 30 minutes monthly.

**Steps.**

1. **Track hours in five columns as you work, not retrospectively:** client work (per engagement), selling (outreach, calls, proposals), learning, admin (invoicing, tax, vault), and life-overflow (the hours the plan consumed that weren't planned). The tracking is a timer or a daily note line — the audit's accuracy lives in capture at the moment, and reconstruction from memory inflates client hours and hides admin.
2. **Compute the effective hourly rate monthly:** income ÷ total hours on the plan. This is the number P45 reprices from. Track it beside the quoted rate; the gap between them is the plan's hidden tax.
3. **Find the three leaks** (file 05 section 14.2): unbilled scope (compare client-work hours against billed scope — the excess is the CR discipline's failure), rework (hours spent fixing your own shipped work), and admin creep (the vault, the tools, the bookkeeping — necessary, but budgeted at X hours; overruns are systemised or cut).
4. **Compare against the budget:** the phase files allocate weekly hours across selling/building/learning. The audit's column totals versus the allocation shows where the plan's design and the plan's reality diverge — a selling column starved for three straight weeks predicts the pipeline floor breach before it happens.
5. **Price the findings into the next quote:** the audit's real output is arithmetic for P45/P47 — if admin is 15% of hours, the effective hourly target must gross up for it; if rework is 10%, the QA investment (P30) pays for itself visibly.
6. **Fix one leak per month, measurably:** the CR discipline tightened, the rework cause patched in the checklist, the admin task automated or delegated. One per month is a system that compounds; five identified and unfixed is a journal of grievances.
7. **Watch the total-hours line against health:** sustained >50-hour weeks are a P69 signal, not a productivity badge — the audit is also the early-warning system for the burnout that file 15's Rule 7 exists to prevent.

**Quality bar:** five-column capture ≥90% of working days; effective hourly computed monthly; one leak fixed measurably per month.

**Failure modes.** (a) *Retroactive estimation* — "about 30 hours on client work" — the audit's numbers become fiction. Counter: capture at the moment. (b) *Auditing without fixing* — the monthly ritual that observes decline. Counter: step 6's one-fix rule. (c) *Hiding admin from yourself* — admin hours feel like work and get counted as client work. Counter: the five columns are mutually exclusive by definition.

---

## Domain G — Product (P51–P58)

### P51 — Run the discovery interview sprint

**Used in:** 07 (section 14.1, Week 83)
**Trigger:** the product-discovery sprint week; before any product code is written.
**Time:** 20 minutes per interview; 5–8 interviews in the sprint week.

**Steps.**

1. **Recruit the right interviewees:** five to eight people who have the problem you suspect — drawn from your client base, the niche's community, and referrals. Interviewees who are also friends produce politeness, not data; the script's discipline exists to extract truth from kindness.
2. **Run the 20-minute script with no pitching** (file 07 section 14.1): walk me through how you do this today → what's the most painful part → what have you tried → what did it cost you last time it failed → who else feels this. The discipline is absolute: no feature ideas, no "would you use", no pitching — past behaviour and money are the only reliable data; intentions are noise.
3. **Quantify wherever the story allows:** "how many hours a week does that take?", "what did that outage cost you?" — the same quantification discipline as P18 step 4, because the product's future price anchors here too.
4. **Capture verbatim:** their words for the problem, recorded in the vault within the hour. The synthesis (P52) works on quotes, not summaries — summaries smooth away the exact phrasing that later becomes the landing page headline.
5. **Watch for the polite nod:** interviewees who agree enthusiastically but describe no workaround, no spending, and no workaround-cost are describing a nice-to-have. The absence of an existing workaround (however janky) is the strongest negative signal in discovery — people pay to replace workarounds, not to fill conceptual gaps.
6. **Log each interview as a row** in the synthesis grid's raw sheet: who, their current workaround, the pain in their words, the money number, the commitment signal. The grid fills during the sprint, not after.
7. **Stop at signal, not at quota:** five interviews with three independent commitments beat ten with none. The sprint's exit condition is P52's commitment test, not the calendar.

**Quality bar:** 5+ interviews, no pitching in any of them, verbatim capture, money/workaround data per row.

**Failure modes.** (a) *The disguised pitch* — "would you pay for X?" questions that collect polite fiction. Counter: the no-pitch rule is the sprint's core discipline. (b) *Interviewing the interested, not the afflicted* — people who chose to attend like your idea. Counter: recruit for the problem, not for the audience. (c) *Summarised capture* — the paraphrase that loses the buyer's language. Counter: verbatim or it didn't happen.

### P52 — Synthesise findings into the commitment test

**Used in:** 07 (section 14.2–14.3)
**Trigger:** end of the discovery sprint.
**Time:** 2 hours.

**Steps.**

1. **Build the synthesis grid:** one row per interviewee; columns for the problem (verbatim), current workaround, hours/money cost, who else has it, and what they did about it. Patterns visible across five rows are signal; patterns inside one enthusiastic row are not.
2. **Extract the pattern statements:** the problem stated by ≥3 interviewees in overlapping language; a workaround that ≥3 already pay for in time or money; a distribution channel ≥3 share in common. Three independent confirmations is the plan's standing bar for belief.
3. **Apply the commitment test** (file 07 section 14.3): did anyone commit anything — a pre-payment, a signed letter of intent, a scheduled pilot with their data, a public referral? Verbal enthusiasm is zero; any resource commitment is signal. The test's pass mark: at least one real commitment from the sprint, or the idea goes back on the shelf without bitterness.
4. **Write the one-page product thesis from the grid:** who it's for (the interviewees' shared definition), the problem (their words), the smallest solution hypothesis, the price hypothesis (anchored to the money numbers), and the channel (where they already are). The thesis is falsifiable by design — each element names what would disprove it.
5. **Kill or commit, in writing:** the decision log gets the entry — proceed to P53, or shelve with the reason. Shelving is a success mode: the sprint cost five interviews and two hours, and it saved three months of building the polite-nod product. The plan's Rule 1 (sell before you build) is enforced exactly here.
6. **Keep the interviewees warm:** those who committed get the update path ("you'll see the first version in 3 weeks"); those who didn't get a thank-you. The warm network is the launch list (P55) — discovery's byproduct is distribution.
7. **Re-run the sprint on the next idea with the same rigour:** the procedure is idea-agnostic; its value is that the kill decision costs days, not quarters.

**Quality bar:** grid complete, pattern statements at the three-confirmation bar, commitment test applied with a written kill-or-commit decision.

**Failure modes.** (a) *Synthesis by enthusiasm* — the one passionate interviewee becomes the thesis. Counter: the three-confirmation bar. (b) *Moving the commitment bar* — "they said they'd definitely use it" is not a commitment. Counter: step 3's definition is resource-based, fixed in advance. (c) *The shelved idea resurrected by boredom* — six months later, rebuilt without new evidence. Counter: the decision log entry names what new evidence would reopen it.

### P53 — Scope the smallest sellable version

**Used in:** 07 (section 15, Weeks 84–85)
**Trigger:** commitment test passed.
**Time:** 3 hours.

**Steps.**

1. **Write the "in / out" table before any code:** in — the one workflow that delivers the committed outcome; out — everything else, listed explicitly (file 07 section 15.1's discipline). The out-list is the scope's real content; the in-list is usually three bullets.
2. **Define the one user, the one job, the one outcome:** the smallest version serves one user doing one job end-to-end. Multi-user roles, settings pages, integrations beyond the core, and "nice for later" features are all out — each is a week of build hiding behind an afternoon of assumption.
3. **Plan the three-week build** (file 07 section 15.2): ten working days, day-level milestones (P09 step 3's method), with the demo-buildable state reached at day 6 — the point where a user could see it working even if the edges are rough. The sell-before-finished plan (P54) depends on that day-6 state existing.
4. **Write the "what it does not do" page for buyers** (file 07 section 15.3): the public-facing scope boundary — what the product is, what it explicitly isn't, and what the roadmap holds. The page converts scope limits from disappointment into honesty, and it is where early adopters self-select.
5. **Choose boring technology for the build:** the stack you know cold, hosting you have used, the database you trust. The smallest version's risk budget is spent on the product hypothesis, not on learning a framework — novelty in the stack is scope creep wearing an engineering hat.
6. **Set the support surface in advance:** how users reach you (one channel), how bugs are tracked (the vault's project folder), and the fix-response promise (48 hours for blockers). Ten users with a promise beat fifty users with silence — file 07 section 20's support discipline starts here, not at scale.
7. **Name the success metric for the first ten users:** the phase files' metric (activation, retention at week 4, or the commitment conversion). One metric, written before launch — P57 instruments it, and the week-91 decision (P58) reads it.

**Quality bar:** in/out table written, day-level plan with day-6 demo state, "does not do" page drafted, one metric named.

**Failure modes.** (a) *The scope stall* — "we also need" additions before launch. Counter: the out-list is the contract with yourself; additions go to the roadmap, not the build. (b) *Novel-stack seduction* — the rebuild in the new framework that consumes the sprint. Counter: step 5. (c) *No support plan* — the launch that drowns in untracked bug reports. Counter: step 6's surface, decided pre-launch.

### P54 — Sell before the build finishes

**Used in:** 07 (Week 85 — "sell before it is finished")
**Trigger:** day 6 demo state exists; commitment-test interviewees are warm.
**Time:** 4 hours across the week.

**Steps.**

1. **Offer the pilot, not the product:** the warm interviewees get a specific offer — "the first working version is ready for [the one job]; you get [the outcome] for [pilot price / free-with-feedback-commitment]; I need [data access / 30 minutes weekly] from you." The pilot's asymmetry (early access for commitment) is the pre-sale that funds and steers the build.
2. **Convert commitments into signed one-pagers:** even for free pilots — scope, duration, what each side provides, and the feedback cadence. A signed pilot is a process commitment; a verbal one evaporates at the first busy week.
3. **Demo the day-6 state live, not described:** 15 minutes, screen-share, the one workflow end-to-end on their real problem shape. The demo's imperfections are an asset in pre-sales — visible roughness with working substance reads as momentum; polished vaporware reads as risk.
4. **Collect the objections as build input:** every "it doesn't do X" from a pilot user is roadmap data, weighted by whether they are committed users or spectators. The roadmap is fed by pilots, not by imagination — this is the entire advantage of selling early.
5. **Price the pilot honestly:** free-with-commitment for the first two (their feedback and data are the payment), paid for the third onward (at the thesis price, anchored from P52's money data). The free pilots are R&D with named beneficiaries; the paid ones are the market test that P47's pricing was built for.
6. **Keep selling through the build:** the weekly outreach (P16) continues during build weeks — the pipeline that existed before the product still feeds the services business, and the product's first ten users (P55) come disproportionately from pipeline activity, not from launch-day magic.
7. **Log every pre-sale in the pipeline** with its commitment type: signed pilot, paid pilot, verbal interest. The week-91 gate review (P58) reads this column as the demand evidence.

**Quality bar:** ≥2 signed pilots before the build completes; demo delivered live; objections logged to the roadmap; paid pilot priced from thesis data.

**Failure modes.** (a) *Building in secret until "ready"* — the launch that meets the market for the first time on day 30. Counter: the day-6 demo state exists precisely to be sold from. (b) *Free pilots without commitment* — free access with no feedback obligation produces users, not data. Counter: the signed one-pager's reciprocity. (c) *Pausing the services pipeline during build* — the income dip that forces panic pricing. Counter: step 6.

### P55 — Launch to the first ten users

**Used in:** 07 (Weeks 88–89, section 19, section 25)
**Trigger:** the build's core path is stable; pilots are active.
**Time:** the launch week's scheduled hours.

**Steps.**

1. **Launch to the warm list first, always:** the pilot users, the discovery interviewees, the niche's community where you have been publishing (P13). The first ten users come from people who already know you — cold launch traffic is a Phase 6+ problem, and treating it as a Phase 4 requirement is how launches fail quietly.
2. **Onboard each user personally:** you set up their account, you import their data, you watch their first session (in person or screen-share). Personal onboarding for the first ten is not scalable — that is the point; it is the highest-resolution user research available, and it feeds P56's churn interviews with real observation instead of self-report.
3. **Instrument before launch, not after:** the four product metrics (file 07 section 22 / file 09 section 11.2) wired into the product — activation, week-1 retention, the core action's frequency, and revenue or commitment proxy. Metrics retrofitted after launch measure nothing useful; the first week's data is the most valuable and the least recapturable.
4. **Run the launch-day sequence:** the "does not do" page live (P53 step 4), the demo video (P48's Loom format, product edition), one announcement post in each warm channel, and the support channel staffed (by you, same-day response). The launch is a week of attention spent deliberately, not a tweet.
5. **Watch the first ten sessions like a hawk:** where do they hesitate, what do they click that doesn't exist, where do they leave? The session observations go verbatim into the vault — the pattern across ten users is the product's real specification, which no amount of pre-build guessing produces.
6. **Fix only what blocks the core action:** launch week produces a bug list longer than the build list; the triage rule is the one metric (P53 step 7) — fixes that serve activation/retention jump the queue, everything else waits for week 2. Launch-week scope discipline is P53's out-list applied under fire.
7. **Thank every early user by name, publicly where they allow:** the first ten are the product's founding cohort — their testimonials (P32 step 5's method, product edition), their patience, and their referrals (P21) are the bridge to users 11–50.

**Quality bar:** ten users onboarded personally, metrics live before launch, session observations captured verbatim, fix queue triaged by the one metric.

**Failure modes.** (a) *The public launch fantasy* — waiting for a Product Hunt moment that the warm-list launch was supposed to make unnecessary. Counter: step 1. (b) *Metrics after launch* — the first week's behaviour unmeasured and gone. Counter: step 3's before-rule. (c) *Fixing everything* — the launch week spent on polish while activation leaks. Counter: the triage rule.

### P56 — Run the churn interview

**Used in:** 07 (section 25.1), 10 (section 14.2), 09 (section 22)
**Trigger:** every user/client cancellation or 30-day inactivity — within 7 days.
**Time:** 15 minutes per interview.

**Steps.**

1. **Ask within 7 days, while the reason is retrievable:** a short personal message — "you stopped using [product] — what happened? One honest sentence helps me more than a survey." The personal ask at low defensiveness converts at a rate surveys never reach; the 7-day window is before the reason decays into rationalisation.
2. **Run the five questions** (file 10 section 14.2's structure): what were you trying to do → where did it stop working → what are you doing instead → what would have kept you → was it price, product, or priority? The fifth question's trichotomy is the diagnostic: price churn means re-pricing (P47), product churn means the roadmap, priority churn means the problem wasn't painful enough — different diseases, different cures, and conflating them is how products die of the wrong medicine.
3. **Listen for the workaround:** what they do now instead of your product is the competing product's real feature list — often a spreadsheet, a person, or nothing. The "nothing" answer is the most informative: it means the job wasn't painful enough to warrant any tool, and the market thesis (P52) was wrong about intensity.
4. **Log every interview in the churn sheet:** date, user, tenure, the trichotomy, the verbatim, the fix hypothesis. Five churn interviews with a common thread are a roadmap directive; one angry exit is an anecdote — the sheet is what separates them.
5. **Distinguish fixable from structural:** fixable churn (missing integration, onboarding confusion, price misalignment) gets a roadmap ticket with the interview linked; structural churn (the job doesn't need software, the segment was wrong) goes to the phase gate review as thesis evidence. Fixing structural churn with features is the classic doomed response.
6. **Close the loop with the user when the fix ships:** "you told us X — it's live now; your account's still there." The win-back rate on closed-loop churn interviews is disproportionately high, and the goodwill compounds — churn handled well is a retention channel, not just a post-mortem.
7. **Feed the survival curve:** the churn sheet joins the metrics (P57) — monthly churn rate by cohort is the number that decides whether the product compounds or leaks. A 10% monthly churn needs 10% of the base added monthly just to stand still; the arithmetic is the wake-up call file 07 section 24's diagnostic formalises.

**Quality bar:** every churn event interviewed within 7 days; trichotomy classified; sheet current; fixable-vs-structural distinguished.

**Failure modes.** (a) *Never asking* — cancellations processed silently, reasons imagined. Counter: the 7-day trigger. (b) *The defensive interview* — arguing the user out of their reason. Counter: the script's job is extraction, not rebuttal. (c) *Feature-rescuing structural churn* — building for users who never had the problem. Counter: step 5's classification.

### P57 — Instrument the four product metrics

**Used in:** 07 (section 22), 09 (section 11.2), weekly product scorecard
**Trigger:** before launch (wiring); reviewed weekly thereafter.
**Time:** 4 hours wiring; 10 minutes weekly reading.

**Steps.**

1. **Wire the four metrics into the product before the first user:** activation (the % of signups who complete the core action within the first session), week-1 retention (% active 7 days after signup), core-action frequency (per active user per week), and revenue or commitment proxy (paid, signed, or the pilot's equivalent). Four numbers, no dashboards of vanity — the phase files name them; this procedure wires them.
2. **Prefer event logs to analytics suites at this scale:** the product's database already records signups, actions, and dates — four SQL queries on a weekly cron into the vault's scorecard beats a week of analytics-tool integration. The tool is not the system; the weekly reading is.
3. **Define each metric's arithmetic in writing:** what counts as "active" (a session? a core action?), what counts as "week 1" (7 days from signup, calendar or rolling). Ambiguous metrics produce arguments; defined metrics produce decisions. The definitions live beside the queries and change only at phase gates.
4. **Read the four numbers weekly** (the product scorecard slot in the weekly review P07): each number beside last week's and the trend since launch. Ten minutes, four numbers, one paragraph of interpretation — the discipline file 09 section 11.1 formalises for the product cadence.
5. **Set the intervention thresholds in advance:** activation below 40% → onboarding is the constraint, next week's build hours go there; week-1 retention below 30% → the core action isn't habit-forming yet, run churn interviews (P56) before building features. The thresholds convert metrics from observation into scheduling — the number decides what the next build week is for.
6. **Resist the fifth metric:** every week someone (including you) will propose tracking something new. The four metrics survive because they answer the four questions that matter (do they start, do they stay, do they act, does it pay); the fifth metric is almost always a vanity avoidance of one of the four.
7. **Report the metrics honestly at the gate review:** the week-91 decision (P58) and every later product decision reads these numbers as they are — a metric massaged at the weekly level is a lie with a weekly cadence, and the gate reviews are where it gets expensive.

**Quality bar:** four metrics wired pre-launch, arithmetic defined, weekly reading in the scorecard, thresholds set and acted on.

**Failure modes.** (a) *Vanity dashboards* — signups celebrated while retention leaks. Counter: the four-metric limit. (b) *Undefined "active"* — the number that means whatever the week needs. Counter: step 3's written arithmetic. (c) *Metrics without scheduling* — numbers read, nothing reassigned. Counter: step 5's thresholds.

### P58 — Decide product or services at the gate

**Used in:** 07 (section 21, Week 91), 08 (Week 100), 09 (section 23)
**Trigger:** the phase gate review; the product's ten-week mark.
**Time:** 2 hours, evidence assembled beforehand.

**Steps.**

1. **Assemble the evidence the gates read:** the four metrics' trajectory (P57), the churn sheet's trichotomy mix (P56), the pipeline's product column (P54 step 7), the services business's margin and capacity, and your own energy audit (P69). The decision is made from this page, not from the week's mood.
2. **Apply the phase files' decision rules:** file 07 section 21's and file 08 section 100's criteria — product evidence (retention above threshold, churn dominated by fixable causes, organic referrals appearing) pushes product; services evidence (product metrics flat, services margin rising, delegation capacity unused) pushes services. The rules are written before the review; the review applies them.
3. **Model the two paths' 12-month arithmetic:** product path — users × conversion × price × retention decay vs build/support cost; services path — capacity × rate × utilisation. The model is rough by design; its job is to prevent the identity-driven default ("I'm a product person now") from overriding arithmetic.
4. **Consider the hybrid explicitly** (file 06 section 14.3's finding): services funding product development at 20% of hours is the pattern that usually wins at this stage — the services cash flow carries the product's experimentation without demanding the product carry payroll. The binary framing is the trap; the allocation question is the real one.
5. **Write the decision with its kill criteria:** whichever path, the entry names what would reverse it and when it gets re-reviewed (next gate). The decision log entry is the commitment device — a decision without named reversal conditions is a mood with a date.
6. **Communicate the decision to the affected parties:** pilot users (product continues/pauses honestly), subcontractors (capacity allocation), and the vault's strategy document (file 08 section 17's three-year document gets its update). The product paused without communication burns the warm list that took a year to build.
7. **Set the next gate's evidence requirements now:** what the next review will need to see — retention at N users, margin at M utilisation — collected by P57's wiring from this week. Gates decide better when the evidence was specified a quarter earlier.

**Quality bar:** evidence page assembled before the meeting; decision rules applied as written; 12-month arithmetic for both paths; kill criteria named; affected parties informed.

**Failure modes.** (a) *The identity decision* — "founders build products" overriding the metrics. Counter: step 2's pre-written rules. (b) *The false binary* — abandoning services income to go all-in on an unproven product. Counter: step 4's hybrid modelling. (c) *The uncommunicated pause* — users discovering the product's fate by its silence. Counter: step 6.

---

## Domain H — People and operations (P59–P66)

### P59 — Hire the first subcontractor

**Used in:** 06 (section 19), 07 (section 17, Week 81)
**Trigger:** a repeatable workflow identified (file 07 Week 79) and capacity math showing the constraint.
**Time:** 4 hours across two weeks.

**Steps.**

1. **Subcontract a workflow, not a job:** the delegation target is the task you have already systematised — the QA pass, the CSS implementation, the report formatting — with a written procedure (this library's format, even two pages). Delegating un-systematised work transfers chaos, not capacity; the runbook precedes the hire.
2. **Source from evidence, not job boards first:** the best first subcontractor is someone whose work you have already seen — a contributor to your open-source projects, a referral from a trusted developer, a candidate from the community you publish in. One test task beats ten interviews.
3. **Run the paid test task:** a small, real, representative piece of the workflow — paid at the agreed rate, with a 48-hour window. The test evaluates exactly three things: does the output meet the quality bar without hand-holding, do they communicate problems early, and do they hit the deadline. Two of three is a maybe; one is a no.
4. **Agree the commercial terms in writing:** rate per unit or per hour, turnaround standard, revision policy (what's a bug vs a change request — P28's rule applies to them too), payment schedule (pay promptly and predictably — subcontractors who are paid well become the capacity that saves the plan), and confidentiality/IP assignment (their work for your clients is yours; the clause is one line but non-optional).
5. **Give the first real brief with the full template** (file 07 section 17.1): context, the procedure document, the quality bar, the deadline, and the escalation path ("message me the moment you're blocked — early beats heroic"). The brief's completeness is what makes the delegation an asset instead of a liability.
6. **Review the first three deliveries line by line** (file 07 section 17.2's checklist): every error gets a specific, non-hostile note — the review round is training, and the notes are the curriculum. By delivery four, review by sampling; by delivery eight, review by outcome only.
7. **Keep the pipeline of one:** always know who the next subcontractor would be. The single point of failure in a one-person-plus-one operation is the one — a second name in the vault, tested on a small task twice a year, is the continuity insurance.

**Quality bar:** written procedure before the hire, paid test task completed to bar, written terms, first three deliveries reviewed line by line.

**Failure modes.** (a) *Delegating the un-systematised* — "just handle the QA" without a procedure produces rework you pay for twice. Counter: step 1's runbook-first rule. (b) *The unpaid test task* — exploitative and attracts exactly the wrong candidates. Counter: pay for the test; it is cheap screening. (c) *The review cliff* — line-by-line forever (no leverage) or never (no quality). Counter: the step 6 fade-out schedule.

### P60 — Brief and review subcontracted work

**Used in:** 07 (section 17.1–17.2)
**Trigger:** every subcontracted task.
**Time:** 20 minutes per brief; 15–30 minutes per review.

**Steps.**

1. **Use the standing brief template:** task and outcome (not activities), the procedure document reference, the quality bar as observable conditions, deadline with timezone, what to do when blocked, and the delivery format. The template lives in the vault; a brief is a filled copy, never an improvised message.
2. **State the quality bar as checks, not adjectives:** "all acceptance criteria tested on mobile Chrome; no console errors; the runbook updated if deploy steps changed" — the same standard P30 applies to your own work, made explicit so review is verification rather than mind-reading.
3. **Review against the checklist, in the work:** comments at the exact line or screenshot, each mapped to the checklist item it fails. Vague review ("this feels off") produces vague fixes; located review produces learning and compliance.
4. **Separate bug from change ruthlessly:** a bug (fails the brief's bar) is fixed free and fast; a change (new requirement) goes through the client's CR process (P28) and may re-price the subcontractor's scope too. The distinction, applied consistently, keeps the economics honest in both directions.
5. **Give the feedback in the review, not in the retrospective:** specific notes at delivery time; the pattern-level feedback ("your last three briefs needed the API docs attached — I'll attach them by default") is yours to own, since brief quality is the briefer's metric.
6. **Track the economics per subcontractor:** effective cost per unit vs your own hours saved, rework rate, and on-time rate. The sheet decides rate raises (good ones get them — retention of a trained subcontractor is the cheapest capacity in the plan) and exits (chronic rework costs more than the saved hours).
7. **Escalate or exit on the pattern, not the incident:** one missed deadline is life; three is a pattern. The exit conversation is short, respectful, and final — and the pipeline-of-one (P59 step 7) is what makes the exit survivable.

**Quality bar:** every task briefed from the template; reviews located and checklist-mapped; economics tracked per subcontractor.

**Failure modes.** (a) *The improvised brief* — three lines on WhatsApp; the output's failure is then the subcontractor's fault by convention rather than by merit. Counter: the template is the brief. (b) *Review as rewrite* — redoing the work yourself teaches nothing and saves nothing. Counter: notes at the line; the fix is theirs. (c) *Rate stagnation* — the trained subcontractor underpaid until they leave mid-project. Counter: step 6's sheet triggers the raise.

### P61 — Hire the first employee (scorecard → process → offer)

**Used in:** 08 (section 16, Week 98), 09 (section 12)
**Trigger:** the role scorecard (file 08 section 16.1) is filled and the revenue case closes.
**Time:** two weeks per the file 08 process.

**Steps.**

1. **Write the role scorecard before recruiting:** outcomes the role must deliver in year one (three to five, measurable), competencies required, and the culture markers that matter at your size (written communication, ownership, comfort with ambiguity). The scorecard is the hiring process's spine — interviews score against it, references probe it, and the 30-60-90 (P62) operationalises it.
2. **Decide the employment form deliberately** (file 08 section 16.2): contractor vs employee vs agency — each with different cost structures (P43's employer additions apply to employees), flexibility, and legal implications. The decision is written with its reasoning; converting later is messier than choosing correctly now.
3. **Run the two-week process** (file 08 section 16.3): sourced candidates (evidence-first screening — repos, work samples, references) → scorecard-scored interviews (one structured interview, one practical exercise paid or take-home short) → reference calls that ask for specifics ("what did she deliver? what broke?"). The process's speed is a feature: good candidates are off the market in two weeks.
4. **Make the offer with the total cost stated:** gross salary, the employer's statutory additions (P43 step 4's ~7.5%), any benefits, and the review cadence. The offer letter's clarity is the first act of management the candidate experiences; ambiguity in it predicts ambiguity in everything after.
5. **Paper the contract correctly:** the employment contract with role, reporting, probation terms (Kenyan practice: typically 3–12 months), termination notice, IP assignment, and confidentiality. The contract is reviewed against the current Employment Act requirements with the accountant/lawyer hour — employment law errors are the most expensive kind of cheap shortcut.
6. **Prepare the landing before day one:** the equipment, the accounts (named user, least privilege — P02's rules apply to staff from their first minute), the onboarding plan (P62), and the first project with a defined done-state. The first week's experience sets the employment's trajectory; a chaotic week one is a self-inflicted wound with months of consequences.
7. **Close the search cleanly:** every interviewed candidate gets a timely, honest outcome message — the rejected candidates of today are the applicants of the next hire, and the community is smaller than it looks.

**Quality bar:** scorecard before sourcing; scorecard-scored process; total-cost offer; contract reviewed; landing prepared before day one.

**Failure modes.** (a) **Hiring to offload confusion** — the employee hired to figure out what you should have decided. Counter: the scorecard's outcomes are defined by you first. (b) **The unpaid take-home** — hours of free work filters for candidates who tolerate exploitation. Counter: short take-homes, or paid exercises. (c) **The slow process** — six weeks of interviews losing the good candidates to faster buyers. Counter: the two-week budget is the discipline.

### P62 — Run the 30-60-90 for a new hire

**Used in:** 09 (section 12.1), 08 (section 16)
**Trigger:** every new employee's start.
**Time:** 1 hour planning; 30 minutes per check-in.

**Steps.**

1. **Write the 30-60-90 before day one:** days 1–30 — learn the systems, ship one small real deliverable with close review; days 31–60 — own one recurring duty end-to-end; days 61–90 — carry a client-visible responsibility with you as fallback only. The plan is written by you, shared with them on day one, and adjusted only in the check-ins — not silently.
2. **Day one: the systems tour and the first commit.** Access works (tested the day before — P61 step 6), the vault's map walked through, the first small task assigned with its quality bar. The first task must be real and small: real, because fake onboarding tasks teach nothing about your standards; small, because a day-three win builds more than a week-three epic.
3. **Weekly 30-minute check-ins through the first 90 days:** what's blocking, what's unclear, what surprised you, next week's target. The check-in is the management rhythm (file 09 section 12.2) in its training-wheel form; skipping it in week two is how small confusions become month-two resignations.
4. **Review at each 30-day mark against the plan, in writing:** met / partially / missed per objective, with the adjustment for the next 30. Probation is a two-way evaluation — the document is what makes the eventual confirmation (or the early, kind exit) a decision instead of a drift.
5. **Hand over a recurring duty completely by day 60:** the duty's procedure (this library's format), the authority to decide within it, and the reporting line back to you. "Ownership with a written procedure" is the delegation unit (P63's ladder); anything less is assistance, not ownership.
6. **Watch the questions' trajectory:** day-10 questions about access and basics are normal; day-40 questions about access and basics are a signal — either the documentation is thinner than you believed or the role's clarity is. Both are yours to fix; neither is a performance verdict.
7. **Confirm or exit at 90 with the same honesty:** the confirmation conversation states what's working and the next quarter's objectives; the exit conversation (if the scorecard says so) happens kindly, early, and with the probation terms honoured — a bad fit at day 90 costs weeks; at month 12 it costs quarters.

**Quality bar:** 30-60-90 written before day one; weekly check-ins held; 30-day written reviews; one duty fully owned by day 60.

**Failure modes.** (a) **The sink-or-swim start** — "smart people figure it out" filters for survivors, not builders, and burns the ones who drown. Counter: the written plan. (b) **The check-in that becomes task assignment** — the 30 minutes consumed by delegation instead of support. Counter: the four-question format. (c) **The drift probation** — neither confirming nor exiting, the worst outcome for both sides. Counter: step 4's written reviews force the decision.

### P63 — Delegate a recurring duty (the delegation ladder)

**Used in:** 06 (section 19), 09 (section 12), 10 (section 27)
**Trigger:** a duty recurring weekly or more, systematised, and no longer needing your judgement in the loop.
**Time:** 2 hours to delegate properly; saves 3–10 hours monthly thereafter.

**Steps.**

1. **Climb the ladder one rung at a time** (file 10 section 27's ladder): do it yourself → do it with them watching → they do it with you reviewing → they do it with outcome reporting → they own it and improve it. Each rung is a period of weeks, not days; skipping rungs is how delegation produces crises.
2. **Write the procedure before the handoff** — this library's format (trigger, steps, quality bar, failure modes) — and walk through it with the delegate live on a real instance of the task. The procedure is the delegation's substance; "I'll show you" without the document produces a delegation that decays the first time an edge case appears.
3. **Define the authority boundary explicitly:** what they decide alone (within the procedure's quality bar), what they consult on (exceptions, money above X), and what escalates to you (the named list). Ambiguous authority produces either learned helplessness (everything escalates) or rogue decisions (nothing does) — the boundary is written.
4. **Set the reporting rhythm:** the outcome report — what was done, exceptions hit, decisions made — in the weekly check-in or the vault's log. Reporting is what keeps delegation visible without surveillance; the format is five lines (P29's discipline, applied downward).
5. **Tolerate the 80% solution:** the delegate's 80%-as-good version done by them is worth more than your 100% done by you, because your hours are the plan's scarcest resource (file 15, Rule 3). The 20% gap gets coaching through review notes, not takeover — the takeover is the rung you fall off.
6. **Audit the delegation quarterly:** is the quality bar still met, has the procedure drifted from reality, has the delegate improved it (the best outcome — their edits to the procedure are promotion material)? The audit is one agenda item in the quarterly review (P66).
7. **Reclaim only deliberately:** taking a duty back is a decision with costs (your hours, their signal) — made at a gate review with the numbers, never in the frustration of a bad week.

**Quality bar:** procedure written before handoff; authority boundary documented; reporting rhythm running; quarterly audit held.

**Failure modes.** (a) **Delegation by abandonment** — "it's yours now" with no procedure, no boundary, no reporting. Counter: steps 2–4 are the delegation. (b) **The boomerang** — the task returns at the first imperfection; the delegate learns that ownership is decorative. Counter: step 5's 80% tolerance. (c) **The stale procedure** — reality moved, the document didn't, the delegate improvises silently. Counter: step 6's audit.

### P64 — Run the weekly operating review (two pipelines)

**Used in:** 06 (section 21), 09 (section 4), the weekly cadence from Phase 6
**Trigger:** weekly, once both the services pipeline and the product/engine run in parallel.
**Time:** 45 minutes (extends P07's 30).

**Steps.**

1. **Run the services pipeline review first** (P24's procedure, unchanged): rows, ratios, floor, three priorities. The services engine is the cash engine; it gets reviewed first so that its needs claim the week's best hours.
2. **Run the product/engine review second** (P57's four metrics + the build week's plan): the four numbers, the intervention thresholds triggered, and the one build priority for the coming week. The product gets the leftover hours by design (file 06 section 14.3's hybrid) — reviewing it second is the allocation made visible.
3. **Arbitrate the conflicts explicitly:** the week where both engines demand the same hours is the review's real work — the decision rule is the phase's one metric (file 15, Rule 2) plus the cash floor (P68). The arbitration is written into the week plan as a decision, not felt as guilt.
4. **Check the delegation load:** what did the subcontractor/employee carry this week, what came back to you, what should move off your plate next (P63's ladder's next rung). The review is where capacity growth is scheduled; without it, delegation stalls at the level of crisis support.
5. **Scan the risk register** (P67) for triggered thresholds: the weekly scan is 60 seconds on a maintained register — the point of the register's triggers is that they surface here without archaeology.
6. **Confirm the money view:** invoices aging (P33), the set-aside current (P35), the buffer balance unchanged or explained. Money anomalies found on Monday are plans; found at month-end they are autopsies.
7. **Write the week's three commitments** (extending P07 step 7): one per engine, one for the self (health/learning). Three commitments across two engines is the honest carrying capacity of a solo operator with support; five is a fiction that makes all five less likely.

**Quality bar:** both engines reviewed with numbers; conflicts arbitrated by written rule; delegation and risk scanned; three commitments written.

**Failure modes.** (a) **The engine that shouts** — the product's excitement consuming the services pipeline's quiet hours. Counter: the review order and the arbitration rule. (b) **Review without reallocation** — both engines "fine", nothing changed. Counter: step 3's written arbitration. (c) **The skipped week** — parallel engines drift in opposite directions. Counter: the 45-minute budget and the P07 anchor.

### P65 — Run the monthly close (60 → 90 minutes)

**Used in:** 04 (section 20), 09 (section 13.1), monthly
**Trigger:** first Monday of the month.
**Time:** 60 minutes (Phases 1–4); 90 minutes (year three onward, per file 09 section 13.1).

**Steps.**

1. **Run the financial close first** (P34's full procedure): reconciliation, the four numbers, fee leakage, anomalies. The financial close is the monthly close's spine; everything else reads its output.
2. **Run the operations close:** the phase metric's monthly value, the pipeline's month-end state (P24), delivery performance (on-time %, estimate-to-actual ratio), and the delegation audit's quick pass (P63 step 6). Operations close answers: did the machine run as designed?
3. **Run the learning and evidence close:** what was learned (P11's outputs), what was published (P13's log), what the evidence trail now proves that it didn't last month. The evidence close is what keeps the market-facing assets compounding while the days are consumed by delivery.
4. **Run the risk and compliance close:** the risk register's monthly review (P67), the tax calendar's compliance check (P36/P40's pack check), and the security baseline's spot check (P03's audit happened? P04's backup ran?). Compliance drift is silent by nature; the close is its monthly alarm.
5. **Write the one-page month close** (file 09 section 28.1): the numbers, the three findings, the decisions. From year three the format extends with the three-month cash forecast (file 09 section 13.2) — the forecast is where the close stops being history and becomes steering.
6. **Make the decisions — minimum one, maximum three:** the close's authority is the decision log's monthly entry. A close that records findings without decisions was accounting; the plan's rule is that every close changes at least one thing (a rate, a schedule weight, a killed zombie, a fixed leak).
7. **Schedule the changes before closing the session:** the decisions get calendar entries and owner assignments immediately — a decision without a date is a wish, and the close is where wishes are converted.

**Quality bar:** four closes run in order; one-page close written; ≥1 decision made and scheduled; forecast current from year three.

**Failure modes.** (a) **The financial-only close** — money tracked, operations drifted. Counter: the four-close sequence. (b) **The findings warehouse** — twelve months of notes, no changes. Counter: step 6's decision minimum. (c) **The unscheduled decision** — "we should raise rates" fading by Tuesday. Counter: step 7.

### P66 — Run the quarterly gate review

**Used in:** every phase file's gate review week; 04 (section 24), 08 (section 22), 11 (section 26)
**Trigger:** the 13th week of each phase (and the year-boundary gates).
**Time:** 3 hours, evidence assembled the day before.

**Steps.**

1. **Assemble the gate pack the day before:** the phase's gate criteria (each phase file's section 1 states them — binary where binary), the twelve weeks' weekly reviews, the monthly closes, the metric's trajectory, the pipeline and money state, and the risk register's changes. The gate is a decision meeting; assembling evidence during it turns decisions into discussions.
2. **Evaluate the gate criteria as written:** each criterion gets met / partially / missed with its evidence link. The binary gates (file 03's "the gate is binary") get the binary answer — the gate's integrity is the plan's integrity; a negotiated pass on a binary gate is the first step of the plan's dissolution.
3. **Run the kill-criteria check honestly:** each phase file's section 13 lists the conditions that should stop or pivot the plan. The check is read aloud, literally, against the evidence. Kill criteria exist to be usable; a kill criterion that has never been seriously evaluated is decoration, and the quarter it is finally needed is the quarter it is too late to have practised.
4. **Decide the three possible outputs:** proceed (next phase's entry conditions confirmed), proceed-with-adjustment (named adjustments, logged), or pivot/pause (the kill criteria's path — the contingency plans from file 04 section 21 activate). The output is written in the decision log with its evidence.
5. **Harvest the phase's lessons into the system:** which procedures failed in practice (this library gets the edit), which estimates were wrong (P32's dataset grows), which assumptions in the phase file were falsified (the file gets a dated correction note). The gate is where the plan learns; without this step, phase 5 repeats phase 4's mistakes with bigger numbers.
6. **Set the next phase's first two weeks concretely:** entry conditions met, the day-level script's first days scheduled, the first outreach block booked. The transition between phases is the highest-drift moment in the plan — momentum is preserved by scheduling, not by motivation.
7. **Write the gate letter** (file 04 section 26's practice, extended): one page to your future self — what this phase proved, what it cost, what the next phase must not repeat. The letters are the plan's memory in your own voice, and at the decade's end they are the asset no spreadsheet replaces.

**Quality bar:** gate pack assembled in advance; criteria evaluated as written; kill criteria read aloud; decision logged; next two weeks scheduled; letter written.

**Failure modes.** (a) **The negotiated gate** — moving the criteria because the work moved. Counter: step 2's as-written evaluation. (b) **The skipped kill-criteria check** — the criteria read for the first time when needed. Counter: step 3's ritual. (c) **The transition drift** — two unscheduled weeks between phases becoming a month. Counter: step 6.

---

## Domain I — Risk, health, longevity (P67–P72)

### P67 — Maintain the risk register and trigger the contingencies

**Used in:** 02 (section 21), 04 (section 21), 09 (section 14), 11 (section 16), 12 (section 16)
**Trigger:** maintained continuously; reviewed at the monthly close and the gate review.
**Time:** 15 minutes monthly; 2 hours to build initially.

**Steps.**

1. **Build the register on the five-column format:** risk, likelihood (H/M/L), impact (H/M/L), early-warning indicator (the observable that fires before the risk lands), and the pre-agreed response. The register's value is almost entirely in the early-warning column — a risk without an indicator is a surprise with paperwork.
2. **Populate from the phase files' risk sections** (each phase's section 21 or equivalent) plus the recurring set: client concentration (file 04 section 17's model), income interruption, health, key-person dependency (you), platform/policy changes (rail rules, tax law), and reputation events. Each phase adds its own; nothing is deleted without a logged reason.
3. **Set the trigger thresholds numerically:** concentration >40% of revenue in one client → the response fires (file 04 section 25's policy); pipeline below floor two weeks running → the selling-first week; buffer below three months → the spending freeze tier. The threshold is what converts the register from a list into a system — indicators without numbers produce debates.
4. **Write the contingency plans before they are needed** (file 04 section 21's structure): for each H-impact risk, the one-page response — who does what, in what order, funded from where. The contingency written during the calm is worth ten written during the crisis; the crisis version is always fiction.
5. **Review monthly at the close (P65 step 4) and at gates:** each risk gets current/changed/triggered status. Triggered risks execute their contingency the same week — the plan's credibility with yourself is built by these small executions.
6. **Log every trigger and response in the decision log:** the trigger event, the response run, the outcome. The log is how the register's calibration improves — thresholds that fired too early or too late get adjusted with evidence, not vibes.
7. **Add the new risks the phase creates:** each gate review (P66 step 5) asks "what can now go wrong that couldn't before?" — the hire creates key-person and payroll risks; the product creates support-load risk; the incorporation creates compliance risk. The register grows with the business or it guards a business that no longer exists.

**Quality bar:** five-column register current; numeric thresholds set; contingencies written for all H-impact risks; monthly review held; triggers executed same week.

**Failure modes.** (a) **The register as museum** — written once, never triggered, never updated. Counter: the monthly close slot. (b) **Vague indicators** — "if things go badly" triggers nothing. Counter: step 3's numbers. (c) **The contingency never rehearsed** — read once at writing, forgotten by need. Counter: the gate review re-reads the H-impact contingencies aloud.

### P68 — Protect the buffer (the spending-freeze tiers)

**Used in:** 04 (section 14, section 48), 09 (section 13.2), 12 (section 28)
**Trigger:** buffer balance crosses a tier threshold; reviewed at every close.
**Time:** the tier rules are pre-written; execution is same-day.

**Steps.**

1. **Size the buffer correctly:** three months of *personal* survival costs (file 04 section 14's three budgets — survival, normal, comfortable) as the irreducible floor, held in the most liquid form available (the account you can reach in 24 hours), and counted honestly — money committed to invoices-in-flight is not buffer.
2. **Define the three tiers in advance:** green (buffer ≥3 months — normal operation), amber (2–3 months — discretionary spending stops: tools reviewed, personal draw trimmed to survival budget, new commitments limited), red (<2 months — the full freeze: survival budget only, every non-essential outflow stopped, selling hours maximised, the contingency plans from P67 activate). The tiers are written and signed by past-you so that present-you doesn't negotiate.
3. **Wire the tier check into the close:** the buffer balance is one of the four numbers (P34 step 4); the tier is stated in every monthly close and every weekly review from Phase 4. A tier change is announced to yourself in writing — "amber as of this close; discretionary stops today" — and logged.
4. **Fund the buffer first, always:** the savings rule (file 04 section 48) moves the buffer contribution before any discretionary spending, exactly as the tax set-aside (P35) works — the buffer is a payroll item the business pays to future-you, not a residual.
5. **Rebuild red to green on a schedule:** the recovery plan (survival budget + maximum selling + the oldest invoices chased) gets a written date for returning to amber and to green. A red tier without a rebuild date becomes a way of life; the date is the difference between a season and a decline.
6. **Never raid the buffer for opportunities:** the investment deployments (P71) come from the savings *above* the buffer, by definition. The "unmissable opportunity" that consumes the buffer is the risk register's income-interruption scenario with better marketing — the buffer's only job is the bad month, and it cannot do that job part-time.
7. **Review the buffer's size annually:** survival costs change (life events, inflation — the plan's own research briefs track Kenya's 7.3% inflation), so the three-month number is re-priced at each annual review (P70) and the tier thresholds move with it.

**Quality bar:** buffer sized to current survival costs; tiers written; tier state declared at every close; contributions automatic; no non-buffer-purpose raids.

**Failure modes.** (a) **The comfortable-budget buffer** — sized to the lifestyle, not the survival; the first real interruption finds it half-real. Counter: step 1's survival-budget basis. (b) **The silent tier slide** — amber drifts in without declaration. Counter: step 3's written declaration. (c) **The opportunity raid** — the buffer spent on the exception that "won't recur". Counter: step 6's absolute rule.

### P69 — Manage health, sleep, and the burnout signals

**Used in:** 06 (Week 76's week off), 12 (section 20), 15 (Rule 7)
**Trigger:** the weekly review's self-check; any two burnout signals together.
**Time:** 10 minutes weekly; the interventions as needed.

**Steps.**

1. **Monitor the six signals weekly** (in the weekly review P07, 60 seconds): sleep (hours and quality), exercise (sessions per week), social contact (real, offline), work hours trend (P50's total), enthusiasm trajectory (is the work still meaning anything), and the body's complaints (the headaches, the back, the chest tightness). Two signals degraded together for two weeks is the amber line.
2. **Treat sleep as infrastructure, not as a reward:** the plan's arithmetic assumes a functioning operator — file 12 section 20's point about the cost of the last mile. The non-negotiable floor: a consistent sleep window, protected as fiercely as a client meeting, because every other procedure in this library runs on the brain that sleep maintains.
3. **Schedule the recovery before it is needed:** the week off (file 06 Week 76), the quarterly 48-hour disconnection, the daily hard stop. Recovery that is scheduled survives the busy season; recovery that is earned never arrives, because the plan can always use one more week.
4. **Name the burnout pattern early:** the plan's specific version is cynicism about the work that you chose — the outreach feels humiliating, the clients feel stupid, the vault feels like a cage. That pattern is a load symptom, not a career verdict; the response is load reduction (a delegated duty, a dropped commitment, a week off), not a pivot decision made by an exhausted person.
5. **Separate the exhausted decision from the rested decision:** any plan-level decision (pivot, kill, quit, big spend) considered during an amber/red health period gets deferred to the next gate review or two weeks of restored sleep, whichever is later. File 15's Rule 7 exists partly for this: the asset being protected is the operator.
6. **Keep one non-work identity active:** the thing you do weekly that produces nothing for the plan — the sport, the music, the community. Its purpose is strategic: it is where the self that the plan is supposed to serve actually lives, and its absence is the leading indicator of the collapse that loses years, not weeks.
7. **Use professional help without drama:** persistent sleep failure, mood collapse, or the physical complaints are medical events — the SHIF cover (P43's system, or private cover per file 12) and a professional consultation are plan infrastructure, same category as the accountant hour. The strongest founders in any cohort are the ones who treated this as maintenance.

**Quality bar:** six signals checked weekly; sleep floor held; recovery scheduled in advance; no major decision made in a degraded state.

**Failure modes.** (a) **The hero season** — 60-hour weeks as a phase strategy; the debt is collected with interest in month five. Counter: P50's total-hours line and step 1's signals. (b) **Recovery deferred** — "after this delivery" forever. Counter: step 3's pre-scheduling. (c) **The exhausted pivot** — abandoning a working plan from a burnt-out state. Counter: step 5's deferral rule.

### P70 — Run the annual net-worth statement and allocation review

**Used in:** 08 (section 21), 12 (section 25), annually
**Trigger:** each year's gate (month 24, 36, 48...); the month-120 checkpoint.
**Time:** 3 hours.

**Steps.**

1. **Build the personal balance sheet:** assets (cash by currency, investments at *current* market value, business equity at the valuation discipline's number — file 12 section 25.1's rule: conservative, formula-based, never aspirational) minus liabilities (loans, credit, tax due). The statement is the plan's true progress metric — income measures activity, net worth measures the plan.
2. **Compute the year's net-worth delta and its composition:** how much came from savings (controlled), how much from investment returns (partly controlled), how much from business value change (partly controlled), how much from FX (uncontrolled). The composition tells you which lever actually moved the number — most years the honest answer is savings, which is why the savings rate is the plan's first metric.
3. **Re-price the buffer and the tiers** (P68 step 7): survival costs at current prices, the three-month number updated, thresholds moved. The buffer that was correct at month 24 is undersized by month 36 in Kenya's inflation environment.
4. **Run the allocation review against the policy** (file 12 section 4, section 18): current allocation vs target by asset class, the rebalancing rule applied (sell what is overweight, buy what is underweight — the mechanical rule that stops you from doing the emotionally satisfying opposite), and the fee audit (file 12 section 18.2's quantified fees — fees are the one return component fully within your control).
5. **Review the business equity line with the valuation discipline:** the formula from file 12 section 25.1 applied to the year's numbers (revenue, margin, concentration, durability per file 10 section 11's value drivers). The discipline exists to prevent both the pessimism that undervalues a real asset and the optimism that lets a fragile one masquerade as wealth.
6. **Update the withdrawal question** (file 12 section 11.1): what the portfolio could sustainably pay if the business stopped — the number that defines what "the plan worked" means at each stage, and the honest counterweight to the business equity line.
7. **Write the annual wealth letter:** the statement's story in one page — what grew, what shrank, what the composition says, what next year's allocation change is. The letter joins the gate letters (P66 step 7) as the plan's longitudinal memory.

**Quality bar:** balance sheet at current values with the valuation discipline; delta decomposed; buffer re-priced; rebalancing applied per rule; letter written.

**Failure modes.** (a) **Aspirational valuation** — the business "worth" what it might sell for someday. Counter: step 5's formula discipline. (b) **The income mirage** — a good income year read as a good wealth year. Counter: step 2's composition analysis. (c) **Emotional rebalancing** — selling the winners and hoarding the losers because it feels right. Counter: step 4's mechanical rule.

### P71 — Execute the investment policy (deploy and rebalance)

**Used in:** 04 (section 15, Week 51), 12 (section 4, section 18, section 24)
**Trigger:** savings above the buffer accumulate to the deployment threshold; the annual allocation review.
**Time:** 1 hour per deployment; the policy is pre-written.

**Steps.**

1. **Operate from the written policy, never from the day's conviction:** file 04 section 15's investment policy — written in a calm month, naming the asset classes, the allocation targets, the deployment rule (e.g. tranche monthly, not lump-sum on a feeling), and the prohibited list (leverage, single-stock concentration, anything you cannot explain to the accountant in one sentence). The policy is the investor; you are the clerk who executes it.
2. **Deploy on the schedule:** the tranche rule (file 04's Week 51 first deployment: US$10k) executes on its calendar — the same automation logic as the tax set-aside (P35). Money waiting in the current account "to be invested" is money that gets spent; the transfer is the decision.
3. **Respect the currency logic deliberately:** the plan's hard-currency thesis (the wealth brief's core finding) means the savings float is predominantly USD-denominated instruments, with the KES portion sized to near-term KES obligations. The split is a policy parameter, not a weekly opinion — and the FX conversion for deployments follows P38's schedule rule, not the day's rate anxiety.
4. **Rebalance mechanically at the annual review** (P70 step 4): the rule sells high and buys low by construction, which is why it feels wrong exactly when it is working. Deviations from the rule require a written decision-log entry made outside any market-moving week.
5. **Keep the prohibited list current and short:** leverage, concentrated single positions, instruments whose fee structure you cannot state from memory, and anything the household cannot explain. Every prohibited-list violation in history started as a reasonable-sounding exception — the list's power is that it does not negotiate.
6. **Audit the costs annually:** the platform fees, fund fees, and FX spreads as a percentage of the portfolio (file 12 section 18.2's quantification). A 1% annual fee difference compounds into a decade-sized difference — the fee line is the one investment decision with a certain return.
7. **Log every deployment and rebalance:** date, amount, asset, rationale (which policy rule), and the fee paid. The log is the audit trail for the month-120 review and the antidote to the memory that will otherwise insist you "always meant" to be disciplined.

**Quality bar:** policy written and current; deployments on schedule; rebalancing mechanical; prohibited list honoured; costs audited annually.

**Failure modes.** (a) **The policy abandoned in a drawdown** — selling at the bottom is the retail investor's signature move, and the policy exists precisely to prevent it. Counter: step 1's clerk role. (b) **The lump-sum feeling** — deploying on a hot tip or a cold fear. Counter: the tranche schedule. (c) **Fee blindness** — 2% annual drag unnoticed for a decade. Counter: step 6's audit.

### P72 — Run the security incident response (the first hour)

**Used in:** all phases; 17 (Gap 1)
**Trigger:** any suspected compromise — a phishing click, an impossible-travel login alert, a client reporting "odd email from you", a lost device.
**Time:** the first hour decides most of the outcome.

**Steps.**

1. **Print the incident card in advance** (P04 step 6's disaster card's security sibling): the one page — the account priority order, the recovery commands, the phone numbers, and the three questions (what was accessed, what was changed, what was taken). In the incident you will not think clearly; the card does.
2. **Minute 0–10: contain the crown jewels in priority order** (the NIST-aligned order from the solo-security guidance): the primary email first (it resets everything else — change its password, revoke sessions, check forwarding rules and signed-in devices), then the password manager, then the domain registrar, then the code host and cloud, then payment rails and bank. Each: new unique password from a clean device, revoke all sessions, verify 2FA still yours.
3. **Minute 10–20: check what was changed, not just what was accessed:** forwarding rules, API keys and OAuth grants (the forgotten backdoors — P03 step 5), payout details on the rails (the BEC endgame), 2FA methods (an attacker who added their own device), and the domain's DNS. Access without change is a scare; change without notice is the loss.
4. **Minute 20–30: assess client exposure honestly:** did the attacker reach client data, client communications, or client systems? If yes, the disclosure obligations from P44's contract clauses apply — clients are told early, factually, and with the remediation already underway. The instinct to quietly fix first and mention never is the reputation-ending version of the incident.
5. **Minute 30–45: preserve the evidence before cleaning:** screenshots of the alerts, the forwarding rules, the session lists; export the audit logs where the platform offers them. You will need them for the client disclosures, the platform's fraud teams, and — where money moved — the bank's and police processes. Then clean.
6. **Minute 45–60: run the lost-device variant if that is the trigger:** remote wipe where configured, the disk encryption (P04) means the data is safe — verify rather than assume — revoke the device's sessions and tokens, and rotate every credential the device could reach (the password manager makes this a list, not an archaeology).
7. **The week after: the post-incident review** (P32's five questions, security edition): how did they get in, which control would have stopped it, which procedure changes, what gets added to the register (P67) and the quarterly access review. Every incident that changes nothing was survived, not learned from — and the same attack returns for the unpatched version of you.

**Quality bar:** incident card printed and current; containment in priority order within 10 minutes; changes (not just access) audited; client disclosure per contract; evidence preserved; review held within the week.

**Failure modes.** (a) **Cleaning before containing** — the malware removed while the attacker's session is still live. Counter: the priority order. (b) **The quiet incident** — client exposure un-disclosed, discovered later by the client. Counter: step 4's early-disclosure rule; the relationship survives competence-with-incident more often than silence-with-incident. (c) **No review** — the same phishing succeeds twice. Counter: step 7's procedure-change requirement.

---

## Evidence and sources

| # | Claim used in this file | Source | URL | Date |
| --- | --- | --- | --- | --- |
| S1 | NSSF Year 4 (Feb 2026): 6%+6% up to KES 108,000; max KES 6,480 each; Tier I first KES 9,000 | DoubleX employer guide | https://www.doublexsoftware.com/blog/nssf-shif-housing-levy-guide-2026 | 2026-11-01 |
| S2 | SHIF 2.75% of gross, min KES 300, no cap; remit by 9th; 2%/month late penalty; no employer match | Clay & Associates | https://clay-law.com/shif-nssf-employer-registration-kenya | 2026-06-25 |
| S3 | Housing Levy 1.5%+1.5%; 3% monthly late penalty; NITA KES 50/employee/month | Deefrent payroll guide | https://wearedeefrent.com/insights/shif-housing-levy-nssf-odoo-payroll-2026 | 2026-10-08 |
| S4 | NSSF/SHIF/AHL deductible before PAYE since 27 Dec 2024; personal relief KES 2,400 | JobInKenya deductions guide | https://jobinkenya.co.ke/career-advice/nssf-shif-housing-levy-explained | 2026-10-14 |
| S5 | Worked payslip: gross 100,000 → net 70,441.65; employer adds 7,550 | Deefrent (worked example) | https://wearedeefrent.com/insights/shif-housing-levy-nssf-odoo-payroll-2026 | 2026-10-08 |
| S6 | ODPC registration: mandatory unless turnover < KES 5M AND <10 employees; financial services always registered; certificate valid 24 months | DLA Piper Kenya | https://www.dlapiperdataprotection.com/index.html?c=KE&t=law | 2026-03-23 |
| S7 | Registration Regulations (LN 265/2021) controller/processor definitions | Kenya Law | https://new.kenyalaw.org/akn/ke/act/ln/2021/265/eng@2022-12-31 | 2022-01-14 |
| S8 | ODPC registration process, portal, 14-day issuance | ODPC FAQs | https://www.odpc.go.ke/faqs | 2024-02-17 |
| S9 | Freelance onboarding: named-user access, client-owned infrastructure, secrets never in source control | CodeItBro | https://www.codeitbro.com/blog/freelance-developer-checklist-first-client | 2026-08-18 |
| S10 | NIST small-business first actions: secure email first; password manager, domain, code host, payments; offline backup + tested restore; incident card | Soloop (NIST checklist) | http://www.soloop.io/blog/solopreneur-cybersecurity-checklist | 2026-11-04 |
| S11 | Security baseline: MFA on email/cloud/code/registrar; named owners; disk encryption; 24-hour offboarding | SpaceStack | https://spacestackworld.com/tools/minimum-security-baseline-small-teams-checklist | 2026-05-04 |
| S12 | Password manager options; 3-2-1 backups; GitHub 2FA mandatory; domain registrar stakes; token audits | pearpages | https://pearpages.com/blog/2026/08/02/your-personal-security-setup-passwords-2fa-recovery-and-backups | 2026-08-02 |
| S13 | BEC: verify payment changes via second channel; app-based 2FA vs push (prompt bombing); quarterly permission review | Tech O Dash | https://techodash.com/remote-work-security-for-freelancers-and-contractors | 2026-06-23 |
| S14 | Remote-work ten-check baseline (encryption, updates, firewall, SSH keys, lost-device plan) | Safeguard | https://www.safeguard.sh/resources/blog/remote-work-security-baseline-for-small-engineering-teams | 2026-10-18 |
| S15 | Freelancer asset inventory, quarterly access review, least-privilege client access | gruv.ai | https://gruv.ai/blog/guide-to-cybersecurity-for-freelancers | n.d. |
| S16 | Wise: ACH receive free, USD→KES ~0.35–2% all-in; wire receive USD 4–7 | paybillke USD payout guide | https://paybillke.com/guides/freelancer-usd-payout-guide-kenya-2026 | 2026-08-20 |
| S17 | Payoneer: 1% non-local receive, 2–2.5% conversion, $1.50 withdrawal; $29.95 inactivity fee (Kenya, since 23 Feb 2026, if <$6,000/12mo) | FreelanceSites Payoneer vs Wise | https://freelancesites.net/guide/payoneer-vs-wise-for-freelancers | 2026-09-12 |
| S18 | Deel contractor plan $49/mo employer-paid; withdrawal: Wise $0, local bank $0, cross-border $5, Payoneer 1% min $12, PayPal 2.5% | Deel help centre | https://help.letsdeel.com/hc/en-gb/articles/7338494928913-How-Contractors-Can-Withdraw-Money-From-Deel | 2026-09-04 |
| S19 | PayPal ~7–8% all-in; SWIFT KES 2,500–4,500 receive + 1–2% spread; M-Pesa holds KES only; CRS reporting of rail balances to KRA | paybillke alternatives guide | https://paybillke.com/guides/paypal-alternatives-freelancers-kenya-2026 | 2026-08-25 |
| S20 | Kenya taxes residents on worldwide income; TOT excludes management/professional fees; KRA PIN creates filing obligation | rateweb.africa | https://ke.rateweb.africa/getting-paid-from-abroad-freelancers-kenya | 2026-09-07 |
| S21 | Rail rankings: Wise gold standard, Payoneer marketplace backbone, Deel/Remote employer-covered, SWIFT for >$5k retainers, USDC <0.5%+spread | Remogrid | https://www.remogrid.com/blog/freelancing/international-payment-methods-for-kenyan-freelancers | 2026-10-17 |
| S22 | Kenya most straightforward payment environment in East Africa; Wise features complete for Kenyan residents; Equity/KCB USD accounts | Kolaborate Africa | https://www.kolaborate.africa/resources/articles/international-payments-african-freelancers-2026 | 2026-06-04 |
| S23 | ~70% of AI-agent users report time saved on specific tasks; 69% increased productivity; 17% team-collaboration gains | Stack Overflow 2025 survey | https://survey.stackoverflow.co/2025/ai | 2025 |
| S24 | AI coding assistant productivity evidence mixed; perceived gains stronger than objectively measured | Leipzig systematic review | https://sws.informatik.uni-leipzig.de/wp-content/uploads/2026/07/Productivity_of_Software_Developers_with_AI_tools_LitRev.pdf | 2026-07-28 |
| S25 | NSSF Haba Haba voluntary savings for the self-employed | JobInKenya (S4, same page) | https://jobinkenya.co.ke/career-advice/nssf-shif-housing-levy-explained | 2026-10-14 |
| S26 | Wise can pay directly to M-Pesa; onboarding pauses possible; mid-market rates | Remogrid (S21, same page) | https://www.remogrid.com/blog/freelancing/international-payment-methods-for-kenyan-freelancers | 2026-10-17 |

**Source quality note:** the statutory rates (S1–S5) are cross-checked across four independent 2026 publications and agree; the rail fees (S16–S21) are provider-published pricing summarised by secondary guides — re-verify against the provider's own pricing page before any rail decision (P38 step 7). The AI-productivity evidence (S23–S24) is genuinely mixed and is used here only for the working-agreement posture, not for any specific productivity number.

---

## Domain J — Operating system and professional practice (P73–P82)

### P73 - Write the quote anatomy (every proposal above KES 100,000)

**Trigger:** any proposal, quote, or rate conversation above KES 100,000 (P44's territory).
**Time:** 30-45 minutes per proposal.
**Steps:**
1. Open with the outcome in the client's words (P09's brief, mirrored back).
2. State the time-box and the fixed fee, anchored precisely (KES 487,500, never KES 500,000 - precise numbers read as calculated and negotiate down less). Hourly appears only as the fallback for genuinely unscoped work.
3. List what is explicitly out of scope (P09's in/out table, verbatim).
4. Offer exactly one optional add-on, priced separately and higher than feels necessary - its job is to make the primary option read as reasonable.
5. Close with payment terms from file 03 section 19: net stated, rail chosen by the client, 50% upfront where the client's size allows.
6. One page. No feature lists, no jargon, no hourly math shown.
**Evidence:** pricing-structure research (file 19 section 1) - time-boxed fixed fees outperform hourly; precise anchors resist negotiation; value framing compounds.
**Failure mode:** a two-column feature/price table. That is a vendor document, not a proposal.

### P74 - Answer the AI question honestly and commercially

**Trigger:** a client, prospect, or interviewer asks how AI is used in your work.
**Time:** 60 seconds.
**Steps:**
1. State the split without hedging: AI generates; I verify, test, and own every line that ships.
2. Name the verification layer concretely: tests written against the spec, review before every commit (P14, P30), the breaking-test-first debugging rule.
3. Turn it into the sale: raw AI output is unowned and unverified; what the client is buying is correctness you can prove and accountability that answers the phone.
4. Never claim all-human work and never hide the tooling. Both destroy trust when discovered; the honest answer sells.
**Evidence:** 2026 market research (file 19 section 2) - generation is commoditising; verification and accountability are the scarce assets (Octoverse AI-agent share; PwC AI premium).
**Failure mode:** the defensive answer ("oh, I barely use AI"). It signals obsolescence in the very skill the client is paying for.

### P75 - Run the flagship release gate (before every v-tag)

**Trigger:** any flagship project (file 13) about to tag a release.
**Time:** 60-90 minutes the first run; 20 once automated.
**Steps:**
1. Supply chain: SBOM generated and attached; SLSA provenance present and signed; OpenSSF Scorecard run and score recorded (>= 7.0 at v1.0).
2. Security: threat model updated for the changes in this release; gitleaks clean; OWASP ASVS-relevant tests green; SECURITY.md current.
3. Verification: full test portfolio green (unit, contract, e2e); eval suite run with numbers published to evals/RESULTS.md; failures.md updated with anything new the release cannot do.
4. Operations: /healthz and /readyz verified in staging; SLO dashboard shows the new surfaces; runbooks updated; rollback rehearsed for this release type and the previous artefact retained.
5. Documentation: README current (including "what this doesn't do yet"); DECISIONS.md has an entry for every architectural change in the release; release notes state what changed, why, and what was rejected.
6. Tag from a clean CI run; artefacts referenced by digest.
**Evidence:** the production-readiness canon (file 13 section 4); the six-question release checklist.
**Failure mode:** tagging from a laptop because "CI is slow." The provenance claim is the product; a laptop build voids it.

### P76 - Play a forming standard (the spec-position play)

**Trigger:** a flagship (F1, F2, F5) targets a gap in a protocol or standard that is still moving.
**Time:** 2-4 hours per engagement; ongoing at low intensity.
**Steps:**
1. Read the official roadmap and issue trackers; identify the exact gap the project addresses and quote the maintainers' own words.
2. Build the reference implementation against the current draft; keep the migration path to the final spec explicit in DECISIONS.md.
3. Open the spec discussion or issue on the standards repo with the implementation linked - visibility where the maintainers already look, framed as evidence not advocacy.
4. Publish the narrate-the-build post with the numbers (the eval results, the adoption metrics).
5. When the official spec lands: migrate in a tracked release within one quarter; the tooling investment carries; the position converts from proposer to reference implementer.
6. If a competing implementation consolidates the niche first: re-run the uniqueness filter (file 13 section 3) and decide pivot vs maintenance mode at the next gate review - never drift.
**Evidence:** the F1/F2/F5 specs in file 13; the MCP roadmap's own commit to the .well-known format.
**Failure mode:** building in private for months and announcing after the standard has settled. In forming standards, being early and public IS the strategy.

### P77 - Run the portfolio-menu selection (quarterly)

**Trigger:** each phase gate and annual review (and quarterly while any wave-2 project is active).
**Time:** 60-90 minutes.
**Steps:**
1. Re-score every menu project (F6-F9, file 20) against the ten-gate checklist (file 20 section 2) with CURRENT evidence - re-run the uniqueness check (G4) against this quarter's landscape, re-date the why-now (G5), re-check the substitute map (G3).
2. Score any NEW candidate ideas the same way before they enter the menu; a new idea enters only if it passes all ten gates with named evidence.
3. Select 0-2 projects onto the OSS-track hours for the coming period; two active flagships (wave 1 + wave 2) is the ceiling the maintenance covenant (file 13 section 4.7) allows.
4. Record the decision in the tracker's decision log: scores, citations, the pick, and what was declined and why.
5. Wire the covenant for anything selected; archive (do not delete) the specs of anything dropped - the spec is the asset, the re-score is cheap.
**Evidence:** file 20 sections 2 and 7; the menu mechanism.
**Failure mode:** selecting on enthusiasm, or letting a dead project keep its weekly hours out of sunk-cost loyalty. The scores decide; the log remembers.

### P78 - Run the launch playbook (every flagship major release)

**Trigger:** any flagship project's first public release or a major milestone release.
**Time:** the launch week; preparation starts two weeks earlier.
**Steps:**
1. Two weeks out: the hero demo is built and rehearsed (the demo is the launch - file 20 section 8.1); README passes the landing-page checklist (one-line pitch, visual above the fold, quickstart that works first try, examples, license, good-first-issues, topics, social preview).
2. Assets: the 30-60 second demo video, the per-channel posts (HN = the specific claim with the number; Reddit = the community's framing; X = the demo; Product Hunt for consumer-facing releases).
3. Launch window: Tuesday-Thursday, 12:00-17:00 UTC (the researched window).
4. The 72-hour rule: staff every comment; each recurring question becomes a docs fix, then a release note, then a post. The flywheel, not the spike, is the growth.
5. Publish the narrate-the-build post per milestone: dead ends, the boundary found, the before/after, the numbers with method.
6. Never game the stars: no paid or automated starring (the ICSE 2026 finding - short boost, lasting liability, policy violation). Track installs, cloners, contributors, deployments.
**Evidence:** file 20 section 8 (launch-day diffusion data, zerobrew post-mortem, OpenLore/Corsair case data).
**Failure mode:** the launch post with no demo, posted at the wrong hour, with a quickstart that fails - the three ways launches die in the first impression.

### P79 - Run the engineering workflow (every code change)

**Trigger:** any code task in any repository.
**Time:** continuous; the ceremony cost is minutes.
**Steps:**
1. Pick the issue (1-3 lines + acceptance criteria). Create it via the GitHub MCP if it does not exist.
2. Branch: type/slug-issue# from up-to-date main (feat/, fix/, docs/, chore/). One branch per task; separate worktrees for parallel sessions.
3. Implement with tests; conventional commits throughout.
4. Open the PR with the template filled (What / How / Evidence / checklist), Closes #N, target <=400 changed lines.
5. Cooling-off self-review: minimum 30 minutes later (ideally next morning), run /self-review - read the full diff as a stranger, post severity-labeled findings, fix, re-run.
6. Merge: squash, after required checks pass (lint, typecheck, build, test). The human clicks merge; agents never do.
7. Branch deleted; board shows Done (automated); release-please maintains the release PR.
**Evidence:** file 21 sections 2 and 4; file 22 sections 4-5.
**Failure mode:** pushing straight to main "just this once", or reviewing your own PR in the same sitting it was written.

### P80 - Run the weekly PM cycle (every week)

**Trigger:** Monday plan; daily standup; Friday retro + status report.
**Time:** ~10 min Monday + 3 min/day + 20 min Friday.
**Steps:**
1. Monday (/plan-week): fill Ready to 5, pick 1-3 goals, capacity-check (hours x 0.7 focus factor; 1 point = 4h; commit ~7 points).
2. Daily (/standup): the 3-line artifact - shipped yesterday, today's Doing card, blockers - into the daily note.
3. During the week: WIP limits enforced (Doing 1, Waiting 3, Review 3, Ready 5); blocked work is Waiting, never Doing; cards sized 15/25/45/90 minutes.
4. Friday (/weekly): retro (shipped / slowed me down / changes) + status report assembled from live data + velocity recorded.
5. Monthly (/retro-monthly): goals review, board cleanup (close >90-day backlog items), risk register refresh (score >=12 gets a board task), backup-restore drill, access review, metrics into the tracker.
**Evidence:** file 21 section 3; file 22 section 5.
**Failure mode:** planning as procrastination (Monday >10 min), or the retro skipped two weeks running - the velocity data goes blind exactly when it matters.

### P81 - Run the client pipeline (every client engagement)

**Trigger:** lead in, engagement out.
**Time:** stage-dependent; transitions recorded same day.
**Steps:**
1. Qualify: intake form + 20-minute check (goal, scope, timeline, budget range asked directly, decision-maker). Output: proceed / decline / one missing fact.
2. Discovery (30-45 min): open 2 min, discover 20-25 (11-14 questions, listen ~54%), clarify 5-10 (say it back), close 5 (next step with a date). Notes into the CRM same day.
3. Scope map then proposal within 1-2 days: outcome, deliverables, acceptance checks, client dependencies, exclusions -> the seven-section proposal with exclusions prominent.
4. Contract: plain-language clauses per file 21 section 5.3, professionally reviewed once, reused; 50% deposit standard.
5. Onboarding: agreement confirmed in writing -> e-sign -> deposit invoiced same day -> structured intake (never passwords in forms) -> access in one list -> kickoff from a decision agenda -> written recap.
6. Delivery: milestones with acceptance criteria on the board; invoices at the contract's trigger; short progress report per milestone; time tracked even on fixed price.
7. Offboarding: files + access transfer + handoff note -> signoff -> CRM closeout with lessons -> feedback + referral ask. Unpaid balances stay visible.
**Evidence:** file 21 section 5 (all stages carry their dated sources).
**Failure mode:** absorbing scope changes without the change-control clause, or letting the pipeline update wait "until the work settles".

### P82 - Run the device sync and shutdown ritual (daily)

**Trigger:** start of day and end of work day.
**Time:** 10 min morning + 5 min shutdown.
**Steps:**
1. Morning: GitHub Project -> fill Ready; pick the Doing card; Super Productivity day plan (timebox per card sizing); 3-line standup (/standup); start the timer.
2. During: captures to Microsoft To Do (personal) or GitHub mobile (work); Waiting cards get blockers noted; the timer reflects reality.
3. Shutdown (/shutdown): finished work to Done; Waiting notes written; tomorrow's first card picked; timer stopped; Super Productivity syncs (WebDAV/Syncthing); ActivityWatch has been recording passively throughout.
4. Weekly additions: Super Productivity worklog into the status report; ActivityWatch merged PC+Android view into the monthly review.
5. Hygiene: one sync service per vault, ever; .obsidian/ and .stfolder/ ignored; the separate git backup job runs on the PC; quarterly restore drill proves the backup.
**Evidence:** file 21 section 7 (tool evidence dated); file 22 section 5.
**Failure mode:** the phone becoming a parallel system instead of a satellite, or two sync services stacked on one vault folder.
