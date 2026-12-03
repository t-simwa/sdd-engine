# 20 — Portfolio Wave 2 — four additional flagship projects (F6–F9)

**Status:** final · **Date:** 16 November 2026 · **Companion to:** file 13 (which holds F1–F5 and the shared production bar — section 4 of file 13 applies to every project in this file verbatim and is not repeated). · **Evidence base:** six Parallel research streams run 16 November 2026 (health-tech OSS gaps, education/learning-tool gaps and AI-tutoring research, smallholder agtech, developer-tools/AI-infrastructure white space, low-resource-language AI and accessibility, and open-source virality mechanics), plus the November 2026 GitHub trending data from the file 13 research pass.

**Scope decisions (user-confirmed):** four new projects (F6–F9); deep specs live in this file, with file 13 carrying the integration summary; the wave-2 projects are a **portfolio menu** — selected 1–2 per year against the checklist in section 2, not auto-scheduled; all markets, Kenya and global, with finance explicitly excluded (F3/F4/F5 already carry the payments thesis); at least some projects must demonstrate world-class production-grade UI and mobile delivery; mobile stack decided per project by ADR.

**The proof sentence for this file:** after reading it, a stranger should conclude that the builder can find unsolved problems in markets they don't already know, evaluate ideas with a disciplined checklist instead of enthusiasm, and ship products whose interface quality is itself the evidence — in health, education, language, and developer infrastructure.

---

## 1. What the research found

### 1.1 Education: the models fail at the part that matters

The 2026 AI-tutoring research is unusually conclusive for a young field:

- **EduClaw-Bench** (August 2026) evaluated AI-agent configurations over a 30-day learning horizon with simulated learners built from real knowledge-tracing data: **almost none of the model/agent combinations — including frontier models — maintained strong tutoring performance over time.** Sustained tutoring demands remembering learner progress, spacing practice, and maintaining strategy — "learner modeling, orchestration, and pedagogical memory."
- **ELBench** evaluated nine models across education-specific dimensions: **the two education-specialized models failed to lead in either education-specific module.** Specialization alone doesn't solve it.
- **The NUMI RCT** (6,000+ middle-school students, August 2026): AI-tutored students progressed more slowly and attempted fewer questions but answered more accurately when they did — the tradeoff is time-vs-quality, and the design question is whether intervention uses time well.
- **The WZB study** (January 2026): AI tutors amplify the returns to structured, goal-directed learning for students who already have self-regulation — and do nothing for those who don't. Learner modeling is the bottleneck, again.
- **Brookings** (January 2026): most platforms individualize rather than personalize, and feedback is answer-level when it must be **step-level** — verification plus elaboration, "high information" and "forward focused."
- Meanwhile the tool landscape is split: **Anki+FSRS** owns flashcard scheduling ("out-schedules every app" — but it schedules cards, not tutoring), and the commercial tutoring apps are closed. **Nobody owns the tutor's brain** — the learner model, pedagogical memory, and strategy layer — as open infrastructure.

### 1.2 Developer infrastructure: permission is the named unsolved gap

The **State of Open Source AI 2026** (September 2026) maps the entire agent-infrastructure stack layer by layer — orchestration, memory, tools/context, sandboxes, evaluation, payment — and finds products for every sub-layer except one. Its own words: **"Permission & identity · the unsolved gap"** and "Every harness sub-layer has products except permission." The eval-tooling lane, by contrast, is crowded (promptfoo, DeepEval, Langfuse, Phoenix, Braintrust, Inspect, agentevals, ReviewBench — with OpenAI's hosted Evals shutdown in November 2026 absorbed by promptfoo). The AI-in-Practice 2026 survey adds context: 48% of teams now point coding agents at production logs; human feedback (86%) dominates evals; "vibes" rose as a quality check — the industry is improvising judgment without infrastructure. The MCP-side governance gap (file 13's F2 evidence) is the enterprise slice of the same hole; the developer/consumer slice — what a *person* sees, grants, and revokes when an agent wants access — has no standard and no product.

### 1.3 Language and accessibility: the models arrived; the applications didn't

