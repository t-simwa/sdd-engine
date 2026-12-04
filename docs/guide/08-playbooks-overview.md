# 8. Playbooks overview

A playbook is a start-to-finish workflow. Every stage ends with a gate; every gate needs evidence.
27 playbooks cover 416 stages.

## 8.1 Shape

```mermaid
flowchart LR
  S[Setup] --> A[Stage] --> G{Gate} --> B[Stage] --> H{Gate} --> Z[Closeout]
```

ASCII:

```
Setup -> Stage -> Gate -> Stage -> Gate -> ... -> Closeout
```

## 8.2 Run one

```powershell
$sdd playbook list --domain software
$sdd playbook show product-zero-to-one
$sdd playbook start product-zero-to-one --path . --param product="..." --param stack="..."
$sdd playbook gate product-zero-to-one --item c1="<proof>" --item c2="<proof>"
$sdd playbook next product-zero-to-one
```

## 8.3 Composition

```mermaid
flowchart LR
  V[Venture Validation] --> P[Product Zero-to-One] --> L[Launch/GTM] --> M[Micro-SaaS]
  C[Consulting] --> T[Proposal/Tender] --> F[Production Feature] --> S[Security] --> I[Incident]
  R[Research Brief] --> W[Long-form Guide] --> L
  PL[Plan Execution] --> E[Career Evidence Pack] --> L
  O[Open-Source Tool] --> S
```

## 8.4 Compose your own

```powershell
$sdd playbook stages
$sdd playbook compose --name "My Flow" --stages setup,specify,build,closeout --path .
$sdd playbook start custom-my-flow --path .
```

## 8.5 Catalog

| Domain | Playbooks |
|---|---|
| software | Product Zero-to-One, Production Feature, Open-Source Tool, Mobile App, API/SDK Platform, Frontend & Accessibility, Legacy Migration, Automation/Internal Tool |
| business | Micro-SaaS, Consulting Engagement, Proposal/Tender, Launch/GTM, Venture Validation, E-commerce Store |
| plan | Long-Horizon Plan Execution, Personal Operations |
| research | Research Brief |
| writing | Long-form Guide/Course, Content Engine |
| data | Data/ML System, AI/LLM Product, Analytics/Data Product |
| security | Security Hardening, Incident/Bug Remediation, Compliance Readiness |
| career | Career Evidence Pack |
| automation | Engine Operations |
