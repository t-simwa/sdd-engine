# 18 — The learning roadmaps: exact structures, integrated with the Route A plan

### Direct answer

This file integrates the exact topic structures of 26 roadmap.sh curricula into the Route A plan. Every roadmap chosen maps onto a skill demand the plan already makes — backend craft (Phases 1–3), cloud and DevOps (Phases 4–6), AI engineering (Phases 4+), security (the payments specialisation), interview preparation (Phase 6), and management (Phases 9–12). The structures are reproduced verbatim below, each followed by (a) how it powers the plan, (b) per-group build annotations — what to *build* when you reach that group, because the plan's learning rule (P11) is build-first — and (c) the phase mapping. Files 01–12 each now carry a condensed topic list in their "Skills to learn" sections pointing here. The learning-science evidence for *how* to run these roadmaps (spaced retrieval d=0.62, interleaving g up to 0.66, topic-scheduled practice) is in file 19.

### How the 26 roadmaps map onto the plan's phases

| Plan phase | Primary roadmaps | Supporting roadmaps |
| --- | --- | --- |
| Phase 1 (Months 0–3) | git-github, python | nodejs (start), leetcode (foundations) |
| Phase 2 (Months 3–6) | backend, nodejs | typescript, postgresql-dba (start), datastructures-and-algorithms |
| Phase 3 (Months 6–9) | full-stack, api-design, postgresql-dba | typescript (finish) |
| Phase 4 (Months 9–12) | system-design, software-design-architecture | linux, docker |
| Phase 5 (Years 2–3) | aws, docker, linux | devops (start), ai-engineer (start) |
| Phase 6 (Years 3–4) | devops, kubernetes, terraform, leetcode, datastructures-and-algorithms | devsecops |
| Phase 6+ (AI specialisation) | ai-engineer, ai-agents, prompt-engineering | vibe-coding, claude-code |
| Payments specialisation (all phases) | cyber-security (selected), devsecops | api-design (compliance group) |
| Phases 9–12 (management) | engineering-manager | system-design (architecture strategy) |

**The curation rule:** you do not complete any roadmap end-to-end except where the plan says so. Each roadmap below is treated as a menu with a spine — the plan's phase files select the groups; the roadmap supplies the exact topics and the order within them. The two exceptions are git-github and python, which are completed nearly end-to-end in Phase 1 because everything else stands on them.

### How to run a roadmap group (the standard loop)

1. **Read the group's topics as a checklist** — the topic names below are the exact roadmap.sh cards, including the `[R]`/`[A]`/`[L]` recommendation markers (`[R]` = recommended, `[A]` = alternative — pick this or the `[R]` option, not both, `[L]` = learn anytime) and the `+` markers for curated additions.
2. **Build the group's build target** (stated in the annotation under each group) — a deployed artefact, not an exercise.
3. **Verify with the P11 completion condition:** the week's output is committed, and you can explain each topic's gotcha in one sentence.
4. **Schedule retention:** memorisable material goes into the spaced-repetition deck (P11 step 5); conceptual material gets re-derived in the weekly review.

---

## 1. Git & GitHub (Phase 1, Weeks 1–4 — complete nearly end-to-end)

Source: roadmap.sh/git-github — 30 groups, 140 topics. Everything else in the plan stands on this roadmap; it is the first one finished.

**01. Version Control & Git Setup** — What is Version Control? · Why use Version Control? · Git vs Other VCS · Installing Git Locally · git init · git config · Local vs Global Config
*Build: initialise the plan's first repo (the reconciliation engine, P09) with a clean config and `.gitignore` on day 1.*

**02. Repositories & the Git Workflow** — Cloning Repositories · Managing Remotes · Pushing / Pulling Changes · Fetch without Merge · Working Directory · Staging Area · Committing Changes · .gitignore
*Build: the day-1 commit loop; every project commit runs through this workflow from now on.*

**03. Branching & Merging** — Creating Branch · Renaming Branch · Deleting Branch · Checkout Branch · Merging Basics
*Build: feature-branch workflow on the reconciliation engine — one branch per plan milestone.*

**04. Merge Strategies & Conflicts** — Fast-Forward vs Non-FF · Rebase · Squash · Handling Conflicts · Cherry Picking Commits
*Build: deliberately create and resolve a conflict once; then use squash-merge as the personal default.*

**05. Git History & HEAD** — Linear vs Non-Linear · HEAD · Detached HEAD · git log options · Viewing Commit History
*Build: nothing new — use `git log --oneline --graph` weekly in the review.*

**06. Undoing Changes** — git revert · --soft · --hard · git reset · --mixed
*Build: recover a "broken" branch on purpose once, using revert (never force-push shared branches — the client rule).*

**07. Rewriting History** — git commit --amend · git rebase · git filter-branch · git push --force
*Build: interactive rebase to clean a feature branch before merge; understand why filter-branch/force-push are red-flagged for client work.*

**08. Viewing Diffs** — Between Commits · Between Branches · Staged Changes · Unstaged Changes
*Build: the P14 review habit — every AI-generated diff is read with `git diff` before merge.*

**09. Stashing** — git stash push / pop / apply · Stashing untracked files (-u) · Stash vs branches & worktrees

**10. Advanced Git Operations** — Git Reflog · Git Bisect · Git Worktree · Git Attributes · Git LFS
*Build: use `git bisect` once on a real regression — it is the debugging superpower nobody teaches.*

**11. Git Hooks** — What and Why? · Client vs Server Hooks · commit-msg · post-checkout · post-update · pre-commit · pre-push
*Build: a pre-commit hook running the formatter and linter on every personal repo (Phase 1) and every client repo (Phase 2+).*

**12. Tagging & Releases** — Managing Tags · Pushing Tags · Checkout Tags · GitHub Releases
*Build: tag v1.0.0 on the first deployed portfolio project; GitHub Releases for every P-project.*

**13. Submodules** — What and Why use? · Adding / Updating