- **Sunflower v2** (Sunbird AI, September 2026): open ASR for 51 African languages (lowest published WER on AfriVox-v2 and SimbaBench, beating Gemini and Meta's Omnilingual), TTS for 20 voices, translation models, and — the milestone — **an on-device speech-to-speech model small enough to run on a phone with no server.** All open-licensed on Hugging Face.
- **The gap is upstream of the models:** the African NLP survey (2026) and the DLI state-of-the-field paper agree that ~98% of Africa's 2,000 languages are unsupported and data is the bottleneck — but Sunbird, Masakhane, the African Languages Lab (40 languages, 19B tokens, 12,628 speech hours), and Microsoft's LINGUA Africa call (26 projects, 50+ languages) are actively filling the model/data layer. **What nobody ships is the developer kit**: there is no open, embeddable, offline-first voice pipeline (wake word → STT → intent → TTS) with UI components that lets an app developer build a voice-first app in Luganda, Dholuo, or Hausa in a weekend. Sunbird has models and a proof-of-concept app (Sunbird Tutor); a kit is a different artefact, and the GSMA/PAFO field research explains why it matters: voice in local languages is *the* adoption unlock for the majority of users literacy and connectivity exclude — BayKart's voice listings took post-harvest losses from 40% to 15% with 2,300 farmers; only ~5% of sub-Saharan Africans use digital agriculture services because text-first tools don't fit.
- The same gap is global: most of the world's ~7,000 languages have no voice tooling. "Offline voice for the next billion" is a category with one open kit absent.

### 1.4 Health: the platform layer is crowded; the component layer has a named opening

OpenMRS (80+ countries), OpenEMR, DHIS2, CARE, and the national EMR waves own the platform layer — building another EHR/HIS is replication with regulatory exposure. But the field's own practitioners name the component layer as open: an NHS engineering-standards contributor (May 2026) lists what's actually solved vs not — NHS number handling solved, SNOMED tooling solved, growth charts solved — and then: **"Clinical Calculators such as QRISK3 and CHADS2Vasc would be a good area to work on. There are plenty of online calculators like MDCalc, but no libraries that would be embeddable in an EHR. Extra points for standardising the UI and for making it work in multiple languages."** MDCalc — the tool every clinician uses — is closed-source, ad-supported, and not embeddable. The awesome-healthcare list confirms the adjacent trend: small, sharp, self-hostable components (GitEHR, HealthChain, Phlox the open scribe) are where the energy is. The patient-facing personal-record space has new entrants (mirobody, HealthWallet.me, health-assistant) — crowded enough to avoid. The calculators gap is precise, documented by a domain insider, globally relevant, and buildable with the plan's validation discipline.

### 1.5 What makes open-source projects go viral (the mechanics, researched)

- **Launch-day data** (138 repo launches, 2024–2025): HN exposure yields +121 stars/24h on average (+289/week), with a heavy tail — the median launch is modest and a few go viral. **Posting timing matters** (12:00–17:00 UTC best, ~200-star swing); the "Show HN" tag itself shows no advantage after controlling for maturity.
- **The demo is the product.** The zerobrew post-mortem (6.8k stars): "I made the demo look fast" — the loading-state design was as important as the 5–20× speedup; "many people already wanted it to exist" is the precondition. The 2026 trending lists confirm design quality is now a category: unslop (13.2k stars/month), taste-skill (115k), impeccable (110k) — "catch AI slop before it ships" is a market signal that **interface quality is a differentiation axis**, not decoration.
- **Launch is a system, not a post:** repo-as-landing-page (link the repo, not a site), quickstart that works first try, launch-week coordination across HN/Reddit/X/Product Hunt, then sustained content — launch spikes decay in ~72 hours; the flywheel is comments→docs→releases→posts. Case data: OpenLore 135→1,700 stars in one month; Corsair 300→2,000 in five weeks — both from deliberate distribution, not luck.
- **Stars are a lagging indicator and a liability when gamed:** ~6M suspected fake stars (2019–2024, ICSE 2026), promotion effect under two months then lasting damage; GitHub prohibits rank abuse. Measure installs, cloners, contributors, deployments.
- **Fake-it-not:** the trending repos that endure solve a felt problem with a demo that proves it in seconds. Every F6–F9 spec below therefore includes a **hero demo** as a first-class deliverable.

### 1.6 Considered and excluded (the uniqueness filter applied beyond finance)

- **Another EHR/HIS/patient-record system** — OpenMRS/OpenEMR/CARE/mirobody/HealthWallet own it; regulatory weight without differentiation.
- **An agtech farmer platform** — the need is documented and painful, but the space is dense with funded startups (AgroCenta, Farmerline, mLouma, Elevarm, M-Omulimisa), adoption is gated on trust-and-distribution economics more than software, and GitHub virality is structurally weak there. The voice-kit idea that survives (F8) serves farmers *as one of its reference apps* instead.
- **Another eval/observability tool** — promptfoo/DeepEval/Langfuse/Phoenix/Braintrust/Inspect/agentevals/ReviewBench; the lane is saturated and OpenAI's shutdown migration already has a designated winner.
- **Agent memory, harnesses, orchestration** — claude-mem, mem0, ECC, orca, ponytail: the 2025–26 land grab already happened (file 13 section 3.2).
- **Creative tooling (video editor class)** — OpenCut's 43.9k-star rise shows demand, but the "open-source X for creative pros" lane now has well-funded entrants in every category.
- **Civic participation platforms** — Decidim and Polis are mature and excellent; a newcomer adds duplication, not leverage.

---

## 2. The good-ideas checklist (defined, then scored)

Grounded in Paul Graham's "How to Get New Ideas" (ideas live in "promising territory" next to discovered things; look for "made of identified X"; schlep blindness hides the valuable ideas; live in the future and notice what's missing) and YC's standing evaluation criteria (problem real and painful; market large or growing; "why now"; founder-market fit; distribution path; unfair advantage), merged with file 13's uniqueness filter. Every F6–F9 project is scored against all ten gates with named evidence; a project that fails a gate is not built — the checklist is a gate, not a vibe.

| # | Gate | The question | Evidence standard |
| --- | --- | --- | --- |
| G1 | Identified problem | Is the pain named by people who have it, in their words? | Quotes/data from users or practitioners, dated |
| G2 | Demand evidence | Is anyone already paying, building workarounds, or measuring the gap? | Survey numbers, spend, benchmarks, or hand-built alternatives |
| G3 | Existing substitutes mapped | What do people do today, and why is it not enough? | Named products/projects with their documented limits |
| G4 | Uniqueness | Does an implementation of this exact niche exist? | The section 1.6-style exclusion map, checked this quarter |
| G5 | Why now | What changed in the last 12–24 months that makes this newly possible or newly urgent? | Dated capability/market/regulatory shifts |
| G6 | Founder-market fit (schlep-worthiness) | Does this builder have unfair advantage — skill intersection, data, community, lived context? | The specific intersection, stated |
| G7 | Scalable distribution | Is there a channel that reaches users without permission? | Named channels with evidence they reach this audience |
| G8 | Defensibility after AI | Does it survive "an agent could build this in a weekend"? | The moat is data, trust, community, standards position, or operational depth — not code volume |
| G9 | Scope honesty | Can a v0.1 exist in ≤6 weeks of part-time work, with the vision intact? | The slice is named; the rest is a roadmap |
| G10 | Values gate | Does it make the builder's name worth having? Public good without harm? | One paragraph, honest |

**Scoring (evidence-based, per project):** every gate is pass/fail with a one-line evidence citation; the summary table in section 7 shows the result. All four pass all ten; the citations differ.

---

## 3. F6 — `tutor-core`: the open pedagogical engine for AI tutors

### 3.1 Problem and evidence

Every AI tutoring product re-implements — badly — the same missing organ: **the tutor's brain.** The EduClaw-Bench finding is the cleanest statement of it: over a 30-day horizon, almost no model/agent combination maintained strong tutoring performance, because sustained tutoring requires **remembering learner progress, spacing practice, and maintaining strategy** — learner modeling, orchestration, pedagogical memory (section 1.1). ELBench shows education-specialized models don't fix it; the WZB study shows the fix must include self-regulation support, which no model has; Brookings specifies the feedback requirement (step-level, verification + elaboration, high-information, forward-focused) that current products don't meet. Meanwhile the learning-science layer is settled knowledge — spaced practice (d≈0.62), interleaving (g≈0.65), retrieval practice, mastery progression — and exists nowhere as a reusable engine. Anki+FSRS proves the demand for the scheduling slice (it "out-schedules every app" and is beloved precisely for the algorithm); tutoring apps prove the demand for the interaction slice; the engine that joins them — the thing the benchmarks measure and find missing — is open territory.

### 3.2 Checklist scoring (summary; full citations in section 1.1)

