# 13 — Projects and Shipped Systems — the two-tier portfolio

**Status:** rewritten 16 November 2026 (v2) · **Replaces:** the v1 project list in full; the Phase 1 client projects are unchanged, everything from Phase 2 onward is restructured around a five-project flagship tier. · **Evidence base:** four Parallel research streams run 16 November 2026 (GitHub trending and repo gaps, MCP/agent infrastructure white space, Kenya/Africa market needs, 2026 hiring-manager signal research, production-readiness canon) plus an agentic-payments scan. Sources are named inline and listed in section 12.

**The proof sentence for this file:** after reading it, a stranger should conclude that the person who ships these five projects can identify unsolved problems with evidence, design systems that survive production, prove correctness with evals, and operate software other people depend on — and that two of the five solve problems Kenyan businesses demonstrably pay to have solved.

---

## 1. The two-tier portfolio

The original plan had one project track: small client-facing builds in Phase 1, growing into a capstone. The research changed the calculus. In a market where agents start over 40% of pull requests (GitHub Octoverse, September 2026) and code generation is commoditising, the portfolio that differentiates is one that proves **judgment, verification, and operation** — not generation. At the same time, the Kenyan market data (Visa's Pay and Get Paid 2026 survey of 256 Kenyan SMEs) shows specific, quantified, unsolved problems that a solo engineer can attack from month one.

The portfolio therefore has two tiers that share infrastructure and standards:

**Tier 1 — the client track (unchanged from v1, Phases 1–5).** The four Phase 1 builds (reconciliation engine, engineering-maturity project, Daraja integration, data/dashboard project) and the client work they seed. These exist to generate cash flow and the first five paying references. They stay exactly as specified in file 01 — with one change: **Project 1 (the reconciliation engine) is now explicitly the seed of flagship F3**, built from week one on the data model F3 will need (section 6.4), so nothing is thrown away.

**Tier 2 — the flagship track (new, Phases 2–8).** Five open-source projects, each targeting a documented white space — a problem with published evidence that it is unsolved, in a market with measured demand, where the existing solutions are mapped and none occupies the niche. Each flagship is specified in section 5–section 9 at build-from-the-README depth: architecture with decision records, threat model, observability, test and eval strategy, production checklist, GitHub traction plan, revenue path, and kill criteria.

| # | Working name | One line | Phase | Audience | Revenue path (research-decided) |
| --- | --- | --- | --- | --- | --- |
| F1 | `mcp-manifest` | Discovery metadata for the 47,000-server MCP ecosystem — implement the roadmap item nobody has shipped | 3–4 | Global devs, registries, enterprises | Reputation → consulting; enterprise registry audits later |
| F2 | `agent-provenance` | Signed delegation chains and audit trails for agent actions — the gap every survey says is unsolved | 5–6 | Global enterprises, agent platforms | Enterprise support; consulting |
| F3 | `pesa-settle` | The multi-rail reconciliation engine every Kenyan payment integrator hand-builds | 2–3 | Kenyan/African fintechs, SMEs | Immediate client services; hosted later |
| F4 | `biashara` | The open-source business OS for Kenyan SMEs — payments, invoicing, payroll, compliance in one | 6–8 | Kenyan SMEs (3.13M M-Pesa merchants) | SaaS freemium — the Phase 8 product |
| F5 | `agent-settle` | Settlement integrity for machine payments — refunds, disputes, and reconciliation for x402/MPP, which today have none | 6 | Frontier: agent-economy sellers | Early; transaction tooling consulting |

**Why these five and not other ideas:** section 3's uniqueness filter. Every candidate idea was checked against what already exists (mapped in section 3.2); these five survived because each sits on a gap that named, dated sources describe as unsolved, in markets with measured demand, and each compounds the plan's two specialisations (payments infrastructure + AI systems) rather than scattering across generic "AI project" territory.

---

## 2. What the research found (the evidence base)

### 2.1 The AI-agent and MCP ecosystem, November 2026

- **Scale and velocity.** The official MCP registry grew from ~2,000 servers (November 2025) to ~46–47,000 (October–November 2026, multiple independent counts agree). The TypeScript SDK records ~257M npm downloads per 30 days; FastMCP ~58M on PyPI. GitHub Octoverse 2026: agents start more than 40% of pull requests as of September (17% in March); repos with agent configuration files average 8× the commits of repos without.
- **What trends.** The fastest-growing categories by star velocity: agent harnesses and skills (ECC ~304k stars; mattpocock/skills ~325k; anthropics/skills ~195k), agent memory and persistent context (claude-mem past 104k; mem0), agent orchestration/fleets (stablyai/orca ~126k), token compression (headroom ~80k), AI code review (alibaba/open-code-review ~52k), agent security skills (cloudflare/security-audit-skill ~73k), computer-use CLIs (vercel-labs/agent-desktop ~24k).
- **What the ecosystem itself says is broken.** The 2026 MCP roadmap (modelcontextprotocol.org, March 2026) names its own gaps: horizontal scaling and session state for remote servers, and — verbatim — "no standard way for a registry or crawler to learn what a server does without connecting to it," with a `.well-known` metadata format planned. Stack Overflow's engineering blog (October 2026) documents the production gap: every team rebuilds authentication, retries, logging, secret handling, rate limiting, and idempotency because "the protocol standardizes the message format, not the operational concerns around it." A March 2026 analysis of open agent standards lists seven unsolved gaps, including portable agent identity, policy enforcement as a protocol primitive, audit trails across delegation chains, and separation of duties. Microsoft's Agent Governance Toolkit post (April 2026) confirms the control-plane gap: "there is no built-in point where policy is evaluated before a call is executed."
- **Quality is measured and it is terrible.** Arcade's ToolBench benchmark (May 2026) analysed 43,400 MCP servers and 219,069 tools: **only 0.5% earned an A grade; 167,333 tools scored F**. The #1 defect is missing tool descriptions (6,568 occurrences). The "unreliability tax" on unconstrained agents is estimated at US$5–8 per task. The ecosystem scaled for breadth before reliability — and its own data says so.
- **Agentic payments are real but immature.** x402 (Linux Foundation, 40+ members including Visa, Mastercard, Stripe, Google) has processed ~196M+ transactions lifetime, but the honest numbers matter: organic 30-day volume ~US$793k, median seller revenue US$0.01/month, 91 businesses earning real revenue. The x402 v2 spec has **no refund or dispute flow** (documented by the agent-payments tracker, October 2026). Mastercard's Agent Pay for Machines entered developer early access 20 October 2026 "building on x402." The infrastructure is being laid; the trust and settlement-integrity layer does not exist.

### 2.2 The Kenyan market, 2026

- **Visa Pay and Get Paid 2026** (256 Kenyan SMEs interviewed in person, March–April 2026, 11-market study): digital payments are near-universal, but **only 19% use an integrated platform** connecting payments to business management; **81% say an all-in-one solution appeals**. 30% struggle to track unpaid invoices; 27% struggle with payroll records; 26% with financial reports. Among the minority already using integrated tools: 85% satisfaction, 81% report efficiency gains. Barriers: 20% don't know such tools exist, 14% think they're too small, 12% see no benefit.
- **The Daraja reality** (Precursor, August 2026; Third River Solutions, October 2026; multiple developer postmortems): the official sandbox "runs almost exclusively in success mode" and cannot simulate production failure states; callbacks can fail to arrive with no published SLA; every production integrator hand-builds a reconciliation loop against the transaction-status endpoint; B2C/B2B whitelisting is opaque. Community-built tooling (Pesa Playground, December 2025; mpesa-mock) exists for simulation — but **no open-source project owns the reconciliation-and-operations layer**, which Third River describes as non-negotiable in production: idempotent disbursement, explicit state machines, reconciliation hooks, audit trails.
- **The compliance wall** (Zoho Kenya analysis, June 2026): eTIMS, SHIF, NSSF, and Housing Levy sit on separate portals with separate deadlines fed by the same underlying records; NSSF alone recovered KES 2.3 billion in employer penalties by end-2024, with KES 26.9 billion unremitted. SMEs stall on compliance before they stall on revenue.
- **Scale.** M-Pesa's merchant network reached 3.13 million businesses by 31 March 2026 (Safaricom FY2026); M-Pesa processed ~46.4 billion transactions in FY2026. Fintech infrastructure gaps named by the market: reconciliation and finance operations, compliance tooling, credit data infrastructure.

### 2.3 What employers reward in 2026

Convergent findings across six hiring/portfolio analyses (2026 editions):

1. **The portfolio's job has changed.** Since every candidate had AI assistance, a portfolio no longer proves you can produce working code. It proves you can **direct a build with judgment**: choose what to build, defend architecture decisions, handle failure modes an assistant won't surface, and explain the outcome.
2. **The four highest-signal project types, ranked:** (1) deployed AI-augmented products with observable behavior — "deployed beats polished every time"; (2) agentic workflows actually run, with documented tool interfaces, error handling, and rate-limit/non-determinism writeups; (3) AI-assisted engineering with a documented oversight process — what the AI handled, what decisions you kept, how you verified; (4) **LLM evaluation infrastructure — "evals appeared in 23% of ads; almost no junior candidate can show one."**
3. **The artefacts reviewers actually open:** the README first; then a decisions file — one reviewer: "I have been looking for a file called DECISIONS.md… that shows per-token cost data, measured latency, and observed error rates… because that says far more about the seniority of whoever wrote it than a thousand lines of clean code"; then evidence of evaluation; then candor about tradeoffs; then the live URL.
4. **Lead with limitations.** "I built a code reviewer that catches security issues" is less interesting than "here is what it catches reliably, what it misses, and how I adjusted it after three weeks of daily use." Failure modes documented are the differentiator; nobody else writes them.
5. **Sustained maintenance beats big one-off builds.** A small project maintained for six months with real users outranks a large abandoned one. Real users — even five — change the signal entirely.
6. **The three-project shape one hiring analysis recommends:** a deployed model-backed application a stranger can use; an evaluation with a test set, a number, and the failures explained; and a production incident write-up — "employers hire for the second incident."

### 2.4 The production-readiness canon (the standards bar)

The current canon, drawn from the standards bodies themselves: **SLSA** build-provenance levels (Build L1–L3: provenance, signed provenance from a hosted build platform, hardened builds); **SBOM** per CISA's minimum-elements guidance; **OpenSSF Scorecard** for supply-chain hygiene; **OWASP ASVS 5.0.0** for application security verification requirements; **OpenTelemetry** for traces/metrics/logs with semantic conventions; **DORA metrics** (deployment frequency, change lead time, change failure rate, recovery time, rework rate) collected from pipeline data, not estimated; the six-question release checklist (code reviewed, dependencies known and safe, secrets out, provenance provable, security tests passed, rollback rehearsed); and production-readiness gates covering health checks, configuration, progressive release, and rehearsed rollback. Section 4 encodes all of this as the bar every flagship must clear before its v1.0 tag.

---

## 3. The uniqueness filter

### 3.1 The rule

A flagship qualifies only if all four hold: **(a)** a named, dated source documents the problem as unsolved; **(b)** measured demand exists (usage numbers, survey data, or money spent); **(c)** the existing solutions are mapped and none occupies the niche; **(d)** the project compounds the plan's specialisations instead of being another wrapper. Ideas that failed the filter are listed in section 3.2 so the record shows the discipline.

### 3.2 What already exists — and is therefore excluded

The research mapped the crowded territory precisely so the plan does not walk into it:

- **Generic MCP linters/eval harnesses — EXCLUDED, crowded.** As of November 2026 there are at least eight: `mcp-quality` (CI quality suite, five dimensions), `mcp-server-lint`/mcp-doctor (static analysis + fuzz + guardrails), `mcp-server-audit`, `mcp-eval` (lastmile-ai), two `mcp-test-harness` projects, `mcp-protocol-validator`, `mcp-lint`, `mcp-linter` (with a before/after eval showing 53%→98% task success), plus Scale AI's MCP-Atlas benchmark. Building "an MCP quality tool" is replication. **But** the tools cluster on *linting and testing individual servers*; none owns discovery metadata, federated indexing, or cross-server governance — which is where F1 and F2 aim.
- **M-Pesa SDKs and sandbox emulators — EXCLUDED, crowded.** `paylod/daraja`, `daraja-js` (14 documented production gotchas), `daraja-kit`, `mpesa-express`, `mpesa-mock` (local emulator with failure-mode triggers), Pesa Playground, plus PHP/Go/Java wrappers and a NestJS boilerplate and a daraja-mcp server. Building another SDK or emulator is replication. **But** every one of them stops at the API boundary; the reconciliation, state-machine, and audit layer that Third River calls non-negotiable remains unbuilt as open source — F3's niche.
- **Agent-payments monetization middleware — EXCLUDED, crowded and early.** Cloudflare's Agents SDK ships `withX402`/`paidTool`; Stripe ships the official `mppx` SDK; PayAI's agentic-payments, MCPay, `mcp-payments` (69 tools), SettleGrid (14 protocols brokered), and MonetizedMCP all exist. Building "accept x402 payments" middleware is replication. **But** the settlement-integrity layer — refunds, disputes, escrow reconciliation, seller trust — is documented as absent from the v2 spec itself, and the median seller earns US$0.01/month partly because buyers have no trust signal. F5's niche.
- **Agent memory, harnesses, token compression, orchestration fleets — EXCLUDED.** claude-mem, mem0, ECC, ponytail, headroom, orca: the trending lists are full of them; entering in late 2026 is arriving after the land grab.
- **RAG chatbots, AI wrappers, clones — EXCLUDED by definition.** The 2026 hiring research names these as actively negative signals ("Netflix clones with no original technical angle").

### 3.3 The five that survived

- **F1 `mcp-manifest`** — the discovery gap. The MCP roadmap itself (March 2026) commits to a `.well-known` metadata format; the AgentMarketCap analysis (April 2026) calls the missing manifest "the ecosystem's most important unresolved infrastructure problem"; 47,000 servers are undiscoverable without connecting to them. No implementation exists. Being first to implement and reference-test the format — before and as it standardises — is a spec-author position, not a follower position.
- **F2 `agent-provenance`** — the accountability gap. Gap 6 and 7 of the open-standards analysis (March 2026): no standard records delegation chains ("Agent A delegated to Agent B which called Tool C — who is accountable?") or separation of duties; Microsoft's AGT post confirms no policy checkpoint exists before tool execution. An SLSA-for-agent-actions library — signed provenance for what an agent did, on whose authority — has no incumbent.
- **F3 `pesa-settle`** — the reconciliation gap. Documented by a production Kenyan fintech (October 2026) as hand-built by every integrator; quantified by Visa (30% of SMEs can't track invoices); confirmed by the SDK landscape (everyone wraps the API, nobody owns settlement truth). The plan's Phase 1 reconciliation project already points here.
- **F4 `biashara`** — the integration gap. Visa: 81% want all-in-one, 19% have one, and the incumbents (LOOP BIZ+, Absa Next) are proprietary and bank-attached. An open-source, self-hostable business OS for Kenyan SMEs has no incumbent and a measured 81-point demand signal.
- **F5 `agent-settle`** — the trust gap. x402 v2 ships no refund/dispute flow; 87%+ of payments are under ten cents, making per-call disputes absurd and session-level integrity essential; the seller side has no reputation or reconciliation tooling. First-mover territory with documented absence, timed exactly as Mastercard builds on x402.

---

## 4. The production bar (shared standards for all five)

Every flagship clears this bar before its v1.0 tag. This section is the canon from section 2.4 converted into enforceable gates; the per-project specs only add what is specific. The bar is itself portfolio evidence — a repo that demonstrably meets it is reviewing-proof in a way feature lists are not.

### 4.1 Supply chain and provenance

- **SLSA Build L2 minimum, L3 target** for release artefacts: builds run on hosted CI (GitHub Actions) from tagged commits; provenance generated and signed (SLSA generic provenance / attestations); release artefacts referenced by digest, never by mutable tag.
- **SBOM** (CycloneDX or SPDX) generated per release, attached to the GitHub release, meeting CISA minimum elements.
- **OpenSSF Scorecard** run in CI; score ≥ 7.0 at v1.0, with the badge public. Dependency policy: lockfiles committed and pinned; new dependencies human-reviewed (name, maintainer, license); CISA Known Exploited Vulnerabilities catalog checked; Renovate/Dependabot enabled with a merge SLA.
- **Secrets**: gitleaks in pre-commit and CI; no credentials in code, logs, or images; secrets rotated on a schedule with a tested revocation path (P03).

### 4.2 Security

- **Threat model per project** using STRIDE, maintained as `SECURITY-THREAT-MODEL.md` and updated at every minor release. For the AI-facing projects (F1, F2, F5) the model must cover the MCP-specific surfaces the ecosystem documents: prompt injection via tool descriptions and results, confused-deputy, over-broad permissions, poisoned tool metadata, secret leakage through arguments, and supply-chain risk from servers themselves.
- **OWASP ASVS 5.0.0** as the verification vocabulary for anything with an HTTP surface; requirements cited by number in the test suite.
- **Security release gate** (the six questions from section 2.4's release checklist): reviewed, dependencies safe, secrets out, provenance provable, security tests passed, rollback rehearsed — automated where possible, documented where not.
- **Responsible disclosure**: SECURITY.md with a response SLA; a private vulnerability reporting channel.

### 4.3 Observability and operations

- **OpenTelemetry** traces, metrics, and logs with semantic conventions from the first release; every cross-service call carries a correlation ID; no PII or secrets in telemetry (the data-handling rule from the canon).
- **Health and status**: `/healthz` (liveness) and `/readyz` (dependency-aware readiness) returning machine-readable bodies; structured logging to stdout with configurable levels.
- **SLOs defined and measured**: each project publishes its SLOs (e.g. p95 latency, error budget) and a synthesis dashboard; alerting wired before launch, not after the first incident.
- **DORA metrics collected from pipeline data** (deployment frequency, change lead time, change failure rate, time to restore, rework rate) — the repo's own delivery performance is public evidence.

### 4.4 Testing and evaluation

- **The test portfolio** (risk-based, per the canon): deterministic checks first (lint, types, unit), then contract/integration tests, then a narrow end-to-end set, then non-functional checks (load with k6, chaos where relevant).
- **An eval suite is mandatory for every AI-touching surface** (F1's legibility scoring, F2's provenance verification, F5's payment flows with model-mediated steps): a hand-curated test set (≥20 cases at v0, ≥100 at v1.0) covering edge cases and regressions; a scoring rule; published numbers with methodology; and a **failures.md** documenting what the system gets wrong and why — the artefact the hiring research says almost no candidate produces.
- **Coverage**: ≥85% lines on core packages, 100% on money-handling and crypto code (F3, F5); mutation testing (mutmut/Stryker) on the money paths.
- **Property-based tests** for parsers and normalizers (F3's rail statement formats, F5's settlement math) — Hypothesis/fast-check.

### 4.5 Delivery and release

- **Trunk-based development**, every merge to main builds, tests, and deploys to a staging environment with no manual step; one immutable artefact promoted through environments.
- **Progressive release** with objective expand/stop criteria; **rollback rehearsed** per release type, previous artefact retained; expand/contract schema migrations for zero-downtime changes (the P7 discipline, applied everywhere).
- **Release notes as decisions**: every release's notes state what changed, why, and what was rejected.

### 4.6 Documentation — the artefacts reviewers open

Every flagship ships, from v0.1: **README** written to the 2026 standard (what it does in one sentence; the problem and its evidence with links; quickstart that works in under five minutes; architecture overview with a diagram; the key decisions and their tradeoffs; an honest "what this doesn't do yet"); **DECISIONS.md** — the architecture decision record reviewers explicitly search for, including measured costs, latencies, and error rates where relevant; **evals/RESULTS.md** with numbers and methodology; **failures.md**; **CONTRIBUTING.md** and a code of conduct; **runbooks** for every operational procedure the project itself needs (deploy, rollback, restore, rotate); and a **narrate-the-build post** per major milestone — dead ends named, model boundaries found, the specific prompt or change that moved results, published on the plan's blog (P20's content engine).

### 4.7 The maintenance covenant

The hiring research is unambiguous: sustained maintenance beats one-off builds. Each flagship carries a public **maintenance budget** — a minimum of 4 hours/week post-v1.0 for issue triage, dependency updates, and release cadence — scheduled in the phase files' weekly calendars (this is P31's weekly review scope, formalised). A flagship that cannot sustain its budget is either handed to a co-maintainer or put into documented maintenance mode with an honest README note — never silently abandoned, because the abandoned repo is a negative signal.

---

## 5. F1 — `mcp-manifest`: discovery metadata for the MCP ecosystem

### 5.1 Problem and evidence

The Model Context Protocol has become the integration layer for AI agents — ~47,000 registered servers, ~257M monthly TypeScript SDK downloads — and it has a discovery problem its own maintainers have scheduled: **there is no standard way to learn what a server does without connecting to it.** The 2026 MCP roadmap (March 2026) states it verbatim: "there's no standard way for a registry or crawler to learn what a server does without connecting to it," with a standard metadata format served via `.well-known` on the roadmap. The AgentMarketCap analysis (April 2026) calls this "the MCP ecosystem's most important unresolved infrastructure problem" and draws the npm comparison: every package registry in the world indexes a manifest at publish time; MCP has no equivalent, creating a circular trust dependency — to discover what a server does, you must first trust it enough to connect.

The downstream costs are documented: registries and crawlers can't index capabilities; enterprises can't build internal catalogs without connecting to unvetted servers; security teams can't audit a server's declared surface before granting it credentials; the discovery fragmentation that Smithery's founder listed as MCP user problem #1 remains open.

### 5.2 Why this is not replication

The eight existing quality tools (section 3.2) all answer "is this server good?" by *connecting to it and testing it*. None answers "what does this server claim to be?" *before* connection. The `.well-known` metadata format is on the official roadmap but unshipped as of November 2026. The project's position is therefore **reference implementation and ecosystem tooling for the format as it lands** — the repo that ships first, validates others, and hosts the index becomes the de facto toolchain, exactly how `eslint-config` communities and test-runner ecosystems consolidated. Risk and upside are the same fact: if the official spec lands with a different shape, the project migrates to it in a tracked release and the tooling investment carries over — being early to a roadmap item is the plan, and the migration path is part of the design.

### 5.3 Thesis and proof sentence

**Thesis:** if servers publish a signed, versioned capability manifest at `/.well-known/mcp-manifest` (or the format the spec lands on), the ecosystem gets npm-grade discoverability, registries get indexable metadata, security teams get pre-connection audit surface, and quality tools get a canonical place to publish their scores.

**Proof sentence:** "After reading this repository, a person should conclude that I can read an in-flight protocol specification, implement it ahead of consensus, build the validator/index/CLI toolchain around it, and steward an open standard's ecosystem position — with the migration discipline to track the spec as it moves."

### 5.4 Architecture and key decisions

```text
┌─────────────────────────────────────────────────────────────┐
│ mcp-manifest monorepo (pnpm workspaces, TypeScript)         │
│                                                             │
│ packages/                                                   │
│   schema/        Zod schemas + JSON Schema for the manifest │
│   serve/         middleware: generate & serve /.well-known  │
│                  (Fastify/Express/Hono adapters + MCP SDK)  │
│   validate/      CLI: fetch, validate, sign-check a URL    │
│   index/         crawler + registry: federated, pull-based  │
│   react/         <ManifestBadge/> for READMEs and catalogs  │
│ apps/                                                       │
│   registry/      hosted index (Cloudflare Workers + D1)     │
│   dashboard/     quality-score aggregation UI               │
└─────────────────────────────────────────────────────────────┘
```

**ADR-1 — Manifest scope.** The manifest carries: server identity (name, version, description, repository, authors), capability summary (tools/resources/prompts with names, one-line descriptions, and input schema digests), annotations (readOnlyHint/destructiveHint per tool — pre-connection safety signal), quality-score references (links to tool-run attestations, consumed from the section 3.2 tools' outputs), and a signature block. *Rejected:* embedding full tool schemas — the manifest is an index, not a duplicate transport; digests point to the live server for the full schema, keeping the manifest small and cacheable.

**ADR-2 — Signature and trust model.** Manifests are signed with Ed25519 (cosign-like envelope or detached JWS); keys are published in the repo and via a key transparency log (Trillian/Sigsum-style). Trust is graduated: unsigned (parsed, untrusted), signed (verified), signed + scorecard-attested (verified and third-party tested). *Rejected:* a central CA — the ecosystem's whole complaint is gatekeeping; federated trust with verifiable signatures preserves permissionless discovery.

**ADR-3 — The index is pull-based and federated.** The hosted registry crawls manifests on a schedule, stores them content-addressed, and exposes a search API; anyone can run their own indexer from the same package. *Rejected:* push-only registration — the crawler model works without server-operator cooperation, which is what makes discovery permissionless (the open-standards analysis's requirement).

**ADR-4 — TypeScript first, schema-language neutral.** The MCP TS SDK's dominance (257M downloads/month) makes TS the right first SDK; JSON Schema output keeps other languages first-class.

### 5.5 Data model (core)

`Manifest { manifestVersion, server: {name, version, description, repo, authors[]}, capabilities: {tools: [{name, description, inputDigest, annotations}], resources[], prompts[]}, quality: {attestations: [{issuer, type, url, digest}]}, signatures: [{alg, keyId, sig}], updatedAt }` — content-addressed by canonical-JSON hash; every field versioned; unknown fields preserved (forward compatibility is a listed roadmap concern).

### 5.6 Security threat model (specifics)

Beyond section 4.2's base: **manifest spoofing** (a crawler indexing a lookalike domain — mitigated by signature verification and provenance of first-seen URL); **key compromise** (transparency log makes key substitution detectable); **metadata poisoning** (a malicious description that is itself a prompt-injection payload when ingested by agents — descriptions are linted and length-capped, and the validator flags directive language, borrowing the injection patterns the security-checklist tools already publish); **digest mismatch attacks** (manifest claims X, server serves Y — the validator re-fetches and compares digests, and drift is reported as a finding, not silently accepted).

### 5.7 Testing and eval strategy

- Contract tests against the manifest schema (property-based: every valid manifest round-trips; every mutation of a required field fails validation).
- **The eval that makes this project senior:** a tool-selection eval. Take 20+ real MCP servers, generate manifests, and measure whether agents given *manifest-only* context (no live connection) pick the right tool for a task at the same rate as agents given live `tools/list` — with a hand-curated task set, published numbers, and failures.md. If manifest-only routing works at ≥90% of live-context accuracy, the project has proven its thesis with a number nobody else has published. Budget: small-model API calls, ~US$20–50/month, inside the ceiling.
- Validator fuzzing: malformed manifests, oversized fields, deeply nested JSON, unicode edge cases.

### 5.8 Production checklist (beyond section 4)

Registry app: D1/Workers free tier, rate-limited search API, `/healthz`, crawl-budget controls and robots compliance, abuse reporting path. Validator CLI: `npx mcp-manifest validate https://server.example` exit-code semantics for CI. Badge service: shields.io-compatible endpoint.

### 5.9 GitHub traction plan

Launch sequence: (1) the spec discussion — open an issue on the MCP spec repo proposing the manifest shape with the implementation linked (visibility where the ecosystem's maintainers already look); (2) ship the validator + schema first (fastest adoptable artefact); (3) seed the index with manifests for the 100 most-used registry servers; (4) the narrate-the-build post: "The 47,000-server ecosystem nobody can search" — the numbers from section 2.1 are the hook; (5) badge adoption loop — every validated server gets a badge, every badge is a backlink. Realistic traction target: the awesome-mcp-servers list (~450k-star category neighbour) and registry maintainers are the distribution channels; 500–2,000 stars in six months is a strong outcome for infrastructure tooling, and the *spec-author position* matters more than stars.

### 5.10 Revenue path (research-decided)

Reputation-first. The revenue arrives as (a) consulting: enterprises building internal MCP catalogs (Sourcegraph documented companies exactly here) pay for the tooling expertise; (b) later, a hosted registry with enterprise features (private catalogs, policy views) — open-core, only if the index becomes load-bearing for others. Not the plan's income engine; the plan's authority engine.

### 5.11 Plan integration

**Phases 3–4** (file 03/04 weekly calendars: the OSS track hours). Draws on: api-design groups 01/14 (the manifest *is* an API contract; discovery and metadata), system-design groups 01/27 (caching, consistency, federated systems), docker (containerised registry), typescript (strict mode throughout). SOPs: P09 (spec-first), P14 (AI-assisted build with review), P30 (QA), P65 (close-the-loop on issues). Budget: US$0 hosting (Workers/D1 free tier) + US$20–50/mo eval calls. **Kill criteria:** if the official spec lands and stabilises with an incompatible format AND the ecosystem consolidates around a vendor's tooling within two quarters, F1 converts to "best implementation of the official format" mode (still valuable, less differentiated) or is demoted to maintenance mode — decided at the Phase 4 gate review, not drifted into.

---

## 6. F3 — `pesa-settle`: the multi-rail reconciliation engine

*(F3 is specified before F2 because it starts earlier in the plan — Phase 2.)*

### 6.1 Problem and evidence

Every production M-Pesa integrator hand-builds the same four things, and a production Kenyan fintech (Third River, October 2026) lists them as non-negotiable: **idempotent disbursement** (retries must not double-pay), **explicit state machines** (pending/success/failed/manual-review stored in the system of record, not inferred from UI), **reconciliation hooks** (matching platform records to settlement reports "without DMing an engineer at 11pm"), and **audit trails** (who approved, who disbursed, what the gateway said). The reasons are structural: Daraja's sandbox cannot simulate failure states, callbacks fail silently with no published SLA, and the transaction-status endpoint returns "pending for extended periods during system congestion" — so every integrator builds a polling-and-matching loop from scratch.

The demand side is quantified: 30% of Kenyan SMEs cannot track unpaid invoices (Visa 2026); merchants rationally pay middlemen 2–3% partly because direct integration is hard (Precursor); the merchant base is 3.13 million businesses. And the OSS landscape confirms the gap: seven SDKs, two emulators, zero reconciliation engines (section 3.2).

### 6.2 Why this is not replication

The SDKs wrap the API; the emulators fake it; `pesa-settle` owns what happens *after* the API call — the state machine, the settlement matching, the discrepancy workflow, the audit trail. It is to Daraja what an accounting engine is to a payment form. It also generalises: the same normalisation layer accepts Airtel Money, T-Kash, card settlements, and bank statements, because the reconciliation problem is rail-independent even though Kenya's rails are not.

### 6.3 Thesis and proof sentence

**Thesis:** if the reconciliation layer exists as a tested, typed, rail-agnostic library with an ops-grade dashboard, Kenyan payment integrators stop hand-building it, SME tools build on it, and the "we integrated M-Pesa" vs "we run M-Pesa in production" gap closes for everyone who adopts it.

**Proof sentence:** "After reading this repository, a person should conclude that I can build money-moving systems that survive partial failure — idempotency, explicit state machines, settlement matching, audit trails — and that I have operated them against a real payment rail, with the incident write-ups to prove it."

### 6.4 Architecture and key decisions

```text
┌──────────────────────────────────────────────────────────────┐
│ pesa-settle                                                  │
│                                                              │
│ packages/core (TypeScript, zero deps)                        │
│   ledger/        double-entry ledger, KES-minor-unit ints    │
│   statemachine/  per-transaction FSM: initiated → pending →  │
│                  succeeded | failed | disputed | reversed    │
│   idempotency/   key store + dedupe window (the no-double-   │
│                  pay guarantee, property-tested)             │
│   rails/         adapters: daraja (STK/C2B/B2C/B2B/status),  │
│                  airtel-money, tkash, card, bank-statement   │
│   match/         settlement matcher: fuzzy amount/time/      │
│                  reference matching with confidence scores   │
│   audit/         append-only event log, hash-chained         │
│ packages/adapters (transport + persistence glue)             │
│   pg/            Postgres store (the plan's stack)           │
│   http/          callback receivers: always-200 + replay     │
│ apps/dashboard   ops UI: pending/succeeded/needs-human-eyes  │
│                  board, discrepancy queue, settlement runs   │
└──────────────────────────────────────────────────────────────┘
```

**ADR-1 — Library first, dashboard second.** The core is an embeddable library (integrators adopt it inside their own systems); the dashboard is the reference app. *Rejected:* SaaS-first — trust in money infrastructure is earned through code people can read and run; the hosted product comes after adoption (and is F4's payment layer anyway).

**ADR-2 — Money is integer minor units, always.** KES has no minor-unit circulation in practice but the ledger stores cents anyway; floats are banned by lint rule and CI check. All arithmetic through the ledger's own functions; property tests assert conservation (every debit has a credit, always).

**ADR-3 — Callback receivers always return 200 and persist for replay** (gotcha #11 from daraja-js's production list — rejecting a callback loses it forever; persisting enables replay). Delivery guarantees are the caller's problem; durability is ours.

**ADR-4 — The matcher is deterministic-first, ML-never (v1).** Settlement matching uses exact keys first (reference, phone, amount+time-window), then scored fuzzy matching with explicit confidence thresholds and a human-review queue below them. *Rejected:* ML matching in v1 — unexplainable money matching is worse than slow matching; the audit requirement kills probabilistic auto-match. This is a documented decision reviewers will find.

**ADR-5 — Hash-chained append-only audit log.** Each event hashes the previous; tampering is detectable; the chain head can be anchored periodically (even just to a signed file) for the fintech buyers who "care, and so should you."

### 6.5 Data model (core)

`Transaction {id, rail, direction, amountMinor, currency, state, idempotencyKey, externalRef, initiatedBy, timestamps per state, confidence?}` · `LedgerEntry {txnId, account, debit/credit, amountMinor}` · `SettlementReport {rail, period, lines[]}` · `Match {txnId, reportLineId, method, confidence, reviewedBy?}` · `AuditEvent {seq, prevHash, hash, actor, action, payload}`.

### 6.6 Security threat model (specifics)

Beyond section 4.2: **callback forgery** (authenticate Daraja callbacks where the rail allows, and treat all inbound as untrusted input with schema validation — the production integrations guide's warning is the threat model); **replay attacks** (idempotency keys with dedupe windows, tested by property tests that fire duplicates concurrently); **privilege escalation in the ops dashboard** (least-privilege roles; every admin action is an audit event); **log injection** (structured logging, no free-text interpolation); **the insider problem** (separation of duties: the person who approves a disbursement cannot be the person who releases it — enforced in the dashboard's role model, mirroring F2's SoD principle in miniature).

### 6.7 Testing and eval strategy

- **Property tests are the headline:** concurrent duplicate disbursements with random interleavings must produce exactly one settlement (the double-pay killer, 10k iterations in CI); ledger conservation under arbitrary operation sequences; matcher precision/recall measured on a labelled fixture set built from real anonymised statement formats.
- **The failure-mode suite:** every documented Daraja failure state (insufficient funds, wrong-PIN exhaustion, USSD timeout, user cancellation, duplicate callback, late callback, status-endpoint stuck-pending) has a fixture and a test asserting the FSM lands in the right state — the suite the official sandbox cannot run, as a CI-native test pack other integrators can adopt against mpesa-mock.
- **Eval numbers to publish:** matcher precision/recall on the labelled set; the double-pay property test result; p95 latency of the status-poll loop under simulated congestion.
- The Phase 1 client reconciliation project (file 01, Week 2) runs on `pesa-settle` core from week one — the client build *is* the dogfood.

### 6.8 Production checklist (beyond section 4)

Postgres with PITR (postgresql-dba group 18 — already in the plan); expand/contract migrations for schema changes; the ops dashboard behind auth with session security (P04); runbooks for the three operational procedures that matter (stuck-transaction triage, settlement-run execution, restore); synthetic monitoring that runs a sandbox STK push every five minutes and alerts on drift.

### 6.9 GitHub traction plan

(1) Ship the core library with the failure-mode test pack — the pack is the demo; (2) the narrate-the-build post: "Every Kenyan payment integrator builds the same four things. Here they are, tested." — targeting the Kenyan dev community (753k GitHub accounts, +49%/yr — the audience is large and underserved); (3) PRs linking the library from the popular SDK repos' discussions (paylod/daraja, daraja-js — complementary, not competitive, so their maintainers have no reason to object); (4) the dashboard demo deployed live (the hiring research: deployed beats polished); (5) adoption target: 5+ real integrators (client work counts) and 300–1,000 stars in six months — Kenyan fintech OSS moves through the WhatsApp/Telegram dev groups more than through stars, and the plan's client pipeline (file 02) is the distribution.

### 6.10 Revenue path (research-decided)

**The plan's income engine, productized.** Phase 2–3: client integrations built on the library bill at the plan's rates (the library makes delivery faster and the client gets the OSS benefit — the open-core wedge). Phase 5+: hosted reconciliation-as-a-service for SME tools that lack backend teams; per-rail connector maintenance retainers for aggregators. This is the rare project where the portfolio and the P&L are the same artefact.

### 6.11 Plan integration

**Phases 2–3** (seed in Phase 1 Week 2; core in Phase 2; v1.0 + dashboard in Phase 3 as the capstone build — the full-stack roadmap's 19 checkpoints land here). Draws on: backend groups 07/13 (auth, transactions/ACID), api-design group 01 (idempotency — the spec's own examples), postgresql-dba groups 08/11/18 (constraints, RLS for multi-tenant, PITR), system-design group 15 (idempotency at scale), software-design-architecture group 10 (Saga/outbox for disbursement flows). SOPs: P30 (QA), P32 (post-mortems — the incident write-ups the hiring research wants), P38 (rail economics), P65. Budget: US$0–10/mo (Neon free tier, Fly.io free allowance, mpesa-mock locally). **Kill criteria:** none realistically — the client work sustains it regardless; the only kill condition is Safaricom shipping a first-class reconciliation product with an SLA, at which point F3 pivots to the multi-rail layer above it.

---

## 7. F2 — `agent-provenance`: signed audit trails for agent actions

### 7.1 Problem and evidence

When Agent A delegates to Agent B, which calls Tool C, which mutates a production system — **who is accountable for the outcome?** The March 2026 analysis of open agent standards lists this as gap #6: "Current protocols have no standard for expressing or recording delegation chains in a way that survives across system boundaries." Gap #7 compounds it: separation of duties — "agents that cannot review their own work, cannot approve their own changes" — is enforced today "by convention, by documentation, or by hoping nobody wires things up incorrectly," when it should be "a declaration in the manifest, not a discipline in the README." Microsoft's Agent Governance Toolkit post (April 2026) confirms the execution-side gap: MCP "standardizes the execution surface without defining how that surface should be governed… there is no built-in point where policy is evaluated before a call is executed." Sourcegraph's field report (March 2026) documents enterprises blocked on exactly this: "questions around reliable authentication and authorization are all that are holding them back."

The SLSA analogy makes the shape obvious: software artefacts got signed provenance because "any software can introduce vulnerabilities into a supply chain" and provenance is how you prove what you're running is what was built. Agent actions have the same problem with higher stakes — an agent's *actions* are the artefact, and nothing records what authorized them.

### 7.2 Why this is not replication

Microsoft's AGT is a policy *gateway* (runtime enforcement, allow/deny/approve) — it answers "may this call proceed?" F2 answers the adjacent, unsolved question: "**what happened, on whose authority, and can you prove it later?**" — the audit/provenance layer that works with any gateway, any framework, any protocol. The LangChain/LangGraph/CrewAI portability analysis shows agent definitions are framework-locked; provenance records deliberately are not: a signed, protocol-neutral event envelope that any framework can emit and any auditor can verify. No incumbent exists for this layer as of November 2026.

### 7.3 Thesis and proof sentence

**Thesis:** if every consequential agent action emits a signed provenance record — who authorized, which agent identity, which delegation chain, which tool, which arguments digest, what outcome — then enterprises can deploy agents into regulated workflows, auditors can reconstruct any incident, and separation of duties becomes verifiable instead of aspirational.

**Proof sentence:** "After reading this repository, a person should conclude that I can design a trust primitive for autonomous systems — threat-model it like a cryptographer, implement it like a payments engineer, and spec it like a standards author — because agent accountability is a payments-grade problem."

### 7.4 Architecture and key decisions

```text
┌────────────────────────────────────────────────────────────┐
│ agent-provenance                                           │
│                                                            │
│ packages/spec        The Action Provenance Record (APR):   │
│                      JSON schema + canonicalisation +      │
│                      Ed25519 signing envelope (COSE/JWS)   │
│ packages/sdk-ts      Emit + verify SDK (framework-agnostic │
│                      core; thin adapters: LangChain,       │
│                      LangGraph, CrewAI, MCP middleware)    │
│ packages/sdk-py      Python SDK (the agent-framework       │
│                      world is Python-heavy)                │
│ packages/verify      Standalone verifier CLI + library:    │
│                      chain validation, SoD rule checks,    │
│                      export to SIEM formats (JSON/ECS)     │
│ packages/store       Append-only stores: Postgres, file,   │
│                      transparency-log client (anchoring)   │
│ apps/playground      Demo: two agents + one tool, a        │
│                      delegation chain, a tamper attempt,   │
│                      and the verifier catching it          │
└────────────────────────────────────────────────────────────┘
```

**ADR-1 — The record, not the gateway.** APR records what happened and who authorized it; enforcement stays with gateways (Microsoft AGT, enterprise proxies) which can *consume* APR for their decisions. Separation keeps adoption friction near zero: emitting a record is one middleware line; replacing someone's gateway is a project. *Rejected:* building enforcement in — it would compete with AGT-class tools instead of completing them.

**ADR-2 — Ed25519 + canonical JSON, hash-chained sessions.** Every record: `{actor identity (DID or key ID), delegation chain (signed parent refs), tool + args digest (not full args — args may carry secrets; the digest proves what was called without storing it), outcome digest, timestamp, prevHash}`. Chains are verifiable offline; periodic anchoring (transparency log or even a signed commit) gives tamper evidence beyond the store.

**ADR-3 — Identity starts pragmatic.** v1 identity = key pairs per agent with a published key directory; DID-method pluggability behind an interface (the standards analysis names DIDs as the promising foundation — support them, don't require them). *Rejected:* waiting for a portable-identity standard — the audit need exists now, and the interface makes the identity swap a minor release.

**ADR-4 — Separation of duties as a checkable policy artifact.** SoD rules ("the approver key ≠ the executor key," "no agent may verify its own output") are declarative JSON the verifier evaluates over chains — making gap #7 "a declaration the tooling checks," exactly the analysis's prescription.

### 7.5 Security threat model (specifics)

This project *is* a security primitive, so its threat model is the product: **key compromise** (rotation procedure, transparency-log detection of substitution); **chain truncation** (an attacker hides an action by forking the chain — anchored heads and store-side monotonic sequence checks catch it); **the signing-oracle problem** (a compromised SDK host can sign anything — documented honestly: provenance proves authorization integrity, not host integrity; the README says so in those words); **args leakage** (digests only by default, with an explicit opt-in redacted-args mode and a lint that warns on full-args logging); **time manipulation** (trusted timestamping optional, monotonic sequencing mandatory).

### 7.6 Testing and eval strategy

- Crypto correctness: known-answer tests for signing/canonicalisation; property tests (any valid chain verifies; any bit-flip in any field fails verification — mutation coverage 100% on the crypto path, per section 4.4's money-path rule applied to the trust path).
- **The eval that makes this project senior:** a red-team eval. A playground with deliberately vulnerable agent setups (self-approving agent, forged delegation, tampered log) — the verifier must catch all of them, and **failures.md documents the attacks it cannot catch** (e.g. a compromised signer) with the compensating controls. Publishing what the system cannot do is the 2026 hiring research's highest-signal move, and for a trust product, candor is the product.
- Interop eval: the same chain emitted from LangChain, CrewAI, and an MCP middleware verifies identically — the portability claim, demonstrated.

### 7.7 Production checklist (beyond section 4)

Key ceremony documentation (generation, storage, rotation — P03's discipline applied to the project's own keys); the store's backup/restore runbook; SIEM export format conformance tests; a compliance-mapping table (which APR fields satisfy which SOC 2 / ISO 27001 evidence asks — the table enterprise buyers ask for, published).

### 7.8 GitHub traction plan

(1) The spec issue on the agent-standards discussions (A2A/ACP repos) linking the implementation — same spec-author play as F1; (2) the playground demo as the launch artefact (a tamper attempt caught live is inherently shareable); (3) the narrate-the-build post: "Nobody can answer 'who told the agent to do that?' — here's the record format that can"; (4) target the governance-motivated audience: the Microsoft AGT community, MCP governance discussions, and the fintech/compliance corners of the Kenyan dev community where audit trails are already a selling point (F3's buyers need this too — F2's SDK slots into F3's audit layer, which is a real integration story, not a logo chart).

### 7.9 Revenue path (research-decided)

Enterprise support and consulting (compliance-driven agent deployments are the paying edge); the compliance-mapping table is the sales artefact. Later: hosted transparency-log anchoring as a paid endpoint. Timeline: revenue relevance from Phase 8+, authority value from Phase 5.

### 7.10 Plan integration

**Phases 5–6** (file 05/06 OSS-track hours). Draws on: ai-engineer groups 06–08 (evals, observability — the SDK's telemetry is OTel-native), ai-agents groups 20–30 (the agent loop it instruments), cyber-security groups 04–05 and devsecops groups 01–02 (the threat-model and hardened-pipeline discipline), software-design-architecture group 09 (event-driven design). SOPs: P14, P30, P32, P67 (risk register). Budget: US$0 infra (free-tier Postgres, local signing) + US$20–40/mo eval LLM calls. **Kill criteria:** if a FIDO/AP2-ecosystem provenance standard lands with momentum before F2's v1.0 (Phase 6 gate), pivot to reference-implementation mode for that standard (the F1 playbook — the tooling investment carries).

---

## 8. F4 — `biashara`: the open-source business OS for Kenyan SMEs

### 8.1 Problem and evidence

Visa's Pay and Get Paid 2026 (256 Kenyan SMEs, in-person): **81% want an all-in-one payment-plus-business-management platform; 19% have one.** The unmet need is specific: 30% can't track unpaid invoices, 27% can't organise payroll records, 26% can't prepare financial reports. Among the 19% who use integrated tools: 85% satisfaction, 81% efficiency gains — the value case is proven among adopters. The barriers are equally specific: 20% don't know tools exist, 14% think they're too small, 12% see no benefit — which reads as a product-distribution and price-point problem, not a demand problem. The incumbents (LOOP BIZ+, Absa Next) are proprietary and bank-attached; the compliance burden (eTIMS + SHIF + NSSF + Housing Levy on separate portals, KES 26.9B unremitted NSSF alone) is the wall SMEs hit "before they hit a revenue ceiling." And the rail is enormous: 3.13M M-Pesa merchants.

### 8.2 Why this is not replication

No open-source, self-hostable SME business OS for Kenya exists. The global open-source accounting tools (Odoo, ERPNext) are heavyweight, generic, and not M-Pesa/eTIMS/KES-payroll native; the Kenyan SaaS incumbents are closed and bank-tied. `biashara` is the modular middle: an open core (invoicing, payments, reconciliation, payroll, compliance calendar) that a 5-person business can self-host on a US$10 VPS, with F3 as its payments backbone and eTIMS-shaped invoicing from day one.

### 8.3 Thesis and proof sentence

**Thesis:** if a Kenyan SME can run invoicing, M-Pesa payments, payroll, and statutory compliance from one self-hostable open-source system — with the reconciliation engine (F3) doing the bookkeeping automatically — the 81/19 gap becomes addressable by the SME itself, and the hosted version becomes the plan's Phase 8 product.

**Proof sentence:** "After reading this repository, a person should conclude that I can take a quantified market gap, architect a modular product against it, integrate a real payment rail end-to-end, and ship the compliance surface (eTIMS, statutory payroll) that makes it legally useful — the full product-engineering arc, not a feature demo."

### 8.4 Architecture and key decisions

```text
┌───────────────────────────────────────────────────────────────┐
│ biashara (modular monolith, TypeScript, Postgres)             │
│                                                               │
│ core/        auth+tenancy (multi-tenant by default, single-   │
│              tenant self-host mode), audit log (F3's chain)   │
│ modules/                                                   │
│   invoicing/     quotes→invoices→receipts; eTIMS-shaped       │
│                  fields; KRA VAT categories; PDF/receipt gen  │
│   payments/      M-Pesa STK/C2B via pesa-settle; manual-entry │
│                  fallback; part-payments; statement view      │
│   payroll/       the statutory stack (file 08's table): NSSF  │
│                  tiers, SHIF, AHL, NITA, PAYE bands+relief;   │
│                  payslip PDFs; filing calendar w/ deadlines   │
│   compliance/    eTIMS integration surface, filing calendar,  │
                  obligation tracker (the wall, productized)     │
│   reports/       P&L, receivables ageing (the 30% gap), cash  │
│   web/           mobile-first UI (SMEs live on phones), Swahili/
│                  English i18n, offline-tolerant forms         │
│ plugins/         extension API (accountants, aggregators)     │
└───────────────────────────────────────────────────────────────┘
```

**ADR-1 — Modular monolith, not microservices.** A 5-person business's operator is the owner; one deployable, one database, plugins at process boundaries. *Rejected:* microservices — operational cost without a scale problem; the plan's own architecture roadmap (software-design-architecture group 05) makes the same call.

**ADR-2 — Multi-tenant by default, self-hostable always.** One codebase, a tenant column with Postgres RLS (postgresql-dba group 11 — already in the plan's syllabus); self-hosters run the same image single-tenant. This is the open-core boundary: hosted multi-tenant is the paid product; self-host is free forever.

**ADR-3 — Payroll is a rules engine, not hardcoded math.** The statutory stack (rates, caps, bands, reliefs) is data + rules with effective-dating, because rates change every February (P43's re-verify rule) and a hardcoded calculator is a liability. The file 08 payslip table is the first fixture.

**ADR-4 — Offline-tolerant, mobile-first.** Kenyan SME reality (networks drop, devices are mixed — Third River's "local context is a product requirement"): forms queue locally and sync; the UI is designed for a phone first, desktop second.

**ADR-5 — eTIMS-first invoicing.** Invoice fields shaped to what eTIMS integration requires from v0; the KRA integration itself lands behind a feature flag pending the eTIMS API access process — the compliance module's calendar and record-keeping work regardless.

### 8.5 Security threat model (specifics)

Beyond section 4.2: **multi-tenant isolation** (RLS tested by property tests — no cross-tenant read under any query shape; the postgresql-dba group 11 discipline); **payment credential handling** (the platform never stores M-Pesa credentials for tenants in plaintext — tenant-side credential model or aggregator mode; threat-model both); **payroll PII** (least-privilege role model, field-level encryption for ID numbers, retention policy per the data-protection act's requirements — P44's ODPC registration covers the hosted product); **invoice fraud** (payment details on invoices are verified against a hash-pinned template — the "CEO fraud" class the plan's P72 already covers, applied to the product's own surface); **the insider accountant problem** (SoD on payroll approval — F2's principle, productized).

### 8.6 Testing and eval strategy

- Payroll: the file 08 worked example (KES 80,000 → net 57,432.99) plus a full rate-matrix fixture set; effective-date tests (a payslip computed "as at" any date uses that date's rules); mutation testing on the payroll engine (100% kill rate required — it is money math).
- Reconciliation: F3's property suite inherited; part-payment and over-payment cases as first-class fixtures.
- Multi-tenancy: adversarial tenant-isolation tests in CI (every query path attempted cross-tenant must fail).
- **The eval with a number that matters:** a usability eval with 5 real SME users (the plan's client network) — task-completion rates for the three jobs Visa names (track an invoice, run a payroll, produce a report), published with the failures. This is also the distribution research in disguise.
- Load: k6 at 100 concurrent tenants on a US$10 VPS — the self-host promise, measured.

### 8.7 Production checklist (beyond section 4)

Backups with tested restore per tenant; the filing calendar wired to reminders (SMS/email — deadlines have penalties); GDPR/DPA data-export and deletion endpoints (the compliance module eats its own dog food); status page for the hosted product; the P43 February re-verification wired as a CI fixture-update task, not a memory task.

### 8.8 GitHub traction plan

(1) Launch the payroll module first — it is the most precisely specified, most painfully felt, and least glamorous (the "boring but load-bearing" niche that gets adopted); (2) the narrate-the-build post: "Kenya's SMEs run on WhatsApp, a notebook, and four government portals — here's the open-source alternative"; (3) the Kenyan dev-community distribution channels (the 753k-account ecosystem) plus accountant/bookeeper communities — the people who *install* such systems; (4) every client engagement from the plan's pipeline that fits becomes a reference deployment with permission; (5) target: the first 10 real SME deployments by the Phase 8 gate — real users, the hiring research's strongest signal.

### 8.9 Revenue path (research-decided)

**This is the Phase 8 product decision, pre-made with evidence.** Open-core: self-host free; hosted multi-tenant SaaS priced for the SME band (KES 500–2,000/month tier — priced against the 2–3% middleman tax Precursor documents, not against enterprise software); accountant-partner tier (multi-client dashboard) as the channel sale. The Visa data is the pitch deck: 81% want it, 19% have it, the gaps are named.

### 8.10 Plan integration

**Phases 6–8**: architecture and invoicing module in Phase 6 (alongside the leetcode sprint, at OSS-track pace); payroll + compliance in Phase 7 (file 07's product push becomes biashara's beta); the Phase 8 gate (file 08's Week 100 "product or services decision") evaluates biashara's traction as the primary evidence. Draws on: full-stack (the UI/API craft), postgresql-dba (RLS, PITR), system-design group 22 (the dashboard), software-design-architecture groups 05/07 (modular monolith, hexagonal boundaries), the plan's payroll/eTIMS knowledge (files 03/08). SOPs: P09, P30, P43 (payroll truth), P44 (pricing), P53 (scope control — the modular monolith is the scope fence). Budget: US$10–30/mo (VPS + Neon) + eval costs, inside the ceiling. **Kill criteria:** if by the Phase 8 gate fewer than 10 SMEs use it AND the hosted conversion rate is under 5%, the product demotes to maintained OSS and the plan's Phase 8 decision reverts to the services path — the decision criteria were already written in file 08; this just gives them a concrete object.

---

## 9. F5 — `agent-settle`: settlement integrity for machine payments

### 9.1 Problem and evidence

Machine payments — agents paying for API calls, data, and inference over HTTP 402 — went from theory to infrastructure in 2026: x402 moved to the Linux Foundation with 40+ members (Visa, Mastercard, Stripe, Google, AWS among them); ~196M+ lifetime transactions; Mastercard's Agent Pay for Machines entered early access "building on x402" (20 October 2026); Stripe's MPP is on the IETF standards track. But the honest numbers expose the gap: organic volume ~US$793k/30 days, **median seller revenue US$0.01/month**, 91 businesses earning real revenue — and the x402 v2 spec **has no refund or dispute flow** (documented by the agent-payments tracker, October 2026). Over 87% of payments are under ten cents, which makes per-call dispute economics absurd and session-level integrity essential — the industry is already converging on "open a tab, settle later" (Solana x402 batch payments, MPP sessions, Lightning channels — three teams, same design).

The seller side has no tooling for the questions that make commerce trustworthy: the buyer paid but claims non-delivery — now what? The facilitator settled but the seller's records disagree — reconcile how? A buyer agent wants a spend cap honored across sessions — enforced where? A seller wants a reputation signal — based on what?

### 9.2 Why this is not replication

The monetization-middleware layer is crowded (section 3.2: Cloudflare's `withX402`/`paidTool`, Stripe's `mppx`, PayAI, MCPay, SettleGrid, MonetizedMCP) — they all move money from buyer to seller. **None owns what happens around the payment**: refunds, disputes, escrow for task-completion, session-tab reconciliation, seller reputation, and settlement matching between facilitator records and seller ledgers. That is the commerce layer every real market eventually grows, and in machine payments it is documented as absent from the protocol itself. The project's DNA is F3's — reconciliation and settlement truth — applied to the newest rail, from the one position (payments infrastructure + AI systems) the plan's specialisations uniquely create.

### 9.3 Thesis and proof sentence

**Thesis:** if machine payments get a settlement-integrity layer — escrow, refunds, dispute records, session reconciliation, and reputation attestations, all as open protocols and libraries on top of x402/MPP — sellers can build real businesses on the rails, and the "median seller earns a penny" problem becomes a trust-infrastructure problem with a solution instead of a ceiling.

**Proof sentence:** "After reading this repository, a person should conclude that I can work at the frontier of a forming standard — read specs as they land, build the missing layer around them, and ship payments-grade correctness (property-tested idempotency, hash-chained audit, reconciliation) into an ecosystem where nobody else has."

### 9.4 Architecture and key decisions

```text
┌───────────────────────────────────────────────────────────────┐
│ agent-settle                                                  │
│                                                               │
│ packages/protocol   The Settlement Integrity Record (SIR):    │
│                     refund requests, dispute filings, escrow  │
│                     terms, session tabs — signed envelopes,   │
│                     x402/MPP-transport-compatible             │
│ packages/middleware Drop-in for the existing monetization     │
│                     stack (Cloudflare Agents SDK, mppx):      │
│                     wraps a paid endpoint, adds escrow/refund │
│                     + per-session tab metering + receipts     │
│ packages/ledger     Seller-side settlement ledger (F3's core, │
│                     generalized): facilitator payouts vs      │
│                     expected, discrepancy queue               │
│ packages/reputation Portable attestation format: completed-   │
│                     session counts, dispute rates, response   │
│                     SLAs — signed, verifiable, self-hosted    │
│ apps/dashboard      Seller console: revenue, tabs open,       │
│                     disputes, reconciliation state            │
└───────────────────────────────────────────────────────────────┘
```

**ADR-1 — Wrap, don't replace.** The middleware composes with the incumbent monetization SDKs (which own the 402 handshake); agent-settle owns the lifecycle around it. *Rejected:* another end-to-end payment stack — that lane is taken, and wrapping is the faster adoption path.

**ADR-2 — Escrow via smart-contract-optional design.** v1 escrow is ledger-based (funds held in a custodial balance the seller operator controls) with a documented path to on-chain escrow (Base/USDC) for the decentralized mode. *Rejected:* on-chain-only — the custodial mode ships in days and serves the 99% case; the chain mode is a pluggable method, mirroring how MPP treats rails.

**ADR-3 — Disputes are records, not verdicts.** v1 provides the dispute *protocol* (filing, evidence digests, response windows, resolution records — signed by both sides where possible) and explicitly does not adjudicate; arbitration is pluggable (self-resolution, community, or a third party). The honesty matters: the tracker's criticism of x402 ("no refund or dispute flow") is answered with infrastructure, not with a promise to be the judge.

**ADR-4 — Session tabs as the default micropayment mode.** Given 87%+ sub-ten-cent payments, per-call settlement is an anti-pattern; the middleware meters calls off-chain against a prepaid tab and settles the net at session close (the pattern Solana's batch payments, MPP sessions, and Lightning all converged on). The tab state machine reuses F3's FSM discipline.

### 9.5 Security threat model (specifics)

Beyond section 4.2: **double-spend on tabs** (concurrent spend against one tab — property tests, the F3 double-pay suite generalized); **facilitator divergence** (facilitator says settled, chain disagrees — the ledger's reconciliation detects and queues); **reputation gaming** (self-attestation inflation — attestations bind to session SIRs, making fake history expensive to fabricate; the threat model documents the residual risk honestly); **dispute fraud** (evidence digests prevent evidence-swapping after the fact); **key custody** (seller keys per section 4.1's rotation discipline; buyer keys are the client SDK's problem and the docs say so).

### 9.6 Testing and eval strategy

- Money-path rigor (section 4.4's 100% mutation-kill rule): tab arithmetic, escrow release conditions, refund idempotency — property-tested.
- **The eval with a number:** end-to-end settlement integrity under chaos — k6-driven concurrent agent traffic against a testnet deployment with injected facilitator failures and duplicate deliveries; publish: zero double-settlements across N operations, reconciliation discrepancy detection latency, tab-close settlement accuracy. Also the honest numbers: fees and latency overhead of the integrity layer vs raw x402 (the tax the seller pays for trustworthiness, measured).
- failures.md: what the layer cannot prevent (e.g. a malicious seller ignoring a dispute record) and what it makes *provable* instead.

### 9.7 Production checklist (beyond section 4)

Testnet-first deployment (Base Sepolia — US$0); the hosted dashboard on free tiers; runbooks for dispute handling and facilitator divergence; the SIR spec published as a standalone document with a governance note (how changes happen — the standards-author posture again).

### 9.8 GitHub traction plan

(1) Ship the middleware + spec while Mastercard's early access draws developer attention to the category (timing is the traction strategy); (2) the narrate-the-build post: "x402 has processed 196 million payments and has no refund button — here's the integrity layer"; (3) the x402 Foundation community channels (it is a Linux Foundation project with public governance — spec contributions are visible); (4) demo: the dashboard running against testnet with a live dispute flow; (5) realistic target: this is the highest-variance project — frontier timing means traction may be 0 or may be the 10k-star kind if the category inflects; the plan treats it as an option, not a dependency (section 10's calendar gives it bounded hours).

### 9.9 Revenue path (research-decided)

Speculative by design. Paths if the category grows: percentage-free tooling with paid hosted reconciliation (the F3 model ported), integrity-audit consulting for sellers, and the authority position in a forming standard. The kill criteria exist because the option's cost must stay bounded.

### 9.10 Plan integration

**Phase 6** (OSS-track hours, alongside the leetcode sprint; can substitute for P8 — see section 10). Draws on: backend group 13 (transactions), system-design groups 15/20/25 (idempotency, event sourcing, compensating transactions — the escrow/dispute machinery is applied Saga design), postgresql-dba group 08, api-design group 01. SOPs: P30, P32, P38 (rail economics — now including machine rails), P67. Budget: US$0 (testnet, free tiers) + dashboard hosting ≤US$10/mo. **Kill criteria (strict, because frontier):** at the Phase 6 gate — if organic x402/MPP commerce volume is still under US$1M/month *and* no design partner has emerged, F5 freezes at v0.x with an honest README note and the hours return to F3/F4. The option cost was ~6 weeks of OSS-track hours; the option value is a first-mover position in a category the card networks are visibly building toward.

---

## 10. Integration — the revised project calendar

### 10.1 How the flagship tier slots into the existing plan

The phase files' weekly calendars keep their structure (client work AM, learning midday, OSS track PM); the OSS track's contents change per this table. The SOP index tables in files 01–12 already point at P-numbers; project references update per this mapping.

| Phase | Client track (unchanged) | OSS/flagship track (revised) | Replaces or adds |
| --- | --- | --- | --- |
| 1 (file 01) | P1 reconciliation engine, P2 engineering-maturity, P3 Daraja, P4 data/dashboard | P1 is built **on pesa-settle's core data model from week one** (the seed, per section 6.11) | Adds intent, changes nothing weekly |
| 2 (file 02) | Client delivery + "Phase 2 upgrades" | **F3 core library**: ledger, FSM, idempotency, Daraja adapter, failure-mode test pack (v0.x public by week 24) | Replaces the generic Phase 2 upgrade builds |
| 3 (file 03) | Client delivery | **F3 v1.0 + ops dashboard** = the capstone full-stack build (all 19 full-stack checkpoints land on a real product) | Replaces the generic capstone |
| 4 (file 04) | Client delivery + platform work | **F1 `mcp-manifest`**: schema + validator + first manifests (v0.1); the P7-style platform hours continue | Adds the OSS track's second project |
| 5 (file 05) | Client delivery + AWS/SAA | **F2 `agent-provenance`**: spec + TS SDK + playground (v0.x); F3 maintenance (4h/wk covenant) | Adds |
| 6 (file 06) | P7 GitOps platform (**kept** — it becomes the deployment platform for F1/F2/F5's hosted components) | **F5 `agent-settle`** (bounded option, section 9.10) **replaces P8** as the senior-backend signal: session tabs are the concurrency-heavy system, with the same CRDT-grade rigor demanded of distributed state; leetcode sprint unchanged | P8 superseded — same slot, same rigor bar, higher uniqueness |
| 7 (file 07) | Product push | **F4 `biashara`** architecture + invoicing + payroll modules; F1/F2 v1.0 maintenance | The product push now has a named object |
| 8 (file 08) | Product-or-services decision | **F4 beta + first 10 SME deployments** feed the Week 100 decision; F3 hosted pilot if demand appears | The decision's evidence base |

### 10.2 The portfolio as the employer sees it (the 2026 checklist, applied)

Every flagship satisfies the hiring research's signals by construction: deployed with a live URL (dashboards and playgrounds); evals with published numbers and failures.md (F1 section 5.7, F2 section 7.6, F3 section 6.7, F4 section 8.6, F5 section 9.6); DECISIONS.md with measured tradeoffs (every ADR above); agentic workflows actually run and documented (F1's tool-selection eval, F2's interop eval, F5's chaos eval); production incident write-ups (P32's post-mortems, published); sustained maintenance (section 4.7's covenant, scheduled in the weekly calendars); and the narrate-the-build posts (P20's content engine gets five of the strongest possible topics). The AI-assisted build process is documented per project (what the agent generated, what was reviewed, what was kept) — the meta-signal the research says managers probe for.

### 10.3 What this changes in the other files

- **Files 02–08:** the OSS-track weekly hours now name their flagship (F-numbers) instead of generic "open-source contribution" lines; the SOP index tables are unchanged (P-numbers still govern); no weekly hour totals change — the flagships occupy time the generic capstone/P8 already budgeted.
- **File 14 (tracking):** the flagship maintenance covenant (section 4.7) becomes a tracked weekly line; each flagship's star/adoption/deployment metrics join the monthly review.
- **File 16 (SOP library):** two new procedures — **P75 (flagship release gate)**: the section 4 checklist as a step-by-step pre-tag procedure; **P76 (spec-position play)**: the F1/F2/F5 playbook for engaging a forming standard (read the roadmap, open the spec issue with an implementation, publish the migration path). Amendments: P31's weekly review gains the maintenance-covenant check.
- **File 19:** unchanged; its market findings (AI premium, entry-level squeeze) are the rationale this file's uniqueness filter operationalizes.

---

## 11. Budget summary (all flagships, steady state)

| Item | Monthly |
| --- | --- |
| Hosting (Workers/D1, Fly/Railway free tiers, VPS for F4 self-host demo) | US$0–30 |
| Postgres (Neon/Supabase free tiers; PITR on F3's prod instance when client work demands) | US$0–20 |
| LLM eval calls (small models, F1/F2/F5 eval suites) | US$40–90 total, throttled per suite |
| Testnet chains (F5), domains (one per flagship), monitoring (free tiers) | US$5–15 |
| **Ceiling check** | **≤ US$100/mo** — inside the plan's tool budget; scales down to ~US$15/mo in lean months by pausing eval runs |

---

## 12. Sources

Retrieved via Parallel research, 16 November 2026. Named primary sources: **GitHub Octoverse 2026** (agent PR share, repo growth, fastest-growing repos); **gittrend.io / github-trending trackers** (star-velocity data, November 2026); **MCP official blog — 2026 roadmap** (March 2026: `.well-known` metadata, transport/session gaps); **Stack Overflow blog** (October 2026: the production-infrastructure gap); **open-standards gap analysis** (Medium, March 2026: the seven gaps incl. provenance and SoD); **Microsoft Agent Governance Toolkit post** (April 2026); **Arcade ToolBench** (May 2026: 0.5% A-grade, unreliability tax); **AgentMarketCap** (April 2026: the manifest/discovery gap); **Sourcegraph field reports** (March 2026); **Smithery/AI Engineer talk** (MCP user/developer problems); **mcp-find.org** (auth/observability immaturity); the existing-tools landscape (mcp-quality, mcp-doctor, mcp-eval, mcp-linter, MCP-Atlas, and the M-Pesa SDK/emulator repos — the replication map of section 3.2); **Visa Pay and Get Paid 2026** (Kenya SME survey, via CIO Africa, SaccoReview, Capital FM, Kachwanya); **Precursor** (August 2026: Daraja sandbox/SLA/go-live frictions); **Third River Solutions** (October 2026: production M-Pesa discipline); **Zoho Kenya** (June 2026: the compliance wall); **Safaricom FY2026 results** (merchant counts, transaction volumes); **startuplist.africa** (fintech infrastructure gaps); hiring/portfolio research 2026 (codercops, codetalenthub, samuelfaj, square1ai, techinterview, wrok, murtazaweb, rcoelho); production-readiness canon (**SLSA** spec v1.2, **CISA SBOM guidance**, **OpenSSF Scorecard**, **OWASP ASVS 5.0.0**, **OpenTelemetry**, **DORA** guidance incl. UK Home Office standard, safeguard.sh release checklist, MIT/InfraZen/Dasha readiness checklists); agentic-payments data (**x402 Foundation/Linux Foundation**, **Fireblocks agent-economy numbers**, **ishchenko tracker**, **amazap statistics**, **Inside Deep Tech guide**, **Visa/Artemis agentic payments report**, **Stripe MPP docs**, **Cloudflare Agents SDK docs**, **Coinbase CDP x402 docs**).

**Verification status:** trend figures (stars, registry counts, transaction volumes) are single-snapshot November 2026 readings and will drift; the structural findings (gaps unsolved, categories crowded, demand quantified) are multi-source and stable. Re-verify at the annual review per the standing rule in file 19 section 6.

---

## 13. Wave 2 — the portfolio menu (F6–F9)

Four additional flagship projects are specified in **`20-portfolio-wave-2.md`**: **F6 `tutor-core`** (the open pedagogical engine for AI tutors — education, global + Kenya), **F7 `agent-permit`** (scoped, revocable permissions for AI agents — the layer the State of Open Source AI 2026 map names "the unsolved gap"), **F8 `sauti-kit`** (the offline voice kit for low-resource languages, with the Sauti Health reference app — language/accessibility, Kenya + global), and **F9 `clinic-calc`** (the open, validated, embeddable clinical calculator library with a world-class reference UI — health, global). None is finance-dependent; three carry world-class UI as a first-class deliverable; F8 is mobile-native by necessity and F6/F9 by ADR.

**The menu mechanism:** wave 2 is not auto-scheduled. At each phase gate and annual review, 0–2 wave-2 projects are selected onto the OSS-track hours by re-scoring the menu against the ten-gate good-ideas checklist (file 20 section 2 — demand evidence, uniqueness, why-now, founder-market fit, distribution, defensibility, scope honesty, values) with current evidence, and the selection is recorded in the tracker's decision log. The section 4 production bar of this file applies to F6–F9 verbatim; the section 4.7 maintenance covenant binds them identically; the launch playbook (file 20 section 8) governs their releases. Recommended default sequencing and per-project kill criteria are in file 20 section 7 and the individual specs. Budget: the whole menu runs under US$60/month.

---

## 15. Professional operations layer

Every flagship and client repo is built and run with the world-class solo operating system defined in **`21-professional-operations.md`** (GitHub Flow with short-lived branches, conventional commits + release-please, PR templates with cooling-off self-review, branch protection on public repos, GitHub Projects PM backbone with WIP limits, MADR ADRs, the client pipeline, the PC+Android tracking stack) and driven through the CLI per **`22-cli-integration.md`** (AGENTS.md constitution, /standup-/weekly-/new-feature-/self-review-/release commands, reviewer/pm/sales-ops agents, GitHub + Context7 MCP servers, Spec Kit for major features). The section 4 production bar governs the *artifact*; files 21-22 govern the *conduct*. SOPs P79-P82 operationalize both.