**14. GitHub Account & Repositories** — Creating Account · GitHub Interface · Setting up Profile · Profile Readme · Creating Repositories · Private vs Public
*Build: the professional profile (P48's stranger test applies) — profile README with the specialisation sentence, pinned repos, green contribution graph.*

**15. Collaboration & Pull Requests** — Forking vs Cloning · Issues · PR from a Fork · Pull Requests · Collaborators · Labelling Issues / PRs · Saved Replies · Mentions · Reactions · GitHub Discussions
*Build: open a real PR to an open-source project by Phase 3 (a foreign-facing proof artefact, P13).*

**16. Teams & Organizations** — Collaborators / Members · GitHub Organizations · Teams within Organization

**17. Documentation & Contribution Standards** — Commit Messages · Markdown · Branch Naming · Project Readme · PR Guidelines · GitHub Wikis · CITATION files · Code Reviews · Contribution Guidelines · Clean Git History
*Build: adopt the commit-message convention (imperative, why-focused) for life; it is part of the engineering signal buyers read.*

**18. GitHub Projects & Planning** — Project Planning · Kanban Boards · Roadmaps · Automations
*Build: a Kanban board per client engagement (P25's milestone calendar rendered as a board the client can see).*

**19. GitHub Actions & CI/CD** — What are these? · Usecases · YAML Syntax · Workflow Triggers · Workflow Expressions · Scheduled Worfklows · Workflow Runners · Workflow Context · Secrets and Env Vars · Caching Dependencies · Storing Artifacts · Workflow Status · Marketplace Actions
*Build: CI on every portfolio project from P1 onward (tests + lint on push) — this is the plan's first CI, reused forever.*

**20. GitHub CLI (gh)** — Installation and Setup · Repository management · Issue Management · Pull Requests · Use in Automation

**21. GitHub Apps & OAuth** — GitHub Apps · OAuth Apps

**22. GitHub API** — REST API · GraphQL API

**23. GitHub Webhooks** — Webhook events & payloads · Webhook secrets & signature verification · Deliveries, retries & debugging
*Build: a webhook receiver is the core of the payments specialisation — Daraja/M-Pesa callbacks are webhooks with signature verification. This group is payments-critical.*

**24. GitHub Copilot** — Inline code completions · Copilot Chat & agents · Copilot code review

**25. GitHub Codespaces** — Cloud dev environments · Dev containers & prebuilds

**26. GitHub Pages & Static Sites** — Custom Domains · Static Site Generators · Deploying Static Websites
*Build: the portfolio site itself (P48) on GitHub Pages with a custom domain — free, professional, version-controlled.*

**27. GitHub Packages** — Publishing npm / Maven / NuGet packages · Container registry (ghcr.io)

**28. GitHub Security** — Dependabot alerts & updates · Code scanning (CodeQL) · Secret scanning & push protection
*Build: enable all three on every repo — Dependabot and secret scanning are one-click security posture (feeds P03/P72).*

**29. GitHub Models** — Model playground & catalog · Inference API & rate limits

**30. GitHub Education** — Student Developer Pack · GitHub Classroom · Campus Program
*Action: claim the Student Developer Pack while eligible — free tools and credits that reduce Phase 1 costs.*

---

## 2. Python (Phase 1, Weeks 2–13 — complete end-to-end)

Source: roadmap.sh/python — 13 groups, 70 topics. The plan's reconciliation engine (P1–P3) and data work are Python; FastAPI is the framework choice.

**01. Learn the Basics** — Lists · Tuples · Sets · Basic Syntax · Dictionaries · Variables and Data Types · Type Casting · Operators · @ · Functions, Builtin Functions · Working with Strings · Exceptions · Conditionals · Comments · Type Annot. · Loops
*Build: the CSV-to-ledger reconciliation script (P1's core) in plain Python before any framework.*

**02. Data Structures & Algorithms (DSA)** — Arrays and Linked Lists · pdm · HashMaps · Heaps, Stacks and Queues · Binary Search Tree · Recursion · Sorting Algorithms
*Build: the transaction-matching logic (the reconciliation core) using dicts and sets deliberately — the matching problem is a hashing problem.*

**03. Modules** — Builtin · Custom

**04. Package Managers** — PyPI · Pip · Conda · uv · Poetry · requirements.txt · venv · uv · Poetry · pdm
*Decision: `uv` + `pyproject.toml` as the personal standard; document it in SETUP.md (P01).*

**05. Common Packages** — pyproject.toml (Configuration)

**06. Variable Scope / Environments** — Pipenv · virtualenv · pyenv
*Decision: one environment manager (uv), not three.*

**07. Object Oriented Programming (OOP)** — Classes · Methods · Inheritance · Encapsulation
*Build: refactor the reconciliation script into classes (Transaction, Ledger, MatchRule) — the first real OOP artefact.*

**08. Static Typing** — typing · mypy · pyright · pyre · Pydantic
*Decision: mypy strict on personal projects; Pydantic for all API boundaries. Typed Python is a foreign-client signal (the seniority marker).*

**09. Learn a Framework** — gevent · aiohttp · Tornado · Sanic · Plotly Dash · Pyramid · Fast API · Django · Flask
*Decision: **FastAPI** (the plan's choice — typed, async, modern, the framework foreign fintech clients expect). Build: the reconciliation engine's HTTP API (P2).*

**10. Concurrency** — Multiprocessing · Asynchrony · GIL · Threading
*Build: the reconciliation engine processes a 10,000-transaction file under one second using batching — measure it (P10's number rule).*

**11. Code Formatting** — yapf · black · ruff · Sphinx (Documentation)
*Decision: ruff (lint + format) + black compatibility; Sphinx only if documentation generation is ever sold.*

**12. File Handling** — glob

**13. Testing** — tox · unittest / pyUnit · doctest · pytest
*Decision: pytest everywhere. Build: the reconciliation engine's test suite — the matching rules get table-driven tests. This test suite is what makes the P3 client deliverable defensible (P30's money-path rule).*

---

## 3. Node.js (Phase 2, Weeks 14–26 — the second runtime)

Source: roadmap.sh/nodejs — 18 groups, 104 topics. The plan's Phase 2 web projects and the product's API layer are Node.

**01. Introduction to Node.js** — What is Node.js? · Why use Node.js? · History of Node.js · Node.js vs Browser · Running Node.js Code · Global Installation · Local Installation

**02. Modules** — CommonJS · ESM · Creating & Importing · [global] keyword
*Decision: ESM everywhere.*

**03. npm** — npx · Semantic Versioning · Promises · async/await · Callbacks · setTimeout · setInterval · setImmediate · process.nextTick

**04. Error Handling** — System Errors · User Specified Errors · Assertion Errors · JavaScript Errors

**05. Async Programming** — Updating Packages · Event Emitter · Running Scripts · Event Loop · npm workspaces · Creating Packages · Uncaught Exceptions · Handling Async Errors · Callstack / Stack Trace · Using Debugger · process.env · dotenv package · process.stdin · Inquirer Package · prompts package
*Build: the event loop explained in one paragraph in the vault — it is the Node interview question and the source of every subtle production bug.*

**06. Command Line Apps** — Exitting / Exit Codes · stdout / stderr · chalk package · figlet package · cli-progress
*Build: a CLI tool (the plan's P4 project) with proper exit codes — exit codes matter in automation contexts.*

**07. Working with Files** — __dirname · __filename · process.cwd() · path module · fs module · glob · globby · fs-extra · chokidar · jsonwebtoken · passport.js · http module · axios · ky · fetch · got package · Express.js · fastify · NestJS · Hono
*Decision: **Express or Fastify** for services (Express for Kenyan SME market familiarity, Fastify for performance-signalling projects); Prisma for database access.*

**08. Building & Consuming APIs** — process.argv · commander

**09. Template Engines** — ejs · pug · marko · Mongoose · Prisma · Native Drivers

**10. Working with Databases** — Drizzle · TypeORM · Knex · Sequelize · Prisma · Native Drivers
*Decision: Prisma (typed, modern, the hiring-market default).*

**11. Testing** — Vitest · Jest · node:test · Cypress · Playwright
*Decision: Vitest for units; Playwright for E2E — Playwright knowledge doubles as the browser-automation skill the plan's own tooling uses.*

**12. Logging** — Winston · Morgan
*Build: structured JSON logging from the first Node service — file 06's observability standard starts here.*

**13. Threads** — Child Process · Cluster · Worker Threads

**14. Streams** — Garbage Collection
*Build: process a large CSV as a stream (not loaded into memory) — the reconciliation engine's large-file mode.*

**15. Debugging** — Memory Leaks · node --inspect · Using APM

**16. Common Built-in Modules** — zlib · crypto · util · os · events (EventEmitter) · net / tcp · url · dns · string_decoder
*Note: `crypto` is payments-critical — HMAC signature verification for Daraja callbacks lives here.*

**17. Monitor Changes (Development)** — --watch · nodemon

**18. Keep App Running** — pm2
*Build: pm2 on the first deployed VPS — the cheap, reliable alternative to container orchestration for Phase 2's budget.*

---

## 4. TypeScript (Phase 2–3, Weeks 20–36 — the seniority signal)

Source: roadmap.sh/typescript — 14 groups, 107 topics. Typed JavaScript is the foreign-client credibility marker; the plan's product and Phase 3+ services are TypeScript.

**01. TypeScript Fundamentals & Primitives** — TS Playground · tsc · ts-node · TypeScript vs JavaScript · Running TypeScript · TS and JS Interoperability · Installation and Configuration · Interface · boolean · Class · number · Enum · string · Array · void · Tuple · undefined · null · Object · never · unknown · any
*Rule: `unknown` over `any` in every codebase — the one-line type-safety signal in code review.*

**02. Configuration & Compiler Options** — tsconfig.json · Compiler Options · strict mode & its flags (strictNullChecks, noImplicitAny, etc.) · module / moduleResolution & target strategies · incremental builds & project references
*Decision: strict mode on, always — including on client projects (offer it as a standard, not a preference).*

**03. Type Assertions & Casting** — as [type] · as any · as const · Non-null Assertion · satisfies keyword

**04. Combining Types & Aliases** — Union Types · Intersection Types · Type Aliases · keyof Operator

**05. Interfaces & Object Types** — Types vs Interfaces · Extending Interfaces · Interface Declaration · Hybrid Types · Optional & readonly properties · Index signatures & dynamic keys · Declaration merging

**06. Type Guards / Narrowing** — instanceof · typeof · Equality · Truthiness · Type Predicates · Discriminated unions (tagged unions)
*Build: model payment states (pending → succeeded → failed → reversed) as discriminated unions — this is exactly how senior payments engineers model transaction lifecycles, and it is portfolio-visible.*

**07. Functions & Typing** — Typing Functions · Function Overloading · Optional & default parameters · Typing `this` & callable signatures

**08. Classes** — Constructor Params · Access Modifiers · Abstract Classes · Inheritance vs Polymorphism · Method Overriding · Constructor Overloading · Parameter properties (constructor shorthand) · Getters, setters & accessor typing · implements vs extends

**09. Generics & Constraints** — Generic Types · Generic Constraints · Generic constraints & defaults · Type parameter inference & variance

**10. Decorators** — Class decorators · Method & accessor decorators · Property & parameter decorators · Decorator factories & composition · Metadata reflection (reflect-metadata)

**11. Utility Types** — Partial · Pick · Omit · Readonly · Record · Exclude · Extract · Awaited · Parameters · NonNullable · ReturnType · InstanceType · Uppercase / Lowercase / Capitalize / Uncapitalize (string utilities)

**12. Advanced Types** — Mapped Types · Conditional Types · Literal Types · Template Literal Types · Recursive Types · Indexed access types (T[K]) · Distributive conditional types · Branded types & nominal typing
*Build: branded types for money amounts (KES vs USD never mix at the type level) — a payments-specialisation signature move that shows up in every code review.*

**13. Modules & Namespaces** — Namespaces · Ambient Modules · External Modules · Namespace Augmentation · Global Augmentation · ES modules (import / export) vs CommonJS · import type / export type (type-only syntax) · Bundler-aware module resolution (node16 / bundler)

**14. Tooling & Ecosystem** — Formatting · Linting · Useful Packages · Build Tools · tsx & fast transpilers (esbuild / SWC) · Editor tooling & IntelliSense (VSCode / tsserver) · Type checks in CI & PRs
*Build: type-check as a CI gate (GitHub Actions, from git-github group 19) on every TypeScript repo.*

---

## 5. Backend (Phase 2–3, Weeks 14–39 — the core craft spine)

Source: roadmap.sh/backend — 24 groups, 132 topics. This is the plan's central roadmap: every service engagement, the product's API, and the payments specialisation draw from it. Groups 01–09 run in Phase 2; 10–19 in Phase 3; 20–24 track the AI shift from Phase 4.

**01. Internet & Web Fundamentals** — How does the internet work? · What is HTTP? · What is Domain Name? · What is hosting? · DNS and how it works? · Browsers and how they work?
*Build: nothing — but be able to draw the request path (browser → DNS → CDN → LB → app → DB) from memory in the Phase 4 system-design work.*

**02. Frontend Basics** — HTML · CSS · JavaScript
*Depth: reading level — the solo operator must read and patch frontend code but does not sell frontend craft (file 02's niche enforcement).*

**03. Pick a Backend Language** — JavaScript · Go · Python · Ruby · Java · C# · PHP · Rust
*Decision: the plan runs **Python + Node/TypeScript** (both learned); Go is the Phase 6+ addition if enterprise work demands it. Never more than two primary languages.*

**04. Version Control Systems** — Git *(→ roadmap 1)*

**05. Repo Hosting Services** — GitHub · GitLab *(→ roadmap 1)*

**06. Relational Databases** — Migrations · MySQL · PostgreSQL · MariaDB · SQLite · MS SQL · Oracle · N+1 Problem
*Decision: PostgreSQL everywhere (→ roadmap 6). The N+1 problem is the first performance interview question — know it cold.*

**07. API Fundamentals & Authentication** — Open API Specs · Authentication · JWT · OAuth · Basic Authentication · Token Authentication · Cookie Based Auth · OpenID · SAML · REST · JSON APIs · SOAP · gRPC · GraphQL
*Payments note: Daraja uses OAuth (bearer tokens); every M-Pesa integration is an OAuth + JWT exercise. Build: token-based auth on the reconciliation API (P2).*

**08. Server-Side Caching** — Redis · Memcached
*Decision: Redis. Build: cache the reconciliation engine's repeated queries; measure the latency delta (P10's number rule).*

**09. Web Servers & Security** — Nginx · Apache · Caddy · MS IIS · HTTP Caching · Web Security · MD5 · SHA · scrypt · bcrypt · OWASP Risks · HTTPS · SSL/TLS · CORS · Server Security · CSP
*Payments note: this group is the specialisation's security floor — bcrypt for passwords, OWASP Top 10 literacy, HTTPS everywhere. Build: put Nginx in front of the reconciliation API with TLS; run an OWASP checklist against your own app.*

**10. Containerization & Environments** — LXC *(→ roadmap 12, Docker, is the practical path)*

**11. CI / CD** — *(→ roadmap 1 group 19, GitHub Actions, is the practical path)*

**12. Testing & Quality Assurance** — Integration Testing · Unit Testing · Functional Testing
*Build: the three-level test pyramid on the reconciliation engine — unit (matching rules), integration (API + DB), functional (end-to-end payment simulation).*

**13. Database Design & Transactions** — Transactions · ORMs · ACID · Normalization · Failure Modes · Profiling Performance
*Payments note: ACID and transactions are the specialisation's heart — double-entry ledgers, idempotent posting, reconciliation as transactional integrity. Build: model a double-entry ledger schema with constraints that make double-posting impossible.*

**14. NoSQL Databases** — Redis · MongoDB · Firebase · DynamoDB · CouchDB · RethinkDB · Neo4j · ClickHouse · Influx DB · AWS Neptune · Cassandra · TimescaleDB · DGraph · ScyllaDB
*Depth: literacy level — know when each fits; Redis (cache/queues) and ClickHouse (high-volume event analytics) are the two with payments relevance.*

**15. Scaling Databases** — Database Indexes · Data Replication · Sharding Strategies · CAP Theorem
*Build: add the right indexes to the reconciliation schema and prove the query-plan change with EXPLAIN (→ roadmap 6 group 9).*

**16. Message Brokers** — Kafka · RabbitMQ
*Decision: RabbitMQ for Phase 3–5 scale; Kafka literacy for Phase 6+ enterprise conversations. Build: an async reconciliation pipeline (webhook → queue → worker) — the exact architecture of production payment-processing systems.*

**17. Real-Time Data** — Server Sent Events · WebSockets · Long / Short Polling
*Build: a live dashboard endpoint (SSE) showing reconciliation status — a demo-worthy feature.*

**18. Architectural Patterns** — Monolith · Microservices · SOA · Serverless · Service Mesh · Twelve Factor Apps
*Position (the plan's): modular monolith until Phase 6; microservices literacy for enterprise conversations, not for early self-inflicted complexity.*

**19. Search Engines & Full-Text Indexing** — Elasticsearch · Solr

**20. AI & LLM Fundamentals** — How LLMs work · AI vs Traditional Coding · Embeddings · Vectors · RAGs
*(→ roadmap 16, ai-engineer, is the deep path; this group is the Phase 4 orientation.)*

**21. AI Assisted Coding** — Claude Code · Cursor · Copilot · Antigravity · Prompting Techniques · Agents · MCP · Skills
*(→ roadmaps 24–25, vibe-coding and claude-code.)*

**22. AI Applications for Engineering** — Code Reviews · Refactoring · Documentation Generation · Gemini · OpenAI · Anthropic
*(→ P14's working agreement is the operating policy for this group.)*

**23. LLM Integration Patterns** — Streaming · Structured Outputs · Function Calling
*Build: add an LLM feature to a client deliverable with structured outputs (Pydantic/Zod-validated) — the 2026 market's differentiating skill (file 19's evidence).*

**24. Reliability & Observability at Scale** — Observability · Graceful Degradation · Instrumentation · Throttling · Monitoring · Backpressure · Loadshifting · Telemetry · Circuit Breaker
*Build: circuit breaker + graceful degradation on the product's third-party integrations (Daraja timeouts are the real-world case). This group is the Phase 6 "reliability engineering" sell.*

---

## 6. PostgreSQL DBA (Phase 2–4, Weeks 20–52 — the data craft)

Source: roadmap.sh/postgresql-dba — 23 groups, 203 topics. PostgreSQL is the plan's database everywhere; the DBA-depth groups (09–20) are what separate a senior engineer from a framework user, and they map directly onto the payments specialisation's integrity demands.

**01. PostgreSQL Fundamentals** — Queries · What are Relational Databases? · Data Types · RDBMS Benefits and Limitations · Rows · Columns · PostgreSQL vs NoSQL Databases · Tables · Schemas · PostgreSQL vs Other RDBMS · Databases

**02. Relational Model** — Domains · Attributes · Tuples · Relations · Constraints · NULL

**03. Object Model** — Table inheritance (INHERITS) · Composite & range types · CREATE TYPE & CREATE DOMAIN · Array and JSON/JSONB columns
*Build: use a custom DOMAIN for money amounts (positive-numeric constraint) in the ledger schema — constraint-level integrity is the DBA signature move.*

**04. Installation & Setup** — Using Docker · Package Managers · Connect using `psql` · Deployment in Cloud · Using `systemd` · Using `pg_ctl` · Using `pg_ctlcluster`

**05. Learn SQL** — Querying Data · For Schemas · Filtering Data · ForTables · Data Types · Modifying Data · Joining Tables · Import / Export Using `COPY` · SELECT, WHERE, ORDER BY, LIMIT · GROUP BY & HAVING
*Build: the reconciliation queries — matching, unmatched-report, daily-summary — in pure SQL before any ORM.*

**06. Advanced SQL & Procedural Code** — CTE · Transactions · Lateral Join · Subqueries · Set Operations · Grouping · PL/pgSQL · Procedures and Functions · Triggers · Recursive CTE · Aggregate and Window functions
*Build: the reconciliation report as a single CTE query with window functions; a trigger that writes an audit row on every ledger mutation (the payments audit trail).*

**07. SQL Query Patterns / Anti-patterns** — Practical Patterns / Antipatterns · N+1 & over-fetching · Correlated subquery vs JOIN · Sargability & index-friendly WHERE · Functions on columns & index suppression

**08. Schema Design Patterns / Anti-patterns** — Data Partitioning · Sharding Patterns · Normalization / Normal Forms · Patterns / Antipatterns · ER modeling & relationships · JSONB flexibility vs relational discipline · Denormalization tradeoffs · Constraint design (FK, CHECK, UNIQUE, EXCLUDE)
*Build: the ledger schema with FK + CHECK + UNIQUE + EXCLUDE constraints — the schema that makes financial bugs impossible is the portfolio artefact.*

**09. Indexes & Query Planning** — B-Tree · BRIN · GiST · Hash · SP-GiST · GIN · Query Planner · Partial, expression & trigram indexes · EXPLAIN ANALYZE & index selection · Index bloat & REINDEX
*Build: EXPLAIN ANALYZE before/after on the reconciliation queries; the measured speedup is a case-study number (P10).*

**10. Configuration & Extensions** — Reporting Logging & Statistics · Adding Extra Extensions · postgresql.conf & parameter scopes · Memory tuning (shared_buffers, work_mem) · Logging & error reporting config · Extension lifecycle (CREATE EXTENSION; pgcrypto, postgis)
*Payments note: pgcrypto for field-level encryption of sensitive columns.*

**11. Security & Access Control** — Default Privileges · Resource Usage · Grant / Revoke · Object Privileges · Authentication Models · Row-Level Security · Roles · pg_hba.conf · SELinux · SSL Settings · pg_hba.conf auth methods (scram-sha-256) · Least-privilege custom roles · Privilege separation & pgaudit
*Build: least-privilege roles for the app (no superuser), RLS demo on a multi-tenant schema — both are client-security-review checkboxes (file 10 section 15's territory).*

**12. Core Database Concepts** — ACID · MVCC · Transactions · Write-ahead Log · Query Processing

**13. PostgreSQL Internals** — Write-ahead Log · Vacuums · Advanced Topics · Checkpoints / Background Writer · Processes & Memory Architecture · Vacuum Processing · Buffer Management · Lock Management · Physical Storage and File Layout · System Catalog · Frozen XIDs & wraparound prevention · HOT updates & table bloat · Process model: postmaster & background workers
*Depth: read-level in Phase 3; the WAL and MVCC understanding is what makes transaction-isolation bugs diagnosable.*

**14. Performance Profiling & Observability** — Per-User, Per-Database Setting · Storage Parameters · OLTP · OLAP · HTAP · EXPLAIN · Depesz · top · sysstat · iotop · pg_stat_activity · perf-tools · PEV2 · Tensor · pg_stat_statements · gdb · strace · explain.dalibo.com · Core Dumps · pgCluu · ebpf · pgBadger · USE · RED · awk · grep · sed · pgcenter · Golden Signals
*Build: pg_stat_statements installed on every project database from Phase 3 — the "what's slow" answer in one query.*

**15. Automation & Configuration Management** — Shell Scripts · Any Programming Language · Salt · Ansible · Chef · Puppet · Idempotent config with Ansible roles · Secrets management

**16. High Availability & Replication** — Replication · Using Logical Replication · Patroni · Patroni Alternatives · Logical Replication · Streaming Replication · Consul · HAProxy · KeepAlived · Etcd · Synchronous replication & quorum commits · Failover & switchover drills · Read replicas & standby query routing
*Depth: literacy in Phase 4–6; the failover-drill concept feeds the runbook (P31).*

**17. Connection Pooling** — PgBouncer · PgBouncer Alternatives · Pgpool-II · Transaction vs session pooling · Pool sizing & max_connections

**18. Backups & Point-in-Time Recovery** — PostgreSQL Anonymizer · pg_dump · pg_dumpall · barman · WAL-G · pg_restore · pgbackrest · pg_basebackup · pg_probackup · Backup Validation Procedures · PITR via archive_command & restore_command · Backup retention & RTO/RPO targets
*Payments note: the client-data backup story (P04) gets its database layer here — pg_dump + WAL archiving with a *tested* restore. Build: PITR rehearsed once on the personal infrastructure.*

**19. Upgrades & Migrations** — Using `pg_upgrade` · Bulk Loading / Processing Data · Migration Related Tools · Major vs minor upgrades (pg_upgrade flags) · Replication-based zero-downtime upgrades · Data checksums & pg_verify_checksums

**20. Monitoring & Observability** — Prometheus · Zabbix · temBoard · check_pgactivity · check_pgbackrest · Resource Usage / Provisioning / Capacity Planning · pg_stat_* views & snapshots · Alerting, thresholds & SLOs · Capacity planning & trend analysis

**21. Kubernetes & Cloud Deployment** — Simple Stateful Setup · Helm · Operators · StatefulSets, PVCs & local volumes · Cloud-managed options (RDS, Cloud SQL, Azure Database)
*Decision note: at solo scale, cloud-managed Postgres (RDS) beats self-managed Kubernetes — the roadmap's own "should you manage your own cluster?" question is answered no until Phase 6 economics justify it.*

**22. Queues & Async Processing** — PgQ · LISTEN / NOTIFY · pg_background & parallel workers · Batch & async job processing
*Build: LISTEN/NOTIFY as the lightweight job queue before adding RabbitMQ — fewer moving parts at solo scale.*

**23. Contributing to PostgreSQL** — Mailing Lists · Reviewing Patches · Writing Patches
*Depth: optional prestige track; a merged Postgres patch is a career artefact, not a plan requirement.*

---

## 7. API Design (Phase 3, Weeks 27–39 — the product's craft)

Source: roadmap.sh/api-design — 15 groups, 96 topics. The product's API and every integration project draw from this roadmap. Group 14 (Standards and Compliance) is payments-critical.

**01. API Design Fundamentals** — What are APIs · URL, Query & Path Parameters · Content Negotiation · Understand TCP / IP · Basics of DNS · HTTP · HTTP Versions · HTTP Methods · HTTP Status Codes · HTTP Headers · Cookies · CORS · HTTP Caching · REST Principles · URI Design · Resource modeling · Naming Conventions · Versioning Strategies · HATEOAS · CRUD Operations · Filtering, Sorting & Search · Pagination · Idempotency · Rate Limiting · Error Handling · RFC 7807 - Problem Details
*Payments note: **idempotency** is the single most important API concept in payments — every payment endpoint must be idempotent (retry-safe). Build: idempotency keys on the product's payment endpoints.*

**02. API Architectural Styles** — RESTful APIs · Simple JSON APIs · SOAP APIs · gRPC APIs · GraphQL APIs
*Decision: REST+JSON everywhere; GraphQL only when a client mandates it.*

**03. Building JSON / RESTful APIs** — Resource-oriented endpoint design · JSON Schema & input validation · OpenAPI 3.1 spec-first workflows · Pagination, filtering & sorting (REST) · Idempotency keys for POST / PUT · Request/response envelopes · Standardized error bodies
*Build: the product's API spec-first (OpenAPI 3.1) — the spec is the sales artefact for technical buyers.*

**04. API Documentation Tools** — Swagger / Open API · Readme.com · Stoplight · Postman

**05. Real-time APIs** — Web Sockets · Server Sent Events · Streaming Responses

**06. Authentication Methods** — Basic Auth · JWT · Token Based Auth · OAuth 2.0 · OIDC · Session Based Auth

**07. Authorization Methods** — ABAC · DAC · PBAC · RBAC · MAC · ReBAC
*Decision: RBAC as the default; the vocabulary matters in enterprise security reviews.*

**08. API Keys & Management** — Key Generation & Rotation · Scopes & Permissions
*Payments note: key rotation discipline maps to P03's rotation dates.*

**09. API Security** — Best Practices · Common Vulnerabilities
*(→ roadmap 20, devsecops, is the deep path.)*

**10. API Performance** — Performance Metrics · Caching Strategies · Load Balancing · Rate Limiting / Throttling · Profiling and Monitoring · Performance Testing · Error Handling / Retries
*Build: rate limiting + retry-with-backoff on the product's Daraja integration (Safaricom rate-limits are real).*

**11. API Testing** — Unit Testing · Integration Testing · Functional Testing · Load Testing · Mocking APIs · Contract Testing
*Build: contract tests as the CI gate between the product and its integrations — the integration-breaking-change detector.*

**12. API Integration Patterns** — Synchronous vs Asynchronous APIs · Event Driven Architecture · API Gateways · Microservices Architecture · Webhooks vs Polling · BFF Pattern · Batch Processing · Messaging Queues
*Payments note: webhooks-vs-polling is the Daraja architecture question (callbacks preferred, polling as fallback) — this group is where the specialisation's integration patterns live.*

**13. Event Streaming & Message Brokers** — Kafka · Rabbit MQ

**14. Standards and Compliance** — GDPR · CCPA · PII · PCI DSS · HIPAA
*Payments note: **PCI DSS** is the payments specialisation's compliance vocabulary — know what it demands (cardholder-data scope, SAQ levels) even though M-Pesa flows often sit outside card rails; enterprise clients will ask. GDPR/PII literacy feeds P44's DPA work for European clients.*

**15. API Lifecycle Management** — API portfolio & product strategy · Governance: design reviews & linting · Versioning strategy & sunset policy · Deprecation & backward-compatibility rules · API catalog & developer portal · Contract testing as a CI gate · Internal vs external API policies
*Build: a versioning + deprecation policy written into the product's docs — enterprise-readiness signal.*

---

## 8. Full Stack (Phase 3, Weeks 27–39 — the end-to-end checkpoint sequence)

Source: roadmap.sh/full-stack — 19 groups, 24 topics. This roadmap is structured as checkpoints — each group is a "prove you can" gate rather than a topic list. It is the plan's Phase 3 integration test: one full-stack application passing all checkpoints.

**01. HTML** — Checkpoint - Static Webpages
**02. CSS** — Checkpoint - Styling & Layout
**03. JavaScript** — Checkpoint - Interactivity
**04. npm** — Checkpoint - External Packages
**05. Git** — Checkpoint - Version Control Fundamentals
**06. GitHub** — Checkpoint - Collaborative Work
**07. Tailwind CSS** — Checkpoint - Utility-First Styling
*Decision: Tailwind as the styling standard — fast, consistent, and the ecosystem default for the product's frontend.*
**08. React** — Checkpoint - Frontend Apps
*Decision: React as the frontend framework (the hiring market's default and the AI-tooling ecosystem's best-supported).*
**09. Node.js** — Checkpoint — CLI Apps
**10. PostgreSQL** — Checkpoint - Relational Data Modeling
**11. RESTful APIs & HTTP** — Checkpoint — Simple CRUD Apps
**12. JWT Authentication** — Checkpoint — Complete App
**13. Redis** — Checkpoint - Caching & Sessions
**14. Linux & Server Basics** — Checkpoint - Server Environment
**15. AWS Fundamentals** — Route53 · SES · EC2 · VPC · S3 · Checkpoint — Deployment
**16. Monit (Process Monitoring)** — Checkpoint — Monitoring
**17. CI/CD with GitHub Actions** — Checkpoint — CI / CD
**18. Ansible** — Checkpoint — Automation
**19. Terraform** — Checkpoint — Infrastructure

*Build (the whole roadmap is one build): the Phase 3 capstone — a complete full-stack application (the product's first version or a flagship portfolio piece) that passes every checkpoint: React frontend, Node/TypeScript API, Postgres, Redis, JWT auth, deployed on AWS with Route53/SES/EC2/S3, monitored, CI/CD'd, Ansible-configured, Terraform-planned. This single artefact is the Phase 3 gate's engineering exhibit and the proof pack's centrepiece.*

---

## 9. System Design (Phase 4, Weeks 40–52 — the seniority unlock)

Source: roadmap.sh/system-design — 27 groups, 157 topics. This roadmap is what changes how clients classify you: from "developer who builds things" to "engineer who designs systems." The plan's Phase 4 rate rises (P45) and enterprise conversations (file 10) stand on this vocabulary.

**01. Introduction** — What is System Design? · How to approach System Design? · CAP Theorem

**02. Performance vs Scalability** — Vertical scaling (scale up) · Horizontal scaling (scale out) · Performance vs scalability trade-offs

**03. Latency vs Throughput** — Measuring latency & percentiles · Throughput, bandwidth & limits · Techniques to reduce latency
*Note: percentiles (p50/p95/p99) are the vocabulary of every serious SLA conversation.*

**04. Availability vs Consistency** — CAP theorem recap · AP vs CP trade-offs · PACELC theorem

**05. Consistency Patterns** — Weak Consistency · Eventual Consistency · Strong Consistency · Fail-Over · Replication

**06. Availability Patterns & Numbers** — Availability in Numbers
*Note: the nines arithmetic (99.9% = 8.7h downtime/year) is the SLA conversation's common language.*

**07. Domain Name System** — Returning Results · DNS record types (A, AAAA, CNAME, MX, TXT) · DNS resolution & caching · Anycast & edge DNS · GeoDNS & latency-based routing

**08. Content Delivery Networks** — Pull CDNs · Push CDNs

**09. Application Layer (Microservices & Discovery)** — Microservices · Service Discovery

**10. Load Balancers** — LB vs Reverse Proxy · Load Balancing Algorithms · Layer 7 Load Balancing · Layer 4 Load Balancing · Horizontal Scaling

**11. Databases** — SQL vs NoSQL · Replication · Sharding · Federation · Denormalization · SQL Tuning · Key-Value Store · Document Store · Wide Column Store · Graph Databases

**12. Caching** — Refresh Ahead · Write-behind · Write-through · Cache Aside · Client Caching · CDN Caching · Web Server Caching · Database Caching · Application Caching · Cache eviction policies (LRU, LFU, FIFO) · Distributed caches (Redis, Memcached) · TTL & cache invalidation
*Build: cache-aside with explicit TTL on the product's hot endpoints; the invalidation bug is the classic interview probe.*

**13. Asynchronism** — Back Pressure · Task Queues · Message Queues

**14. Background Jobs** — Event-Driven · Schedule Driven · Work queues (SQS, Celery) · Cron & scheduled tasks · Failure handling & retries
*Build: the reconciliation engine's scheduled nightly run + retry-with-dead-letter — the exact pattern of production payment settlement jobs.*

**15. Idempotent Operations** — Why idempotency matters · Idempotency keys & client retries · Idempotent HTTP verbs (PUT vs POST)
*Payments note: idempotency is *the* payments-systems design concept — a payment endpoint that double-charges on retry is the career-defining bug. This group is specialisation-critical.*

**16. Communication** — HTTP · TCP · UDP · RPC · gRPC · REST · GraphQL · WebSockets · Server-Sent Events (SSE) · HTTP/2 & HTTP/3 · Long polling

**17. Performance Antipatterns** — Busy Database · Improper Instantiation · Busy Frontend · Monolithic Persistence · Chatty I/O · Noisy Neighbor · Retry Storm · Synchronous I/O · No Caching · Extraneous Fetching
*Build: find and fix one real antipattern in your own codebase per quarter — the antipattern vocabulary is also the code-review vocabulary.*

**18. Cloud Design Patterns** — What are cloud design patterns? · Pattern categories overview

**19. Design & Implementation Patterns** — Strangler Fig · Sidecar · Static Content Hosting · Leader Election · CQRS · Pipes & Filters · Ambassador · Gateway Routing · Gateway Offloading · Gateway Aggregation · External Config Store · Compute Resource Consolidation · Backends for Frontend · Anti-Corruption Layer
*Build: strangler fig on the first legacy-modernisation engagement (the Phase 5+ migration project pattern).*

**20. Data Management Patterns** — Valet Key · Static Content Hosting · Sharding · Materialized View · Index Table · Event Sourcing · CQRS · Cache-Aside
*Payments note: event sourcing is the audit-log architecture of fintech — know it, and know why most small systems should *not* use it.*

**21. Messaging Patterns** — Sequential Convoy · Scheduling Agent Supervisor · Queue-Based Load Leveling · Publisher/Subscriber · Priority Queue · Pipes and Filters · Competing Consumers · Choreography · Claim Check · Async Request Reply

**22. Reliability Patterns** — Retry & exponential backoff · Circuit breaker · Bulkhead & timeout isolation · Graceful degradation · Load shedding / failover
*Build: retry + circuit breaker + timeout on every external call in the product (the three-call resilience trio).*

**23. Availability Patterns** — Deployment Stamps · Throttling · Geodes · Health Endpoint Monitoring · Queue-Based Load Leveling

**24. High Availability Patterns** — Deployment Stamps · Geodes · Bulkhead · Health Endpoint Monitoring · Circuit Breaker

**25. Resiliency Patterns** — Bulkhead · Circuit Breaker · Compensating Transaction · Health Endpoint Monitoring · Leader Election · Queue-Based Load Leveling · Retry · Scheduler Agent Supervisor
*Payments note: compensating transactions are how distributed payment flows reverse safely — the alternative to distributed transactions.*

**26. Security Patterns** — Federated Identity · Gatekeeper · Valet Key

**27. Monitoring** — Health Monitoring · Availability Monitoring · Performance Monitoring · Security Monitoring · Usage Monitoring · Instrumentation · Visualization & Alerts · Metrics, logs & traces (observability) · Golden signals (RED / USE) · SLI / SLO / SLA · Distributed tracing (Jaeger, Zipkin)
*Build: the four golden signals (latency, traffic, errors, saturation) on the product's dashboard — file 06's observability standard, formalised.*

---

## 10. Software Design & Architecture (Phase 4, Weeks 40–52 — the code-quality spine)

Source: roadmap.sh/software-design-architecture — 13 groups, 123 topics. This roadmap runs alongside system-design: one is about systems, this one is about code. Together they are the senior-engineer distinction the plan's Phase 4 pricing depends on.

**01. Clean Code Principles & Heuristics** — Clean Code · Programming Paradigms · Object Oriented Programming · Design Principles · Design Patterns · Architectural Principles · Architectural Styles · Architectural Patterns · Enterprise Patterns · Be consistent · Meaningful names over comments · Indentation and Code Style · Keep methods / classes / files small · Pure functions · Minimize cyclomatic complexity · Avoid passing nulls, booleans · Keep framework code distant · Use correct constructs · Tests should be fast and independent · Organize code by actor it belongs to · Command query separation · Keep it simple and refactor often
*Build: adopt the heuristics as a personal lint list; the pre-commit hook (roadmap 1, group 11) enforces the mechanical ones.*

**02. Programming Paradigms** — Structured Programming · Functional Programming · Object Oriented Programming · Polymorphism · Inheritance · Encapsulation · Abstraction · Reactive programming · Logic programming (overview) · Metaprogramming & macros

**03. Object Oriented Programming** — Abstract Classes · Concrete Classes · Scope / Visibility · Interfaces · Composition vs inheritance trade-offs · Interface segregation in practice

**04. Design Principles** — Law of Demeter · SOLID · Tell, don't ask · DRY · Hollywood Principle · YAGNI · Composition over Inheritance · Encapsulate what varies · Program against abstractions · CQS (Command Query Separation) · Law of Demeter (practical examples) · Interface Segregation Principle deep-dive
*Note: YAGNI is the solo operator's most valuable principle — every avoided abstraction is a week saved.*

**05. Design Patterns** — GoF Design Patterns · PoSA Patterns · Singleton dangers & alternatives · Strategy & Observer patterns · Adapter & Decorator patterns · Factory vs Builder decision criteria

**06. Domain-Driven Design & Modeling** — Domain Models · Anemic Models · Domain Language · Class Variants · Layered Architectures · Aggregates & aggregate roots · Domain events & side effects · Anti-corruption layer
*Build: model the payments domain (Merchant, Transaction, Settlement, Reconciliation) with an explicit domain language — the DDD exercise that doubles as the specialisation's vocabulary.*

**07. Structural Architecture** — Component-Based · Monolithic · Layered · Hexagonal / Ports & Adapters · Event-driven architecture (EDA) · Service-oriented architecture (SOA)
*Decision: hexagonal (ports & adapters) for the product — it keeps the Daraja integration swappable and testable.*

**08. Architectural Principles** — CAP theorem · Twelve-Factor App methodology · Evolutionary architecture & fitness functions

**09. Architectural Styles** — Pipe-and-filter architecture · Microkernel architecture details · Space-based architecture · Peer-to-peer vs client-server trade-offs

**10. Architectural Patterns** — Domain-Driven Design · Model-View Controller · Microservices · Blackboard Pattern · Microkernel · Serverless Architecture · Message Queues / Streams · Event Sourcing · SOA · CQRS · Saga pattern for distributed transactions · Sidecar pattern · Strangler Fig for incremental migration · Ambassador pattern
*Payments note: the Saga pattern is how multi-step payment flows stay consistent without distributed transactions — specialisation-critical.*

**11. Enterprise Patterns** — DTOs · Identity Maps · Usecases · Repositories · Mappers · Transaction Script · Commands / Queries · Value Objects · Domain Models · Entities · ORMs · Unit of Work · Service Locator vs Dependency Injection · Specification pattern · CQRS implementation patterns
*Build: Value Objects for Money and Currency in the product codebase (with the TypeScript branded types from roadmap 4).*

**12. Messaging** — Event-Driven · Publish-Subscribe · Message broker patterns (queue vs topic) · Event sourcing & CQRS integration · Dead letter queues & poison pill handling · Transactional outbox pattern
*Payments note: the transactional outbox is how you publish an event and commit a transaction atomically — the exact problem every payment webhook system hits.*

**13. Distributed Systems** — Component Principles · Client-Server · Policy vs Detail · Peer-to-Peer · Coupling and Cohesion · Boundaries · Service discovery patterns · Circuit breaker & bulkhead isolation · Distributed tracing (OpenTelemetry) · Consensus algorithms (Raft, Paxos) · Sharding strategies

---

## 11. Linux (Phase 3–4, Weeks 27–52 — the server fluency)

Source: roadmap.sh/linux — 16 groups, 134 topics. Every VPS the plan touches (Phase 2's pm2 deploys, Phase 4's infrastructure) runs Linux; this roadmap is fluency, not administration as a job.

**01. Navigation & File Basics** — Basic Commands · Moving Files / Directories · Creating & Deleting Files / Dirs · Directory Hierarchy Overview · pwd / ls pitfalls & options · Absolute vs relative paths (~, ., ..) · Tab completion & shell history

**02. Editing Files** — Vim · Nano · Vim modes & navigation · Find & replace in Vim / Nano
*Decision: Vim competence (not mastery) — every server edit happens over SSH.*

**03. Shell Fundamentals** — Command Path · Environment Variables · Command Help · Redirects · Super User · echo / printf / whoami / date · Command substitution & quoting · Aliases & environment files (~/.bashrc) · Shell completion & history

**04. File Operations & Permissions** — File Permissions · Archiving and Compressing · Copying and Renaming · Soft Links / Hard Links · chmod / chown / umask · Decoding ls -l permission strings · find / locate · rsync basics
*Security note: permissions literacy is the server-security floor — most self-inflicted breaches are permission mistakes.*

**05. Text Processing** — stdout / stdin / stderr · cut · paste · sort · tr · head · tail · join · split · pipe · tee · nl · wc · expand · unexpand · uniq · grep · awk · xargs · sed stream editing · jq for JSON · diff / cmp
*Build: a log-analysis one-liner repertoire (grep + awk + sort + uniq) — the "what happened last night" skill.*

**06. Process Management** — Background / Foreground Processes · Listing / Finding Processes · Process Signals · Killing Processes · Process Priorities · Process Forking · ps / top / htop · nice & renice · Jobs & signals (SIGTERM / SIGKILL / Ctrl-Z)

**07. User Management** — Create / Delete / Update · Users and Groups · Managing Permissions

**08. Service Management with systemd** — Creating New Services · Checking Service Logs · Starting / Stopping Services · Checking Service Status · systemctl enable / disable / mask · Unit files & dependencies · journalctl service log filtering
*Build: a systemd unit for the reconciliation engine's worker — the production-service pattern.*

**09. Package Managers** — Package Repositories · Snap · Finding & Installing Packages · Listing Installed Packages · Install / Remove / Upgrade Packages · apt vs dnf vs pacman · dpkg / rpm internals · PPAs & third-party repositories · Package signing & verification

**10. Filesystem Layout & Storage** — Inodes · Filesystems · Mounts · LVM · Adding Disks · Swap · df / du / lsblk / blkid · fstab & automounts · LVM thin pools & snapshots · Filesystem choice (ext4, XFS, btrfs)

**11. Linux Boot Process** — Logs · Boot Loaders · GRUB configuration & dual boot · initramfs & kernel cmdline · systemd targets & rescue mode

**12. Networking Essentials** — TCP/IP Stack · Subnetting · Ethernet & arp/rarp · DHCP · IP Routing · DNS Resolution · Netfilter · SSH · File Transfer · ip / ss (iproute2) · curl / wget · Firewall: ufw / firewalld · DNS tooling: dig / nslookup / host
*Security note: ufw/firewalld competence is the VPS hardening minimum (P02's server baseline).*

**13. Network Troubleshooting** — ICMP · ping · traceroute · netstat · Packet Analysis · tcpdump basics · Port checks with lsof / ss · Latency & packet-loss diagnosis
*Build: diagnose one real connectivity issue with tcpdump — the skill that turns "the API is down" into a five-minute answer.*

**14. Server Health & Diagnostics** — Uptime and Load · Authentication Logs · Services Running · Available Memory / Disk
*Note: authentication-log checking (`/var/log/auth.log`) is the intrusion-detection habit that feeds P72.*

**15. Bash Scripting Essentials** — Literals · Variables · Loops · Conditionals · Debugging · Shebang & executable permissions · Exit codes & set -e · Functions & arguments · cron / scheduling scripts
*Build: the backup script (P04's weekly offline copy) as a proper bash script with `set -euo pipefail`.*

**16. Containers & Virtualization** — ulimits · cgroups · Container Runtime · Docker · Namespaces & cgroups review · OCI images & registries · Podman / containerd alternatives
*(→ roadmap 12, Docker.)*

---

## 12. Docker (Phase 4, Weeks 40–52)

Source: roadmap.sh/docker — 14 groups, 73 topics. Containers are the plan's deployment standard from Phase 4 onward: same environment locally, in CI, and in production.

**01. Introduction** — What are Containers? · Why do we need Containers? · Bare Metal vs VMs vs Containers · Docker and OCI · Package Managers · Users / Groups Permissions · Shell Commands · Shell Scripting · Programming Languages · Application Architecture

**02. Underlying Technologies** — Namespaces · cgroups · Union Filesystems

**03. Installation & Setup** — Docker Desktop (Win/Mac/Linux) · Docker Engine ( Linux )

**04. Docker Fundamentals** — Images vs containers mental model · Container lifecycle: create → start → stop → rm · docker ps / inspect / logs · docker exec & attach · Port mapping (-p) & environment variables (-e) · Image layers & the build cache

**05. Running Containers** — docker compose · docker run · Runtime Configuration Options · docker compose up / down / logs · Healthchecks & restart policies · CPU / memory resource limits
*Build: docker-compose as the local dev environment for every project from Phase 4 — app + Postgres + Redis up in one command.*

**06. Using Third-Party Images** — Databases · Command Line Utilities

**07. Data Persistence** — Ephemeral Container Filesystem · Volume Mounts · Bind Mounts
*Payments note: database volumes are the data-persistence discipline — a containerised Postgres without a volume is a data-loss incident waiting.*

**08. The Docker CLI** — Images · Containers · Volumes · Networks

**09. Building Images & Dockerfiles** — Dockerfiles · Efficient Layer Caching · Image Size and Security · Multi-stage builds · .dockerignore & build context · Distroless & slim base images
*Build: multi-stage builds with slim base images for the product — small images are faster deploys and smaller attack surfaces.*

**10. Container Registries** — Dockerhub · Others (ghcr, ecr, gcr, acr, etc) · Image Tagging Best Practices · Semantic versioning & tag hygiene · Image signing & supply-chain provenance (cosign) · Private registries & pull-through caches

**11. Networking & Ports** — The docker network command · Bridge, host & none drivers · Exposed vs published ports · Container-to-container DNS & aliases · Overlay networks for Swarm

**12. Container Security** — Image Security · Runtime Security · Run as non-root (UID / GID) · Read-only root filesystem · Secrets vs environment variables · Vulnerability scanning (trivy / grype)
*Security note: non-root + read-only rootfs + trivy scanning in CI is the container-security baseline — feeds devsecops (roadmap 20).*

**13. Developer Experience** — Hot Reloading · Debuggers · Tests · Continuous Integration · Dev Containers & devcontainer.json · Docker watch & hot reload · Cache mounts for faster rebuilds

**14. Containers in Production** — Nomad · Docker Swarm · Kubernetes · PaaS Options · Single-host vs orchestrated deployments · AWS ECS / Azure Container Apps quickstart · Rolling updates & zero-downtime deploys
*Decision: single-host Docker Compose through Phase 5; ECS or Kubernetes (→ roadmap 14) when Phase 6's scale or client requirements demand it.*

---

## 13. AWS (Phase 5, Weeks 53–65 — the certification-backed cloud)

Source: roadmap.sh/aws — 16 groups, 112 topics. The plan's AWS SAA certification sprint (P12, file 05 section 19) runs on this roadmap; the free-tier account is the Phase 5 lab.

**01. Cloud Computing Fundamentals** — What is Cloud Computing? · IaaS vs PaaS vs SaaS · IAM - Access Control · VPC - Network Layer · EC2 - Compute · Public vs Private vs Hybrid Cloud · Introduction to AWS · AWS Global Infrastructure · Shared Responsibility Model · Well Architected Framework
*Note: the Shared Responsibility Model and Well Architected Framework are SAA exam staples and client-conversation vocabulary.*

**02. AWS Services Overview** — S3 - Storage · SES - Emails · Route53 - DNS · Cloudwatch - Monitoring · Cloudfront - CDN · RDS - Managed Database · DynamoDB - NoSQL Storage · ElastiCache - Redis/Memcached · ECS - Containers · EKS - Kubernetes · Lambda · ECS Fargate

**03. IAM** — Identity-based · Policies · Resource-based · Users / User Groups · Roles · Instance Profiles · Assuming Roles
*Security note: least-privilege IAM is the cloud half of P02's account discipline — one role per service, no wildcard policies, MFA on the root account (which then never logs in).*

**04. VPC** — CIDR Blocks · Subnets · Private Subnet · Public Subnet · Route Tables · Security Groups · Internet Gateway · NAT Gateway · Flow logs & reachability analysis · VPC peering & transit gateways
*Build: the standard two-tier VPC (public ALB, private app, private DB) — the architecture diagram that appears in every serious proposal.*

**05. EC2** — Instance Types · CPU Credits · Storage / Volumes · Keypairs · Elastic IP · User Data Scripts · Purchasing Options

**06. Auto Scaling** — AMIs · Launch Templates · Auto-Scaling Groups · Scaling Policies · Elastic Load Balancers · Launch Config / Autoscaling Groups

**07. S3** — Buckets / Objects · Bucket / Object Lifecycle · Standard · S3-IA · Glacier · Versioning & MFA delete · Bucket policies vs ACLs · Encryption (SSE-S3 / KMS)
*Security note: public S3 buckets are the cloud's most common data breach — bucket policies + SSE-KMS is the default posture.*

**08. Route 53** — Hosted Zones · Routing Policies · Health Checks · Record types: A / AAAA / CNAME / ALIAS · Failover & latency routing

**09. CloudFront** — Distributions · Policies · Invalidations · Signed URLs & signed cookies · Origin groups & behaviors

**10. SES** — Sandbox / Sending Limits · Identity Verification · DKIM Setup · Feedback Handling · Configuration Sets · Sender Reputation · Dedicated IP
*Build: transactional email (verification, receipts) through SES with DKIM — the product's email infrastructure.*

**11. RDS** — DB Instances · Storage Types · Backup / Restore
*Decision: RDS for Postgres from Phase 4 onward — managed backups and patching beat self-managed at solo scale (roadmap 6, group 21's conclusion).*

**12. DynamoDB** — Tables / Items / Attributes · Primary Keys / Secondary Indexes · Data Modeling · Streams · Capacity Settings · General Purpose · Limits · Backup / Restore · Provisioned IOPS · DynamoDB Local · Magnetic

**13. ElastiCache** — Quotas · Redis vs Memcached engines · Cluster modes & sharding · Security groups & auth

**14. Lambda** — Creating / Invoking Functions · Layers · Custom Runtimes · Versioning / Aliases · Event Bridge / Scheduled Execution · Cold Start and Limitations · API Gateway · Lambda@Edge · Reserved & provisioned concurrency · Graceful shutdown & extensions
*Build: the reconciliation engine's scheduled runs as Lambda + EventBridge — serverless where the workload is spiky, EC2 where it is steady.*

**15. ECS** — Clusters / ECS Container Agents · Tasks · Services · Fargate

**16. CloudWatch** — Metrics · Events · Logs
*Build: CloudWatch alarms on the product's error rate and latency — the SLI/SLO practice (roadmap 9, group 27) made concrete.*

---

## 14. DevOps (Phase 5–6, Weeks 53–78 — the delivery machine)

Source: roadmap.sh/devops — 22 groups, 152 topics. The plan runs DevOps as a capability, not a job title: groups 01–15 are Phase 5; 16–22 are Phase 6 (where the P7 GitOps project lives).

**01. Programming Language** — Python · Ruby · Go · Rust · JavaScript / Node.js · A scripting language for automation (Python or Go) · Infrastructure-as-code habits (DRY, idempotency)
*Decision: Python for automation scripts; the IaC habits (idempotency, DRY) are the transferable discipline.*

**02. Operating System** — Windows · FreeBSD · Ubuntu / Debian · OpenBSD · SUSE Linux · NetBSD · RHEL / Derivatives
*Decision: Ubuntu/Debian as the server standard.*

**03. Terminal & Shell** — Bash · Power Shell · Process Monitoring · Performance Monitoring · Networking Tools · Text Manipulation · Vim / Nano / Emacs *(→ roadmap 11)*

**04. Version Control Systems** — Git *(→ roadmap 1)*

**05. Remote Hosting & Services** — GitHub · GitLab · Bitbucket

**06. Networking & Protocols** — FTP / SFTP · DNS · HTTP · HTTPS · SSL / TLS · SSH · OSI Model · White / Grey Listing · SMTP · DMARC · IMAP · SPF · POP3S · Domain Keys
*Note: the email protocols (SPF, DKIM, DMARC) are deliverability infrastructure — every client's transactional email depends on them being right.*

**07. Containers** — Docker · LXC · Container runtime layers (OCI, runc, containerd) · Dockerfile best practices · Multi-stage builds *(→ roadmap 12)*

**08. Proxies, Web Servers & Load Balancers** — Forward Proxy · Reverse Proxy · Caching Server · Firewall · Load Balancer · Nginx · Caddy · Tomcat · Apache · IIS · HAProxy as a load balancer · NGINX reverse proxy configuration patterns · Let's Encrypt & automated TLS
*Build: Nginx reverse proxy + Let's Encrypt automated TLS on every deployed service — free HTTPS is table stakes.*

**09. Cloud Providers** — AWS · Azure · Google Cloud · Digital Ocean · Hetzner · Render · Alibaba Cloud · Heroku
*Decision: AWS primary (roadmap 13); Hetzner/DigitalOcean where cost wins for non-client infrastructure.*

**10. Serverless** — AWS Lambda · Cloudflare · Azure Functions · Vercel · Netlify · GCP Functions

**11. Configuration Management** — Chef · Ansible · Salt · Puppet · Declarative vs imperative configuration · Idempotency & drift detection
*Decision: Ansible. Build: an Ansible playbook that provisions a fresh VPS to fully configured in one command — the disaster-recovery asset.*

**12. Provisioning** — AWS CDK · CloudFormation · Pulumi · Terraform · State management & drift detection · Modules & remote state backends
*Decision: Terraform (→ roadmap 15).*

**13. CI/CD Tools** — Railway · Buildkite · TeamCity · Jenkins · GitLab CI · Circle CI · Octopus Deploy · GitHub Actions · Pipeline as code · Artifacts & caching in pipelines · Deployment gates & approval flows
*Decision: GitHub Actions everywhere (roadmap 1, group 19) — one CI to learn deeply.*

**14. Log Management** — Papertrail · Splunk · Loki · Elastic Stack · Graylog · Log shipping pipelines (Vector / Fluent Bit) · Structured logging (JSON logs)
*Decision: structured JSON logs from the app + Loki/Grafana when self-hosting; CloudWatch on AWS.*

**15. Infrastructure Monitoring** — Prometheus · Grafana · Zabbix · Datadog · SLOs / SLIs & alerting · Alert fatigue & on-call rotations · Prometheus scraping & remote write
*Build: Prometheus + Grafana on the product's stack with SLO-based alerting — the observability stack that is also the client deliverable.*

**16. Secrets Management** — Sealed Secrets · ESO · Vault · SOPs · Cloud Specific Tools
*Decision: AWS SSM Parameter Store at solo scale; Vault literacy for enterprise conversations. Secrets never in env files in repos (P03).*

**17. Container Orchestration & Kubernetes** — GKE / EKS / AKS · AWS ECS / Fargate · Docker Swarm · Kubernetes · OpenShift · Helm & Kustomize · Pod lifecycle & probes · RBAC & namespaces · Workload resources (Deployments, StatefulSets, CronJobs) *(→ roadmap 15)*

**18. Observability** — Jaeger · New Relic · Datadog · Prometheus · OpenTelemetry · Dynatrace · Three pillars: logs, metrics, traces · Sampling strategies & cardinality management · Distributed tracing context propagation
*Build: OpenTelemetry instrumentation on the product — vendor-neutral tracing is the 2026 standard.*

**19. Artifact Registries** — Artifactory · Nexus · Cloud Smith

**20. GitOps** — ArgoCD · FluxCD · Declarative desired state in Git · Pull-based vs push-based deployment · GitOps testing & drift detection
*Build: the P7 project's core — GitOps deployment with ArgoCD; the Git repo is the source of truth for what runs.*

**21. Service Mesh** — Istio · Consul · Linkerd · Envoy · mTLS within the mesh · Traffic splitting & canary releases · Service mesh vs API gateway
*Depth: literacy only — service meshes are an enterprise-scale concern; know when *not* to add one.*

**22. Cloud Design Patterns** — Availability · Data Management · Design and Implementation · Management and Monitoring · Backends for Frontend (BFF) · Circuit breaker & retry patterns *(→ roadmap 9, groups 19–25)*

---

## 15. Kubernetes (Phase 6, Weeks 79–91)

Source: roadmap.sh/kubernetes — 14 groups, 86 topics. Kubernetes enters the plan at Phase 6 for the P7 GitOps project and the enterprise-client conversations; it is learned after Docker (roadmap 12), never instead of it.

**01. Introduction** — Overview of Kubernetes · Why use Kubernetes? · Key Concepts and Terminologies · Kubernetes Alternatives · Control plane vs worker nodes · Declarative vs imperative management (kubectl apply)

**02. Containers** — Container images & registries · Docker / OCI images & layers · Container runtimes (containerd, CRI-O)

**03. Setting up Kubernetes** — Deploying your First Application · Choosing a Managed Provider · Installing a Local Cluster · kubectl & kubeconfig basics · Namespaces for isolation
*Decision: a local cluster (kind/minikube) for learning; EKS when production demands — managed control plane beats self-managed at every solo scale.*

**04. Workloads & Controllers** — Pods · ReplicaSets · Deployments · StatefulSets · Jobs · DaemonSets · CronJobs
*Build: the product deployed as a Deployment + Service + Ingress; the reconciliation jobs as CronJobs.*

**05. Config Management (ConfigMaps & Secrets)** — Injecting Pod Config with ConfigMaps · Using Secrets for Sensitive Data · Consuming ConfigMaps & Secrets (env, volumes) · Immutable ConfigMaps & Secrets

**06. Services & Networking** — External Access to Services · Load Balancing · Networking & Pod-to-Pod Communication · Service types (ClusterIP, NodePort, LoadBalancer) · Ingress & Ingress Controllers · Network Policies · DNS & CoreDNS

**07. Resource Management** — Setting Resource Requests and Limits · Assigning Quotas to Namespaces · Monitoring & Optimizing Resource Usage · LimitRanges & default requests/limits
*Note: requests/limits are the cost-control and the noisy-neighbour defence — set them on everything.*

**08. Security** — Role Based Access Control (RBAC) · Network Security · Container and Pod Security · ServiceAccounts & token-based auth · Pod Security Standards & admission · Runtime security (seccomp, AppArmor)

**09. Observability: Monitoring & Logging** — Logs · Metrics · Traces · Resource Health · Observability Engines · Prometheus & Grafana basics · Kubernetes Events & audit logs

**10. Storage & Volumes (CSI, PV/PVC)** — CSI Drivers · Stateful Applications · Volumes vs Persistent Volumes (PV/PVC) · StorageClasses & dynamic provisioning · PVC lifecycle & access modes

**11. Scheduling** — Basics · Taints and Tolerations · Topology Spread Constraints · Pod Priorities · Evictions · Node affinity & nodeSelector · Pod affinity & anti-affinity

**12. Autoscaling** — Horizontal Pod Autoscaler (HPA) · Vertical Pod Autoscaler (VPA) · Cluster Autoscaling · Metrics Server & custom metrics API · HPA behavior & scale targets

**13. Deployment Strategies & Platform Extensions** — Creating Custom Controllers · CI / CD Integration · Custom Schedulers and Extenders · GitOps · Custom Resource Definitions (CRDs) · Helm Charts · Kubernetes Extensions and APIs · Canary Deployments · Blue-Green Deployments · Rolling Updates / Rollbacks · Recreate vs RollingUpdate strategies · Operator pattern with kubebuilder
*Build: canary deployments via ArgoCD (the P7 GitOps project's headline feature) — progressive delivery is the enterprise-sell vocabulary.*

**14. Cluster Administration & Advanced Topics** — Should you manage your own Cluster? · Installing the Control Plane · Adding and Managing Worker Nodes · Multi-Cluster Management · Control plane components (API server, etcd) · etcd backup, restore & snapshots · Cluster upgrade strategy & versioning

---

## 16. Terraform (Phase 6, Weeks 79–91)

Source: roadmap.sh/terraform — 23 groups, 117 topics. Infrastructure-as-code is the plan's discipline answer to server sprawl: every piece of infrastructure the plan owns becomes reviewable, reproducible code.

**01. Introduction** — What is Infrastructure as Code? · What is Terraform? · Usecases and Benefits · CaC vs IaC · Installing Terraform · Terraform vs Pulumi / CloudFormation · Declarative vs imperative IaC

**02. Terraform Language (HCL)** — What is HCL? · Basic Syntax

**03. Terraform Init & Project Bootstrap** — terraform init & provider installation · .terraform.lock.hcl dependency locking · Backend configuration & partial configuration

**04. Providers** — Terraform Registry · Configuring Providers · Versions

**05. Resources** — Resource Behavior · Resource Lifecycle · Meta Arguments · depends_on · count · for_each · provider · lifecycle

**06. Variables** — Input Variables · Type Constraints · Variable Definition File · Local Values · Environment Variables · Validation Rules

**07. Outputs** — Output Syntax · Sensitive Outputs · Preconditions · Outputs as module interfaces

**08. Format, Validate & Lint** — terraform fmt · terraform validate · TFLint

**09. Deployment** — terraform plan · terraform apply · terraform apply -auto-approve & plan-file apply · Drift detection (plan vs reality) · Apply-time errors & partial application
*Rule: never `-auto-approve` on anything but throwaway labs — the plan review is the safety gate.*

**10. Destroying Resources** — terraform destroy

**11. State** — Sensitive Data · Versioning · Splitting State Files · Import Existing Resources · State Locking · Remote State · terraform.tfstate anatomy · Remote state backends (S3/GCS/Azure + locking)
*Security note: state files contain secrets — remote state with encryption and locked access is mandatory from the first real project.*

**12. State Management Best Practices** — State file security & encryption · Splitting state by environment / service

**13. Inspecting & Modifying State** — graph · show · list · output · rm · mv · -replace option in apply · state pull / push · state replace-provider · state force-unlock

**14. Modules** — Root vs Child Modules · Published Modules Usage · Creating Local Modules · Inputs / Outputs · Modules Best Practices · Module sources & version pinning · Module composition & interfaces · Private vs public module registries

**15. Provisioners** — When to Use? · Creation / Destroy Time · file provisioner · local-exec provisioner · remote-exec provisioner · Custom Provisioners
*Note: provisioners are the last resort — configuration belongs in Ansible (roadmap 14, group 11), not in Terraform.*

**16. Data Sources** — Querying existing infrastructure with data sources · Combining data sources with resources

**17. Template Files** — templatefile() function · Rendering cloud-init / user_data scripts

**18. Workspaces** — Terraform workspace commands · Workspaces vs separate configurations · Environment isolation patterns

**19. CI/CD Integration** — GitHub Actions · Circle CI · GitLab CI · Jenkins
*Build: terraform plan on every PR (the infrastructure code review) — plan in CI, apply manually or on merge.*

**20. Testing** — Unit Testing · Contract Testing · Integration Testing · End to End Testing · Testing Modules

**21. Scaling Terraform** — Splitting Large State · Parallelism · Deployment Workflow · Version Management · Terragrunt · Infracost · Remote state per environment · Terragrunt for DRY configuration
*Note: Infracost shows the monthly cost of a plan before apply — the cost-awareness habit for client work.*

**22. Security** — Secret Management · Compliance / Sentinel · Terrascan · Checkov · Trivy · KICS · Sensitive values & state exposure · Secrets via Vault / AWS SSM / Doppler · Policy-as-code (OPA / Sentinel) in CI
*Build: Checkov/Trivy scanning in the CI pipeline — the IaC security gate that feeds devsecops (roadmap 20).*

**23. HCP** — What and when to use HCP? · Enterprise Features · Authentication · Workspaces · VCS Integration · Run Tasks · Terraform Cloud vs open-source · Run workflows & policy checks (HCP / TFC)

---

## 17. AI Engineer (Phase 4+, from Week 40 — the 2026 differentiator)

Source: roadmap.sh/ai-engineer — 9 groups, 171 topics. This is the highest-leverage roadmap in the 2026 market: the plan's research (file 19) shows AI-skill wage premiums (PwC: 56%; Indeed: +5.7% across AI-exposed occupations, +45% for seniors) and GitHub's Octoverse showing over 40% of PRs now started by AI agents. The plan's P6 RAG project and the AI-assisted-services positioning draw from here.

**01. Introduction** — What is an AI Engineer? · Roles and Responsiblities · Impact on Product Development · AI Engineer vs ML Engineer
*Position: the plan produces an AI *engineer* (building products with models), not an ML *engineer* (training models) — the former is where freelance demand lives.*

**02. Working With LLMs** — AI vs AGI · Large Language Model (LLM) · Embeddings · Training · Inference · Vector DBs · AI Agents · RAGs · Context Window · Fine-tuning · Prompt Engineering · Context Engineering · Tokens · Context · Sampling Parameters · Temperature · Top-K · Top-P · Repetition Penalties · Input Format · System Prompting · Role & Behavior · Context · Constraints · Structured Output · Zero-Shot · Few-Shot · ReAct · CoT · Function Calling · Prompt Caching · Streaming Responses · Context vs Prompt Eng. · What is a Context Layer? · Context Sources · MCP · Context Security · Context Evaluation · RAG & Dynamic Filters · Memory Systems · Context Compaction · Long-Context Processing · State & Historical Context · Multi-agent Context Sharing · Context Isolation · Context Failure Modes · modus · DataHub · Atlan · PostHog
*Build: the vocabulary is the entry ticket — every term on this list explained in one sentence in the vault, before any code.*

**03. AI Models** — Pre-trained Models · Closed vs Open Source Models · Self-Hosted Models · Hugging Face · Hugging Face Tasks · Hugging Face Hub · Transformers.js · Ollama · LM Studio · OpenRouter · OpenAI Response API · Claude Messages API · Google Gemini APi · Hugging Face Inference SDK · OpenAI-compatible APIs · Anthropic Claude · Google Gemini · OpenAI (GPT, o-series) · Cohere · Mistral · Meta Llama · DeepSeek · Qwen · Gemma
*Decision: build against OpenAI-compatible APIs with a provider-abstraction layer; self-host via Ollama only where data-residency demands it.*

**04. Embeddings & Vector Databases** — Semantic Search · Data Classification · Recommendation Systems · Anomaly Detection · Open AI Embeddings API · Gemini Embedding · Cohere · Sentence Transformers · Models on Hugging Face · Jina · Purpose and Functionality · Chroma · Pinecone · Weaviate · FAISS · LanceDB · Qdrant · Supabase · MongoDB Atlas · Indexing Embeddings · Performing Similarity Search
*Decision: **pgvector** (Postgres extension) at solo scale — one database fewer; graduate to a dedicated vector DB only when scale demands.*

**05. RAGs** — What are RAGs? · RAG Usecases · RAG vs Fine-tuning · Chunking · Embedding · Vector Database · Retrieval Process · Generation · Using SDKs Directly · Langchain · Llama Index · Haystack · RAGFlow
*Build: **the P6 RAG project** — a retrieval system over Kenyan tax/SME documentation with grounded citations. Chunking strategy and evaluation are where the quality lives.*

**06. AI Agents** — Agents Usecases · ReAct Prompting · Tools & Function Calling · Multi-agents · Manual Implementation · OpenAI AgentKit & Agent SDK · Claude Agent SDK · Vertex AI Agent Builder · Google ADK · MCP Host · MCP Client · MCP Server · Data Layer · Transport Layer · Building an MCP Server · Building an MCP Client · Connect to Local Server · Connect to Remote Server
*(→ roadmap 18, ai-agents, is the deep path. Build here: one MCP server exposing the reconciliation engine's capabilities — the portfolio artefact that proves agentic literacy.)*

**07. AI Safety and Ethics** — Prompt Injection Attacks · Security and Privacy Concerns · Bias and Fairness · Content Moderation APIs · Adding end-user IDs in prompts · Conducting adversarial testing · Robust prompt engineering · Know your Customers / Usecases · Constraining outputs and inputs
*Payments note: prompt injection against a system that can move money is an attack class of its own — constrain outputs, validate everything server-side.*

**08. Evaluation & Observability** — Tracing & logging · Cost/latency monitoring · Production monitoring · LangSmith · Langfuse · Helicone · Arize AI · Deterministic Evals · Model-Based Evals · Human Evals · Evaluation Metrics · DeepEval · RAGAS · Regression Testing
*Build: an eval suite for the RAG project (RAGAS metrics + a golden-question set) — "we measured retrieval quality" is the sentence that separates AI engineers from prompt tinkerers.*

**09. Other AI Applications** — Multimodal AI Usecases · Image Understanding · Image Generation · Video Understanding · Audio Processing · Text-to-Speech · Speech-to-Text · OpenAI Vision API · DALL-E API · NanoBanana API · Whisper API · Hugging Face Models · LangChain for Multimodal Apps · LlamaIndex for Multimodal Apps · Claude Code · Gemini · Codex · Cursor · Devin · Replit

---

## 18. AI Agents (Phase 4+, after ai-engineer groups 01–06)

Source: roadmap.sh/ai-agents — 35 groups, 146 topics. The agent specialisation is the 2026 market's fastest-growing demand (the plan's research: agent skills "very high" demand in Kenya's 2026 market; agentic patterns dominate new product work).

**01. Basic Backend Development** — HTTP & REST fundamentals · Servers, routing & middleware · Databases & persistence basics *(→ roadmap 5)*

**02. Git and Terminal Usage** — Git workflow & branching · Shell fundamentals & scripting · Package managers (npm, uv, pip) *(→ roadmap 1, 11)*

**03. REST API Knowledge** — REST design & best practices · API keys & token auth · Rate limits, pagination, idempotency *(→ roadmap 7)*

**04. Streamed vs Unstreamed Responses** — Token streaming & SSE · Async UI updates & cancellation · Backpressure & retry handling
*Build: a streaming chat endpoint (SSE) with cancellation — the UX baseline of every AI product.*

**05. LLM Fundamentals & Transformers** — Tokenization · Context Windows · Token Based Pricing · Temperature · Top-p · Frequency Penalty · Presence Penalty · Stopping Criteria · Max Length · Personal assistant · Code generation · Data analysis · Web Scraping / Crawling · NPC / Game AI · Web Search · Code Execution / REPL · Database Queries · API Requests · Email / Slack / SMS · File System Access

**06. Reasoning vs Standard Models** — Reasoning models (o1, R1) & test-time compute · When reasoning beats standard inference · Latency & cost tradeoffs
*Note: reasoning models cost 5–50× standard inference — the routing decision (which model for which task) is an engineering skill with direct cost consequences.*

**07. Embeddings and Vector Search** — Embedding models & similarity (cosine, dot) · Vector DBs (pgvector, Pinecone, Qdrant, Weaviate) · Hybrid search & rerankers

**08. Understand the Basics of RAG** — Chunking & splitting strategies · Retrieve-then-generate pipeline · Grounded answers & citations

**09. Open Weight Models** — Llama, Mistral, Qwen, DeepSeek families · Self-hosting & inference servers (vLLM, Ollama) · Licensing & capability caveats

**10. Closed Weight Models** — OpenAI, Anthropic, Gemini APIs · Model versioning & deprecations · Provider reliability & rate limits

**11. Pricing of Common Models** — Token pricing & context sizing · Cost modeling at scale · Cache hits, model tiering & fallbacks
*Build: a cost model for the product's AI features (per-user, per-month) — pricing AI features without cost modelling is how margins die.*

**12. Fine-tuning vs Prompt Engineering** — When fine-tuning beats prompting · RAG vs fine-tuning decisions · Evals to compare approaches
*Position: almost never fine-tune at solo scale — RAG + prompting covers 95% of cases; saying so credibly is itself a differentiator.*

**13. Prompt Engineering Basics** — Be specific in what you want · Provide additional context · Use relevant technical terms · Use Examples in your Prompt · Iterate and Test your Prompts · Specify Length, format etc *(→ roadmap 19)*

**14. Chain of Thought (CoT)** — Zero-shot CoT prompting · Step-by-step reasoning & structured output

**15. Tree-of-Thought** — Exploring multiple reasoning branches · Best-first search over reasoning states

**16. What is Agent Memory?** — RAG and Vector Databases · What counts as agent memory? · Memory vs context window · Recall, consolidation & eviction

**17. Short Term Memory** — Summarization / Compression · Session & conversation history · Working memory in the agent loop · Context compression techniques

**18. Episodic vs Semantic Memory** — Episodic: experiences & outcomes · Semantic: facts & knowledge · Memory indexing & retrieval

**19. Long Term Memory** — User Profile Storage · Forgetting / Aging Strategies · Persistent stores (DB, vector, files) · User profile & preference memory · Compaction & refresh policies

**20. The Agent Loop** — Perception / User Input · Reason and Plan · Acting / Tool Invocation · Observation & Reflection · What are AI Agents? · What are Tools?
*Build: the agent loop hand-rolled (group 29) before any framework — the understanding that survives framework churn.*

**21. Tool Definition** — Tool schemas (Pydantic / JSON Schema) · Descriptions that route models well · Validation, errors & retries
*Note: tool descriptions are prompts — the quality of the description determines whether the model picks the right tool.*

**22. Model Context Protocol (MCP)** — MCP Hosts · MCP Client · MCP Servers

**23. Building MCP Servers** — Local Desktop · Remote / Cloud
*Build: an MCP server for the reconciliation engine (roadmap 17, group 06's artefact) — the plan's own tooling becomes the demo.*

**24. Tool Use & Function Calling** — OpenAI Functions Calling · OpenAI Assistant API · Gemini Function Calling · Anthropic Tool Use

**25. RAG Agent** — Retrieval loop inside the agent · Multi-hop retrieval & reranking · Grounded output & citation checks

**26. ReAct & Common Architectures** — Multi-Agents · Self-critique Agents

**27. Planner Executor** — Plan-then-execute separation · Plan revision mid-execution · Subgoal decomposition

**28. Multi-Agent Frameworks & Orchestration** — LangChain · LangGraph · Haystack · LlamaIndex · CrewAI · AutoGen · Smol Depot · Agno
*Decision: LangGraph for stateful agent flows; hand-rolled for simple loops. Frameworks change; the loop (group 20) does not.*

**29. Manual (from scratch)** — Hand-rolling the agent loop in code · Custom tool dispatch & error handling · When to build instead of adopt a framework

**30. Evaluation & Observability** — Metrics to Track · Unit Testing for Individual Tools · Integration Testing for Flows · Human in the Loop Evaluation · LangSmith · DeepEval · Ragas · Structured logging & tracing · LangSmith · Helicone · LangFuse · openllmetry · Agent trajectory evals (ReActBench style) · Tracing every LLM & tool call · Cost & token accounting per run
*Build: per-run cost accounting on every agent — the operations discipline that makes agent products viable.*

**31. Prompt Injection / Jailbreaks** — Direct & indirect injection · Delimiter & data-flow defenses · Jailbreak resistance testing
*Payments note: indirect injection (malicious content in retrieved documents) is the attack vector against RAG systems — the defence is data-flow separation, not prompt heroics.*

**32. Tool sandboxing / Permissioning** — Least-privilege tool access · Sandboxed code execution & isolation · Approve/deny gates for risky tools

**33. Data Privacy + PII Redaction** — PII detection & redaction · Data retention & deletion policies · Regulatory compliance (GDPR, HIPAA)
*Note: PII redaction before any LLM call is both a compliance control (P44) and a client-trust signal.*

**34. Bias & Toxicity Guardrails** — Input & output moderation · Bias evaluation across demographics · Policy layers & content filters

**35. Safety + Red Team Testing** — Adversarial prompt suites · Automated red teaming harnesses · Hazard classification & severity

---

## 19. Prompt Engineering (Phase 4, alongside ai-engineer)

Source: roadmap.sh/prompt-engineering — 7 groups, 47 topics. The compact roadmap that runs alongside the AI track; its content is embedded in ai-engineer group 02 but stands alone as the craft of instructing models.

**01. Foundations & Key Terminology** — LLMs and how they work? · What is a Prompt? · What is Prompt Engineering? · LLM · Tokens · Context Window · Hallucination · Agents · Prompt Injection · Model Weights / Parameters · Fine-Tuning vs Prompt Engg. · AI vs AGI · RAG · OpenAI · Google · Anthropic · Meta · xAI

**02. Sampling Parameters** — Temperature · Top-K · Top-P · Seeded generation for reproducible outputs
*Note: temperature 0 for extraction/classification tasks, higher for creative generation — the setting is a design decision, not a default.*

**03. Output Control** — Max Tokens · Stop Sequences

**04. Repetition Penalties** — Frequency Penalty · Presence Penalty

**05. Core Prompting Techniques** — Step-back Prompting · Chain of Thought (CoT) Prompting · Self-Consistency Prompting · Tree of Thoughts (ToT) Prompting · ReAct Prompting · Prompt Tuning · System Prompting · Role Prompting · Contextual Prompting · Zero-Shot Prompting · One-Shot / Few-Shot Prompting · Chain-of-Verification · Self-Refine loops
*Build: a prompt library in the vault — every production prompt versioned with its eval results (the craft becomes an asset, not folklore).*

**06. Structured Outputs & Parsing** — JSON mode & schema enforcement · Tool calling with typed schemas · Parsing & validating structured output
*Payments note: structured outputs with schema validation are how LLM features touch financial data safely — the model proposes, the schema validates, the code decides.*

**07. Safety, Evaluation & Calibration** — Prompt Debiasing · Prompt Ensembling · LLM Self Evaluation · Calibrating LLMs · Prompt injection resistance testing

---

## 20. Cyber Security (selected groups — Phase 3+ ongoing, the specialisation's security depth)

Source: roadmap.sh/cyber-security — 6 groups, 295 topics. This roadmap is consumed *selectively*: the plan takes the security-engineering slice (defensive, web-focused), not the full offensive curriculum. Groups 01, 03, 04 (selected) and the web-attack core of group 05 are the plan's portion; the certification zoo (CompTIA/OSCP/CISSP) is out of scope unless a client segment demands it.

**01. Fundamental IT & Networking Skills (selected)** — HackTheBox · TryHackMe · VulnHub · picoCTF · pwn.college · Basics of Computer Networking · CompTIA Security+ (syllabus as reading, not the exam) · Basics of Subnetting · Public vs Private IP Addresses · loopback · CIDR · localhost · subnet mask · default gateway · VLAN · DMZ · ARP · VM · NAT · DHCP · DNS · IP · Router · Switch · VPN · SSH · RDP · FTP · SFTP · HTTP / HTTPS · SSL / TLS
*Build: TryHackMe's beginner path (20–30 rooms) as the hands-on lab — offensive literacy makes defensive code better.*

**03. Networking & Protocols** — Understand the OSI Model · Common Protocols and their Uses · Common Ports and their Uses · SSL and TLS Basics · Basics of NAS and SAN · Kerberos · RADIUS · LDAP · SSO · Certificates · Local Auth

**04. Core Security Knowledge & Threats (the defensive core)** — Core Concepts of Zero Trust · Understand Common Hacking Tools · Roles of Compliance and Auditors · Blue / Red / Purple Teams · Understand the Definition of Risk · False Negative / False Positive · Understand Concept of Defense in Depth · Understand Backups and Resiliency · Understand Concept of Runbooks · Cyber Kill Chain · Basics of Threat Intel, OSINT · MFA & 2FA · Understand CIA Triad · Basics of Vulnerability Management · Privilege Escalation · Web Based Attacks and OWASP10 · Learn how Malware works and Types · Authentication vs Authorization · Phishing · Salting · Hashing · Key Exchange · Private vs Public Keys · Social Engineering · Zero day · ATT&CK
*Note: OWASP Top 10 fluency is the web-security baseline every client security review probes; the phishing/social-engineering literacy feeds P39's BEC defence.*

**05. Cloud Security & Infrastructure (the web-attack core)** — SQL Injection · XSS · CSRF · MITM · DoS vs DDoS · Spoofing · Directory Traversal · DNS Poisoning · Patching · Endpoint Security · SIEM · Event Logs · Firewall & Nextgen Firewall · IDS · NIDS · Sandboxing · Jump Server · WPA vs WPA2 vs WPA3 vs WEP · VirusTotal · urlscan · any.run · Buffer Overflow · Preparation · Identification · Containment · Eradication · Recovery · Lessons Learned · Pass the Hash · APT · Zero Day · Compliance · SaaS · PaaS · IaaS · Private · Public · Hybrid · AWS · GCP · Azure
*Payments note: the incident-response lifecycle (Preparation → Identification → Containment → Eradication → Recovery → Lessons Learned) is the framework P72 implements — this roadmap supplies the vocabulary.*

**06. Programming & Scripting** — Python · Go · JavaScript · C++ · Bash · Power Shell *(already covered by the plan's language stack)*

---

## 21. DevSecOps (Phase 6, alongside kubernetes — security as pipeline)

Source: roadmap.sh/devsecops — 2 groups, 77 topics. The bridge between the security roadmap and the DevOps roadmap: security controls automated in the pipeline. The payments specialisation's credibility question ("is this integration secure?") is answered by this roadmap's practices.

**01. DevSecOps Fundamentals** — DevSecOps vs DevOps · Ruby · Python · Rust · Go · JavaScript / Node.js · Bash · PowerShell · Vim / Nano / Emacs · Firewalls · VLANs · ACLs · Network Segmentation · DNS · HTTP · TLS · CIA Triad · Authentication · Authorization · OWASP Top 10 · Encryption · Symmetric · Asymmetric · Networking Basics · SQL Injection Prevention · XSS Prevention · Input Validation Patterns · IAM · Least Privilege · Role Based Access · Burp Suite · Nmap basics · Wireshark basics · SIEM · Alert Types · Log Analysis · STRIDE · PASTA · Threat Modeling Workflows · Attack Surface Mapping · SOAR Concepts · Automated Patching · CSPM · IAM · Key Management Service · Docker · Kubernetes · Image Scanning · Nessus · Nmap · OpenVAS · Qualys
*Build: STRIDE threat model on the product (one page: what can go wrong at each trust boundary) — the artefact that turns "we take security seriously" into evidence.*

**02. Secure Architecture** — IR Lifecycle · Forensics · Containment · Root Cause Analysis · SHA 256 · bcrypt · Cryptographic Hashing · PKI Design and Failover · Certificate Lifecycle · Defense in Depth Concepts · Zero Trust Concepts · Secure API Design · Multi Region Security Planning · Large Scale Identity Strategy · IDS · IPS · DDoS Miligation Strategy · Secure Network Zoning · SOAR Automation · Supply Chain Security · Endpoint Detection · SBOMS · Response Strategy · Build Pipeline Hardening · Dependency Risk Management · Audit & Compliance Mapping · Risk Quantification · SOC 2 · ISO 27001 · NIST
*Enterprise note: SOC 2 / ISO 27001 literacy is the vocabulary of Phase 6+ enterprise security reviews — you will not certify at solo scale, but you must speak the frameworks and map your controls to them.*

*Build (the roadmap's single continuous deliverable): the hardened pipeline — dependency scanning (Dependabot/CodeQL from roadmap 1 group 28), container scanning (trivy from roadmap 12), IaC scanning (Checkov from roadmap 16), secret scanning, and the security test suite — running on every repo from Phase 6 onward.*

---

## 22. LeetCode (Phase 6, Weeks 79–91 — the interview gate)

Source: roadmap.sh/leetcode — 22 groups, 131 topics. The plan's Phase 6 interview preparation (file 06's remote-employment track) runs on this roadmap's pattern sequence. The study-method group (01) is the roadmap's most valuable content and aligns with the learning-science evidence in file 19.

**01. Getting Started with LeetCode** — Struggle before asking for help · Ask for hints, not solutions · Always debrief after solving · Pattern first, code second · Revisit problems cold after 3 days · Navigating the problem list & search · Run vs Submit semantics · Using hints, discussions & solutions ethically
*Note: "revisit problems cold after 3 days" is spaced retrieval — the same evidence base as file 19's learning procedures.*

**02. Understanding Coding Patterns** — Recognize the pattern before coding · Learn templates, then build intuition · Map patterns to problem classes

**03. Pick a Language** — Python · JavaScript · Java · Ruby · C · C++ · Go · Rust
*Decision: Python (already fluent from roadmap 2).*

**04. Foundations: Complexity & Strategy** — Time & space complexity (Big-O) · Brute force -> optimized refinement · Edge cases (empty input, overflow, negatives) · Space-time tradeoffs in the interview

**05. Arrays & Hashing** — Two Sum · Valid Anagram · Contains Duplicate · Group Anagrams · Top K Frequent Elements · More Exercises

**06. Two Pointers** — Valid Palindrome · 3Sum · Container With Most Water · Trapping Rain Water · Two Sum II · More Exercises

**07. Stacks** — Valid Parentheses · Min Stack · Daily Temperatures · Generate Parentheses · Largest Rectangle in Hist. · More Exercises

**08. Binary Search** — Binary Search · Search in Rotated Array · Minimum in Rotated Array · Koko Eating Bananas · Median of Two Arrays · More Exercises

**09. Sliding Window** — Best Time to Buy and Sell · Substring Without Repetition · Minimum Window Substring · Character Replacement · Sliding Window Maximum · More Exercises

**10. Linked List** — Reverse Linked List · Merge Two Sorted Lists · Linked List Cycle · Reorder List · Merge K Sorted Lists · More Exercises

**11. Trees** — Binary Tree Level Order · Maximum Depth of Binary Tree · Lowest Common Ancestor · Binary Tree Maximum Path Sum · Serialize and Deserialize · More Exercises

**12. Heap / Priority Queue** — Kth Largest Element in an Array · K Closest Points to Origin · Task Scheduler · Find Median from Data Stream · Merge K Sorted Lists · More Exercises

**13. Backtracking** — Subsets · Combination Sum · Permutations · Word Search · N-Queens · More Exercises

**14. Tries** — Implement Trie · Design Add and Search Words · Word Search II · Longest Common Prefix · Replace Words · More Exercises

**15. Graphs** — Number of Islands · Clone Graph · Pacific Atlantic Water Flow · Course Schedule · Word Ladder · More Exercises

**16. Advanced Graphs** — Network Delay Time · Min Cost to Connect All Points · Cheapest Flights Within K Stops · Swim in Rising Water · Reconstruct Itinerary · More Exercises

**17. 1-D Dynamic Programming** — Climbing Stairs · House Robber · Coin Change · Longest Increasing Subsequ. · Word Break · More Exercises

**18. 2-D Dynamic Programming** — Unique Paths · Longest Common Subsequence · Edit Distance · Burst Balloons · Regular Expression Matching · More Exercises

**19. Greedy** — Jump Game · Jump Game II · Gas Station · Partition Labels · Non-overlapping Intervals · More Exercises

**20. Intervals** — Merge Intervals · Insert Interval · Non-overlapping Intervals · Meeting Rooms · Min. Interval to Include Query · More Exercises

**21. Bit Manipulation** — Single Number · Number of 1 Bits · Counting Bits · Reverse Bits · Sum of Two Integers · More Exercises

**22. Math & Geometry** — Rotate Image · Spiral Matrix · Set Matrix Zeroes · Happy Number · Pow(x, n) · More Exercises

*Execution rule (P12's method applied): 60% practice questions, 30% targeted reading on misses, 10% review; every miss logged with why-the-wrong-answer-was-wrong; two full timed mocks in the final week.*

---

## 23. Data Structures & Algorithms (Phase 2 foundations + Phase 6 depth)

Source: roadmap.sh/datastructures-and-algorithms — 14 groups, 106 topics. The conceptual foundation under the LeetCode roadmap; groups 01–10 start in Phase 2 (alongside the Python DSA group), 11–14 complete in Phase 6.

**01. Pick a Language** — JavaScript · C# · Java · C++ · Go · Python · Ruby · Rust
*Decision: Python.*

**02. Programming Fundamentals** — Language Syntax · Control Structures · Pseudo Code · Functions · OOP Basics · Reading inputs & printing output · Using a debugger effectively

**03. Data Structures Overview** — Common Runtimes · Constant · Logarithmic · Linear · Polynomial · Exponential · Factorial

**04. Basic Data Structures** — Array · Linked Lists · Queues · Stacks · Hash Tables

**05. Algorithm Analysis & Complexity** — Time vs Space Complexity · How to Calculate Complexity? · Asymptotic Notation · Big-O Notation · Big-θ Notation · Big-Ω Notation

**06. Sorting Algorithms** — Bubble Sort · Merge Sort · Insertion Sort · Quick Sort · Selection Sort · Heap Sort · Stable vs unstable sorts · Non-comparison (counting/radix) sorts

**07. Search Algorithms** — Binary Search · Linear Search

**08. Graph Data Structures** — Directed Graph · Undirected Graph · Search Algorithms · Breadth First Search · Depth First Search · Shortest Path Algorithms · Dijkstra's Algorithm · Bellman-Ford Algoritm · A* Algorithm · Adjacency list vs adjacency matrix · Topological sorting

**09. Tree Data Structures** — Search Algorithms · Breadth First Search · Depth First Search · Tree Traversal · In-Order Traversal · Pre-Order Traversal · Post-Order Traversal

**10. Advanced Data Structures** — Binary Trees · Binary Search Trees · AVL Trees · B-Trees · Heap · Trie · Segment Trees · Fenwick Trees · Disjoint Set (Union-Find) · Suffix Trees and Arrays · Minimum Spanning Tree · Prim's Algorithm · Kruskal's Algorithm · LRU / LFU cache design · Bloom filters
*Note: B-Trees and hash indexes are literally how Postgres works (roadmap 6, group 09) — this group makes the database internals legible.*

**11. Complex Data Structures** — 2-3 Trees · B/B+ Trees · Skip List · ISAM

**12. Indexing** — Linear · Tree-Based · Hash indexes · Composite and covering indexes

**13. Problem-Solving Paradigms** — Brute Force · Backtracking · Greedy Algorithms · Randomised Algorithms · Divide and Conquer · Kth Element · Recursion · Dynamic Programming · Two Pointer Technique · Sliding Window Technique · Prefix sums & range queries · Monotonic stack & queue patterns

**14. Coding Patterns & Platforms** — Island traversal · Multi-threaded · Two Heaps · Merge Intervals · Cyclic Sort · Fast and Slow Pointers · Leetcode · Edabit · HackerRank & CodeSignal · Pramp-style mock interviews

---

## 24. Engineering Manager (Phases 9–12, from Year 4 — the management transition)

Source: roadmap.sh/engineering-manager — 26 groups, 142 topics. The plan's management transition (files 09–12: second hire, manager hire, org design, governance) draws from this roadmap. It is consumed group-by-group as each management phase arrives, not end-to-end.

**01. Foundations of Engineering Management** — Process · EM vs Tech Lead vs IC · People · Product · Transitioning from IC to EM · Manager of one to manager of many · Setting a leadership operating rhythm
*Plan mapping: file 09 section 12 (second person) — the IC-to-EM transition starts with one report.*

**02. Quality & Process** — System Monitoring & Performance · CI/CD Implementation · Development / Release Workflow · Testing Strategies · Technical Standards Setting · Security Best Practices · Incident Management · DORA & SPACE delivery metrics
*Plan mapping: file 09 section 12.1 — the standards you already run personally (P30, P65) become the team's standards.*

**03. Technical Strategy** — Technical Roadmapping · Architectural Decision-Making · Build vs Buy Evaluation · Technical Risk Assessment · Scaling Infrastructure · Legacy System Retirement
*Plan mapping: file 10 section 13 (enterprise architecture conversations).*

**04. Foundational Knowledge** — Software Engineering Background · System Design and Architecture · Technical Debt and Management · Code Review Best Practices · Technical Documentation

**05. Leadership Skills** — Delegation · Conflict Resolution · Feedback Delivery · Team Motivation · Trust / Influence Building · Emotional Intelligence · Servant leadership · Psychological safety
*Plan mapping: P63's delegation ladder is this group's first rung; feedback delivery is P62's check-in skill formalised.*

**06. Team Development** — Hiring and Recruitment · Team Structure and Design · Performance Evaluations · Career Development Planning · Mentoring and Coaching · Structured hiring & interview rubrics · Onboarding & ramp plans
*Plan mapping: P61–P62 (scorecard hiring, 30-60-90) are this group's implementation.*

**07. Communication** — One-on-One Meetings · Team Meetings · Status Reporting · Stakeholder Management · Cross-functional Collaboration
*Plan mapping: P62's weekly check-ins and P29's client updates are the 1:1 and status-report skills.*

**08. Execution & Delivery** — Agile methodologies · Project Tracking · Milestone Management · Scope Management · Timeline Estimation
*Plan mapping: P27–P28 (scoping, change control) scaled to a team.*

**09. Project Planning** — Resource Allocation · Sprint Planning · Release Management · Risk Management · Dependency management

**10. Strategic Thinking** — Product strategy alignment · Business Case Development · ROI analysis · Market awareness · Competitive Analysis
*Plan mapping: P58's product-or-services gate and the annual strategy document (file 08 section 17).*

**11. Measurement & Metrics** — KPI Definition · Velocity Tracking · Quality Metrics · Team Health Metrics · Project Postmortems · OKRs & goal setting
*Plan mapping: P32's post-mortems and P65's close, extended to team metrics.*

**12. Financial Management** — Budget Planning · Resource forecasting · Cost Optimization · Vendor Management · Headcount & capacity budget planning
*Plan mapping: file 11 section 11's financial model and P43's payroll economics.*

**13. Organizational Awareness** — Company Culture · Change management · Organization structure · Politics navigation · Cross-department collaboration

**14. Team Culture** — Defining and Enforcing Values · Inclusive environment creation · Team Traditions and Rituals · Recognition programs · Social connections · Bias Recognition / Mitigation

**15. Engineering Culture** — Innovation fostering · Learning culture development · Knowledge sharing practices · Technical excellence mindset · Blameless Post-mortems
*Plan mapping: the blameless post-mortem (P32) is the culture artefact that scales.*

**16. Incident Response** — Emergency protocols · War Room Management · Stakeholder Communication · Service Recovery · Post-incident analysis
*Plan mapping: P72's incident response, extended to team-run incidents.*

**17. Risk Mitigation** — Contingency planning · Disaster recovery · Business continuity · Security incident handling · Production issues management
*Plan mapping: P67's register and P04's DR, formalised for a team.*

**18. Team Support** — Burnout prevention · Critical situation leadership · Emergency staffing · Stress management · Work-life balance during crises
*Plan mapping: P69's health procedures extended to the people you employ — the manager's version of the operator's discipline.*

**19. Partner Management** — Vendor relationships · Technology partnerships · Integration management · API strategy · External collaboration

**20. Customer Relations** — Customer feedback integration · Technical customer support · Customer success alignment · Feature prioritization · Technical partnerships

**21. Documentation** — Architecture documentation · Process documentation · Decision records · Best Practices · Lessons Learned
*Plan mapping: the vault's decision log (P06) and this file's SOP library are the documentation culture already in place.*

**22. Executive Communication** — Board presentations · Executive summaries · Strategic proposals · Budget requests · Vision alignment
*Plan mapping: file 11 section 12's governance pack.*

**23. Knowledge Transfer** — Mentoring Programs · Knowledge bases · Tech Talks · Brown Bags

**24. Technical Change** — Migration planning · Legacy system retirement · Technology adoption · Tool transitions · Process changes

**25. Organizational Change** — Change strategy · Impact assessment · Stakeholder management · Communication planning · Resistance management

**26. Team Change** — Reorganizations · Team mergers · Role transitions · Responsibility shifts · Culture evolution

---

## 25. Vibe Coding (Phase 1 onward — the AI-assisted working method)

Source: roadmap.sh/vibe-coding — 12 groups, 55 topics. This roadmap is P14's working agreement made concrete: the method for directing AI assistants productively from day one of the plan.

**01. What is Vibe Coding?** — Definition: directing an AI assistant to write code from natural-language prompts · Strengths & limitations of the approach · When vibe coding suits a project (and when it does not) · Treat AI output as a draft, not a finished product

**02. AI Assisted Coding Tools** — Claude Code · Gemini · Codex · Cursor · Devin · Copilot · Choosing & configuring your coding assistant
*Decision: Claude Code as the primary agent (→ roadmap 26); the others at literacy level.*

**03. Frontend-Focused AI Builders** — v0 · Lovable · Pairing generators with code control points
*Use case: throwaway UI prototypes and client mock-ups — never production code without review.*

**04. The Vibe Coder Mindset** — Iterate fast and keep momentum · Maintain curiosity: understand what the code does · Budget for review, not just generation · Stay disciplined: log what AI changed and why

**05. Plan Before You Code** — Plan what you need to develop (MVP, Different Phases) · Work step by step rather than trying to build everything at once · Illustrate AI with examples (mockups, code samples, images) · Implement Spec-Driven Development (SDD)
*Plan mapping: P09's brief-first rule and P53's in/out table are the SDD practice.*

**06. Tech Stack & Coding Practices** — Pick a popular tech stack rather than new/niche ones · If you have style/coding preferences, document them for AI · Ask AI to keep the code modular and aim for smaller modules/files · Regularly ask the AI to review and refactor the codebase · Use skills created by others

**07. Security Best Practices** — Explicitly ask AI to perform a security audit of the application · Never hardcode or credentials; use env variables instead · Run secret scanning & never ship credentials · Audit dependencies (supply-chain hygiene) · Apply least-privilege permissions

**08. Prompting Best Practices** — Ask for one task at a time rather than five different items. · Be specific about what you want, rather than high-level, vague instructions · Based on your previous coding sessions, tell AI what NOT to do · Give AI mockups, reference files and material that can help it · Use "act as" framing when helpful (e.g. act as a UX researcher) · Regularly update your context document (e.g. CLAUDE.md) · Explicitly tell AI to "think" or "brainstorm" before complex problems

**09. Context Management** — Leverage long context window when available and necessary · If AI fails after 3 prompts, stop, and start a fresh chat · For unrelated tasks, proactively clean and start new sessions · Ask AI to use subagents, if possible

**10. AI-Assisted Debugging** — Prompt error messages and let AI do the rest · If errors persist, ask Al to create a list of possible causes · Tell AI to add logs to find the bug faster · Install and ask AI to use MCP (e.g. Playwright for browser), when possible

**11. Version Control & Git Workflow** — Use `git commit` regularly (e.g. after every successful AI task) · Start each new feature with a clean Git slate · If you need to revert, use Git rather than AI native revert functionality · Ask AI to handle your Git and GitHub CLI tasks

**12. Testing with AI** — Ask AI to write tests (E2E tests can help build a stable product) · Consider Test-driven development (TDD) · When you find a bug, ask AI to write a breaking test and then fix · Once tests are in place, refactor regularly
*Plan mapping: the breaking-test-first debugging rule is P30's QA discipline, AI-accelerated.*

---

## 26. Claude Code (Phase 1 onward — the primary tool mastered)

Source: roadmap.sh/claude-code — 3 groups, 94 topics. The plan's primary AI agent, mastered rather than merely used. This roadmap is the tool-level complement to vibe-coding's method-level.

**01. Introduction** — What is Vibe Coding? · What is a Coding Agent? · What is Agentic Loop? · Setting up Claude · Claude CLI · Desktop App · Editor Extensions · Mobile (Channels) · Community Tools · Subscription · API usage · Common Usecases · CLAUDE.md · Skills · Context · Modes · Models · Tools · MCP · Plugins · Hooks · Subagents · Opus · Sonnet · Haiku

**02. Understand the Basics** — Ctrl+C · Ctrl+R · Esc · Esc + Esc · Shift+Tab · Slash Commands (/) · ! · \ · @ · claude · claude -r · claude "query" · claude -p · claude -c · claude --add-dir · /help · /usage · /clear · /cost · /exit · /export · /status · /rewind · /plan · /doctor · /context · /compact · /init · /memory · /config · /permissions · /model · /agents · /hooks · /mcp · SessionStart · SessionEnd · PreToolUse · PostToolUse · UserPromptSubmit · Stop · Permission Modes · Plan Mode · Manage Sessions · Resume · Rewind · How to Structure · Locations · Creating Skills · Skill Best Practices · Creating Subagents · Hook Events & Matchers · Hook Types · Hook Inputs & Outputs · Loops · Understand Claude Pricing · Use /compact and /clear · Be mindful of extensions · Use subagents and hooks · Thinking modes & Effort · Prompt Caching
*Build: a personal CLAUDE.md per project (the plan's conventions, the P14 rules, the commit style) — the context document is the highest-ROI configuration in the whole roadmap set.*

**03. Advanced Claude Code** — Customize Status Line · Connecting Tools with MCP · Skills for MCP · Channels · Tunnels · Scheduling Jobs · Model Configuration · Opusplan · Output Styles · Plugins · Code Intelligence · Headless mode · Git Worktrees · Agent Team · Claude Code Security
*Plan mapping: headless mode + Git Worktrees is how parallel work streams run (the plan's own tooling uses this pattern); hooks automate the P14 review gate.*

---

## 27. The phase-by-phase condensed topic lists

These are the lists embedded in files 01–12's "Skills to learn" sections — the plan-facing summary of what each phase draws from the roadmaps above.

**Phase 1 (Months 0–3):** git-github groups 01–19, 26 (complete); python groups 01–09, 11, 13 (complete); nodejs group 01 (orientation); leetcode group 01's method; vibe-coding groups 01, 05, 08 (the working method from day one); claude-code group 02's CLAUDE.md and session basics.

**Phase 2 (Months 3–6):** backend groups 01–09, 12–13 (core path); nodejs groups 02–13, 16–18 (complete); typescript groups 01–09; postgresql-dba groups 01–09; datastructures-and-algorithms groups 01–10; backend group 07's auth block is the Daraja OAuth foundation.

**Phase 3 (Months 6–9):** full-stack (all 19 checkpoints — the capstone); api-design groups 01–14 (complete); postgresql-dba groups 10–14, 18, 22; typescript groups 10–14 (finish); linux groups 01–08, 15; backend groups 14–17 (data breadth).

**Phase 4 (Months 9–12):** system-design groups 01–17, 22, 27 (complete); software-design-architecture groups 01–12 (complete); docker groups 01–12; linux groups 09–14, 16; aws groups 01–04 (start); ai-engineer groups 01–02 (orientation); cyber-security group 04's defensive core.

**Phase 5 (Years 2–3):** aws groups 01–16 (complete — the SAA certification base); docker groups 13–14; devops groups 01–15; ai-engineer groups 03–05 (the RAG project); postgresql-dba groups 15–16 (HA literacy).

**Phase 6 (Years 3–4):** devops groups 16–22 (GitOps = the P7 project); kubernetes groups 01–13; terraform groups 01–22; leetcode groups 02–22 (the interview sprint); datastructures-and-algorithms groups 11–14 (finish); devsecops groups 01–02; ai-engineer groups 06–08; ai-agents groups 20–30.

**Payments specialisation (continuous):** backend group 07 (auth), 13 (transactions/ACID); api-design group 01 (idempotency), 12 (webhooks), 14 (PCI DSS/GDPR); postgresql-dba groups 08, 11, 18 (constraints, RLS, PITR); system-design groups 15, 20, 25 (idempotency, event sourcing, compensating transactions); software-design-architecture groups 06, 10, 12 (DDD, Saga, outbox); cyber-security group 04–05 (defensive core); git-github group 23 (webhooks).

**AI specialisation (Phase 4+):** ai-engineer (complete, in order); ai-agents groups 05–20, 28–35; prompt-engineering (complete); claude-code (complete); vibe-coding (complete).

**Phases 9–12 (management):** engineering-manager groups 01–12 (Years 2–3), 13–26 (as each arrives); system-design group 19–25 (architecture strategy refresh).

**The standing rule:** the phase files' skill lists point here; this file points to the roadmap sources on disk (`~/.config/opencode/skills/career-roadmap/references/roadmaps/<name>/<name>_structure.txt`) and to roadmap.sh for the interactive versions. When roadmap.sh updates a structure (the source files carry update dates), re-diff against this file at the annual review and update the affected groups.
