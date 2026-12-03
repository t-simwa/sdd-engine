# 17 — The gap-closure audit: what the Route A plan was missing, and what was added

## Direct answer

The Route A plan (files 00–15) was audited against a full checklist of what a ten-year, zero-to-US$1m-net-worth plan for a 29-year-old Kenyan software developer must contain. The audit's verdict: the plan's *spine* — phases, gates, sales system, delivery discipline, money rules, product method, hiring, investing — is complete and internally consistent, and nothing structural needs to change. But eleven material gaps existed at the level of *specific, executable detail*, concentrated in four domains the plan treated too lightly: personal digital security, Kenyan statutory compliance at the moment of hiring, the payment-rail fee stack and its reporting reality, and the operator's own health and records discipline. All eleven are now closed: eight new procedures (P39, P40, P44, P72, and the security, payroll, rail-operations, and access-review procedures among P02–P04, P38, P43, P69–P70) were added to the SOP library (file 16), each of files 01–15 now carries an index table mapping its activities to procedures, and this file documents every gap with its evidence. The single most consequential finding: **the plan had no security baseline at all** — a solo operator handling client payments infrastructure with no password-manager mandate, no 2FA discipline, no backup-restore test, and no fraud protocol was the largest unpriced risk in the entire ten-year plan, and it is now a first-week procedure (P02–P04) with an incident-response runbook (P72).

## How this audit was run

1. **Inventory:** every heading in files 00–15 was extracted (765 headings across 16 files) and classified into domains — foundation, portfolio, sales, delivery, money, pricing, product, people, risk, health, tracking, mindset.
2. **Coverage check:** for each domain, the question asked was not "is this mentioned?" but "could someone execute this activity on a Monday morning knowing exactly what to do?" — the difference between coverage and executability is where most plans fail.
3. **External completeness research:** three research streams (statutory compliance 2026, security/SOP best practice, payment rails) were run against current sources to find what the plan's original research never surfaced — full source table at the end of this file.
4. **Closure:** every confirmed gap was converted into a numbered SOP procedure (file 16) rather than prose advice, and indexed from the phase files, so that closure means executability, not acknowledgement.
5. **What was deliberately not changed:** the phase structure, the gates, the numbers, the sales and product methods — the audit found no evidence that any of these are wrong; it found activities inside them that were under-specified.

## What the plan already covers (verified, not assumed)

Before listing gaps, the record should show what the audit checked and found sound, because the temptation in any audit is to manufacture findings:

- **Phase architecture and gates** — 12 phases, each with purpose, binary gate criteria, entry/exit conditions, SMART goals, kill criteria, and contingency logic (files 01–12 section 1–3, section 13). Verified complete and consistent.
- **Sales system** — prospecting, five channels ranked, scripts for WhatsApp/email/LinkedIn/in-person, discovery structure, one-page proposal, follow-up cap, objection handling, referral engineering, pipeline review with volume rules (files 01–03 section 9–10, section 15–17; file 05 section 17, section 20). Executable as written.
- **Delivery method** — kickoff, weekly updates, change requests, handover, post-mortem, case studies (file 02 section 18–19). Executable.
- **Money architecture** — the four numbers, buffer arithmetic with three budgets, investment policy written before deployment, Kenyan tax calendar, retainer economics, revenue-concentration modelling, monthly close (file 04 section 14–20). Executable; the tax calendar's specific 2026 rates were the one under-specified element (Gap 2).
- **Foreign transition** — proof pack, foreign screening, contract checklist, FX timing, async standards, failure modes of the first foreign month (file 03 section 14–21). Executable; the rail-fee specifics were under-specified (Gap 4).
- **Product method** — discovery without pitching, commitment test, smallest-version scoping, sell-before-finished, launch, churn interviews, four metrics, the week-91 decision (files 07 section 14–25, 09 section 11). Executable and unusually disciplined.
- **People** — subcontractor system, first hire with scorecard, 30-60-90, delegation ladder, manager hire, org design, governance (files 06–10 relevant sections). Executable; the statutory payroll numbers were missing (Gap 2).
- **Longevity** — diversification, estate, succession, the decade's allocation, the "what the plan cannot do" honesty (file 12). Complete.
- **Tracking and mindset** — the vault, twelve metrics, evidence log, decision log, anti-tracking rule; the seven rules and five failure modes (files 14–15). Complete and genuinely good.

The gaps below are therefore additions at the detail level, not corrections of the plan's direction.

## Gap 1 — Personal digital security baseline (the largest gap)

**What the plan had:** nothing. Files 01–15 contain no security procedure of any kind — no password-manager mandate, no 2FA standard, no device encryption requirement, no backup discipline beyond the vault, no fraud protocol, no incident response. The word "security" appears in delivery contexts (client systems) but never about the operator's own attack surface.

**Why it matters more than it looks:** the Route A operator is, by design, a single person holding (a) client payment-system credentials (the specialisation is M-Pesa and payments integrations), (b) foreign-client contracts and banking details, (c) the plan's entire financial record-keeping, and (d) by year three, payroll for employees. Business email compromise — attackers impersonating clients or vendors to redirect payments — is identified in current guidance as one of the most damaging attacks on freelancers specifically because they manage invoices and payment details alone. A single successful wire-redirect or mailbox takeover in Phase 3 could erase a quarter of income and, worse, the client trust that the whole plan compounds on. The plan insured against income interruption (buffer) but not against the attack that converts trust into loss directly.

