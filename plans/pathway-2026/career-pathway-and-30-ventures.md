# Career Pathway and 30 Monetisable Ventures: Kenya and Global, 2026

**Research brief | 11 November 2026 | Prepared for a 29-year-old Kenyan CS graduate, Nairobi, no professional experience, no portfolio, under KSh 20,000 capital | FX KSh 129.5 = US$1**

---

## 1. Direct answer

**The obvious plan does not work, and the evidence is not close.** "Learn to code for a year, then apply for a remote junior developer job" fails on three independent measurements taken this year: only **4.5%** of US software-development job adverts target entry level (Indeed Hiring Lab, Q1 2026); only **1.2%** of remote job adverts worldwide target junior candidates (RemoShift, Q3 2026); and only **2.1%** of remote adverts have no country restriction at all. In Kenya the median graduate takes **11.6 months** to a first job and **40%** take more than a year (CUE, June 2026). You are already inside that average; applying harder to the same door is not a strategy.

**What works instead is a three-lane sequence, run in this order, not in parallel from day one:**

1. **Months 0–3 — sell a narrow outcome to Nairobi businesses for shillings.** Not a website. A workflow: reconcile M-Pesa against invoices, chase rental arrears, file eTIMS invoices, produce a monthly dashboard from a messy spreadsheet. Price KSh 15,000–40,000 per engagement or KSh 3,000–8,000 per month. The market evidence is unusually specific: **81% of Kenyan SMEs say an all-in-one payment-and-records tool appeals to them and only 19% use one**, while **30% cannot track outstanding invoices** and **26% cannot prepare financial reports** (Visa Pay and Get Paid 2026, n=256 Kenyan SMEs).
2. **Months 3–18 — convert that client work into employment.** Kenyan employers do not ask whether your experience was salaried; they ask whether you have shipped. Two or three paid local deployments plus a public portfolio converts to a Nairobi junior/mid role far faster than a certificate does, because lack of work experience is the single largest barrier employers report (CUE 2026).
3. **Months 18–60 — use employment as the passport to hard currency.** Either a remote role (Arc's own network data puts Kenya-based remote developers at **US$51,274 average, US$54,712 senior**, and DevOps at **US$57,399**) or a product sold globally (Shopify keeps **0% of your first US$1m** in app revenue; WordPress plugin makers with at least US$1,000 in sales average about **US$43,000 a year**).

**On sector specialisation: it matters, but not yet, and not the way it is usually sold.** At zero skill, specialising by *industry* (health, agriculture, logistics) is a trap — you cannot sell to a clinic on the strength of knowing clinics. Specialise by **workflow** (reconciliation, arrears, statutory filing, stock). Workflow expertise transfers across industries, is verifiable in a demo, and is what buyers actually pay to stop doing. Industry depth becomes the moat later, once one workflow has paying customers in one sector.

**On the 30 ventures: the honest top of the list is small, boring, compliance-anchored, and billed monthly.** Ten of thirty score 9/10 on the DK Good Idea Checklist; none scores 10, because criterion 8 ("harnesses your strengths") is genuinely unmet today and no amount of enthusiasm fixes that in 90 days. The four that clear every other bar *and* can collect money within 30 days are: **invoice/M-Pesa reconciliation for SMEs (V01)**, **wholesale WhatsApp order book (V13)**, **M-Pesa Daraja integration as a service (V17)**, and **data cleanup plus dashboards (V19)**.

---

## 2. How to read this brief

### 2.1 Evidence tiers

Every number carries a source ID in brackets, resolved in section 16. Sources are graded:

| Tier | Meaning | Examples used here |
|---|---|---|
| **A — Official / primary statistics** | Government agency, regulator, or primary publication with stated method | Indeed Hiring Lab; US BLS; New York Fed; CUE; KNBS; KRA; ODPC; Shopify developer docs |
| **B — Named-methodology survey or platform dataset** | Stated sample, stated collection method, primary data | Visa Pay and Get Paid 2026 (n=256, face-to-face, 11 markets); RemoShift index (137,587 postings); SignalFire State of Tech Talent 2026; Arc.dev network salary data; Freemius WordPress survey |
| **C — Commercial aggregator** | Self-reported profiles, modelled estimates, undisclosed samples | Upwork published rate pages; InsightRaider Gumroad modelling; ProvenStartups cohort |
| **D — Vendor marketing** | Price pages and SEO guides from firms selling the service | Kenyan web-design and POS price pages; outsourcing marketplace acceptance-rate claims |

Tier D is used **only** for two things: (a) actual advertised prices, which are facts about what a vendor charges, and (b) showing the direction and size of disagreement. No headline claim rests on Tier D alone.

### 2.2 Three labels used throughout

- **Measured** — a figure taken directly from a cited source.
- **Derived** — arithmetic performed on measured figures, with the arithmetic shown.
- **Estimate** — my judgement. Always flagged. Never presented as data.

### 2.3 Currency and period conventions

Kenyan figures are gross monthly shillings unless stated. Global figures are annual US dollars unless stated. Freelance rates are hourly US dollars. KSh 129.5 = US$1 (September 2026 rate, used in HiveDesk's Kenya cost model). Where a source used a different rate, the source's own figure is quoted unchanged.

### 2.4 What this brief is not

It is not a salary survey (that was the previous brief). It does not claim to know which occupation you will still want in 2036. It does not assume a laptop you do not have, a visa, or an investor. Every recommendation is constrained by: **under KSh 20,000 capital, 40+ hours a week, no credentials, no network, Nairobi-based, willing to relocate.**

---

## 3. Your actual starting position, measured

### 3.1 The global entry door is nearly shut

| Measure | Value | Source |
|---|---|---|
| US software-development adverts targeting entry level, Q1 2026 | **4.5%** | Indeed Hiring Lab, 23 Jul 2026 [S1] |
| US software-development adverts targeting senior, Q1 2026 | **69.3%** | Indeed Hiring Lab [S1] |
| Entry-level share of *all* US adverts, same quarter | 46% | Indeed Hiring Lab [S1] |
| Share of the May 2025–May 2026 postings rebound that was senior roles | **71%** | Indeed Hiring Lab, 8 Jul 2026 [S2] |
| Share of that rebound with "AI" in the title | 37% | Indeed Hiring Lab [S2] |
| New-grad hiring change vs 2019, 12 largest tech employers | **−65%** | SignalFire, Jun 2026 [S3] |
| New-grad hiring change vs 2019, early-stage startups | **−76%** | SignalFire [S3] |
| Software engineers as share of all tech hiring (was 46% in 2019) | 55% | SignalFire [S3] |
| Unemployment, recent CS graduates (22–27) | **7.0%** (all majors 4.2%) | New York Fed, Feb 2026 release [S4] |
| Underemployment, employed recent CS graduates | 19.1% | New York Fed [S4] |

Read the first two rows together. Software development is the **most senior-skewed occupation Indeed tracks** — more skewed than law, finance, or management. This is not a temporary freeze: postings have risen 33% from the May 2025 low, but the recovery is a senior and AI-titled recovery [S1, S2].

### 3.2 Remote work is not an entry door either

| Measure | Value | Source |
|---|---|---|
| Active remote postings analysed | 137,587 (20,183 companies, 122 country markets) | RemoShift, Q3 2026 [S5] |
| Postings explicitly **junior** | **1.2%** (1,594 jobs) | RemoShift [S5] |
| Postings mid-level | 71.9% | RemoShift [S5] |
| Postings senior / lead-executive | 17.8% / 9.1% | RemoShift [S5] |
| Postings with **no country restriction** | **2.1%** | RemoShift [S5] |
| Postings disclosing any salary | 38.1% | RemoShift [S5] |
| Median advertised annual pay where disclosed | US$107,000 (developer median US$120,000) | RemoShift [S5] |
| Where junior intake actually concentrates | Customer service and support | RemoShift [S5] |

The 1.2% figure is the single most important number in this brief, because it destroys the most popular plan among Kenyan CS graduates. **97.9% of remote jobs are geo-restricted.** "Work from anywhere" is, in RemoShift's own words, the biggest misconception in remote work.

### 3.3 Why the remote junior door is shut — the compliance arithmetic

This is the mechanism almost nobody explains to job seekers, and it explains everything.

A foreign employer cannot simply pay a Kenyan employee. It must either (a) engage them as an independent contractor invoicing in USD, or (b) use an Employer of Record that employs them locally. Contractors can invoice in USD; employees must be paid in KES through a Kenyan bank account [S11]. The EOR route costs the employer a **fixed fee per head per month**:

| Provider model | Published starting fee | Source |
|---|---|---|
| RemotePass EOR | US$349/mo per employee | EOR Ledger, 27 Oct 2026 [S9] |
| Playroll EOR | US$399/mo | EOR Ledger [S9] |
| Deel / Remote / Atlas EOR | US$599/mo | HiveDesk; EOR Ledger [S9, S12] |
| Shor EOR | US$299/mo + statutory 12–18% | Shor, 4 Aug 2026 [S11] |
| Payoneer EOR / AOR / contractor system | US$199 / US$99 / US$19 per month | Payoneer [S10] |
| Remote contractor management | from US$29/contractor/mo | Remote [S13] |
| Kenyan employer statutory add-on | ~7.6% of gross (NSSF, AHL, NITA) | HiveDesk [S12] |

**Derived:** US$349–599/month is **KSh 45,200–77,600 per month, per head**, before salary. That fee does not shrink for a junior. So a US startup comparing "hire a Kenyan junior remotely" against "hire a senior contractor who needs no training and no supervision" pays nearly identical compliance overhead and gets wildly different output. **The junior remote market is not a talent shortage problem; it is a fixed-cost-per-head problem.** This is my inference from the fee structure, clearly labelled as inference, but it is consistent with the 1.2% measurement and with RemoShift's finding that junior intake survives only where the work is supervised by design (customer support).

### 3.4 The Kenyan entry door is slow but open

| Measure | Value | Source |
|---|---|---|
| Graduates employed within 6 months | **25.3%** | CUE, Jun 2026 (Table 3, N=102) [S6] |
| Employed within 6–12 months | 34.7% | CUE [S6] |
| Took 1–2 years | 26.7% | CUE [S6] |
| Took more than 2 years | 13.3% | CUE [S6] |
| Average time to first employment | **11.6 months** | CUE [S6] |
| Largest reported barrier | **Lack of work experience** | CUE [S6] |
| Other barriers, in order | Limited opportunities; skills mismatch; weak networks; poor labour-market information | CUE [S6] |
| Kenyan job adverts analysed (early Nov 2026) | 1,674 | Monica [S7] |
| Adverts stating pay | fewer than 1 in 100 | Monica [S7] |
| Adverts located in Nairobi | ~80% | Monica [S7] |
| Senior-titled adverts vs entry-level | **6 : 1** | Monica [S7] |
| SMEs in Kenya | 7.4 million (1.5m licensed, 5.9m unlicensed) | KNBS MSME Survey [S8] |
| People employed by MSMEs | 14.9 million | KNBS [S8] |

**The CUE sample is small (N=102 for the duration table) and drawn from graduates and HR practitioners, so treat 11.6 months as directionally solid, not precise.** The barrier ranking is the more useful finding: employers are telling you, in a government-published study, that the missing thing is *evidence of having done the work*. That is a problem you can solve without permission.

### 3.5 What this rules out, and what it leaves

**Ruled out as a primary plan:**

- Applying to global remote junior developer roles at volume. Base rate 1.2%, country-eligibility filter eliminates most of even that.
- Toptal / Arc / Turing / Proxify / Lemon.io as an entry route. Published acceptance rates are **3%, 2%, 1%, 1%, 1.2%** respectively, and all screen for 3+ years of professional experience [S14, S15].
- Andela as an entry ramp. Andela's own numbers now describe a **17,000-strong senior and mid-level vetted network plus a 150,000-person learning community**, with roughly **8 open roles globally** in November 2026 and a stated focus on reskilling senior technologists for AI work [S16, S17]. Its historic D0 junior-training pipeline is not the current model.
- Venture capital. A solo founder with no product and no traction is not fundable in this market; the productive assumption is bootstrap or nothing.
- Any plan requiring upfront capital above KSh 20,000.

**Left open, and sufficient:**

- Paid local service work, sold directly, at Kenyan market prices (section 9).
- Local employment at a Kenyan SME, agency, or software house — reached through demonstrated work, not applications.
- Global freelance marketplaces at the *bottom* of their rate band while building a record (Upwork web developers US$15–50/hr [S18]).
- Global product distribution where the platform handles billing and discovery (Shopify App Store, WordPress, Notion marketplace).
- AI-adjacent evaluation and annotation work, which pays in USD and hires without a portfolio (section 9.7).

---

## 4. The three-lane model, and the 60-month sequence

### 4.1 Why three lanes and not one

Each lane has a different currency, clock, and failure mode. Running them in the right order means each one funds and de-risks the next. Running them in the wrong order — product first, service never, employment hoped for — is the most common way capable Kenyan graduates spend three years earning nothing.

| | **Lane A — Local service** | **Lane B — Employment** | **Lane C — Product** |
|---|---|---|---|
| Currency | KES, mobile money, same week | KES salary, then USD salary | USD, platform payout, monthly |
| Time to first money | **2–6 weeks** | 6–18 months | 6–24 months |
| Ceiling | KSh 150,000–400,000/mo as a studio | US$51k–57k remote (Arc, Kenya) [S19] | Unbounded; median outcome near zero |
| What it builds | Evidence, references, sales skill, cash | Credential, scale exposure, salary history | Distribution, recurring revenue |
| Main failure mode | Trading hours for money forever | Never getting the first offer | Building something nobody wants |
| Capital needed | < KSh 20,000 | 0 | < KSh 20,000 |
| Your fit today | **Strong** — you are in Nairobi, English/Swahili, 40+ hrs | Medium — gated by experience | Weak — no distribution, no audience |

### 4.2 The 60-month sequence

**Months 0–3 — Lane A only.** One workflow, one buyer type, ten conversations a week. Target: three paying engagements and one written testimonial. Do not build a product. Do not apply for remote jobs. Do not start a YouTube channel.

**Months 3–9 — Lane A plus capability.** Keep selling; deliver manually where possible. Every delivery is a portfolio entry. Begin the capability stack in section 6. Target: KSh 60,000–120,000/month gross, one repeat client on a monthly retainer.

**Months 9–18 — Lane A plus Lane B.** Convert the strongest client relationship into either a job offer or a contract retainer. Apply to 5 local roles a week, always with a portfolio link and a specific proposal for the employer's problem. Target: first salaried or contract role, or KSh 150,000/month from services.

**Months 18–36 — Lane B as anchor.** Salary covers living costs; evenings go to one of: a remote role search (now with 18 months of verifiable experience), or Lane C product built on the workflow you now know better than anyone.

**Months 36–60 — Choose.** Remote employment at US$51k–57k equivalent [S19], a local senior role, or a product with paying customers. The choice should be made on evidence, not preference, and by then you will have some.

**The sequencing rule that matters:** never let Lane C consume time that Lane A or B needs, until Lane C has one paying customer who is not your friend.

---

## 5. Occupation pathways: how to reach the top of each

### 5.1 The sixteen occupations, compared on your terms

"Top of ladder" means the terminal senior individual-contributor or leadership role in that occupation, not a job title at one company. "First rung" is the realistic first paid role for someone with no experience in Nairobi, not the ideal one. Months are my estimate for *this* profile at 40+ hrs/week, labelled as estimates.

| # | Occupation | Top of ladder | Entry requirement (real, not advertised) | Realistic first rung in Nairobi | Est. months to first paid work | Verdict for you |
|---|---|---|---|---|---|---|
| 1 | Software engineer (product) | Staff/principal engineer; eng manager | A shipped product someone else uses | Junior dev at an SME, agency, or software house | 9–15 | **Yes**, but only via Lane A evidence |
| 2 | QA / test automation | QA architect; head of quality | Ability to break software systematically | Manual QA at a software house | **4–8** | **Yes — fastest technical entry** |
| 3 | Data analyst / BI | Head of analytics; analytics engineer | SQL + one BI tool + one real dataset | Reporting analyst at an SME or NGO | 6–10 | **Yes** — pairs perfectly with Lane A |
| 4 | Data engineer | Principal data engineer | Pipelines that run unattended | Junior DE at a data-heavy firm | 12–18 | Later, after analyst |
| 5 | AI/ML engineer | Staff ML engineer; head of AI | A model in production serving real users | AI engineer at a startup | 15–24 | No — too long, too gated |
| 6 | DevOps / SRE | Principal SRE; platform lead | On-call experience, incident history | Junior cloud support / NOC | 12–20 | Later, as a specialisation |
| 7 | Cybersecurity analyst | Security architect; CISO | A certification plus lab evidence | SOC analyst L1 | 10–18 | Possible, capital-gated by exams |
| 8 | Mobile developer | Mobile lead | One app in a store with real installs | Junior Android dev at an agency | 10–16 | Weak — market thin locally |
| 9 | UI/UX designer | Design lead; head of design | 3 case studies with outcomes | Junior designer at an agency | 8–14 | Possible if visually strong |
| 10 | Product manager | Head of product; CPO | Shipped decisions with numbers attached | Associate PM / product analyst | 15–24 | No — PM is a second career |
| 11 | Solutions architect | Principal SA | Two or three system designs at scale | Pre-sales engineer / implementation engineer | 18–30 | No, not first |
| 12 | IT manager / sysadmin | IT director | Running a real estate of users and devices | IT support officer | **3–6** | **Yes as a cash bridge** |
| 13 | Network / database admin | Principal DBA | Production database you did not break | Junior DBA / NOC | 10–18 | Niche, declining locally |
| 14 | Technical writer | Documentation lead | Portfolio of docs people actually read | Docs contractor | 6–12 | Underrated; low competition |
| 15 | Technical programme manager | Director of TPM | Cross-team delivery record | Project coordinator | 18–30 | No, not first |
| 16 | Fintech / payments engineer | Payments platform lead | One live integration with real money | Integration engineer at a fintech | 8–14 | **Yes — highest local leverage** |

### 5.2 The four that actually make sense first

**QA and test automation (row 2) is the fastest legitimate technical entry, and almost nobody in Nairobi treats it as a career.** The reason is structural: entry-level QA does not require architectural judgement, only the ability to find where software fails and describe it precisely. RemoShift's data shows QA-adjacent and support-adjacent work carries the highest junior intake in the remote market [S5], and Upwork's own role pages price QA and testing as a distinct, hireable service. The path is: manual QA at a software house (months 4–8) → automation with Playwright or Cypress (months 8–14) → QA lead or SDET (months 18–30). Your leverage: every Kenyan software house ships bugs, and none of them have a person whose only job is finding them.

**Data analyst (row 3) is the highest-leverage occupation for someone already selling to SMEs.** The work is identical to Lane A venture V19: take a messy spreadsheet, produce a number the owner trusts. The occupation and the business are the same skill. Progression: analyst at an SME or NGO (6–10) → analytics engineer (18–30) → head of analytics (48+). Your leverage: you will already have real messy Kenyan data, which is the thing bootcamp graduates never have.

**IT support (row 12) is the fastest cash, and you should be honest that it is a bridge, not a destination.** Kenyan SMEs, schools, clinics, and law firms all need someone to fix laptops, manage Google Workspace, and stop staff from losing files. It pays poorly at the bottom and teaches you nothing about engineering, but it converts to a salary in 3–6 months and puts you inside a business where you can see the workflows that become products.

**Payments/fintech engineering (row 16) is the highest-leverage technical specialisation available to a Kenyan, full stop.** M-Pesa integration is a skill that is (a) in permanent demand locally, (b) impossible to outsource to a developer who has never touched Daraja, and (c) the exact thing 81% of SMEs say they want and 19% have [S20]. Vendor price pages show M-Pesa add-ons quoted at KSh 5,000 as a bolt-on to a website [S21], and full integrations quoted as part of KSh 50,000–200,000 builds [S21, S22] — meaning the skill is already being sold, badly, by generalists.

### 5.3 The ones to rule out now, with reasons

**AI/ML engineer** (row 5) is the most oversold path for a beginner in 2026. It requires mathematics, production engineering, and evaluation discipline, and it competes with people who have all three. The AI money available to you *now* is not model-building; it is **evaluation, annotation, and workflow installation** (section 9.7 and ventures V20, V28).

**Product manager** (row 10) is not an entry-level occupation anywhere, and in Kenya it is usually filled by promoting an engineer or an operations person. Nobody hires an associate PM with no shipped product.

**Solutions architect, TPM, engineering manager** (rows 11, 15, and the top of row 1) are all second-decade roles. Aiming at them from zero is not ambition, it is mis-sequencing.

**Mobile developer** (row 8) is technically accessible but commercially thin in Nairobi: local app budgets are small, and the global market prefers developers with store history. If you go mobile, go via a client who is paying for an app, not via a course.

### 5.4 What "top of the ladder" actually requires, in every case

Across all sixteen, the terminal roles share four requirements that no certificate provides:

1. **Ownership of a system that other people depend on.** Not code you wrote; a thing that breaks when you are asleep.
2. **A decision record.** Evidence that you chose between alternatives and were right often enough to be trusted.
3. **The ability to make other people productive.** Reviewing, mentoring, writing the document that stops a meeting.
4. **A reputation held by people who are not you.** References, not testimonials you wrote.

Lane A gives you (1) and (2) early if you sell systems rather than deliverables. Lane B gives you (3) and (4). This is why the sequence is service → employment → product, and not the reverse.

---

## 6. The capability stack from zero

The goal is not "learn programming". It is: **be able to take a business process, model it in data, automate part of it, and prove the result.** That is a 12-month build at 40 hrs/week, and it is testable at every stage.

### 6.1 The four blocks, in order

**Block 1 — Weeks 1–6: Spreadsheets, data, and the truth about numbers.** Spreadsheet fluency (lookups, pivots, clean tables), CSV handling, and one structured query language. Deliverable: take a real Kenyan business's export — M-Pesa statement, sales book, stock list — and produce a reconciled summary. You are done when someone pays you for it. This block is not glamorous and it is where most of the money is.

**Block 2 — Weeks 6–16: One language, one framework, one database.** Python or JavaScript, not both. One web framework. One relational database, with real schema design, not an ORM tutorial. Deliverable: a small internal tool with login, one form, one list, one export. Do not build a social app. Build the thing V01 or V13 needs.

**Block 3 — Weeks 16–32: Integration and deployment.** HTTP APIs, authentication, webhooks, error handling, and the specific art of integrating a payment provider. Deploy to a real server with a real domain, backups, and logs. Deliverable: a live system with a paying user, uptime you can see, and a documented rollback.

**Block 4 — Weeks 32–52: Engineering discipline.** Version control used properly, tests on the parts that break, code review (give and receive), and one AI-assisted workflow you can defend. Deliverable: a public repository with a README a stranger can follow, and one code review you gave on someone else's work.

### 6.2 The 20% that produces 80% of the hiring signal

Employers and clients cannot evaluate your knowledge. They evaluate five observable things:

1. **Does the thing work when they click it?** (deployment)
2. **Can they read what you built?** (README, schema, one diagram)
3. **Do you handle being wrong?** (a fixed bug, documented)
4. **Do you finish?** (a project with an end date and a user)
5. **Can you explain it to a non-technical person in 90 seconds?** (the stranger test, section 7.3)

Everything else — the fourth framework, the certification, the LeetCode streak — is optional until these five exist.

### 6.3 What to deliberately not learn yet

Cloud certifications (capital-gated, and meaningless without a system to run), Kubernetes, blockchain, prompt-engineering courses, and any second programming language. Each is a way to feel like you are progressing while not earning.

---

## 7. A portfolio that meets global standard

### 7.1 Why most Kenyan portfolios fail

The typical portfolio is a template site with three clone projects, screenshots, and no users. A reviewer in Nairobi or Berlin spends 40 seconds on it and learns nothing about whether you can be trusted with a production system. The fix is not better design. It is **evidence of consequence**.

### 7.2 The five artefacts, in the order they should exist

| # | Artefact | What it proves | Standard to hit |
|---|---|---|---|
| 1 | **One live system with a real user** | You can ship | A URL, a real business name, a number that changed (hours saved, shillings collected) |
| 2 | **A reconciliation case study** | You can handle messy money data | Before/after: 400 M-Pesa lines, 180 invoices, 12 unmatched, all resolved, with method |
| 3 | **A written technical decision record** | You can choose and defend | One page: context, options, decision, what you would reverse |
| 4 | **A public repository with a README** | You can be read | Setup in under 10 minutes on a clean machine; schema diagram; known limitations listed |
| 5 | **A 90-second screen recording** | You can explain | No slides; you, the screen, the problem, the result |

Artefact 1 is the only one that cannot be faked and the only one that matters to a first client. Artefacts 2–5 are what convert a client into an employer.

### 7.3 The stranger test

Give the portfolio link to someone who does not know you, with no explanation, and ask three questions: *What does this person do? What did they build? Would you trust them with your invoices?* If any answer is "I'm not sure", the portfolio has failed, regardless of how it looks. Run this test monthly with a different stranger.

### 7.4 Global-standard specifics that Kenyans routinely get wrong

- **English written in the portfolio must be edited.** CUE's employer findings name communication as a top weakness among graduates [S6]. This is fixable in a week and it is the cheapest credibility you can buy.
- **Do not hide that you are in Kenya.** Timezone is an asset for European clients; RemoShift's country-eligibility data shows Europe is a real market for EAT-overlapping work [S5]. Hiding location creates a trust problem at the contract stage.
- **Put prices on your services page.** Fewer than 1 in 100 Kenyan job adverts state pay [S7]; the reverse is true of good service businesses. A price is a filter, not a weakness.
- **Show the boring system, not the beautiful landing page.** Buyers of business software are persuaded by a screenshot of a reconciled ledger, not by a hero image.

---

## 8. Is sector specialisation crucial?

### 8.1 The short answer

**Not at entry. Yes at month 12 onward. And it is the wrong axis to specialise on first.**

### 8.2 Why industry specialisation fails at zero

Specialising by industry means claiming to understand a clinic, a school, or a matatu SACCO. Buyers in those sectors are sold to by people with ten years inside them, and they can tell within one meeting whether you have ever stood in their back office. You have not. An industry claim you cannot back is worse than no claim, because it invites the one question you cannot answer.

### 8.3 Why workflow specialisation works instead

A workflow is a repeated, observable, painful sequence that exists in every industry: money comes in, money must be matched to what it was for, a record must be filed, someone must be told what happened. Workflow expertise is:

- **Verifiable in a demo**, which industry expertise is not.
- **Transferable**, so your second customer costs a third of your first.
- **Priced on outcome**, not on your CV, which is the only way to charge well without a reputation.

The Visa data is the clearest evidence available that Kenyan SME pain is workflow-shaped, not industry-shaped: invoice tracking (30%), payroll records (27%), and financial reporting (26%) cut across retail, services, hospitality, and professional firms alike [S20].

### 8.4 What the evidence says about specialisation and price

The claim that specialists charge 2–3× generalists circulates widely and is supported mainly by vendor content and rate-guide aggregators, which is Tier D evidence and should be treated as directional only. One aggregated rate dataset puts a generalist full-stack developer and a niche-specialised developer with the same years of experience at a **80–100%+ rate gap**, and puts marketplace rates **20–40% below** direct-client rates for the same skill [S23]. Upwork's own published ranges show the spread plainly: web developers **US$15–50/hr** against web analytics **US$40–83/hr** and agile consultants **US$50–120/hr** [S18].

**Derived reading:** the premium is not for "specialising" as an identity. It is for moving from *building things* to *being responsible for an outcome someone measures*. That is a positioning change available to you in month three, not a five-year expertise project.

### 8.5 The recommended specialisation, and when

| Period | Specialise in | Do not specialise in |
|---|---|---|
| Months 0–6 | **One workflow**: reconciliation, arrears, or statutory filing | Any industry, any technology |
| Months 6–12 | **One buyer type** within that workflow (e.g. wholesale distributors) | A whole sector |
| Months 12–24 | **One sector's version** of the workflow, with two reference customers | A second workflow |
| Months 24+ | Sector depth plus a product, if the workflow repeats enough to productise | Services breadth |

This is the sequence that produces both cash and a moat. Skipping to the last row is how people end up with a "platform" and no customers.

---

## 9. Every income avenue, with the mechanics that actually matter

Nine lanes exist. They are listed in the order a person in your position should consider them, not in order of prestige.

### 9.1 Lane 1 — Local employment

**Mechanic.** A Kenyan employer pays a salary, deducts PAYE, NSSF, SHIF, and the Affordable Housing Levy, and remits them. Employer statutory cost is roughly **7.6% of gross** on top of salary (NSSF 6% capped at KSh 6,480/month, AHL 1.5%, NITA KSh 50) [S12]. Minimum wage for a general labourer in Nairobi is **KSh 18,047.40/month** excluding housing allowance (Legal Notice 108 of 2026, effective 1 May 2026) [S12] — irrelevant to you, but it fixes the floor of the formal labour market.

**What matters.** Only 25.3% of graduates are employed within six months and the average wait is 11.6 months [S6]. Nairobi holds ~80% of adverts [S7]. Senior-titled adverts outnumber entry-level 6:1 [S7]. **Conclusion: the job board is the worst channel and the referral is the only channel.** Referrals come from clients, which is why Lane A precedes Lane B.

**Rate anchor.** Local junior salaries sit materially below the remote equivalent; the prior brief in this folder benchmarks Nairobi bands against FNF's 70-company cost survey and Plane payroll data. For the remote equivalent, Arc's own network data for Kenya-based developers is **US$51,274 average** and **US$54,712 senior** [S19].

### 9.2 Lane 2 — Global freelance marketplaces

**Mechanic.** You list a service, bid on posted work, get paid through the platform, and withdraw to a Kenyan bank or mobile wallet. Upwork's published ranges for the work you can actually do today: web developers **US$15–50/hr**, web designers **US$15–30/hr**, WordPress/WooCommerce **US$15–29/hr**, Webflow **US$20–45/hr**, data analysts **US$20–50/hr**, bookkeepers **US$11–25/hr**, transcription **US$12–22/hr** [S18, S27]. Clients on Upwork's basic plan pay a **5% marketplace fee** on payments [S14].

**What matters.** Marketplaces are a price-discovery engine, not a career. The bottom of every range is where a new account starts, and the platform's own economics push you toward speed over depth. **Use them for the first 20 reviews, then move the relationship direct** — aggregated rate data puts marketplace rates **20–40% below** direct-client rates for the same skill [S23].

**Verdict.** Good for weeks 4–20. Bad as a permanent home.

### 9.3 Lane 3 — Direct local service contracts

**Mechanic.** You quote a Kenyan business in shillings, invoice them, get paid by M-Pesa or bank transfer. No platform, no fee, no international compliance. **This is the only lane where your location is an advantage rather than a filter.**

**Actual advertised Kenyan market prices (Tier D, but they are real prices customers pay):**

| Service | Advertised range | Source |
|---|---|---|
| Basic informational website | KSh 20,000–30,000 | WPfoss, Nov 2026 [S21] |
| Professional business website | KSh 50,000–120,000 | WPfoss [S21] |
| E-commerce site | KSh 50,000–200,000 | WPfoss [S21] |
| Custom web application | KSh 200,000–500,000+ | WPfoss [S21] |
| Business website, other vendors | KSh 35,000–80,000 / KSh 95,000–355,000 | Owldid; Sparkle [S25, S24] |
| Custom business systems (school, HR, inventory, CRM) | KSh 160,000–650,000 | Sparkle [S24] |
| School management system (subscription) | KSh 9,999/month | Owldid [S25] |
| POS software subscription | KSh 1,499–14,999/month (US$12–115) | sell.ke [S22] |
| POS per till, other vendors | KSh 1,500–5,000/month | Thabiti [S26] |
| Owned POS system (one-off) | KSh 30,000–150,000 | Thabiti [S26] |
| M-Pesa add-on to an existing site | KSh 5,000 one-off | WPfoss [S21] |
| Website maintenance | KSh 4,000–20,000/month | Devure; WPfoss [S28, S21] |
| Monthly build-plus-maintenance retainer | from KSh 18,000/month | Owldid [S25] |

**What matters.** Two lessons hide in that table. First, **subscription pricing is normal in Kenya** — KSh 9,999/month for a school system and KSh 1,499/month for a POS tell you that SMEs will pay recurring amounts when the software carries their daily operations. Second, **the market is crowded at the website end and thin at the workflow end**: every vendor sells a website, almost none sells "your invoices will match your M-Pesa by the 3rd of the month".

### 9.4 Lane 4 — Global product ecosystems

**Mechanic.** You publish into someone else's store, they handle billing and discovery, you keep most of the revenue.

| Channel | Economics | Source |
|---|---|---|
| **Shopify App Store** | **0% revenue share on your first US$1m lifetime**; 15% above; plus 2.9% payment processing | Shopify developer docs [S29] |
| **Notion Marketplace** | Notion handles tax and refunds; **1% FX fee** for non-US creators; USD pricing; approval is a waitlist reviewed at Notion's discretion | Notion help [S30] |
| **WordPress plugins (self-hosted sales)** | Among makers with at least US$1,000 in sales, average **~US$43,000/year**; top makers over **US$700,000** | Freemius, Oct 2026 [S31] |
| **Chrome extensions** | **No store billing** — Google shut down Chrome Web Store Payments in 2020, so you must bill yourself | BigIdeasDB [S32] |
| **Gumroad / template shops** | Extremely top-heavy: top 10% of Notion templates at ~**US$7,560 lifetime**; revenue per product peaks at 2–3 products | InsightRaider, Sep 2026 [S33] |

**What matters.** Shopify is the single best product channel available to a Kenyan solo developer right now, because the 0%-to-US$1m structure means the platform takes nothing while you are small, and because merchants are businesses with budgets rather than consumers with appetites. Chrome extensions are the worst, because you must build your own billing and the store gives you no discovery advantage to compensate.

### 9.5 Lane 5 — Content and audience

**Mechanic.** Publish; monetise through ads, sponsorships, affiliates, or by selling your own service to the audience.

**What matters, honestly.** This lane has the worst ratio of effort to first shilling of anything on this list and the least reliable published data. Platform payouts depend on country-of-viewer, not creator, and the payout thresholds are high enough that most African creators never cross them. Treat it as a **distribution asset for Lane 3**, not an income lane: a YouTube channel or a newsletter that produces three inbound client enquiries a month is worth more to you in year one than any ad revenue. Anyone who tells you otherwise is selling a course.

### 9.6 Lane 6 — Teaching and coaching

**Mechanic.** Paid cohorts, corporate training, one-to-one sessions, or curriculum licensing, priced per person or per engagement.

**What matters.** You cannot teach what you have not done, and buyers can tell. The version that works for you is narrow and late: once you have closed five clients on one workflow, you can teach that workflow to other freelancers or train a client's staff. Teaching *code* in Nairobi is a saturated, low-trust market you should not enter with no track record.

### 9.7 Lane 7 — AI data and evaluation work

**Mechanic.** You are paid hourly, in USD, to grade model outputs, label data, write evaluations, or red-team prompts. No portfolio is required; there is a screening test and a quality bar maintained through continuous review.

**What matters.** This is the most accessible USD income available to a Kenyan with no reputation, and Upwork's own data shows the split that matters: freelancers doing AI work earn **34% more per hour**, and those doing *complex* AI-augmented work saw earnings rise **45% year on year**, while low-complexity generative work grew 90% in contract volume but **fell 13% in per-contract earnings** [S34]. Translation: sell judgement, not generation.

**Advertised rates (Tier D aggregator, but real postings):** search-quality rating and annotation **US$12–19/hr**; computer-vision annotation **US$10–17/hr**; AI coding model evaluation **US$24–72/hr**; Python/SQL data-query evaluation **US$23–40/hr** [S35]. The high end requires demonstrable technical skill — which is precisely what Block 1 and Block 2 of the capability stack build.

### 9.8 Lane 8 — Grants, tenders, and institutional contracts

**Mechanic.** NGOs, county governments, and donor programmes procure software and services through published tenders and framework agreements.

**What matters.** Real money, slow cycles, and document-heavy qualification. You cannot win these alone at month three; you can subcontract to someone who already wins them, which is a legitimate and underrated route into institutional work. The skill to build first is written proposals, not code.

### 9.9 Lane 9 — Relocation and employment abroad

**Mechanic.** Employer-sponsored or intra-company transfer to a market where the same skill pays 5–10× local rates.

**What matters.** This is a three-to-five-year outcome, not a plan. It becomes available *after* Lane B produces a specialisation someone abroad needs. The countries with the largest remote-eligible markets in the RemoShift index are the US (45.8% of postings), the UK, Canada, and India — and geo-eligibility is a legal constraint, not a preference [S5].

### 9.10 The nine lanes, compared

| Lane | Buyer | Currency | Realistic price | Ramp | Ceiling | Capital | Recommend |
|---|---|---|---|---|---|---|---|
| 1 Local employment | Kenyan employer | KES | Market junior rate | 6–18 mo | Local senior / manager | 0 | Yes, months 9+ |
| 2 Freelance marketplaces | Global SMB | USD | US$15–50/hr at start | 4–8 wks | Plateaus fast | 0 | Yes, months 1–5 |
| 3 Direct local service | Kenyan SME | KES | KSh 25k–200k/project; KSh 5k–18k/mo | **2–6 wks** | KSh 400k/mo as a studio | <20k | **Primary** |
| 4 Product ecosystems | Global merchants | USD | US$9–99/mo per customer | 4–12 mo | Unbounded | <20k | Months 12+ |
| 5 Content | Advertisers/audience | USD/KES | Effectively zero at first | 12–24 mo | Slow | 0 | Only as marketing |
| 6 Teaching | Individuals/employers | KES/USD | Per seat | 12+ mo | Moderate | 0 | Months 18+ |
| 7 AI data/evaluation | AI labs & vendors | USD | US$12–72/hr | **1–3 wks** | Hourly ceiling | 0 | Yes, as bridge |
| 8 Tenders/grants | Institutions | KES/USD | Contract-sized | 6–18 mo | High but lumpy | Low | Via subcontract |
| 9 Relocation | Foreign employer | USD/EUR | 5–10× local | 36–60 mo | Highest | 0 | Outcome, not plan |

---

## 10. The 30 ventures, scored

### 10.1 How these were selected

Three filters, applied before scoring. Each idea had to (a) be startable with under KSh 20,000, (b) reach a paying customer without a reputation, and (c) be deliverable by one person using tools that already exist. Ideas requiring a licence, a physical premises, staff, or an investor were excluded. Every idea is a **workflow someone already pays to have done badly**.

Prices shown are **my recommended launch prices**, anchored on the advertised Kenyan market rates in section 9.3 where a comparable service exists, and labelled as estimates where no anchor exists. "Days to first cash" is an estimate of elapsed days from start to a cleared payment, assuming full-time effort and direct selling.

### 10.2 The table

| ID | Venture | Who pays | Launch price (est.) | Days to first cash | DK /10 | Build capital | Main risk |
|---|---|---|---|---|---|---|---|
| **V01** | Invoice-to-M-Pesa reconciliation service | SME owner, wholesale/retail | KSh 25,000 setup + KSh 6,000/mo | **21** | **9** | <5k | Owner won't share statements |
| **V02** | School fees ledger + CBC records | Private primary/junior schools | KSh 45,000 + KSh 5,000/mo | 45 | **9** | <10k | School-year seasonality |
| **V03** | eTIMS-ready POS reseller/integrator | Retail, pharmacy, restaurant | KSh 30,000 setup + KSh 3,000/mo | 30 | 8 | <20k | Vendor dependency |
| **V04** | SACCO books + statutory returns | SACCOs, welfare groups | KSh 40,000 + KSh 8,000/mo | 60 | 8 | <5k | Needs accounting credibility |
| **V05** | Rental arrears + statement manager | Landlords, 5–50 units | KSh 20,000 + KSh 400/unit/mo | 30 | 8 | <5k | Landlord distrust of software |
| **V06** | Payroll bureau for small firms | Firms with 5–40 staff | KSh 350/employee/mo | 30 | 6 | <5k | Statutory change risk |
| **V07** | Clinic records + SHA claim pack | Small private clinics | KSh 60,000 + KSh 10,000/mo | 75 | 8 | <15k | Long trust cycle |
| **V08** | Hotel/guesthouse booking + folio | Small guesthouses | KSh 35,000 + KSh 5,000/mo | 60 | 5 | <10k | OTA integration complexity |
| **V09** | Matatu/SACCO fleet cash control | SACCOs, fleet owners | KSh 50,000 + KSh 5,000/mo | 60 | 8 | <15k | Sector access, cash culture |
| **V10** | Restaurant POS + stock | Cafés, small restaurants | KSh 30,000 + KSh 3,000/mo | 45 | 5 | <15k | Crowded, price-sensitive |
| **V11** | Contractor job costing + quotes | Fundis, small contractors | KSh 25,000 + KSh 3,000/mo | 40 | 8 | <5k | Low willingness to pay |
| **V12** | Agrovet/stock ledger | Agrovet and hardware shops | KSh 25,000 + KSh 2,500/mo | 45 | 8 | <5k | Thin margins |
| **V13** | Wholesale WhatsApp order book | Wholesalers, distributors | KSh 35,000 + KSh 6,000/mo | **25** | **9** | <10k | WhatsApp API cost |
| **V14** | Practice billing for law/accounting firms | 2–15 person practices | KSh 45,000 + KSh 8,000/mo | 50 | **9** | <10k | Professional resistance |
| **V15** | Church/NGO contribution register | Churches, small NGOs | KSh 20,000 + KSh 2,000/mo | 45 | 4 | <5k | Very low budgets |
| **V16** | Website-in-a-week fixed offer | SMEs, professionals | KSh 35,000 flat | **14** | 6 | <3k | Race to the bottom |
| **V17** | M-Pesa Daraja integration as a service | Businesses with a site or app | KSh 25,000 per integration | **18** | **9** | <3k | Safaricom approval delays |
| **V18** | eTIMS onboarding + invoice cleanup | Newly registered businesses | KSh 8,000 per onboarding | **20** | 7 | <3k | Commodity service |
| **V19** | Data cleanup + monthly dashboards | SMEs, NGOs, schools | KSh 20,000 + KSh 5,000/mo | **21** | **9** | <3k | Scope creep |
| **V20** | AI workflow installation (one process) | SMEs, agencies, NGOs | KSh 40,000 + KSh 8,000/mo | 40 | **9** | <5k | Hype collapse, overpromise |
| **V21** | Tech career coaching for graduates | Graduates, parents | KSh 5,000/session | 30 | 6 | <2k | No credibility yet |
| **V22** | Tender/RFP response writing | SMEs bidding for contracts | KSh 15,000 per bid | 40 | 5 | <2k | Unverifiable win rate |
| **V23** | B2B content repurposing | Agencies, consultancies | KSh 30,000/mo retainer | 30 | 5 | <3k | Commodity, AI-substitutable |
| **V24** | QA-as-a-service for local software teams | Software houses, fintechs | KSh 60,000/mo retainer | 45 | **9** | <5k | Needs access to their builds |
| **V25** | Diaspora-owned SME bookkeeping | Kenyan SMEs with diaspora owners | US$150/mo | 45 | **9** | <5k | Trust and timezone of client |
| **V26** | Vertical micro-SaaS on one workflow | Global SMEs in one niche | US$29–99/mo | 120 | **9** | <20k | No distribution |
| **V27** | Template/productised toolkit library | Freelancers, small firms | US$19–49 one-off | 90 | 5 | <5k | Top-heavy returns |
| **V28** | AI evaluation + annotation subcontracting | AI labs, data vendors | US$15–35/hr | **14** | 4 | 0 | Rate compression |
| **V29** | Paid niche newsletter (Kenyan business ops) | Operators, consultants | US$8/mo | 180 | 5 | <2k | Audience build time |
| **V30** | Payments middleware / USSD-API product | Local developers, fintechs | US$49/mo | 120 | 8 | <20k | Regulatory surface |

### 10.3 What the table says when read as a whole

**Four ideas can take money inside three weeks:** V16 (website-in-a-week), V17 (Daraja), V18 (eTIMS), V19 (data cleanup), plus V01 and V13 at three to four weeks. All six share the same property — **the deliverable is something the buyer can see working in one sitting**, and none requires the buyer to change how they work for more than a day.

**Everything scoring 9 shares three properties:** a workflow that already costs the buyer money every month, a price that is small relative to that cost, and no dependence on the buyer being technologically adventurous. Every idea scoring 4–5 fails at least one of those.

**Nothing scores 10.** Criterion 8 of the DK checklist — *does it harness your strengths?* — is the binding constraint. You have no strengths yet in the sense that checklist means: no track record, no domain depth, no network. Ten of the thirty still score 1 on it, but in only three cases (V01, V13, V24) is the reason genuinely positional: you are physically in Nairobi and can walk into a wholesaler's yard, and you can sit in the same room as a Kenyan software team. The other seven rest on things you can acquire within weeks — spreadsheet fluency, an integration you can learn from public documentation, a workflow you have already run by hand.

---

## 11. Eight ventures in detail

These are the eight I would actually start, in the order I would start them. Each card answers the only questions that matter in the first month: what is the pain, what exactly do you sell, what do you charge, where do the first ten customers come from, how do you deliver it before you can build it, and when do you quit.

### 11.1 V01 — Invoice-to-M-Pesa reconciliation

**The pain, measured.** 30% of Kenyan SMEs say tracking outstanding invoices is difficult, and 26% say preparing financial reports is difficult (Visa, n=256) [S20]. The underlying cause is structural: most owners reconcile by reading an M-Pesa statement against a notebook or a spreadsheet, by hand, at month end.

**The offer.** "By the 3rd of every month you get: every M-Pesa receipt matched to an invoice or flagged as unmatched, a list of who owes you what and for how long, and one page showing money in, money out, and what is left. KSh 25,000 to set up your records, KSh 6,000/month to keep them current."

**Why they buy.** It replaces a task they already hate, it produces a document they can take to a lender, and it costs less than the interest on one late invoice.

**First ten customers.** Not online. Walk the wholesale and hardware cluster on your nearest market street, ask for the owner, and open with one question: "When you want to know who owes you money, what do you do?" Anyone who answers with a notebook is a lead. Ten conversations a day for two weeks produces ten customers.

**Delivery before software.** Do it manually in a spreadsheet for the first three clients. You are selling the outcome, not the tool. The tool comes when you have done it by hand five times and know exactly which steps repeat.

**Defensibility.** The client's historical ledger becomes yours to maintain. Switching means re-entering two years of records. That is a real moat, and it is available in month one.

**Kill criteria.** If after 60 conversations nobody will pay KSh 15,000, the price is wrong or the buyer is wrong — change the buyer type (try distributors with field sales, who have worse records) before abandoning the workflow.

### 11.2 V13 — Wholesale WhatsApp order book

**The pain.** A wholesaler takes orders all day on WhatsApp from dukas and resellers: voice notes, photos of handwritten lists, "same as last week plus two". The order is then re-typed into a book, then into an invoice, then into eTIMS. Every retype loses money and creates disputes.

**The offer.** "Your customers order by WhatsApp as they do now. You get one screen with every open order, priced from your own price list, ready to convert into an eTIMS invoice in one click. KSh 35,000 to set up, KSh 6,000/month."

**Why they buy.** It removes the retyping, not the habit. This distinction matters: products that demand a behaviour change fail in this market; products that sit behind an existing habit sell.

**First ten customers.** Start with any wholesaler who already sends you (or anyone) a weekly price list as a WhatsApp image. That image is proof they are running their business through WhatsApp. There are thousands of them.

**Delivery before software.** Run it as a concierge service for two clients: they forward orders to a dedicated number, you return a priced order sheet within 30 minutes. Charge KSh 3,000/month for that. You will learn the real edge cases — credit terms, returns, unit conversions — in two weeks at zero build cost.

**Defensibility.** Their price list and customer credit ledger live in your system. High switching cost, low technical complexity.

**Kill criteria.** If wholesalers will not pay for the concierge version, they will not pay for the software version either.

### 11.3 V17 — M-Pesa Daraja integration as a service

**The pain.** Every Kenyan business with a website eventually wants to collect money on it, and the integration is a specialised, badly-documented job. Vendors quote it as a bolt-on — one Nairobi studio prices M-Pesa on an existing site at **KSh 5,000 one-off** [S21], which tells you the market expects it cheap and treats it as trivial. It is not trivial: Daraja credentials, callback handling, idempotency, reconciliation of the C2B confirmation against your own order record, and failure paths.

**The offer.** "Live M-Pesa collection on your site or app in 5 working days, including the Safaricom application, callback handling, and a reconciliation report that matches every payment to an order. KSh 25,000 per integration. KSh 5,000/month to keep it monitored."

**Why they buy.** Because the alternative is a developer who has never done it, discovering the callback problem after launch.

**First ten customers.** Every web design studio in Nairobi. They sell websites and cannot do payments well. Offer to be their subcontractor at KSh 18,000 per integration, white-labelled. Ten studios is more work than you can handle in year one.

**Delivery.** This is one of the few ventures where you must build before selling, but the build is small and the documentation is public. A working demo store that takes KSh 1 and shows the reconciliation is your entire sales asset.

**Defensibility.** Reputation for a narrow, high-anxiety integration. Once three studios trust you, you are their default.

**Kill criteria.** None on the demand side — the demand is structural. The risk is Safaricom approval friction, so price the work as time-and-materials if go-live slips.

### 11.4 V19 — Data cleanup and monthly dashboards

**The pain.** The same Visa survey puts 26% of SMEs at "difficult" on financial reporting [S20]. Every one of them has data; none of them has a trustworthy number.

**The offer.** Two products, deliberately separated. **Cleanup: KSh 20,000 one-off** — "give me your exports, I return a clean dataset and tell you what was wrong with it." **Dashboard: KSh 5,000/month** — "one page, updated monthly: sales, stock, who owes you, what you spent."

**Why they buy.** Cleanup is a one-off decision an owner can make on the spot. The dashboard is a subscription they can cancel, which lowers the commitment. Selling the one-off first is how you get the subscription.

**First ten customers.** Anyone who has ever sent you an Excel file with merged cells. Also: NGOs and schools, which have reporting obligations and no analyst.

**Delivery.** This is Block 1 of the capability stack wearing a business suit. Do it in a spreadsheet first; move to SQL when a client's data exceeds what a spreadsheet opens reliably.

**Defensibility.** Weak on its own. It becomes defensible when the monthly dashboard becomes the source of truth the owner quotes to their bank.

**Kill criteria.** If cleanup clients never convert to dashboards after three months, the subscription has no value and you should sell cleanup repeatedly instead.

### 11.5 V24 — QA as a service for local software teams

**The pain.** Kenyan software houses ship fast and test by clicking. Nobody owns quality. RemoShift's data confirms the structural point globally: junior intake survives where work is supervised by design, and QA-adjacent roles carry the highest junior share [S5].

**The offer.** "For KSh 60,000/month I test every release before it goes to your client: a written test plan, a regression pass, a bug list with reproduction steps, and a go/no-go note." Start at KSh 35,000 for one product.

**Why they buy.** A single production bug in a client demo costs them more than the retainer, and hiring a QA person costs far more than KSh 60,000/month fully loaded.

**First ten customers.** Software houses, fintechs, and agencies with 5–40 staff. Find them on LinkedIn by searching for Nairobi companies with "we're hiring a developer" posts — hiring signals mean delivery pressure.

**Delivery.** Manual first, with a disciplined written format. Automation (Playwright, Cypress) comes when a client's regression suite is stable enough to be worth automating, which is also when you can raise the price.

**Defensibility.** You accumulate their regression knowledge. That is exactly the kind of switching cost that survives.

**Kill criteria.** If you cannot get a second retainer within 90 days of the first, the buyer is wrong — try fintechs, where the cost of a bug is measured in regulatory terms.

### 11.6 V26 — Vertical micro-SaaS on one workflow

**The pain.** A workflow that repeats identically across hundreds of businesses in one niche, currently done in a notebook or a spreadsheet.

**The offer.** One job, done completely, at US$29–99/month. Not a platform. Not a suite. The Shopify App Store is the best distribution channel available to you because it charges **0% on your first US$1m in lifetime revenue** and 15% thereafter, plus 2.9% processing [S29] — meaning the platform takes nothing while you are proving the idea.

**Why this is last, not first.** Distribution is the constraint, not code. Solo-founder share of new companies has risen, but the products that survive are the ones with a distribution channel — search, direct sales, integrations, or a community. A product with no channel is a hobby with a database.

**First ten customers.** Existing service clients. If five of your reconciliation clients run the same workflow, that workflow is a product. Charge them US$29/month instead of KSh 6,000/month and let the pricing signal which side of the business you are building.

**Delivery.** Build only after five paying service clients do the same thing manually. The service business is the product's specification, its funding, and its first customers.

**Kill criteria.** If you cannot get five service clients on the workflow, there is no product. If you can, and none will prepay for software, the workflow is a service, not a product — and a service business at KSh 400,000/month is a perfectly good outcome.

### 11.7 V20 — AI workflow installation

**The pain.** Owners have heard about AI and cannot name one process it would fix. Meanwhile the money is shifting: freelancers doing AI work earn **34% more per hour**, complex AI-augmented work grew earnings **45% year on year**, and low-complexity generative work grew 90% in volume while **falling 13% in per-contract earnings** [S34].

**The offer.** "One process, fixed: you tell me the most annoying repeated task in your business, I install a working AI-assisted version of it in two weeks, and I train one person to run it. KSh 40,000 plus KSh 8,000/month to keep it working." Examples that sell: drafting quotations from a price list, summarising supplier emails into a purchase list, turning a month of WhatsApp complaints into a categorised report.

**Why they buy.** Because it is scoped to one process with a measurable before and after, not a "digital transformation".

**First ten customers.** Existing clients. This is an upsell, not a cold sale. Cold-selling AI to a Kenyan SME in 2026 mostly produces scepticism; installing it inside a relationship you already have produces a case study.

**Delivery.** Do not build models. Build workflows around tools that exist, and be explicit that you are installing a process, not inventing intelligence.

**Defensibility.** Moderate. The defensible part is the training and the maintenance, not the prompt.

**Kill criteria.** If clients cannot name a process in the first meeting, stop selling AI and sell reconciliation. The demand for AI is real but shallow at SME level; the demand for not doing boring work is deep.

### 11.8 V05 — Rental arrears and statement manager

**The pain.** A landlord with 5–50 units tracks rent on WhatsApp and a notebook. Arrears are discovered late, statements are hand-written, and every dispute is a memory contest.

**The offer.** "Every tenant gets a monthly statement by SMS or WhatsApp on the 1st. You get one page: who paid, who is behind, by how much, for how long. KSh 20,000 to set up, KSh 400 per unit per month."

**Why they buy.** The per-unit price scales with their portfolio, so a 30-unit landlord pays KSh 12,000/month without feeling overcharged, and the statement itself does the collections work.

**First ten customers.** Property managers and landlords in Nairobi's mid-market rental belts (Kasarani, Embakasi, Ruaka, Kilimani service plots). Ask a caretaker who the landlord is; caretakers know everything.

**Delivery.** Manual statement generation for the first five clients. The automation is a scheduled message, which is a weekend of work once the format is stable.

**Defensibility.** Tenant ledger history plus the fact that changing systems mid-tenancy is disruptive for the landlord.

**Kill criteria.** If landlords demand the software be free and only pay per statement, sell per statement — the unit economics still work.

---

## 12. Appendix — DK Good Idea Checklist scoring

### 12.1 The framework, as applied

The DK book's Good Idea Checklist (pp.16–17) asks ten questions of a business idea. I scored each 1 or 0 — no half marks, because half marks are how bad ideas survive. The questions, in the book's terms:

| # | Criterion | The question being asked |
|---|---|---|
| 1 | **Gap in the market** | Is there a real, unmet need — something people already try to solve badly? |
| 2 | **Innovates** | Does it do something new, or materially better, rather than the same thing again? |
| 3 | **Challenges alternatives** | Does it beat what customers do now, on a dimension they care about? |
| 4 | **Stands out** | Can a buyer tell it apart from the ten similar offers they have already seen? |
| 5 | **Meets expectations** | Will it deliver what was promised, on time, at the stated quality? |
| 6 | **Good value** | Will the customer feel they got more than they paid for? |
| 7 | **Clear purpose** | Can you state what it does, and for whom, in one sentence? |
| 8 | **Harnesses your strengths** | Does it use skills, knowledge, contacts, or position you actually have today? |
| 9 | **Growing market** | Is demand rising rather than flat or shrinking? |
| 10 | **Scalable** | Can revenue grow without cost growing in proportion? |

**Two honest notes on the method.** First, criterion 8 is scored against your position *today*, which is why it is 0 for most ideas and why nothing reaches 10. That is the checklist working correctly, not a flaw in the ideas. Second, a score of 8 or 9 is not a prediction of success; it is a statement that the idea has no structural defect visible before you start.

### 12.2 Scores

| ID | Venture | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | **Total** |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V01 | Invoice/M-Pesa reconciliation | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | **9** |
| V02 | School fees + CBC records | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | **9** |
| V03 | eTIMS-ready POS | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | **8** |
| V04 | SACCO books + returns | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | **8** |
| V05 | Rental arrears manager | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | **8** |
| V06 | Payroll bureau | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | **6** |
| V07 | Clinic + SHA claims | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | **8** |
| V08 | Hotel booking + folio | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | **5** |
| V09 | Matatu/SACCO fleet cash | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | **8** |
| V10 | Restaurant POS | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | **5** |
| V11 | Contractor job costing | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | **8** |
| V12 | Agrovet/stock ledger | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | **8** |
| V13 | Wholesale WhatsApp order book | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | **9** |
| V14 | Practice billing (law/accounting) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | **9** |
| V15 | Church/NGO contributions | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | **4** |
| V16 | Website-in-a-week | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | **6** |
| V17 | Daraja integration service | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | **9** |
| V18 | eTIMS onboarding | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | **7** |
| V19 | Data cleanup + dashboards | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | **9** |
| V20 | AI workflow installation | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | **9** |
| V21 | Tech career coaching | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | **6** |
| V22 | Tender/RFP writing | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | **5** |
| V23 | B2B content repurposing | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | **5** |
| V24 | QA-as-a-service | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | **9** |
| V25 | Diaspora SME bookkeeping | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | **9** |
| V26 | Vertical micro-SaaS | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | **9** |
| V27 | Template library | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | **5** |
| V28 | AI evaluation subcontracting | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | **4** |
| V29 | Paid niche newsletter | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | **5** |
| V30 | Payments middleware/API | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | **8** |

### 12.3 What the scores mean

**Ten ideas score 9.** All ten have a measured gap, a workflow that already costs the buyer money, a clear one-sentence purpose, and a growing market. Four of the ten fail only on scalability (V13, V17, V20, V24), because they are services — which is correct and not a problem: a service at KSh 200,000/month is a better outcome than a product with no users.

**No idea scores 10, and that is the finding.** Criterion 8 ("harnesses your strengths") is 1 for only ten of the thirty, and it is never 1 for the same reason twice. For V01, V13 and V24 the advantage is positional and cannot be bought: you are physically in Nairobi, able to stand in a wholesaler's yard or a software team's office, speaking both languages, with nothing else competing for your time. For the other seven it is something acquirable in weeks — spreadsheet fluency, an integration you can learn from public documentation, a workflow you have already run by hand for a client.

**Eight ideas score 5 or below, and none should be your first business.** V15 (church/NGO contribution registers, 4) and V28 (AI evaluation subcontracting, 4) fail hardest — budgets too thin in the first case, rate compression with no accumulation of position in the second. V08 (hotel booking), V10 (restaurant POS), V22 (tender writing), V23 (content repurposing), V27 (templates) and V29 (paid newsletter) each score 5: crowded, price-sensitive, or building no asset that compounds. V28 remains useful as a two-week cash bridge while V01 is being sold; it is not a business.

---

## 13. The 90-day plan and the 12-month map

### 13.1 Days 1–14: choose and demonstrate

- Pick **one** workflow. Default: V01 (reconciliation) if your nearest market street is wholesale or hardware; V19 (data cleanup) if you have spreadsheet confidence and no walkable market.
- Build a demo on **fake data that looks like theirs**. 300 M-Pesa lines, 180 invoices, 12 unmatched. Nothing else.
- Write a one-page offer: the problem in their words, the deliverable, the price, the timeline, your phone number. No logo, no stock photos.
- List **40 named businesses** within walking or matatu distance. Name, owner if known, what they sell, why they are a lead.
- Start 10 conversations a day. The opening line is a question about their process, never a pitch.

**Day-14 checkpoint:** demo works on your laptop, 40 named leads, 10+ conversations held. If the demo is not working, the plan has failed at the only step that must work.

### 13.2 Days 15–30: first money

- 60 more conversations, 10 demos, one **paid pilot at KSh 15,000–25,000**. A pilot, not a discount — it must be paid, because unpaid pilots teach you nothing about willingness to pay.
- Register the business (Business Registration Service, via eCitizen) and open a separate account or wallet for business money.
- Deliver the pilot manually, in a spreadsheet, faster than promised.

**Day-30 checkpoint:** one cleared payment. If zero, change buyer type, not idea.

### 13.3 Days 31–60: repeat and systematise

- Deliver clients two and three at the **full price**; the pilot price is never repeated.
- Write the case study: before, after, numbers, in one page.
- Convert one client to a monthly retainer.
- Ask every client for **three named referrals** — not "do you know anyone", but "who are the three business owners you drink tea with".
- Begin Block 1 of the capability stack: SQL against your own client data.

**Day-60 checkpoint:** two to three paid clients, KSh 60,000+ cumulative, one retainer signed, one page case study published.

### 13.4 Days 61–90: make it a position

- Productise delivery: a checklist, a template, a fixed scope, a fixed price.
- Publish a one-page site with **prices visible**, the case study, and a booking link.
- Apply to **five local roles per week**, each with the case study attached and a specific paragraph about that employer's product or client.
- Offer V17 or V18 as an add-on to every existing client.
- Take one AI evaluation contract only if cash is short — cap it at 15 hours a week.

**Day-90 checkpoint:** KSh 100,000+ cumulative revenue **or** a signed job offer; three portfolio artefacts of the five in section 7.2; Block 1 complete.

### 13.5 The 12-month map

| Month | Revenue target (est.) | Clients | Portfolio artefacts | Capability | Employment |
|---|---|---|---|---|---|
| 3 | KSh 60,000 cumulative | 2–3 | Live system, case study | Block 1 | — |
| 6 | KSh 100,000/month | 5–6 + retainer | + decision record, repo | Block 2 | Applying |
| 9 | KSh 150,000/month | 7–8, 3 retainers | + 90-second video | Block 3 | Offer stage |
| 12 | KSh 150,000–250,000/month or salary | 8–10 | All five | Block 4 | Employed or contracted |

These are **estimates**, and they assume 40+ hours a week and a walkable market. They also assume you do not spend months building something nobody asked for. The most common way this plan fails is not price or skill; it is spending month two writing code instead of selling.

---

## 14. Conflicts, risks, and what would change this answer

### 14.1 Unresolved conflicts in the evidence

| Conflict | Position A | Position B | How I handled it |
|---|---|---|---|
| **Turnover tax rate** | **3%** for MSMEs with turnover KSh 1m–25m (PwC, Finance Act 2026, reviewed 17 Jul 2026) [S39] | **1.5%** effective 19 Mar 2024 (KRA's own TOT publication) [S38]; KRA's investor page still says **1%** and a KSh 50m ceiling [S38 via KRA site] | Treated as **unresolved**. Confirm on iTax before issuing any invoice. Do not assume the lower rate |
| **Kenyan graduate employment** | 25.3% within six months, 11.6 months average (CUE) [S6] | Nation/Standard reporting of the same report agree on the headline numbers but the duration table rests on **N=102** [S6, S45] | Headline used; precision flagged in section 3.4 |
| **Junior share of remote work** | 1.2% explicitly junior (RemoShift index) [S5] | Junior roles are less likely to be posted publicly, so the true share may be slightly higher | Used as an upper bound on the difficulty, not an exact rate |
| **Kenya-based remote developer pay** | US$51,274 average (Arc network, expected salaries of vetted developers) [S19] | Survivorship bias: only people who passed vetting are in the sample | Used as a ceiling for a *later* stage, not a current expectation |
| **Kenyan web design prices** | KSh 15,000–35,000 basic from some vendors [S21, S25] | KSh 95,000–355,000 from others [S24] | Both shown in section 9.3. The spread is real and reflects scope, not error |
| **Data protection registration** | Registration mandatory above KSh 5m turnover **or** 10+ employees [S42, S43] | Certain sectors are never exempt regardless of size (education, health, financial services, telecoms, transport, direct marketing) [S42] | Stated as a threshold rule with the sector exception, not as a blanket requirement |

### 14.2 Risks to this plan, ranked

1. **You build instead of selling.** Highest probability, highest cost. Mitigation: no code until a paid pilot exists, in writing, with a price.
2. **Cash flow kills you at month two.** Kenyan SMEs pay late. Mitigation: 50% deposit, and never more than one client's fees outstanding at a time.
3. **Tax and compliance exposure.** eTIMS applies to **all persons in business**, VAT-registered or not, since 1 September 2023, and from 1 January 2024 an expense not supported by an eTIMS invoice is not deductible [S36, S37, S44]. If you store personal data at scale — tenant ledgers, clinic records, customer lists — ODPC registration applies above the thresholds and is **KSh 4,000 for micro/small entities, renewable at KSh 2,000 every two years** [S42, S43]. Penalties are real; budget a morning to get this right before client three.
4. **Client concentration.** One client at 70% of revenue is a job with worse terms. Mitigation: cap any client at 40% of revenue from month four.
5. **The AI rewrite of entry-level work.** Low-complexity generative work already shows volume growth with falling per-contract earnings [S34]. Mitigation: stay on the judgement side (reconciliation decisions, QA go/no-go, workflow design), which is where the premium sits.
6. **Health and burnout.** One person running delivery, sales, and learning breaks. Mitigation: fixed hours, one non-negotiable day off, and no client work after 20:00.

### 14.3 What would change this answer

- **If you already have a personal referral into a Nairobi software house or fintech**, skip to Lane B immediately and use Lane A only as proof of work. The 11.6-month average does not apply to referred candidates.
- **If you had two or more years of any professional experience** (sales, operations, teaching), the sequencing changes: sell services in your existing domain first, because domain credibility is the asset you actually have.
- **If capital were above KSh 500,000**, the calculus on certifications and paid apprenticeships changes, though not the sequencing.
- **If a Kenyan employer offers you a junior role this month**, take it and run Lane A on evenings only. Employment is a faster credential than self-employment, and it is the thing you are currently missing.
- **If KRA confirms the 3% turnover tax**, the compliance-driven ventures (V03, V18) become *more* attractive, not less, because complexity is what you are selling relief from.

---

## 15. Gaps and confidence

### 15.1 What this brief could not establish

- **No Kenyan occupation-level wage projections to 2035 exist**, and no national occupational-prestige survey. Any forward-looking pay claim would be extrapolation, so none is made here.
- **No reliable published data on Kenyan freelance earnings by skill.** Platform dashboards are private; the public aggregators are either paywalled lead-generation or too small to generalise.
- **No verified cost-of-living figure** is used, because the source could not be re-verified in this session and a wrong one would distort every price recommendation.
- **YouTube and creator payout rates for Kenya** are not verified here. Section 9.5 therefore describes mechanics only, with no numbers.
- **African startup funding data** was gathered earlier in this project but is not relied upon, because it does not change the recommendation for a solo founder with no capital.
- **Venture day-counts and revenue targets are estimates**, constructed from the price anchors and typical SME sales cycles. They are the least reliable numbers in this document and should be treated as targets to test, not forecasts.

### 15.2 Confidence by claim type

| Claim | Confidence | Why |
|---|---|---|
| Entry-level technical hiring is severely constrained | **High** | Three independent sources (Indeed, SignalFire, NY Fed) agree in direction and magnitude [S1–S4] |
| Remote junior roles are rare and geo-restricted | **High** | Single large index, but transparent methodology and consistent with the EOR cost structure [S5, S9] |
| Kenyan graduates face a long, experience-gated transition | **High** | Government-published study, corroborated by national press [S6, S45] |
| Kenyan SME pain is workflow-shaped, not industry-shaped | **Medium–High** | One 256-firm survey, but the three top pain points are administrative and cut across sectors [S20] |
| Kenyan service price bands | **Medium** | Vendor pages are Tier D and disagree by 2–3×; the ranges are real but scope-dependent [S21–S26] |
| Local service work is the fastest route to first income for this profile | **Medium–High** | Inference from price anchors, sales-cycle mechanics, and the absence of any credential gate |
| DK scores | **Medium** | The criteria are applied consistently, but criterion 8 depends on a judgement about your current position |
| Specific revenue targets and day-counts | **Low** | Estimates. Test them in the first 30 days and revise |

---

## 16. Sources

| ID | Source | Publisher | Published / updated | URL |
|---|---|---|---|---|
| S1 | The Labor Market Is Tilting Toward Seniority (software development: 69.3% senior, 4.5% entry, Q1 2026) | Indeed Hiring Lab | 23 Jul 2026 | https://hiringlab.indeed.com/2026/07/23/the-labor-market-is-tilting-toward-seniority |
| S2 | AI and Job Postings: From Destruction to Creation? (71% of rebound senior, 37% AI-titled) | Indeed Hiring Lab | 8 Jul 2026 | https://www.hiringlab.org/2026/07/08/ai-and-job-postings-from-destruction-to-creation |
| S3 | State of Tech Talent Report 2026 (new-grad hiring −65% / −76%; SWE 55% of hiring) | SignalFire | Jun 2026 | https://www.signalfire.com/blog/signalfire-state-of-talent-report-2026 |
| S4 | The Labor Market for Recent College Graduates (CS unemployment 7.0%, underemployment 19.1%) | Federal Reserve Bank of New York | Feb 2026 release | https://www.newyorkfed.org/research/college-labor-market |
| S5 | State of Remote Hiring Q3 2026 (137,587 postings; junior 1.2%; no country restriction 2.1%) | RemoShift | 9 Sep 2026 | https://remoshift.com/guides/state-of-remote-hiring-2026-q3 |
| S6 | Employability of Graduates in Kenya: A Study of Perceptions and Expectations of Employers (25.3%; 11.6 months; Table 3, N=102) | Commission for University Education | Jun 2026 | https://www.cue.or.ke/index.php?Itemid=495&download=297:employability-graduates&id=90:research-reports&option=com_phocadownload&view=category |
| S7 | What 1,674 Kenyan job adverts tell us about the job market (6:1 senior to entry; 80% Nairobi; <1% state pay) | Monica | 5 Nov 2026 | https://monicahr.com/blog/kenya-geo-putting-every-job-in-the-right-county |
| S8 | Micro, Small and Medium Establishment (MSME) Survey — Basic Report (7.4m MSMEs; 1.5m licensed; 14.9m employed) | Kenya National Bureau of Statistics | Sep 2016 | https://www.knbs.or.ke/wp-content/uploads/2023/09/2016-Micro-Small-and-Medium-Enterprises-Basic-Report.pdf |
| S9 | Employer of Record in Kenya 2026: Costs and Providers (US$349–599/mo; KES 77,588 example) | EOR Ledger | 27 Oct 2026 | https://www.eorledger.com/countries/kenya |
| S10 | Employment laws in Kenya 2026 (EOR from US$199; AOR US$99; CMS US$19) | Payoneer | 10 Apr 2026 | https://www.payoneer.com/resources/workforce-management/employment-laws/kenya |
| S11 | Employer of Record in Kenya: 2026 Startup Guide (US$299/mo; contractors invoice USD, employees paid KES) | Shor | 4 Aug 2026 | https://shorpay.com/blog/guides/kenya |
| S12 | Employer of Record in Kenya: Complete 2026 Guide (statutory ~7.6%; minimum wage KES 18,047.40, Legal Notice 108 of 2026; Deel/Remote US$599) | HiveDesk | 2026 | https://www.hivedesk.com/compliance/employer-of-record-kenya |
| S13 | Employer of Record and Payroll Services — Kenya (contractor management from US$29/mo) | Remote | 2026 | https://remote.com/country-explorer/kenya |
| S14 | Arc.dev Alternatives and Pricing (acceptance rates: Toptal 3%, Arc 2%, Lemon 1.2%, Proxify 1%, Turing 1%; Upwork client fee 5%) | Second Talent | Nov 2026 | https://www.secondtalent.com/alternatives/arc-dev |
| S15 | Best Remote Job Boards for Software Engineers in 2026 (vetted pools, 3+ years experience) | RoamJobs | 15 Sep 2026 | https://roamjobs.com/guides/getting-hired/best-remote-job-boards-for-software-engineers/ |
| S16 | For Talent — how matching works; network requirements | Andela | 2026 | https://www.andela.com/for-talent |
| S17 | Andela jobs and careers (8 open roles, 9 Nov 2026) | TheJobsMap | 9 Nov 2026 | https://www.thejobsmap.com/company/andela |
| S18 | Upwork Hourly Rates: Rates by Skill and Experience in 2026 | Upwork | 2 Nov 2026 | https://www.upwork.com/resources/upwork-hourly-rates |
| S19 | Remote Software Developer Salary in Kenya 2026 (US$51,274 avg; US$54,712 senior; DevOps US$57,399) | Arc.dev | 2026 | https://arc.dev/salaries/software-engineers-in-kenya |
| S20 | Digital payment gaps continue to weigh on Kenyan SMEs (Visa Pay and Get Paid 2026; n=256; 19% integrated, 81% appeal, 30% invoices, 27% payroll, 26% reporting) | Capital FM | 3 Nov 2026 | https://capitalfm.africa/digital-payment-gaps-continue-to-weigh-on-kenyan-smes-visa-report-finds |
| S20b | Digital payments fail to solve SMEs' productivity gap — report (corroboration, same survey) | The Star (Kenya) | 2 Nov 2026 | https://www.the-star.co.ke/business/2026-11-02-digital-payments-fail-to-solve-smes-productivity-gap-report |
| S21 | How Much Does a Website Cost in Kenya? 2026 Pricing Guide (KSh 20k–30k basic; 50k–120k professional; M-Pesa add-on KSh 5,000) | WPfoss | 4 Nov 2026 | https://wpfoss.ke/blog/website-cost-kenya |
| S22 | POS System Cost in Kenya 2026 (KSh 1,499–14,999/mo; US$12–115) | sell.ke | 2026 | https://sell.ke/pos-pricing-kenya |
| S23 | Developer Rate Data (junior web US$25–35/hr; marketplace rates 20–40% below direct) | CodeTalentHub | 25 Jul 2026 | https://www.codetalenthub.io/developer-rate-data |
| S24 | How Much Does a Website Cost in Kenya in 2026? Real Price Ranges (KSh 95k/180k/355k; systems 160k–650k) | Sparkle Online Solutions | 27 Jul 2026 | https://sparkleonlinesolutions.com/blog/website-development-cost-kenya-2026 |
| S25 | Web Design Pricing in Kenya 2026 (35k–350k tiers; school system KSh 9,999/mo; retainer from KSh 18,000/mo) | Owldid | 28 May 2026 | https://owldid.com/blog/web-design-pricing-kenya-2026 |
| S26 | POS System Price in Kenya (eTIMS-Ready) 2026 (KSh 1,500–5,000/till; owned 30k–150k; support from 10k/mo) | Thabiti Technologies | 30 Sep 2026 | https://www.thabititechnologies.com/blog/pos-system-price-kenya |
| S27 | How Much Do Freelancers Make in 2026? (role rate table) | Upwork | 2026 | https://www.upwork.com/resources/how-much-do-freelancers-make |
| S28 | Website & Software Pricing in Kenya (maintenance KSh 4,000/mo) | Devure Technologies | 2026 | https://devuretechnologies.com/pricing |
| S29 | Revenue share for Shopify App Store developers (0% to US$1m lifetime; 15% above; 2.9% processing) | Shopify | 2026 | https://shopify.dev/docs/apps/launch/distribution/revenue-share |
| S30 | Sell templates on Notion Marketplace (1% FX fee for non-US creators; waitlist review) | Notion | 2026 | https://www.notion.com/help/selling-on-marketplace |
| S31 | How do WordPress Plugin Developers Make Money? (≥US$1,000 sellers average ~US$43,000/yr; top >US$700,000) | Freemius | 4 Oct 2026 | https://freemius.com/blog/how-wordpress-plugin-developers-make-money |
| S32 | How to Monetize a Chrome Extension in 2026 (Web Store Payments removed 2020) | BigIdeasDB | 12 Sep 2026 | https://bigideasdb.com/how-to-monetize-a-chrome-extension |
| S33 | Notion Template Earnings on Gumroad (top 10% ~US$7,560 lifetime; 24,724 sellers) | InsightRaider | 23 Sep 2026 | https://insightraider.com/en/answers/how-much-can-you-make-selling-notion-templates-on-gumroad |
| S34 | Future Workforce Index 2026 (AI work +34%/hr; complex AI work +45% YoY; low-complexity −13%/contract) | Upwork Inc. (investor release) | 14 Jul 2026 | https://investors.upwork.com/news-releases/news-release-details/upworks-future-workforce-index-2026-how-ai-redefining-value-work |
| S35 | Remote company directory for Kenya-based applicants (advertised rates; paywalled aggregator — Tier D) | KenyaRemoteJobs | 2026 | https://kenyaremotejobs.com/companies |
| S36 | Learn about eTIMS (all persons in business; small-business buyer-initiated invoicing) | Kenya Revenue Authority | 2026 | https://www.kra.go.ke/helping-tax-payers/faqs/learn-about-etims |
| S37 | On-boarding of Non-VAT Taxpayers on eTIMS (effective 1 Sep 2023; deductibility from 1 Jan 2024) | Kenya Revenue Authority | 17 Nov 2023 | https://www.kra.go.ke/news-center/public-notices/2071-on-boarding-of-non-vat-taxpayers-on-etims |
| S38 | Unpacking Turnover Tax (1.5% from 19 Mar 2024; KSh 1m–25m; excludes professional/management/training fees) | Kenya Revenue Authority | Oct 2024 (rev.) | https://www.kra.go.ke/images/publications/Everything-About-Turnover-Tax.pdf |
| S39 | Kenya — Corporate — Significant developments (turnover tax 1%→3%; DST repealed, SEP tax 3%) | PwC Worldwide Tax Summaries | 17 Jul 2026 | https://taxsummaries.pwc.com/kenya/corporate/significant-developments |
| S40 | Kenya enacts changes under the Tax Laws (Amendment) Act, 2024 (5% WHT on resident digital-marketplace income; SEP replaces DST) | EY Global Tax News | 2025 | https://globaltaxnews.ey.com/news/2025-0233-kenya-enacts-changes-under-the-tax-laws-amendment-act-2024-and-other-legislation |
| S41 | eTIMS for Freelancers in Kenya (VAT, TOT and WHT are separate decisions; TOT excludes professional fees) | Risiti | 5 May 2026 | https://dashboard.getrisiti.com/blog/etims-for-freelancers |
| S42 | FAQs — registration of data controllers and processors (thresholds; KSh 4,000 micro/small; never-exempt sectors) | Office of the Data Protection Commissioner | 2026 | https://www.odpc.go.ke/faqs |
| S43 | The Data Protection (Registration of Data Controllers and Data Processors) Regulations, 2021 (Legal Notice 265) | Kenya Law | 2022 | https://new.kenyalaw.org/akn/ke/act/ln/2021/265/eng@2022-12-31 |
| S44 | E-invoicing in Kenya (2026): mandate status, deadlines and requirements | e-invoicing.org | 2026 | https://e-invoicing.org/kenya |
| S45 | Report: Why Kenyan graduates struggle to find employment | Daily Nation | 16 Sep 2026 | https://www.nation.africa/kenya/news/education/report-why-kenyan-graduates-struggle-to-find-employment-5597362 |

---

*Prepared 11 November 2026. All figures are as published by the cited source on the date shown. Where a source could not be re-verified in this session, the claim was omitted rather than estimated. Prices in Kenyan shillings are vendor-advertised market rates, not guarantees. Nothing in this document is legal, tax, or investment advice; the tax and data-protection positions in section 14.2 should be confirmed with KRA and the ODPC before invoicing.*
