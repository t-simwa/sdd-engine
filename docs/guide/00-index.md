# SDD Engine Handbook

Every feature, mode and playbook, explained in plain language.

```mermaid
flowchart LR
  A[Idea] --> B[Constitution] --> C[Specify] --> D[Clarify] --> E[Plan]
  E --> F[Checklist] --> G[Tasks] --> H[Analyze] --> I[Implement] --> J[Converge]
  J -->|gaps| G
  J -->|clean| K[Release]
```

ASCII:

```
Idea -> Constitution -> Specify -> Clarify -> Plan -> Checklist -> Tasks
     -> Analyze -> Implement -> Converge -> (gaps? Tasks) / Release
```

## Contents

0. [Contents](00-index.md)
1. [Getting started](01-getting-started.md)
2. [Concepts and glossary](02-concepts.md)
3. [The /sdd-engine launcher](03-launcher.md)
4. [Engine CLI reference](04-cli-reference.md)
5. [Process modes: SDD, bug and idea assessment](05-process-modes.md)
6. [Project and customization modes](06-project-and-customization.md)
7. [Plan execution](07-plan-execution.md)
8. [Playbooks overview and composition](08-playbooks-overview.md)
9. [Software playbooks](09-software-playbooks.md)
10. [Business playbooks](10-business-playbooks.md)
11. [Plan playbooks](11-plan-playbooks.md)
12. [Research playbook](12-research-playbooks.md)
13. [Writing playbooks](13-writing-playbooks.md)
14. [Data playbooks](14-data-playbooks.md)
15. [Security playbooks](15-security-playbooks.md)
16. [Career and automation playbooks](16-career-automation-playbooks.md)
17. [Worked examples](17-worked-examples.md)
18. [Security and trust model](18-security-model.md)
19. [Troubleshooting and FAQ](19-troubleshooting-faq.md)
20. [Migration and upgrade](20-migration-upgrade.md)
21. [Engine internals](21-engine-internals.md)
22. [Appendices: indexes and cheat sheet](22-appendices.md)

Mermaid diagrams render on GitHub and the docs site; every diagram has an ASCII
equivalent that also renders in the PDF.