**The evidence base (retrieved):**
- NIST's small-business security guidance, as operationalised for solo operators: secure the primary email first because it resets everything; protect the password manager, domain registrar, code host, payments, and cloud accounts with passkeys or authenticator apps; keep one backup copy disconnected from the computer and *test restoring it*; write the incident card before anything goes wrong (Soloop's NIST checklist, 2026-11-04).
- The minimum-baseline checklists converge on the same controls: MFA on email, cloud, code hosting, domain registrar and payroll as non-optional; hardware keys or app MFA for the 3–5 highest-risk accounts; full-disk encryption on every device holding client data; named human owners for every critical account; offboarding revocation within 24 hours (SpaceStack, 2026-05-04; Safeguard's ten-check remote baseline, 2026-10-18).
- Credential discipline: a password manager is non-negotiable, 20+ character unique passwords, the vault itself 2FA-protected with a printed recovery kit; GitHub 2FA is mandatory for contributors; personal access tokens and OAuth grants are the classic forgotten backdoor and need scheduled audits; the domain registrar is among the highest-stakes accounts because losing it loses the recovery email for everything else (pearpages, 2026-08-02).
- Freelancer-specific practice: separate business and personal accounts completely; verify any payment-detail change through a second, pre-established channel without exception; prefer code-entry authenticator apps over push approvals because of prompt-bombing; review shared-folder permissions quarterly; back up client work with an offline copy and test recovery (Tech O Dash, 2026-06-23); maintain an asset inventory and a quarterly access review with least-privilege client access (gruv.ai).

**What was added:** P02 (core account set with dependency order and 2FA-at-creation), P03 (password manager and credential discipline with monthly audit), P04 (3-2-1 backups with quarterly tested restore and the disaster card), P39 (the BEC payment-verification protocol), P72 (the incident-response first hour), and the security rows in P65's monthly close and P67's risk register. The phase files' Week 1 now indexes to these procedures directly.

**Residual risk after closure:** the baseline is deliberately minimal — it is what one person can maintain in under two hours a month. It does not address client-side breaches, supply-chain compromise of dependencies, or targeted attacks; those enter the risk register (P67) as accepted risks with monitoring indicators, which is the honest treatment at this scale.

## Gap 2 — The 2026 statutory numbers for the first hire (and the self-employed's own obligations)

**What the plan had:** file 08 correctly identified that the first hire triggers payroll obligations and named them (PAYE, NSSF, SHIF, Housing Levy), and file 04's tax calendar listed filing dates. What it lacked: the actual 2026 rates, caps, deadlines, and penalties — the numbers a first payslip is computed from. A plan that says "run payroll" without the rates leaves the operator to assemble them under time pressure from whatever the search engines surface, which is exactly how the classic errors happen.

**The evidence base (retrieved, cross-checked across four independent 2026 publications):**
- **NSSF Year 4** (effective 1 February 2026): 6% employee + 6% employer on pensionable pay up to KES 108,000. Tier I on the first KES 9,000 (KES 540 each); Tier II on KES 9,001–108,000 (up to KES 5,940 each); maximum KES 6,480 each, KES 12,960 combined. Year 3's limits (KES 8,000 / 72,000, max KES 8,640 combined) ended 31 January 2026 — payslips still on Year 3 values underpay and misallocate tiers. Tier II can be contracted out to an approved private scheme with RBA approval (DoubleX 2026-11-01; Deefrent 2026-10-08; PwC tax summaries 2026-07-17).
- **SHIF** (replaced NHIF October 2024): 2.75% of gross monthly salary, minimum KES 300, no upper cap; employee-deducted, employer remits by the 9th; no employer match. Late remittance: 2% of the outstanding per month, and — the clause that changes behaviour — employees with unpaid contributions may be unable to access SHIF services until dues are settled (Clay & Associates 2026-06-25; PwC).
- **Affordable Housing Levy:** 1.5% employee + 1.5% employer, no cap, remitted by the 9th working day; late payment 3% per month (Deefrent; KRA notice).
- **NITA levy:** KES 50 per employee per month, employer only (DoubleX; g-amini).
- **PAYE interaction:** NSSF, SHIF, and AHL are all deducted before PAYE is computed (since 27 December 2024), with KES 2,400 monthly personal relief. Worked check: gross KES 100,000 → NSSF 6,000 → SHIF 2,750 → AHL 1,500 → taxable 89,750 → PAYE before relief 21,708.35 → PAYE 19,308.35 → net 70,441.65; employer additionally pays 7,550 (NSSF 6,000 + AHL 1,500 + NITA 50) (Deefrent worked example; g-amini's identical arithmetic).
- **Self-employed obligations:** NSSF Haba Haba exists for voluntary self-employed contributions; SHIF applies to all Kenyan residents including the self-employed — the plan's Phase 1–3 operator is not outside this system (JobInKenya 2026-10-14).

**What was added:** P43 (run payroll) embeds the full 2026 rate stack, the test-payslip verification method, the true-cost-of-employment arithmetic (~7.5% employer additions on top of gross), the 9th-of-month remittance discipline, and the penalty asymmetries (the SHIF one harms the employee directly). P05 (KRA registration and the tax calendar) and P35 (set-aside) were extended to cover the self-employed's own SHIF/NSSF-Haba-Haba obligations from Phase 1, not just the incorporated era.

**Residual risk:** rates change each February (NSSF's phased schedule) and via legislation; the procedure mandates re-verification against official notices every February and before the first pay run of any year, and the figures above are dated to their sources.

## Gap 3 — Data-protection registration (ODPC) and the DPA 2019 obligations

**What the plan had:** file 10 section 15 covers "legal and IP hygiene" (contracts, IP assignment, licences) but never mentions the Data Protection Act, 2019, registration with the Office of the Data Protection Commissioner, or the controller/processor distinction — despite the plan's specialisation (payments systems) putting the operator's work in the vicinity of the "provision of financial services" category, for which registration is mandatory regardless of size.

**The evidence base (retrieved):**
- Section 18 of the Data Protection Act, 2019 and the Registration Regulations (LN 265/2021) require data controllers and processors processing personal data of data subjects in Kenya to register with the ODPC; registration is via the online portal, the certificate issues within 14 days of satisfaction, and is valid 24 months, renewable (ODPC FAQs; Kenya Law; DLA Piper, 2026-03-23).
- The exemption: a controller or processor with annual turnover or revenue below KES 5 million AND fewer than 10 employees is exempt from *mandatory* registration — but the exemption falls away entirely for listed purposes including provision of financial services, credit, gambling, education, health, property management, and direct marketing (DLA Piper; ODPC).
- The controller/processor distinction is definitional and consequential: a processor processes on a controller's instruction under contract without decision-making power over purpose and means; controllers determine purpose and means (Kenya Law, LN 265/2021 reg. 3). Client project work typically makes the operator a processor; the operator's own client records make them a controller. Warranting the wrong role in a contract is a self-inflicted breach.

**Why the gap was material:** the plan's trajectory crosses the exemption's turnover threshold (KES 5M ≈ US$38,760) during Phase 4–5 by design — the plan *schedules* crossing it. A compliance obligation that the plan's own success triggers, and which the plan never mentions, is a textbook gap. Additionally, from Phase 3 onward, foreign and corporate clients increasingly include data-processing terms in contracts; an operator who cannot classify their own role answers those clauses badly.

**What was added:** P44 (register with the ODPC and maintain DPA compliance) — the exemption test with its written answer, the registration procedure with the 24-month renewal diary, the per-engagement controller/processor classification, the minimum-viable compliance set (purpose limitation, security, deletion, data-subject requests), the one-page data-handling policy (which also becomes a sales asset in client security reviews), and the contract-flow requirements (DPAs, subcontractor confidentiality, breach-notification lines). P25 (onboarding) and P59 (subcontractor brief) reference it.

**Residual risk:** enforcement practice against small consultancies is evolving; the procedure treats registration as cheap insurance and good client hygiene rather than as a prediction about enforcement, which is the defensible posture either way.

## Gap 4 — The payment-rail fee stack and its reporting reality

**What the plan had:** file 03 section 19 works the FX-and-cash-timing arithmetic and file 04 section 12 handles multi-currency money — but neither names the actual rails, their 2026 fee structures, the decision rules for routing a given payment, or the reporting environment (CRS) the rails operate in. The wealth brief (the plan's parent document) established *that* hard-currency income matters; the plan never specified *how* it should arrive.

**The evidence base (retrieved):**
- **Wise** is the cost winner for direct client payments: receiving USD via ACH is free, USD wires cost roughly $4–7 to receive, conversion runs at the mid-market rate plus a fee — roughly 0.35–2% all-in for USD→KES in 2026 depending on corridor and size; no separate withdrawal fee to Kenyan banks; Wise can pay out directly to M-Pesa (paybillke, 2026-08-20 and 2026-08-25; Remogrid, 2026-10-17).
- **Payoneer** is the marketplace default (Upwork's flows route through it) but costs more: ~1% to receive into a non-local-currency account, 2–2.5% conversion margin, $1.50 withdrawal fee, and — the trap — a $29.95 annual inactivity fee that applies in Kenya since 23 February 2026 when 12 months pass without $6,000 received (FreelanceSites, 2026-09-12; BizStack Africa, 2026-10-18).
- **Deel** costs the contractor nothing directly (the $49/month contractor plan is billed to the hiring company) and offers $0 withdrawals to Wise or local banks; its value is the compliance paper trail, and it is the right rail exactly when the client runs contractor management (Deel help centre, 2026-09-04; paybillke).
- **SWIFT** wires to Kenyan banks cost KES 2,500–4,500 to receive plus 1–2% FX spread — sensible only for single transfers above roughly $2,000–5,000; **PayPal** runs ~7–8% all-in via the Safaricom service — a last resort whose cost must be priced into the quote (paybillke; Remogrid).
- **The reporting reality:** Kenya taxes residents on worldwide income regardless of rail; Wise and Payoneer balances above thresholds are reportable to KRA under the Common Reporting Standard; a KRA PIN creates an annual filing obligation even with zero income; Turnover Tax applies to KES 1M–25M turnover but KRA's own guidance excludes management and professional fees — a facts-and-circumstances question worth an accountant's hour (paybillke; rateweb.africa, 2026-09-07).
- **Operational traps:** M-Pesa holds KES only (every USD lands in a USD-capable account first); platform account reviews can freeze rail balances without warning, so rails should hold transit money, not savings; onboarding pauses on some rails happen periodically (Remogrid; Kolaborate, 2026-06-04).

**What was added:** P08 (set up the rails) now carries the fee table with verification dates and the decision rules (Wise for direct, Payoneer for marketplaces, Deel for contractor-managed, SWIFT for large singles, PayPal priced-in last resort); P38 (operate the rail) adds the net-of-fees quoting rule, the conversion schedule, the CRS operating assumption, the inactivity-fee and account-review traps, and the quarterly re-verification; P40's evidence pack makes monthly rail CSV exports part of the KRA record; P34's close now includes a fee-leakage check (fees should sit at 1–2% of inflows; 5% means a wrong rail was used).

**Residual risk:** fees change frequently; the table is dated and re-verified quarterly by procedure. The figures above are from August–October 2026 publications and should not be quoted from memory a year later.

## Gap 5 — The fraud protocol (business email compromise)

**What the plan had:** nothing. The plan's sales and delivery procedures are meticulous about money flowing *in*, and silent about the attack class that redirects money in flight.

**Why it matters:** freelancers are structurally exposed to BEC — they move invoices and payment details over email and WhatsApp, alone, with no finance department to cross-check. The attack is cheap to run and devastating to land: a single redirected payment in Phase 3 (US$2,500 invoices) or Phase 6 (US$5,000 months) is a material fraction of annual savings. The 2026 guidance is unambiguous that the verification habit is the single highest-value defence (Tech O Dash, 2026-06-23), and that it must apply symmetrically — to requests that claim to come from your clients *and* to requests about your own outflows.

**What was added:** P39 — the payment-verification protocol: every payment-detail change verified through a second, pre-established channel (never the requesting one); the three pressure markers (urgency, secrecy, plausible change-reason); the freeze-on-doubt default with its asymmetry argument (a delayed legitimate payment costs an apology; a wire to a fraudster is usually unrecoverable); the onboarding briefing that makes the protocol routine rather than insulting; and the surrounding hardening (forwarding-rule checks, transaction alerts, code-entry 2FA). P72's incident response covers the post-event version.

**Residual risk:** social engineering defeats procedures through urgency in the moment; the protocol's defence is that the *default* is freeze-and-verify, and the asymmetry argument is written into the procedure so the exception requires a conscious, logged decision.

## Gap 6 — Backup and disaster-recovery discipline

**What the plan had:** file 14's vault and the tracking system — but no backup architecture, no restore testing, and no disaster card. The plan assumed the cloud implicitly without specifying the 3-2-1 discipline or, critically, the tested-restore requirement.

**Why it matters:** the plan's entire memory — the evidence log, the decision log, the client archives, the tax evidence pack (P40) — lives in systems the operator controls. A laptop death, ransomware event, or account compromise in year three destroys not just work but the audit trail that the tax position (P37–P40) and the client relationships depend on. The NIST-aligned guidance is specific that the backup discipline includes a copy disconnected from the computer *and a tested restore* — untested backups are the failure mode that surfaces exactly when needed (Soloop/NIST, 2026-11-04; pearpages' 3-2-1 treatment, 2026-08-02).

**What was added:** P04 — the 3-2-1 system (working copy, versioned cloud copy, weekly offline copy on a disconnected encrypted drive), the data classification step (code, client deliverables, tax records, vault, configurations), the quarterly three-file restore test with logged results, the printed disaster card (restore order: credentials → code → client data), and the encryption requirement for anything leaving the operator's control. P44's data-handling policy references it for client-data placement.

**Residual risk:** discipline decay — the offline copy that stops being weekly. The quarterly restore test is the tripwire: a missed test reveals a dead backup routine before it reveals a dead backup.

## Gap 7 — The AI-tool leverage policy

**What the plan had:** nothing explicit. The plan was written into an environment where AI coding assistants are default equipment, and it neither banned nor governed them — which meant their use would be governed by habit, the least reliable governor.

**The evidence base (retrieved):** the honest picture is mixed. The Leipzig systematic review (2026-07-28) found reported effects often positive but stronger in perceived than objectively measured results, and concluded the evidence does not yet support simple, context-independent productivity claims. The Stack Overflow 2025 survey found ~70% of agent users agreeing agents reduced time on specific tasks and 69% reporting increased productivity — but only 17% reporting team-collaboration improvement, and the gains are personal-efficiency-shaped. The correct inference is not "AI is magic" or "AI is hype" but: **the gains are real for well-specified, verifiable work and unreliable at the edge of competence** — which is exactly the boundary a solo operator needs to draw deliberately.

**Why the gap was material:** the plan's economics assume a certain output per hour (the rate arithmetic, the estimate-to-actual discipline). An ungoverned tool that sometimes doubles output and sometimes plants subtle defects is a variance amplifier on the plan's most important number. And the client-data question (what enters a tool whose retention settings you have not checked) intersects directly with P44's obligations.

**What was added:** P14 — the AI-assistant working agreement: the leverage position stated with the evidence; the role assignment (boilerplate, scaffolding, migrations, drafts, explanations — for the assistant; architecture, security-sensitive code, client-money paths, and the final read — for the operator); the no-unreviewed-merge rule; the verify-claims rule (model output is a claim, not a source — the evidence-log habit applied to machines); the client-data-in-prompts prohibition with the retention-settings check; the measured self-experiment (a month of tracked speed/rework with and without heavy use); and the quarterly tool-list re-approval inside the access review.

**Residual risk:** the evidence base will move fast; the procedure's quarterly review is the update mechanism, and the measured self-experiment (step 6) outranks any external study for the operator's own numbers.

## Gap 8 — Health insurance and income protection for the operator

**What the plan had:** file 12 section 20 addresses health and time at the decade level ("health, time, and the cost of the last mile"), and the buffer (file 04) protects income interruption. What it never specified: the operator's own health cover in Phases 1–4 — the sole-trader years before any employer scheme exists — even though SHIF registration applies to all Kenyan residents and the plan's arithmetic treats a health event as an unpriced tail risk.

**Why it matters:** the plan's most valuable asset is a healthy operator with ten years of runway; a health event without cover in Phase 2 converts directly into buffer raiding (P68's red tier) at the exact moment income is least resilient. The statutory system (SHIF at 2.75% of gross, or the minimum KES 300 for low earners) provides the base layer; the plan's own income trajectory (KSh 150k/month by end of Phase 2) makes a private top-up cover a rational, small line item that was simply never budgeted.

**What was added:** P69 (health, sleep, burnout) now carries the cover requirement — SHIF registration as a self-employed contributor from Phase 1 (the Haba Haba voluntary NSSF pension sits here too), private top-up cover budgeted from the Phase 3 income level, and the explicit statement that medical and mental-health consultations are plan infrastructure in the same category as the accountant hour. P05's tax calendar and P35's set-aside were checked to confirm they handle the self-employed SHIF contribution without amendment.

**Residual risk:** private-cover pricing in Kenya varies widely and was not researched to quote level; the procedure mandates getting two quotes at the Phase 3 gate rather than embedding a number that would date badly.

## Gap 9 — Early retirement savings (the decade-long compounding the plan leaves late)

**What the plan had:** file 04 section 15 writes the investment policy at month 9–12 and file 12 handles the decade's allocation — but the retirement-specific vehicle question (NSSF Haba Haba voluntary contributions, private pension schemes with RBA approval, their tax treatment) was never addressed, and the default trajectory invests everything into the generic policy portfolio.

**Why it matters:** two reasons. First, tax: retirement contributions receive favourable treatment within limits, and the plan's own PAYE arithmetic (P43) shows pension contributions as deductible — the self-employed equivalent is free money the plan wasn't collecting. Second, structure: Tier II NSSF contributions can be contracted out to an approved private pension scheme with RBA approval (the 2026 employer finding, P43) — meaning the incorporated-era operator can direct mandated savings into a vehicle they choose, a decision that should be made deliberately at the hire, not discovered at 60.

**What was added:** P70 (the annual net-worth and allocation review) now includes the retirement-vehicle line: Haba Haba contributions from Phase 1 (small, habitual), the pension-scheme decision at incorporation or first hire (with the accountant hour confirming current treatment), and the annual check that retirement savings are growing as a distinct line rather than dissolving into the general portfolio. The wealth brief's compounding arithmetic applies unchanged — the gap was only that the plan never gave retirement its own named lane.

**Residual risk:** pension tax treatment and RBA rules change; the annual accountant hour (P05 step 6) is the re-verification point, and no figure in this gap should be relied on without that year's check.

## Gap 10 — Client offboarding and the quarterly access review

**What the plan had:** onboarding (P25's checklist, file 02 section 18.1) and handover (P31) — both strong. What it lacked was the *reverse* discipline: revoking the operator's access to client systems when engagements end, and periodically auditing the access the operator *holds* across all clients and tools.

**Why it matters:** two directions of the same hole. Outbound: an operator who still holds production access to a former client's payment system is a liability the client didn't agree to carry, and a standing temptation-to-error; the professional standard (and several clients' security reviews) expect revocation at engagement end. Inbound: the operator's own access sprawl — the old contractor's repo access, the abandoned tool's OAuth grant, the ex-subcontractor's vault folder — accumulates silently and is exactly what the baseline checklists target with quarterly reviews and 24-hour offboarding revocation (SpaceStack, 2026-05-04; gruv.ai's quarterly access review; Safeguard's leaver process, 2026-10-18).

**What was added:** P31 (handover) now includes the access-revocation confirmation in both directions — the operator's access to client systems is surrendered and confirmed in writing as part of the handover package. P72's quarterly access review (referenced from P02 step 6, P65 step 4, and P14 step 7) runs the full inventory: every account, every client system still held, every OAuth grant, every AI tool's access, every subcontractor's rights — with revocation as the default and renewal as the justified exception. The 24-hour revocation standard applies to any departing subcontractor or employee.

**Residual risk:** none material — this gap was pure discipline debt, and the procedures make the discipline cheap.

## Gap 11 — Records hygiene as a standing system (the KRA evidence pack)

**What the plan had:** file 04's tax calendar and the monthly close — but the *record-keeping system* underneath (invoice numbering, receipt capture, rail exports, retention) was implicit rather than built. The plan's research briefs modelled evidence discipline for claims; the plan never gave the operator's own tax records the same treatment.

**Why it matters:** the difference between a one-hour audit response and a two-week panic is entirely a records question. Kenya's requirements (worldwide-income declaration, the TOT/income-tax regime question, CRS-visible rail balances) mean the operator's financial records will eventually be examined by someone — the plan's choice is only whether that examination finds a system or an archaeology project.

**What was added:** P40 — the evidence pack: the folder structure (invoices/receipts/rail-exports/bank/mpesa/tax/contracts, per year), same-day receipt capture, monthly rail CSV exports, the unbroken invoice register (sequential numbering, cancellations marked, never reused), the business/personal separation with in-month annotation of any mixing, the 15-minute monthly pack check inside the close, and five-year retention. P33 (invoicing) and P34 (reconciliation) reference it as their filing destination.

**Residual risk:** none material; the gap was specification, and the specification now exists.

## What was checked and deliberately left alone

The audit examined and explicitly passed (with reasoning, so future audits don't re-litigate):

- **The phase structure and gate binary-ness** — the gates are the plan's integrity mechanism; no evidence supported softening them.
- **The sales volume rules and channel rankings** — consistent with the plan's own conversion data model and the Kenya-market reality the research briefs established.
- **The product method's no-pitching discovery and commitment test** — stricter than common practice and correct; the audit's only note is that P51–P52 now make the discipline executable rather than aspirational.
- **The buffer-before-investing sequence** (file 04 section 14's "why the buffer comes before investing") — correct and now enforced by P68's tier mechanics.
- **The "deliberately does not contain" list** (file 00's closing section) — the plan's stated exclusions (e.g., no get-a-job pathway, no migration route detail) remain intentional; this audit added nothing that contradicts them. The gaps closed here are all *inside* the plan's declared scope.
- **The word counts and file structure** — the 16 files' organisation (00 index, 01–12 phases, 13 projects, 14 tracking, 15 mindset) is sound; the two new files (16, 17) extend it without disturbing it.

## Conflicting evidence and honest limitations

1. **Rail fees are a moving target.** The Wise/Payoneer/Deel figures are from provider-published pricing as summarised by four secondary guides (August–October 2026); providers revise fees frequently, and Payoneer's inactivity-fee trigger is described slightly differently across its own pages. The procedures mandate quarterly re-verification against the providers' own pricing pages; the figures in this file are anchors, not constants.
2. **The AI-productivity evidence is genuinely unsettled.** The systematic review's finding (perceived gains stronger than measured) means any specific productivity percentage would be theatre. The procedures therefore encode a *posture* (review everything, measure yourself) rather than a number — the honest treatment.
3. **Statutory rates are dated to February 2026 / verified October–November 2026.** NSSF's phased schedule moves each February; legislation can move SHIF and the levies. The February re-verification ritual (P43 step 2) is part of the closure, not an afterthought.
4. **The ODPC exemption boundary is a facts-and-circumstances question.** Whether a payments-focused consultancy's processing falls under the always-register "financial services" category is not settled by the regulations' text alone; the procedure requires the written accountant answer (P44 step 1) and treats registration as cheap insurance if ambiguous.
5. **No Kenyan source was found for private health-cover pricing at the plan's income levels** — Gap 8's closure mandates quotes at the Phase 3 gate rather than embedding a number. This is a deliberate incompleteness, logged as such.
6. **The audit's own scope limit:** it assessed completeness against the plan's stated goal (Route A to US$1m net worth in ten years) and the operator's stated context. It did not re-audit the underlying market data (that was the research briefs' job, with their own confidence statements), and it did not attempt to quantify the plan's probability of success — no honest audit can.

## Confidence statement

**High confidence:** the eleven gaps are real (each verified against the plan's actual text, not memory); the statutory figures are cross-checked across four independent 2026 publications; the security baseline reflects convergent current guidance (NIST-derived checklists from three independent sources agreeing on the control set); the rail decision rules follow directly from the fee arithmetic.

**Medium confidence:** the rail fee *magnitudes* (moving targets, secondary-source summarised); the ODPC exemption interpretation for this specific consultancy profile.

**Low confidence / explicitly open:** private health-cover pricing (unresearched, deferred to the Phase 3 gate with quotes); the long-run behaviour of AI-assistant economics (the posture is robust, the numbers are not).

**What would change this assessment:** a February 2027 statutory notice changing NSSF/SHIF rates (updates P43, not this audit's structure); a provider fee restructuring (updates P38's table); ODPC enforcement guidance clarifying the financial-services category (updates P44's step 1).

## Sources

| # | Claim | Source | URL | Date |
| --- | --- | --- | --- | --- |
| 1 | NSSF Year 4 rates, caps, tier mechanics from Feb 2026 | DoubleX Software employer guide | https://www.doublexsoftware.com/blog/nssf-shif-housing-levy-guide-2026 | 2026-11-01 |
| 2 | NSSF/SHIF/AHL rates and remittance deadlines (cross-check) | PwC Tax Summaries — Kenya other taxes | https://taxsummaries.pwc.com/kenya/individual/other-taxes | 2026-07-17 |
| 3 | SHIF 2.75%, min KES 300, 9th deadline, 2% penalty, no employer match; NSSF Act s.19–20 | Clay & Associates Advocates | https://clay-law.com/shif-nssf-employer-registration-kenya | 2026-06-25 |
| 4 | Worked payslip arithmetic; Year 3 vs Year 4 caps; AHL 3% penalty; NITA KES 50 | Deefrent payroll guide | https://wearedeefrent.com/insights/shif-housing-levy-nssf-odoo-payroll-2026 | 2026-10-08 |
| 5 | Deductions table, PAYE interaction, SHIF/HL deductible since 27 Dec 2024, Haba Haba | JobInKenya | https://jobinkenya.co.ke/career-advice/nssf-shif-housing-levy-explained | 2026-10-14 |
| 6 | PAYE bands and calculation order (cross-check) | Cazini | https://cazini.co.ke/guides/kenya-statutory-deductions | 2026-10-16 |
| 7 | PAYE bands, worked example, common payroll mistakes | g-amini payroll guide | https://g-amini.co.ke/learn-payroll-deductions-kenya | n.d. |
| 8 | ODPC registration requirement, exemption thresholds, always-register categories | DLA Piper Data Protection Laws of the World — Kenya | https://www.dlapiperdataprotection.com/index.html?c=KE&t=law | 2026-03-23 |
| 9 | Registration Regulations text, controller/processor definitions | Kenya Law — LN 265/2021 | https://new.kenyalaw.org/akn/ke/act/ln/2021/265/eng@2022-12-31 | 2022-01-14 |
| 10 | ODPC portal process, 14-day issuance, 24-month validity | ODPC FAQs | https://www.odpc.go.ke/faqs | 2024-02-17 |
| 11 | NIST first actions for solo businesses; email first; offline backup + tested restore; incident card | Soloop | http://www.soloop.io/blog/solopreneur-cybersecurity-checklist | 2026-11-04 |
| 12 | MFA/hardware keys/named owners/disk encryption/24h offboarding baseline | SpaceStack | https://spacestackworld.com/tools/minimum-security-baseline-small-teams-checklist | 2026-05-04 |
| 13 | Password managers, 3-2-1 backups, GitHub 2FA, domain stakes, token audits | pearpages | https://pearpages.com/blog/2026/08/02/your-personal-security-setup-passwords-2fa-recovery-and-backups | 2026-08-02 |
| 14 | BEC second-channel verification; app 2FA vs push; quarterly permission review; offline client backup | Tech O Dash | https://techodash.com/remote-work-security-for-freelancers-and-contractors | 2026-06-23 |
| 15 | Ten-check remote baseline; quarterly re-attestation; leaver process | Safeguard | https://www.safeguard.sh/resources/blog/remote-work-security-baseline-for-small-engineering-teams | 2026-10-18 |
| 16 | Asset inventory, quarterly access review, least-privilege client access | gruv.ai | https://gruv.ai/blog/guide-to-cybersecurity-for-freelancers | n.d. |
| 17 | Client onboarding: named users, client-owned infra, secrets discipline | CodeItBro | https://www.codeitbro.com/blog/freelance-developer-checklist-first-client | 2026-08-18 |
| 18 | Wise fee stack (ACH free, 0.35–2% all-in, wire $4–7); rail decision rules; M-Pesa KES-only | paybillke USD payout guide | https://paybillke.com/guides/freelancer-usd-payout-guide-kenya-2026 | 2026-08-20 |
| 19 | PayPal ~7–8%; CRS reporting to KRA; rail fee comparison at KES 100k/month | paybillke alternatives guide | https://paybillke.com/guides/paypal-alternatives-freelancers-kenya-2026 | 2026-08-25 |
| 20 | Payoneer fees incl. $29.95 inactivity fee (Kenya, from 23 Feb 2026, <$6,000/12mo); Upwork routing | FreelanceSites | https://freelancesites.net/guide/payoneer-vs-wise-for-freelancers | 2026-09-12 |
| 21 | Wise country availability nuance for African freelancers; Payoneer universal | BizStack Africa | https://bizstackafrica.com/guides/wise-vs-payoneer-african-freelancers | 2026-10-18 |
| 22 | Deel withdrawal fees ($0 Wise/local; $5 cross-border; 1% Payoneer min $12; 2.5% PayPal) | Deel help centre | https://help.letsdeel.com/hc/en-gb/articles/7338494928913-How-Contractors-Can-Withdraw-Money-From-Deel | 2026-09-04 |
| 23 | 13 rails ranked; SWIFT KES 2,500–4,500 + 1–2%; USDC <0.5%+spread; account-review freeze risk | Remogrid | https://www.remogrid.com/blog/freelancing/international-payment-methods-for-kenyan-freelancers | 2026-10-17 |
| 24 | Worldwide income taxable; KRA PIN filing obligation; TOT excludes professional/management fees | rateweb.africa | https://ke.rateweb.africa/getting-paid-from-abroad-freelancers-kenya | 2026-09-07 |
| 25 | Kenya easiest payment environment in East Africa; Equity/KCB USD accounts | Kolaborate Africa | https://www.kolaborate.africa/resources/articles/international-payments-african-freelancers-2026 | 2026-06-04 |
| 26 | ~70% agent users report task-time reduction; 69% productivity; 17% collaboration | Stack Overflow Developer Survey 2025 — AI | https://survey.stackoverflow.co/2025/ai | 2025 |
| 27 | AI coding assistant productivity: perceived gains stronger than measured; no context-independent conclusions | Leipzig systematic literature review (PDF) | https://sws.informatik.uni-leipzig.de/wp-content/uploads/2026/07/Productivity_of_Software_Developers_with_AI_tools_LitRev.pdf | 2026-07-28 |

**Usage note:** no billed `parallel_web_research` call was required — the three `parallel_web_search` streams returned sufficient evidence; `_meta["parallel/usage"]` cost data was again not returned by the MCP, so no research cost is reported (consistent with every prior brief in this project).

## Appendix A — Worked example: the first payslip at the plan's real numbers

The plan's first hire (file 08, Week 98) is a junior developer at a Kenyan-market salary. The plan's own budget context suggests KES 80,000/month gross as the realistic first-employee level. Running the full 2026 statutory stack on that number, using the verified rates (Gap 2), produces the payslip below — and it is the arithmetic P43 step 3 requires every operator to reproduce before their first real pay run.

| Line | Calculation | Amount (KES) |
| --- | --- | --- |
| Gross salary | agreed | 80,000.00 |
| NSSF Tier I (employee) | 6% × 9,000 | 540.00 |
| NSSF Tier II (employee) | 6% × (80,000 − 9,000) | 4,260.00 |
| SHIF | 2.75% × 80,000 | 2,200.00 |
| Housing Levy | 1.5% × 80,000 | 1,200.00 |
| Taxable pay | 80,000 − 6,000 − 2,200 − 1,200 | 70,600.00 |
| PAYE before relief | 10%×24,000 + 25%×8,333 + 30%×38,267 | 15,567.01 |
| Less personal relief | fixed | −2,400.00 |
| PAYE |  | 13,167.01 |
| **Net pay** | 80,000 − 6,000 − 2,200 − 1,200 − 13,167.01 | **57,432.99** |
| Employer: NSSF match |  | 6,000.00 |
| Employer: Housing Levy match |  | 1,200.00 |
| Employer: NITA |  | 50.00 |
| **Total cost of employment** | 80,000 + 7,250 | **87,250.00** |

Three things this table teaches that the plan's prose did not:

1. **The true cost of the first hire is ~9% above the gross salary** (87,250 vs 80,000 — 9.06%), not the ~7.5% quoted for the KES 100,000 example, because the NSSF match's Tier II component scales with salary up to the KES 108,000 cap. The offer conversation (P61 step 4) must quote total cost; a business case built on gross alone underprices the hire.
2. **The employee's net is 71.8% of gross** at this level — the hire's real take-home expectations should be set at offer time with exactly this arithmetic, because a candidate comparing your KES 80,000 gross against a competitor's "net" quote will misread the comparison unless you show the table.
3. **The withheld total (NSSF 6,000 + SHIF 2,200 + HL 1,200 + PAYE 13,167.01 = KES 22,567.01) plus the employer's 7,250 moves on payday** — P43 step 5's tax-sub-account discipline means KES 29,817.01 is segregated the day the salary is paid, and remitted by the 9th. A month that pays salaries without segregating is a month borrowing from the tax authority at penalty rates.

The same arithmetic at the plan's own salary (if the operator pays themselves through the company at, say, KES 200,000/month): NSSF caps at 6,480 employee + 6,480 employer (Tier II maxes at the 108,000 cap), SHIF runs 5,500 (2.75%, no cap — the uncapped SHIF is the deduction that grows linearly forever), HL 3,000 + 3,000, taxable 185,020, PAYE before relief 44,756, PAYE 42,356, net 142,664. The SHIF-no-cap feature is the quiet long-term cost of high declared salaries — one more reason the plan's salary-versus-dividend mix (file 11 section 13's territory) is an annual accountant question, not a set-and-forget.

## Appendix B — Worked example: rail fees at the plan's actual invoice sizes

The plan's foreign income arrives at three characteristic sizes: the first foreign contract (~US$1,500–2,500/month, Phase 3), the productised offer (US$2,500 fixed, Phase 5), and the US$5,000 month (Phase 6). Running each through the 2026 fee stacks (Gap 4) shows why the routing rules in P38 exist:

| Scenario | Rail | Receive cost | Conversion | Withdrawal | Total cost | Net on US$2,500 |
| --- | --- | --- | --- | --- | --- | --- |
| Direct client, monthly retainer | Wise | $0 (ACH) | ~0.6–1% | included | ~0.6–1% | ~$2,475–2,485 |
| Same client insists on PayPal | PayPal | ~2.9%+fixed | built into ~7–8% all-in | to M-Pesa/bank | ~7–8% | ~$2,300–2,325 |
| Upwork-sourced contract | Payoneer | ~1% (non-local) | 2–2.5% | $1.50 | ~3.5–4% | ~$2,400–2,412 |
| Contractor-managed client | Deel→Wise | $0 (employer pays plan) | Wise conversion | $0 | ~0.6–1% | ~$2,475–2,485 |
| One-off US$5,000 project, client insists on wire | SWIFT | KES 2,500–4,500 (~$20–35) | 1–2% | n/a | ~1.4–2.7% | ~$4,865–4,930 |

The decisions this table drives, at the plan's scale:

- **The PayPal-only client costs US$175–200 per US$2,500 invoice versus Wise** — KES 22,600–25,900/month, or roughly KES 270,000/year at the Phase 5 run rate. That is not a fee; that is 2–3% of the entire Phase 5 savings target surrendered for convenience. P38 step 3's rule (quote net, let the client pick the rail) exists to put this number in front of the client, where it usually converts them to Wise immediately.
- **Upwork's Payoneer routing is acceptable but not optimal** — the ~2.5–3% premium over Wise on marketplace work is the price of the platform's demand, and belongs in the platform-vs-direct channel economics (file 09 section 19's channel test) rather than being absorbed invisibly.
- **SWIFT crosses into viability only above ~$2,000** — below that, the flat receive fee dominates. The table's numbers are why P38's decision rules are size-dependent.
- **The annual inactivity trap is real at Phase 3's lumpy income:** a client gap of 12 months under $6,000 total triggers Payoneer's $29.95 — trivial in itself, but the signal it carries (a dormant rail account) is the same signal as the account-review freeze risk; P38 step 6's transit-not-storage rule handles both.

At the decade level, the difference between operating at ~1% and ~4% all-in on foreign income is roughly 3% of cumulative foreign revenue. Against the plan's Phase 6+ run rates, that is a five-figure USD sum over the decade — obtained by a routing table and a quarterly 30-minute re-verification, which is why the fee table is a procedure and not a note.

## Appendix C — Worked example: the security-baseline afternoon

P02–P04's procedures are scheduled as Week 1's Day 1–2 block. For the operator who has never done them, the realistic first-run sequence is one focused afternoon plus one verification morning:

**Hour 1 — the identity (P02 steps 1–2).** Buy the domain (KES ~1,000–1,500/year for .com), create the business email on it, enable the registrar lock and 2FA *before* anything else touches the domain, and point renewal notices at the new inbox. The hour ends with a domain that is already harder to steal than most small companies'.

**Hour 2 — the vault of secrets (P03 steps 1–3).** Install the password manager, set the vault passphrase and second factor, print the recovery kit, and generate fresh credentials for the ten accounts created in hour 3. Do not migrate old passwords yet — they migrate as each old account is touched.

**Hour 3 — the account set (P02 steps 3–5).** Create, in dependency order: code host, cloud provider, invoicing tool, calendar/booking. Each gets a generated 20+ character password from the manager and app-based 2FA at creation, recovery codes printed. The primary email gets its hardening pass (passkey or authenticator, recovery codes offline, forwarding rules checked).

**Hour 4 — the backup skeleton (P04 steps 1–4).** Classify the data (there is almost none yet — which is the point of doing this before there is), configure the cloud sync, encrypt the external drive, run the first offline copy, unplug it, store it. Write the disaster card's first draft — it will be thin, and that is fine; it thickens as the systems do.

**Morning two, hour 1 — the proof (P04 step 5, P01 step 7).** The restore test: create a test file, let it sync, delete it locally, restore from the cloud copy. Then the environment loop: clone the template repo, branch, commit, push, PR, merge. Both loops green inside the hour, or the gap is fixed before any client work exists.

**Morning two, hour 2 — the inventory (P02 steps 6–7).** Fill the account-inventory table in the vault: every account, owner, recovery method, 2FA method, date. This table is the seed of the quarterly access review (P72's cadence), and filling it while the account count is ~12 teaches the discipline at a scale where it is easy — the habit formed at 12 accounts is what holds at 60.

Total: ~5 hours of one-time work, after which the monthly audit (P03 step 6) is 15 minutes and the quarterly restore test is 30. The plan's Week 1 already budgets this; the worked sequence exists so the first run does not stall on "what exactly do I do first?"

## Appendix D — The integration calendar: when each new procedure first fires

The gap closures do not all matter on day one; they fire on the plan's own timeline. This table is the audit's answer to "what do I do with 11 gaps?" — the answer is that each procedure activates when the plan reaches it, and the table makes that explicit:

| Plan point | New procedures that fire | What changes in practice |
| --- | --- | --- |
| Week 1, Day 1–2 | P01, P02, P03, P04, P05, P06, P08 (local rails) | The security baseline exists before the first client conversation; KRA/iTax verified; vault live |
| Week 6 (first selling) | P15–P24 | Outreach, discovery, proposals, closing run as procedures rather than improvisation |
| Week 9 (first delivery + invoice) | P25–P33, P39, P40 | Onboarding checklist, delivery QA, invoicing with the aging policy, BEC protocol live from the first invoice, evidence pack started |
| Week 13 (gate 1) | P66 | The gate review runs with the pack, kill-criteria read-aloud, and letter |
| Week 26–27 (Phase 3 entry) | P08/P38 (USD rail), P48 | The USD rail opens with the fee table; the foreign proof pack builds |
| Week 36 (tax sprint) | P36, P37, P40, P44 step 1 | Monthly obligations operational; the annual-return machinery rehearsed; the ODPC exemption answer obtained in writing |
| Week 51–52 (first deployment) | P70, P71 | The investment policy executes; the first net-worth statement |
| Week 93 (incorporation) | P41, P42 | The company sequence and the VAT-threshold monitor |
| Week 98 (first hire) | P43, P61, P62 | Payroll with the 2026 stack and test payslip; the hiring process; the 30-60-90 |
| Week 83 (product sprint) | P51–P58 | Discovery, commitment test, smallest version, pre-sell, launch, churn, metrics, gate decision |
| Every month from Phase 2 | P34, P50, P65, P67 | Close, hours audit, monthly close, risk register |
| Every quarter | P04 (restore test), P72's access review, P66 | Backup proof, access audit, gate rhythm |
| Every year | P37, P70, P68 step 7 | Annual return, net-worth and allocation review, buffer re-pricing |
| On any incident | P72 | The first hour, in priority order |

The calendar's practical use: at any point in the plan, the operator can check which procedures are *live* versus *pending*, and the weekly review (P07) can flag any live procedure that has not run on its cadence — the same exception logic the plan applies to metrics.

## Appendix E — The completeness checklist (published for re-use)

This is the checklist the audit ran against files 00–15, published so that any future audit (annual, or at the plan's revision points) re-runs the same instrument rather than inventing a new one. Verdicts shown are from this audit; a future audit updates them.

| # | Checklist item | Domain | Verdict this audit |
| --- | --- | --- | --- |
| 1 | Every phase has binary gate criteria with evidence sources | Architecture | Covered |
| 2 | Every phase has kill criteria and a pivot path | Architecture | Covered |
| 3 | Entry/exit conditions defined per phase | Architecture | Covered |
| 4 | Day-level scripts exist for phase transitions | Architecture | Covered |
| 5 | Machine/environment setup is a repeatable procedure | Foundation | Covered (P01) |
| 6 | Account inventory with 2FA standard | Foundation | **Was missing → P02** |
| 7 | Password/credential management mandated | Foundation | **Was missing → P03** |
| 8 | Backup with tested restore | Foundation | **Was missing → P04** |
| 9 | Tax registration and calendar | Money/Compliance | Covered, extended (P05) |
| 10 | Payment rails specified with fees | Money/Compliance | **Was under-specified → P08, P38** |
| 11 | Invoice-to-receipt reconciliation cadence | Money/Compliance | Covered, extended (P34) |
| 12 | Tax set-aside mechanised | Money/Compliance | Covered (P35) |
| 13 | Monthly filing procedure | Money/Compliance | Covered, extended (P36) |
| 14 | Annual return procedure | Money/Compliance | Covered, extended (P37) |
| 15 | Fraud/BEC protocol | Money/Compliance | **Was missing → P39** |
| 16 | Records/evidence pack for KRA | Money/Compliance | **Was missing → P40** |
| 17 | Incorporation sequence | Money/Compliance | Covered (P41) |
| 18 | VAT threshold monitoring | Money/Compliance | Covered (P42) |
| 19 | Payroll with current statutory rates | Money/Compliance | **Was missing rates → P43** |
| 20 | Data-protection registration/obligations | Money/Compliance | **Was missing → P44** |
| 21 | Portfolio project lifecycle | Portfolio | Covered (P09) |
| 22 | Case study/README standard | Portfolio | Covered (P10) |
| 23 | Learning method with completion conditions | Portfolio | Covered (P11) |
| 24 | Certification with business-case gate | Portfolio | Covered (P12) |
| 25 | Public evidence cadence | Portfolio | Covered (P13) |
| 26 | AI-tool governance | Portfolio | **Was missing → P14** |
| 27 | Prospect list method | Sales | Covered (P15) |
| 28 | Outreach per channel with logging | Sales | Covered (P16) |
| 29 | In-person round | Sales | Covered (P17) |
| 30 | Discovery with quantified pain | Sales | Covered (P18) |
| 31 | Proposal standard | Sales | Covered (P19) |
| 32 | Follow-up cap | Sales | Covered (P20) |
| 33 | Referral ask | Sales | Covered (P21) |
| 34 | Objection handling with rate floor | Sales | Covered (P22) |
| 35 | Close with deposit discipline | Sales | Covered (P23) |
| 36 | Pipeline review with floor | Sales | Covered (P24) |
| 37 | Client onboarding checklist | Delivery | Covered (P25) |
| 38 | Kickoff with exclusions read-back | Delivery | Covered (P26) |
| 39 | Estimation method | Delivery | Covered (P27) |
| 40 | Change-request discipline | Delivery | Covered (P28) |
| 41 | Weekly client update | Delivery | Covered (P29) |
| 42 | QA/ship checklist incl. money paths | Delivery | Covered (P30) |
| 43 | Handover with access transfer | Delivery | Covered, extended (P31) |
| 44 | Post-mortem with template change | Delivery | Covered (P32) |
| 45 | Offboarding/access revocation | Delivery | **Was missing → P31 ext., P72 cadence** |
| 46 | Rate-setting and raising method | Pricing | Covered (P45) |
| 47 | Productisation method | Pricing | Covered (P46) |
| 48 | Outcome pricing with floor check | Pricing | Covered (P47) |
| 49 | Foreign proof pack | Pricing | Covered (P48) |
| 50 | Niche selection and enforcement | Pricing | Covered (P49) |
| 51 | Hours audit | Pricing | Covered (P50) |
| 52 | Discovery interviews (no pitching) | Product | Covered (P51) |
| 53 | Commitment test | Product | Covered (P52) |
| 54 | Smallest-version scoping | Product | Covered (P53) |
| 55 | Pre-sale before build completes | Product | Covered (P54) |
| 56 | Launch to first ten users | Product | Covered (P55) |
| 57 | Churn interviews | Product | Covered (P56) |
| 58 | Product metrics wired pre-launch | Product | Covered (P57) |
| 59 | Product-vs-services gate decision | Product | Covered (P58) |
| 60 | Subcontractor hire and management | People | Covered (P59–P60) |
| 61 | Employee hire process | People | Covered (P61) |
| 62 | 30-60-90 onboarding | People | Covered (P62) |
| 63 | Delegation ladder | People | Covered (P63) |
| 64 | Two-pipeline weekly review | People | Covered (P64) |
| 65 | Monthly close (multi-domain) | People | Covered, extended (P65) |
| 66 | Quarterly gate review ritual | People | Covered (P66) |
| 67 | Risk register with numeric triggers | Risk | Covered, extended (P67) |
| 68 | Buffer with spending-freeze tiers | Risk | Covered, extended (P68) |
| 69 | Health/burnout monitoring with cover | Risk/Health | **Cover was missing → P69** |
| 70 | Annual net-worth statement | Longevity | Covered, extended (P70) |
| 70a | Retirement vehicles named | Longevity | **Was missing → P70 ext.** |
| 71 | Investment policy execution | Longevity | Covered, extended (P71) |
| 72 | Incident response | Risk | **Was missing → P72** |
| 73 | Tracking vault with evidence/decision logs | Tracking | Covered (P06, file 14) |
| 74 | Weekly/monthly review rituals | Tracking | Covered (P07, file 14) |
| 75 | Mindset rules and failure modes | Mindset | Covered (file 15) |

**Score: 75 items — 62 covered by the original plan, 13 gaps found and closed.** The ratio is the audit's one-line summary: the plan was ~83% complete against the executability standard, and the missing 17% was concentrated in security, compliance detail, and operator protection — the unglamorous domains that are invisible right up until each is the only thing that matters.

## Closing note

The Route A plan now carries its own operating manual. Files 01–15 say what to do and when; file 16 says how, 72 times over, with triggers, quality bars, and failure modes; this file records what was missing, why each gap mattered, what evidence closes it, and what remains honestly open. The next audit — and there should be one, at the year-one gate at the latest — re-runs Appendix E's checklist against the plan as it then exists, updates the verdicts, and adds the procedures that another year of operation will inevitably reveal. That is the standard the plan set for itself in file 14's evidence log: claims with sources, decisions with logs, and a system that improves by procedure rather than by memory.

## Appendix F — The first 30 days with the new procedures: an integration script

The plan's Phase 1 schedule (file 01) already scripts weeks 1–13 at day level. This appendix overlays the new procedures onto the first 30 days so that the gap closures integrate with the existing rhythm instead of competing with it. Where file 01's script says "environment and accounts", the reference below says which procedure and which step — the two documents are designed to be read side by side for the first month.

**Days 1–2 — Foundation (the heaviest lift, front-loaded).**
- Morning one: P01 hours 1–2 (toolchain with verification), then P02 hour 1 (domain and business email, locked and 2FA'd before anything else).
- Afternoon one: P03 hour 2 (password manager, recovery kit printed), P02 hour 3 (core account set in dependency order).
- Morning two: P04 hour 4 (backup skeleton) and the restore test; P01's environment loop (clone→PR→merge) as the verification pass.
- Afternoon two: P05 (KRA PIN/iTax check, regime question logged for the accountant, tax calendar built), P06 (vault structure with all templates), P08's local half (M-Pesa confirmation, bank account application started — banks take days).
- Evening two: the account inventory table filled (P02 step 6) — ~12 rows, 20 minutes, the seed of the quarterly review.
- The day-level note in the vault records all of it (P06 step 2's template, from day one).

**Days 3–5 — The first project begins, correctly.**
- P09 steps 1–2: the one-paragraph brief for P1 (the reconciliation engine) and the "does not do" page — written before any code, per the plan.
- P09 step 5: the project scaffold imported from the template (P01 step 5) — the 4-minute setup, not the 40-minute one.
- P14 adopted from the first commit: the working agreement is a Day-3 decision, not a later refinement; the AI assistant's roles are assigned and the no-unreviewed-merge rule is in force from the first diff.
- P11's learning block runs in its scheduled slot with the build-first rule: the first skill (the plan's list, in order) gets its smallest buildable thing.

**Days 6–7 — The market exists again.**
- P15 hours 1–3: the first 50 rows of the prospect list (the full 100 completes in week 2's slot; 50 is the day-6 target that prevents list-building from eating the week).
- P13's first artefact: the portfolio site skeleton with the P1 project's placeholder — the evidence trail starts before the evidence does, so the habit exists when the work arrives.
- Sunday: P07's first full run — 30 minutes, the template, the first metric number (probably zero, honestly recorded), the first written commitment.

**Week 2 — Volume begins.**
- P15 completed to 100 rows with named decision-makers; P16's first outreach block (10–15 sends, logged, personalised first lines).
- P09's build continues on the day-milestone schedule; the first milestone check happens against the written brief, not against enthusiasm.
- P40's evidence pack starts with its first folder and the invoice register's empty shell — created before the first invoice so the numbering starts clean at #1.
- P03's first monthly audit is trivially quick and establishes the rhythm.

**Week 3 — First project ships; the delivery procedures fire for real.**
- P09 steps 6–8: README as sales document, deployment, formal close with post-mortem (P32's method, self-directed).
- P10: the first case study written within the 7-day window while the details are warm.
- P16 continues daily; the first replies trigger P18's discovery-call preparation.
- P04's weekly offline copy runs for the first time on schedule — and the habit is now three data-points old.

**Week 4 — First calls; the money rails meet reality.**
- P18's first discovery calls run from the script with the quantified-pain discipline; the logs are written same-day.
- P19's first proposal goes out within 24 hours of the first qualified call.
- P08's USD rail is opened now (not at first foreign contract — the account needs to exist and be verified before it is urgent), with the fee table's first version and a small test transaction.
- P39's briefing line is included in the first real client conversation — the protocol is announced at onboarding from the very first client, when it is easiest to establish as "how I work".
- P67's risk register is built (2 hours, from file 01's risk section plus the recurring set) — month one is the cheapest moment to think about risks, and the register's first version is necessarily naive; it improves monthly.
- Day 30 closes with P34's first monthly reconciliation (small numbers, full discipline) and P65's first one-page close with its minimum one decision.

**What this script deliberately does not do in the first 30 days:** no productised offer (P46 fires in Phase 3), no subcontractor (P59 fires in Phase 6's logic), no incorporation paperwork (P41 waits for the decision rules), no ODPC filing (P44's exemption answer is obtained at the Week 36 sprint; the *policy page* can be drafted any time after P44 is read). The integration is sequenced so that each procedure arrives when the plan needs it — the calendar in Appendix D is the authoritative schedule, and this script is its first month rendered at day level.

**The one rule that outranks the script:** if any day's procedure block collides with a real client opportunity, the client wins — the procedures exist to make the plan executable, not to become a substitute for it. A missed procedure block is rescheduled within 48 hours (P07's make-up rule) and logged; a missed client is not recoverable by any procedure in this library.

**Document status:** this audit was completed on 16 November 2026 as the resumed continuation of the original Route A plan session; the SOP library (file 16) and this file are the plan's first two addenda, and both carry the same evidence discipline as the files they extend.