G1 ✓ benchmark authors and tutoring researchers name it ("learner modeling, orchestration, pedagogical memory") · G2 ✓ benchmarks exist to measure it; commercial products ship inferior in-house versions; Anki's popularity proves scheduling demand · G3 ✓ Anki (cards only, no learner model), commercial tutors (closed, answer-level feedback), raw LLM prompting (no memory across sessions) · G4 ✓ no open pedagogical engine exists (checked November 2026) · G5 ✓ the 2026 benchmarks created the vocabulary and the visible failure; on-device models make private learner data feasible · G6 ✓ the plan's own learning-science base (file 19 section 3) and the builder's daily use of P12's method · G7 ✓ GitHub + the edtech developer community + the benchmarks' audiences · G8 ✓ the moat is the validated pedagogy and the community of researchers contributing studies — not code · G9 ✓ v0.1 = learner model + FSRS-compatible scheduler + step-level feedback contract, one subject · G10 ✓ open-source pedagogy is one of the highest-leverage public goods available.

### 3.3 Thesis and proof sentence

**Thesis:** if the pedagogical layer — learner model, pedagogical memory, scheduling, and a step-level feedback contract — exists as an open, model-agnostic engine with a published eval harness, then every AI tutor (commercial or hobbyist) can stop improvising pedagogy, and the benchmarks gain a baseline to beat.

**Proof sentence:** "After reading this repository, a person should conclude that I can translate learning science into a working system — with the studies cited, the effects measured, and the failures documented — and that I can build the boring infrastructure a hot field is missing."

### 3.4 Architecture and key decisions

```text
┌──────────────────────────────────────────────────────────────┐
│ tutor-core                                                   │
│                                                              │
│ packages/engine (TypeScript, zero deps, deterministic)       │
│   learner/     learner model: per-skill mastery estimates,   │
│                confusion patterns, self-regulation signals   │
│   memory/      pedagogical memory: what was taught, what     │
│                was missed, what was retried, session summaries│
│   scheduler/   FSRS-compatible spaced scheduling + mastery   │
│                gates + interleaving policies (file 19 section 3)    │
│   feedback/    the step-level feedback contract: typed       │
│                hints/scaffolds, never answer-first           │
│   strategy/    session planner: what to practice now and why,│
│                explainable (every decision cites its rule)   │
│ packages/adapters                                              │
│   llm/         LLM adapter interface: the engine calls the   │
│                model, the model never calls the pedagogy     │
│   storage/     local-first persistence (SQLite/OPFS)         │
│ apps/reference  the reference tutor: world-class UI, one     │
│                subject done perfectly (see 3.6)              │
│ evals/         the benchmark harness + datasets              │
└──────────────────────────────────────────────────────────────┘
```

**ADR-1 — The engine is deterministic and model-agnostic; the LLM is a component, not the brain.** Scheduling, mastery, and strategy are pure functions with cited rules; the LLM generates explanations *within* the contract the engine sets. This is the architectural answer to the benchmarks' finding: models fail at sustained pedagogy, so pedagogy must not live in the model. *Rejected:* LLM-as-judge pedagogy — the survey data (human feedback 86%, LLM-judge 38%) and the benchmark failures both point against it.

**ADR-2 — Every pedagogical decision is explainable and citable.** The strategy layer's output includes "why": which rule, which study, which learner state. This is both the trust feature and the research interface — a tutor app can show a parent *why* tonight's session is review-heavy.

**ADR-3 — Local-first learner data.** The learner model is the most sensitive educational data that exists; it lives on-device by default (SQLite/OPFS), sync is optional and E2E-encrypted. Privacy is also the distribution story for schools (the WZB/Brookings safeguard concerns become design features).

**ADR-4 — FSRS-compatible, not FSRS-dependent.** The scheduler speaks the FSRS parameter model so Anki decks and research import cleanly, but the implementation is owned (mastery gates and interleaving are additions FSRS doesn't model).

### 3.5 The eval harness (the project's sharpest edge)

The engine ships with **the benchmark the field is missing at the engine level**: simulated learners (built from knowledge-tracing datasets, EduClaw-style) + scoring for sustained-tutoring quality (retention curves, time-to-mastery, over-scaffolding detection) + the reference implementations of the published studies' conditions. The engine's own numbers against this harness are the README's headline: "here is the learner-model effect on 30-day retention, measured, with the baseline being prompt-only tutoring." Publishing the harness invites researchers to attack it — which is the community-building move.

### 3.6 The reference app — where the world-class UI lives

One subject, done perfectly: **mathematics practice for Kenyan secondary school (KCSE-aligned)** — chosen because it is global-relevant (algebra is algebra), locally grounded, and the NUMI RCT's domain. The UI bar: the design-quality standard the 2026 trending cluster (unslop, taste, impeccable) defines — editorial typography, motion with purpose, an interface that reads as designed rather than generated. Mobile: **Expo/React Native** (ADR: the plan's TS stack, over-the-air updates, one codebase to the web app; Flutter rejected here for stack divergence — revisitable per project). Offline-first by ADR-3: a student with a KES 2,000 phone and no bundle studies tonight's session on the matatu. The app is also the eval's human-subjects instrument: task-completion and retention measured on real users (the plan's community), published with the failures.

### 3.7 Production specifics (beyond file 13 section 4)

Assessment-content pipeline with provenance (every item cites its source and difficulty calibration); the content-review workflow (wrong pedagogy is a defect class with its own test suite — reviewer sign-off gates); child-safety and data-protection review (Kenya DPA + GDPR-aligned; no accounts required for local mode); accessibility to WCAG 2.2 AA (the plan's UI bar includes it everywhere); load profile is trivial (local-first) — the SLO that matters is sync integrity.

### 3.8 Traction plan, revenue, budget, kill criteria

**Traction:** (1) ship the engine + harness first with the benchmark numbers — researchers share measurements; (2) the narrate-the-build post: "The benchmarks proved AI tutors forget your student. Here's the memory they're missing."; (3) the reference app's demo video is the viral asset — a KCSE student's real retention curve, beautifully presented; (4) education-developer channels (the EdTech Insiders audience, the tutoring-benchmark communities) plus Kenyan study communities. **Revenue (research-decided):** the engine is MIT and stays free; the reference app is the wedge for a future hosted school product (Phase 9+ menu decision); near-term value is authority — "the person who built the pedagogy engine" is a hiring signal in every edtech interview. **Budget:** US$0–30/mo (local-first app, free-tier sync, eval compute within the file 13 ceiling). **Kill criteria:** if a major open-source tutoring engine ships with credible benchmarks before F6's v0.1 (menu decision point), pivot to the adapter/reference-app layer or drop from the menu — the checklist's G4 re-run decides.

---

## 4. F7 — `agent-permit`: permissions and identity for AI agents

### 4.1 Problem and evidence

The State of Open Source AI 2026 maps the agent stack and finds every layer stocked with products except one — its own diagram reads **"Permission & identity · the unsolved gap,"** with "Every harness sub-layer has products except permission" as the caption (section 1.2). The gap has two faces. Enterprise face: no policy checkpoint exists before tool execution (Microsoft's AGT post, file 13's F2 evidence) — but AGT-class tooling is heavyweight governance. Human face: **when an agent wants to act as you — read your email, open a PR, spend your money — there is no standard way to grant, scope, display, and revoke that permission.** OAuth solved this for apps-to-APIs twenty years ago; agents re-broke it: permissions are implicit (whatever tools are connected), invisible (buried in config files), unscoped (all-or-nothing), and unrevocable-in-practice. The AI-in-Practice survey's finding that teams improvise oversight ("vibes" as a quality check) is the same hole seen from the team side.

### 4.2 Checklist scoring

G1 ✓ named by the stack's own cartographers as the unsolved layer; enterprises blocked on auth/authorization (Sourcegraph field reports) · G2 ✓ every harness reinvents permission internally (the duplication pattern); enterprises pay for governance tooling · G3 ✓ config-file allowlists (invisible, all-or-nothing), Microsoft AGT (enterprise gateway, heavy), F2-class provenance (after-the-fact, not consent) · G4 ✓ no developer/consumer-grade permission standard or library exists (checked November 2026) · G5 ✓ agents crossed from demo to production in 2025–26 (Octoverse: 40%+ of PRs agent-started); the x402/Mastercard work proves machine-authorization is being built for *payments* — the general case is open · G6 ✓ the plan's payments-grade authorization discipline (F3's SoD, F2's records) is exactly the intersection · G7 ✓ GitHub + the agent-framework communities (LangChain/CrewAI/MCP) + the standards venues · G8 ✓ the moat is the standard position and the trust brand — "the permission layer" is a category-defining slot · G9 ✓ v0.1 = the permission schema + a TS SDK + consent UI components, working over MCP · G10 ✓ making agent power legible and revocable by humans is the right side of the field's biggest risk.

### 4.3 Thesis and proof sentence

**Thesis:** if agents' authorities are expressed as scoped, human-readable, revocable permission grants — a schema plus SDK plus consent UI, transport-agnostic (MCP, A2A, HTTP) — then agent deployments become legible to the people who bear their risk, and the ecosystem gets the layer its own map calls missing.

**Proof sentence:** "After reading this repository, a person should conclude that I can design a trust primitive end-to-end — schema, SDK, UI, and migration path — and that I understand authorization deeply enough to make it *usable*, which is where every prior attempt died."

### 4.4 Architecture and key decisions

```text
┌───────────────────────────────────────────────────────────────┐
│ agent-permit                                                  │
│                                                               │
│ packages/schema     Grant: {principal (agent identity),       │
│                     resource/tool scope, action class,        │
│                     constraints (rate, budget, time, args-    │
│                     schema subset), expiry, revocation,       │
│                     delegation chain ref (F2-compatible)}     │
│ packages/sdk-ts     Enforce + request: middleware for MCP     │
│                     servers/clients; `permit.request()` →     │
│                     consent flow; policy evaluation is        │
│                     deterministic (no model in the gate)      │
│ packages/sdk-py     Python SDK (the agent-framework world)    │
│ packages/ui         Consent + dashboard components: the       │
│                     human-readable grant card ("this agent    │
│                     may read your calendar, 20 req/hr,        │
│                     expires Friday, revoke now"), audit view  │
│ packages/cli        `agent-permit audit` — show every grant   │
│                     across every agent on this machine        │
│ apps/demo           The hero demo: one agent, three tools,    │
│                     a live consent moment, a live revocation  │
│                     mid-task, and the deny that saved the day │
└───────────────────────────────────────────────────────────────┘
```

**ADR-1 — Grants are data, enforcement is local, the standard is the schema.** The project ships the grant format and the reference enforcement; it does not run a server. *Rejected:* a hosted permission service — permission infrastructure that phones home is self-refuting.

**ADR-2 — Human-readable is a first-class requirement, not a nicety.** Every grant renders to a sentence a non-engineer can parse; the UI package enforces it (a grant that cannot be rendered plainly fails validation). This is the consumer-face differentiator against AGT-class tooling.

**ADR-3 — Deterministic evaluation at the gate.** Like F6's ADR-1: the model may *request*; the policy engine (pure functions over the grant) decides. Prompt injection cannot talk its way past a scope check.

**ADR-4 — F2 compatibility by design.** Grants reference delegation chains; provenance records cite the grant that authorized them. The two projects are the before/after of the same trust story — documented as an integration, not an accident.

**ADR-5 — The payments path is the wedge, not the whole.** Spend limits (the x402/AP2 world's "scoped authority") are one constraint type among many; the schema is general. This keeps F7 out of finance-territory overlap with F5 while riding its standardization momentum.

### 4.5 Security threat model (specifics)

The threat model *is* the product: **consent fatigue** (grants so granular users click through — mitigated by sensible defaults and the audit CLI making blanket grants visible); **scope-escape via tool composition** (two innocuous grants combine into an exfiltration path — the schema supports deny-combinations and the docs demonstrate the attack); **grant forgery** (signed grants, key rotation per file 13 section 4.1); **the confused deputy** (delegation-chain refs make "on whose behalf" checkable); **revocation latency** (revocation must propagate to cached decisions — TTL-bounded, tested).

### 4.6 The eval and the demo

Eval: the permission-decision suite — 100+ scenarios (scope boundaries, combination attacks, expiry, revocation timing) with published pass rates and failures.md. Demo (the viral asset): a 60-second recording — an agent asks to read the calendar (granted, scoped, one card), later asks to email its contents (the consent card shows the scope violation), the user revokes mid-task, the agent's next call fails *visibly and safely*. The demo makes an abstract standard feel obvious — the zerobrew lesson applied to trust.

### 4.7 Traction, revenue, budget, kill criteria

**Traction:** spec issue + implementation on the MCP/A2A governance discussions (the P76 play); the demo across X/HN; the audit CLI as the developer's "what do my agents actually have access to?" moment — a shareable scare. **Revenue:** authority-first (the category-defining position is the career asset); enterprise support later if the standard lands. **Budget:** US$0. **Kill criteria:** if a major vendor (Anthropic/OpenAI/Microsoft) ships a first-party permission standard with momentum before F7 v0.1, pivot to the best third-party implementation + the cross-agent audit CLI (the migration playbook, P76 step 5) — decided at the menu review, not drifted.

---

## 5. F8 — `sauti-kit`: the offline voice kit for low-resource languages

### 5.1 Problem and evidence

The model layer for African languages arrived in 2026: **Sunflower v2** ships open ASR for 51 languages (best published WER on both independent benchmarks), TTS for 20 voices, translation, and an on-device speech-to-speech model that runs entirely on a phone (section 1.3). The data layer is being filled (African Languages Lab: 40 languages, 19B tokens, 12,628 speech hours; LINGUA Africa: 26 funded projects across 50+ languages; Kenyan sets: KenSpeech, KenTrans, KenPos, Dholuo speech). But between the models and the millions of people who need them stands **nothing**: no open, embeddable, offline-first voice kit that an app developer can pick up and build a voice-first app in Luganda, Dholuo, or Kiswahili in a weekend. Sunbird itself ships models plus one proof-of-concept app — a kit is a different, unbuilt artefact. The field research explains the stakes: voice in local languages is the adoption unlock for users whom text-first, English-first, connectivity-dependent tools exclude (66% of sub-Saharan Africans live under mobile coverage but don't use it; ~5% use digital agriculture services; BayKart's voice listings cut post-harvest losses 40%→15% with 2,300 farmers). The same absence is global — most of the world's languages have no voice tooling at all.

### 5.2 Checklist scoring

G1 ✓ GSMA/PAFO/IDRC field studies quote farmers and users on voice, local language, and offline as the requirements; the LINGUA Africa call exists because institutions name the gap · G2 ✓ funders are paying for the layer (Gates, Google.org, Microsoft); BayKart/Sisi's traction numbers · G3 ✓ Sunflower (models, not a kit), closed assistants (English/cloud only), WhatsApp bots (connectivity-dependent, text-first) · G4 ✓ no open offline voice kit for low-resource languages exists (checked November 2026) · G5 ✓ Sunflower v2's on-device model (September 2026) made the kit *possible* this year; phone NPUs crossed the threshold · G6 ✓ the builder's intersection: production mobile/web craft + the plan's AI-specialisation track + lived Kenyan multilingual context · G7 ✓ GitHub + the Masakhane/LINGUA/Sunbird communities + African dev communities (753k accounts) + the accessibility audience · G8 ✓ the moat is the kit's community (language-community contributors add their languages), the benchmark harness, and first-mover trust — models alone are commodity · G9 ✓ v0.1 = one language (Kiswahili) end-to-end on Android: wake word → STT → intent → TTS, with one reference app · G10 ✓ voice for excluded users is the definition of the values gate.

### 5.3 Thesis and proof sentence

**Thesis:** if the on-device voice pipeline for low-resource languages is packaged as a kit — models, runtime, UI components, evaluation sets, and a language-addition guide — then every developer, NGO, and startup can ship voice-first apps for the billions of speakers the current AI excludes, and language communities can add their own languages without being ML engineers.

**Proof sentence:** "After reading this repository, a person should conclude that I can take frontier open models and engineer them into a production on-device system — latency budgets, battery, offline sync, graceful degradation — and that I can build for users the industry's default design excludes."

### 5.4 Architecture and key decisions

```text
┌────────────────────────────────────────────────────────────────┐
│ sauti-kit                                                      │
│                                                                │
│ packages/runtime (Kotlin/Swift + C++ core, on-device)          │
│   audio/         capture, VAD, echo handling, low-end-mic      │
│                  compensation (the actual field condition)     │
│   asr/           pluggable STT: SunflowerASR, Whisper FTs,     │
│                  streaming + batch modes, model quantization   │
│   nlu/           intent layer: slot filling, multilingual      │
│                  code-switching (Swahili↔English mixing is     │
│                  how people actually speak — first-class)      │
│   tts/           pluggable TTS: Sunflower TTS, quality tiers   │
│   wakeup/        on-device wake word, privacy by default       │
│   session/       offline session state + sync when online      │
│ packages/flutter-ui  reference voice UI components (waveform,  │
│                  transcript, confirm-cards) — Flutter chosen   │
│                  here by ADR: on-device perf + one codebase    │
│                  to Android/iOS, where RN/Expo's JS bridge is  │
│                  the wrong layer for audio DSP (the ADR the    │
│                  user's per-project rule produces)             │
│ packages/model-garden  per-language packs: model, sample rate, │
│                  intents, phrases, license, provenance         │
│ apps/reference   the hero app (see 5.6)                        │
│ evals/           per-language WER/intent-accuracy harness +    │
│                  field-recording protocol (accent, noise,      │
│                  distance — the conditions that break demos)   │
└────────────────────────────────────────────────────────────────┘
```

**ADR-1 — Kit, not app.** The runtime and UI are libraries; the reference apps prove them. *Rejected:* building one vertical product — the gap in the ecosystem is the enablement layer, and one app serves one market while a kit serves all of them.

**ADR-2 — On-device by default, server by exception.** Privacy (health, farming, finance-adjacent conversations), latency, and connectivity reality all point the same way. The model garden pins quantization levels to device tiers (flagship/mid/low-end) with measured latency per tier.

**ADR-3 — Code-switching is first-class.** Kenyan Swahili is spoken mixed with English (and Sheng); a kit that treats languages as sealed boxes fails its users on day one. The intent layer handles mixed-language input as the normal case, with eval sets built from real mixed speech.

**ADR-4 — Community language packs with provenance.** A language pack bundles model + intents + phrases + license + speaker-consent records; the guide makes "add my language" a documented pipeline, not a research project. This is the community-moat mechanism (G8) and the answer to the 98%-unsupported statistic — the kit scales where the kit's owners can't.

### 5.5 The eval harness

Per-language: WER and intent-accuracy on the public benchmarks (AfriVox-v2, SimbaBench) plus a **field-protocol suite** the lab benchmarks miss — recordings at 1m/3m distance, market noise, feature-phone mics, accented and mixed speech — because the GSMA finding is that lab accuracy ≠ field trust ("one inaccuracy eroded group trust"). Publish per-device-tier latency and battery-per-session. failures.md names the languages and conditions where the kit should not be trusted yet — the trust product's honesty requirement.

### 5.6 The reference app — the hero demo

**`Sauti Health`: voice-first maternal-health information in Kiswahili and Dholuo** — a domain LINGUA Africa itself funds (AFYA-LINGUA; Makerere's maternal speech dataset), where the user base is exactly the excluded population, and where offline + voice + local language is not a feature but the whole product. Content sourced from WHO/Kenya-MoH public guidance with provenance; the app answers spoken questions with spoken answers, fully offline, with a beautiful Flutter UI that treats a feature phone's constraints as a design brief, not a limitation. This app is simultaneously: the kit's proof, the plan's health-domain entry (without building health records), and the viral asset — a phone answering a grandmother's spoken question in Dholuo, offline, is a 30-second video that carries itself. **Scope care:** information provision only, clinically reviewed content, prominent limits — no diagnosis, no triage (the values gate, enforced in the product's copy and the threat model).

### 5.7 Production specifics (beyond file 13 section 4)

On-device performance SLOs (cold start, time-to-first-audio, battery per 10-minute session, per device tier — published); model-update pipeline with signature verification (supply-chain rules applied to model files — a real attack surface the threat model covers); storage encryption for any session logs (default: none kept); accessibility (voice UIs are accessibility — the irony of an inaccessible voice app is a named failure mode); content review workflow for the reference app (clinical reviewer sign-off per content release, P75-gated).

### 5.8 Traction, revenue, budget, kill criteria

**Traction:** (1) the Kiswahili pack + runtime first, with the field-protocol eval numbers; (2) the demo video is the launch asset across X/LinkedIn/HN — "offline voice AI in Dholuo" stops scrolls in both the African-tech and ML communities; (3) the Masakhane/Sunbird/LINGUA communities are the adoption channel *and* the contribution pipeline for language packs; (4) NGO/dev-org partnerships (the LINGUA awardees need exactly this kit — outbound with a working artifact). **Revenue (research-decided):** kit is Apache-2.0 and free; revenue paths if traction: funded language-pack contracts (NGOs pay for their language), the hosted pack-builder service, and consulting — plus the authority position in a space the funders are visibly filling. **Budget:** US$0–20/mo (on-device compute is free; test devices are the cost — one mid-range Android ~US$150 one-off, inside the plan's hardware allowance; eval compute minimal). **Kill criteria:** if Sunbird or a LINGUA awardee ships a comparable open kit before F8 v0.1, pivot to the UI-component layer + the language-pack community tooling (the parts a model lab won't build), or drop from the menu — G4 re-run decides.

---

## 6. F9 — `clinic-calc`: the open, validated, embeddable clinical calculator library

### 6.1 Problem and evidence

Clinicians use clinical calculators (QRISK3 cardiovascular risk, CHA₂DS₂-VASc stroke risk, Wells scores, CURB-65, pediatric dosing, growth percentiles) constantly — and the ecosystem's answer is **MDCalc**: closed-source, ad-supported, web-only, non-embeddable. The gap is named by an NHS engineering-standards contributor (May 2026): "There are plenty of online calculators like MDCalc, but **no libraries that would be embeddable in an EHR**. Extra points for standardising the UI and for making it work in multiple languages" (section 1.4). Every EHR, telehealth app, and clinical-tool builder either re-implements formulas from papers (a patient-safety risk with no validation story) or links out to ads. The awesome-healthcare ecosystem's direction — small, sharp, self-hostable components — confirms the component layer is where energy flows. The validation requirement is the moat and the barrier: formulas must be implemented exactly as published, tested against the validation cohorts, versioned with their citations, and reviewed — which is precisely the discipline this plan's production bar encodes, and precisely what ad-supported consumer sites don't do.

### 6.2 Checklist scoring

G1 ✓ named by a clinical-software practitioner in the field's own forum · G2 ✓ MDCalc's usage proves the demand; EHR vendors build in-house copies (the duplication pattern) · G3 ✓ MDCalc (closed, ads, non-embeddable), journal PDFs (untestable), scattered GitHub gists (unvalidated, unmaintained) · G4 ✓ no open validated embeddable clinical-calculator library exists (checked November 2026; the NHS post dates the gap) · G5 ✓ FHIR adoption makes "embeddable in an EHR" newly concretely integrable; the open-healthcare component trend · G6 ✓ the intersection: test-first engineering + validation discipline + the plan's health-adjacent context; no medical degree required to implement published formulas *with citations and cohort tests* — the discipline is the qualification · G7 ✓ GitHub + the open-healthcare community (awesome-healthcare, OpenHIE adjacent) + med-tech dev communities · G8 ✓ the moat is validation trust: versioned formulas, cohort-tested, clinician-reviewed — replicable code, unreplicable trust · G9 ✓ v0.1 = 5 calculators, each with its validation-cohort test set and a beautiful reference UI · G10 ✓ open, validated clinical decision support is unambiguous public good; the limits are stated everywhere (section 6.6).

### 6.3 Thesis and proof sentence

**Thesis:** if every published, validated clinical calculator exists as a typed, tested, versioned library function — each with its validation-cohort test set, its citation, and its changes tracked like a drug's label — then EHR builders, telehealth apps, and offline clinics get decision support they can trust and embed, and the ad-supported status quo loses its excuse.

**Proof sentence:** "After reading this repository, a person should conclude that I can implement safety-critical published algorithms with textbook rigor — provenance, validation against cohort data, semantic versioning of formulas, and a test suite a clinical reviewer would sign — which is the transferable core of regulated-software engineering."

### 6.4 Architecture and key decisions

```text
┌───────────────────────────────────────────────────────────────┐
│ clinic-calc                                                   │
│                                                               │
│ packages/core (TypeScript, zero deps)                         │
│   formulas/     one module per calculator: typed inputs,      │
│                 units validated at the type level, outputs    │
│                 with interpretation bands — each formula      │
│                 versioned to its publication (e.g. QRISK3-    │
│                 2015- ClinRisk) with the citation in the docs │
│   validation/   per-formula test sets: published cohort       │
│                 data / worked examples from the papers,       │
│                 reproduced exactly; any mismatch is a         │
│                 release blocker                               │
│   registry/     machine-readable catalog: name, inputs,       │
│                 outputs, version, citation, review status,    │
│                 FHIR mapping where applicable                 │
│ packages/fhir   FHIR input/output adapters (Questionnaire/    │
│                 Observation mapping) — the embeddable path    │
│ packages/ui     the calculator UI kit: the "standardised UI,  │
│                 multiple languages" ask from the NHS post —   │
│                 accessible, i18n-ready, offline-capable       │
│ apps/reference  the reference app: MDCalc-class experience,   │
│                 open (see 6.6) — PWA + mobile via Expo        │
│                 (ADR: web-first clinicians + RN shares the    │
│                 TS core; Flutter rejected for stack split)    │
└───────────────────────────────────────────────────────────────┘
```

**ADR-1 — The library is the product; the app is the demonstration.** Embeddability (EHRs, telehealth) is the unmet need; a beautiful standalone app is the adoption front-door and the portfolio's UI showcase. *Rejected:* app-first — it recreates MDCalc's shape instead of replacing its infrastructure role.

**ADR-2 — Formula provenance is absolute.** Every calculator module carries: the publication (DOI), the exact version/year of the formula, the validation cohort results reproduced as tests, the reviewer sign-off record, and a changelog that reads like a drug label (what changed, why, what the old version got wrong). Units are type-level (mg/dL vs mmol/L mixing is the classic killer — the type system makes it unrepresentable).

**ADR-3 — Interpretation is separated from calculation.** The library computes; interpretation bands ("high risk → discuss with clinician") are data attached to outputs, always phrased as decision *support* with explicit scope limits. The line between calculator and diagnosis is the project's legal and ethical boundary, drawn in code.

**ADR-4 — Offline-first, low-end-device-first.** The reference PWA works fully offline (service worker, local formula execution — trivially possible since the core is dependency-free) because the clinicians who need it most are in connectivity-poor facilities; the Kenyan use case and the global use case are the same build.

### 6.5 The validation discipline (the moat, operationalized)

Each formula's test set comes from the publication's own validation section (cohort statistics, worked examples, published implementation spreadsheets where the authors released them); where a formula has multiple published validations, all are reproduced; discrepancies are issues, not surprises. A clinical reviewer (recruited from the open-healthcare community — the plan's network reaches them) signs off per formula; the sign-off is a recorded artefact, per P75's gate. Mutation testing on all formula code (100% kill — this is the money-path rule applied where the stakes are literal lives). The FHIR adapters are tested against the official validator.

### 6.6 The reference app — the UI showcase

**The MDCalc experience, open and offline:** search-to-answer in under three seconds on a mid-range phone; every result screen shows the formula's citation, version, and "decision support — not diagnosis" scope line; inputs use unit-aware fields (the UI prevents the mg/dL error the type system already prevents — belt and braces, because trust is the product); i18n from day one (the NHS post's "multiple languages" — Kiswahili among the first, which makes the Kenyan clinic use case real). The design bar is the same as F6's: this is one of the two projects whose *interface quality is the evidence* — a clinical tool that looks and feels this good, offline, open, with provenance on every screen, is a portfolio piece that survives any interview.

### 6.7 Production specifics (beyond file 13 section 4)

The threat model's headline item: **wrong-formula-wrong-patient risk** — mitigations are the validation gates, the provenance chain, and a documented incident procedure (a formula defect is handled like a drug recall: version bump, advisory note, changelog entry — rehearsed per section 4.5's rollback rule). Medical-device regulatory line walked explicitly and documented (decision *support* with clinician-in-the-loop framing; jurisdiction-specific analysis in the docs, reviewed rather than guessed); no patient data stored by the reference app (stateless calculations, local history only, opt-in).

### 6.8 Traction, revenue, budget, kill criteria

**Traction:** (1) launch with the first five calculators *fully validated* — depth over breadth is the trust signal (the anti-MDCalc position); (2) the narrate-the-build post: "Clinicians use MDCalc 40 times a shift. It has ads, no offline mode, and no test suite. Here's the open one."; (3) the open-healthcare community (awesome-healthcare, OpenMRS/OpenEHR adjacent channels) is the adoption and reviewer-recruitment pipeline; (4) the FHIR adapter makes EHR vendors the natural second wave. **Revenue (research-decided):** the library is MIT and free; paths: sponsored validations (vendors fund the calculator they need), the maintained-enterprise tier, and consulting on clinical-tool integrations — plus the authority position in digital health, a sector the plan's network touches through F4's clients. **Budget:** US$0–10/mo (static hosting on free tiers; the app is offline-first). **Kill criteria:** none structural — the gap is documented and stable; the only exit is the maintenance covenant's honest-mode if time runs short (menu discipline, section 7).

---

## 7. The menu — how F6–F9 fit the plan

### 7.1 The mechanism

The Phase 1–6 calendar is full (client track + F1–F5 + leetcode + the P12 study method). Wave 2 is therefore **a menu, not a schedule**: at each phase gate and annual review, the builder selects **0–2 wave-2 projects** to run on the OSS-track hours for the coming period, chosen by scoring the menu against the section 2 checklist *as it stands that quarter* (the evidence changes; the gates don't). The selection is a recorded decision (the tracker's decision log) with the scores attached — enthusiasm is not a selection criterion. Projects not selected stay specified and re-scored; nothing rots, because the specs are the asset and the re-score is cheap.

**Default sequencing (the recommendation the research supports, overridable by the scores):**

| Period | Recommended pick | Rationale |
| --- | --- | --- |
| Phase 5 (Year 2) | **F7 `agent-permit`** | Rides the agent-infrastructure window while it is hot; cheapest to run (US$0); complements F2 (which is already active in Phase 5) into one trust story |
| Phase 6 (Year 2–3) | **F8 `sauti-kit`** | The on-device model milestone (Sunflower v2, Sept 2026) makes this the right-now window; the demo is the strongest viral asset in the whole portfolio; mobile/UI requirement satisfied at the highest bar |
| Phase 7 (Year 3) | **F6 `tutor-core`** | The education evidence base matures with each benchmark release; the reference app pairs with the plan's own learning-systems use |
| Phase 8+ (Year 3+) | **F9 `clinic-calc`** | Lowest urgency (stable gap), highest trust-building value as the portfolio matures; pairs with the digital-health authority F4's client base creates |

Two-at-a-time is the ceiling: the file 13 section 4.7 maintenance covenant applies to wave-2 projects identically, and the covenant is the binding constraint.

### 7.2 What this changes in the other files

- **File 13:** section 13 (new) summarizes wave 2, points here for the specs, and extends the section 10 integration table with the menu rows; the production bar (section 4) is declared to apply to F6–F9 verbatim.
- **File 14 (tracking):** the menu mechanism gets tracked lines — the quarterly re-score, the selection decision record, and per-selected-project covenant metrics (same as wave 1).
- **File 16 (SOP library):** **P77 — Run the portfolio-menu selection** (the quarterly gate: re-score the menu against section 2 with current evidence, select ≤2, record the decision, wire the covenant) and **P78 — Run the launch playbook** (the section 8 sequence, per project, with the timing rule and the no-fake-stars rule). Amendments: P31's weekly review gains the wave-2 covenant check when any wave-2 project is active.
- **Phase files:** no weekly-hour changes (the menu occupies the same OSS-track hours the plan already budgets); files 05–08 gain a one-line pointer in their skills sections ("wave-2 menu: file 20") at the next edit pass.
- **README:** Addendum 4 records wave 2.

### 7.3 The full portfolio after wave 2

Nine flagship specs, five domains, one bar: **F1** discovery (AI infra) · **F2** provenance (AI infra) · **F3** reconciliation (payments/Kenya) · **F4** business OS (SME product/Kenya) · **F5** settlement integrity (frontier payments) · **F6** pedagogy engine (education/global) · **F7** permissions (AI infra/global) · **F8** voice kit (language/Kenya+global) · **F9** clinical calculators (health/global). Three carry world-class UI as a first-class deliverable (F6, F8, F9); two are mobile-native (F8 by necessity, F6/F9 by ADR); none is finance-dependent except the payments trio that anchors the plan's income thesis; every one passes the ten-gate checklist with named evidence; and the menu mechanism means the builder always works the highest-scoring option rather than the first idea.

---

## 8. The launch playbook (research-derived, per project)

Applies to every flagship's major release; P78 is the procedure.

1. **The demo is the launch.** Build the hero demo before the announcement (zerobrew's lesson: the demo's *perceived* quality is the product). Every F6–F9 spec names its demo; record it as a 30–60 second video and an interactive artifact.
2. **The repo is the landing page.** One-line pitch, visual above the fold, quickstart that works first try, real examples, license/CONTRIBUTING/good-first-issues, all 20 topics, custom social preview. Link the repo, not a marketing site (repos convert to stars; sites don't).
3. **Launch-week coordination, not a single post:** Hacker News (title = the specific claim, e.g. the benchmark number or the named gap), the relevant subreddits (adapted per community norms), X thread with the demo, Product Hunt for consumer-facing ones (F6/F8/F9). **Timing: Tuesday–Thursday, 12:00–17:00 UTC** (the researched window; ~200-star swing). Expect +100–300 stars/week from a good HN hit — and expect the median launch to be modest; the tail is the point.
4. **The 72-hour rule:** launch spikes decay in ~72 hours; the flywheel that survives is comments→docs fixes→small releases→content. Every recurring question becomes the next post (the OpenLore/Corsair pattern: 12× in a month came from sustained distribution, not the launch post).
5. **The narrate-the-build post per milestone:** dead ends named, the boundary found, the before/after prompt or change, the numbers with method, what you'd change. This is simultaneously the hiring-research artefact and the distribution engine.
6. **Never game the stars:** ~6M suspected fake stars (ICSE 2026), sub-two-month effect, lasting liability, GitHub policy violation. Track installs, cloners, contributors, deployments; stars are the lagging shadow of usefulness.
7. **Sustained presence beats launch heroics:** awesome-list submissions (per each list's format), the daily/weekly useful post, small frequent releases, comparison content that answers what developers actually search.

---

## 9. Budget summary (wave 2, steady state)

| Item | Monthly |
| --- | --- |
| F7 | US$0 |
| F8 | US$0–20 (eval compute; test device is a one-off ~US$150) |
| F6 | US$0–30 (local-first; sync free tier) |
| F9 | US$0–10 (static hosting) |
| **Selected-pair ceiling** | **≤ US$50/mo** — comfortably inside the file 13 ceiling; the whole menu together stays under US$60/mo |

---

## 10. Sources

Retrieved via Parallel research, 16 November 2026. **Education:** Stanford AI Hub / NSSA "AI Tutoring is Not a Monolith" (August 2026); EduClaw-Bench and ELBench (via EdTech Insiders, August 2026); NUMI mastery-based RCT (EdWorkingPapers 26-1552, August 2026); WZB AI-tutoring study (January 2026); Brookings generative-AI tutoring review (January 2026); Anki+FSRS landscape (Forasoft comparison, November 2026); ToolSift student-tools roundup (June 2026). **AI infrastructure:** State of Open Source AI 2026 (September 2026 — the permission gap, verbatim); AI-in-Practice Survey 2026 (October 2026); the eval-tooling landscape (VDF comparison October 2026; Context Studios October 2026; Splunk September 2026; Reinventing.AI September 2026 — OpenAI Evals shutdown and migration). **Language/accessibility:** Sunbird AI Sunflower v2 release (September 2026); The African Languages Lab (ACL 2026); DLI State of African LLMs (PMLR 302, 2026); African NLP survey (arXiv); Microsoft LINGUA Africa open call (May 2026); Lacuna Fund and FAIR Forward dataset catalogs; GSMA smallholder AI field testing (January 2026); PAFO/COLEAD digitalisation session highlights (November 2026); IDRC farmer-tools scoping report; Incofin agtech lessons report (May 2026). **Health:** NHS open-healthhub clinical-calculators discussion (May 2026); awesome-healthcare tracker (November 2026 state); Out-of-Pocket open-source healthcare analyses (July–August 2026); Kapsule EHR-in-Africa guide (February 2026); OpenClinic GA Burkina Faso pilot (PubMed, May 2026); the patient-record entrants (mirobody, HealthWallet.me, health-assistant — the excluded lane). **Virality mechanics:** Launch-Day Diffusion (arXiv 2511.04453 — HN launch effects, timing); zerobrew launch post-mortem (March 2026); Studio1 launch playbook with OpenLore/Corsair case data (October 2026); Soloop marketing analysis with the ICSE 2026 fake-stars finding (November 2026); TheLinuxCode 100-day viral metrics; Powerset GitHub data study (February 2026); Runa Capital ROSS Index (Q3 2026); Forkable hottest-OSS-startups (February 2026).

**Verification status:** all gap claims are the named sources' own statements (quoted or closely paraphrased), dated; star counts and trend snapshots are single-date readings and will drift; the structural findings (which lanes are crowded, which gaps are named by practitioners) are multi-source. Re-verify at the quarterly menu re-score (P77) — which is the point of the menu: the checklist re-runs on current evidence, every time.
