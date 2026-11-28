# BRD Knowledge Base Master Index Template

> **App Name:** `{{app_name}}`  
> **Source Spec Baseline:** `{{source_document_name_and_version}}`  
> **Primary Source Language:** Arabic | English | Mixed  
> **Canonical Spec Language:** English (with Arabic domain anchors)  
> **Default Locale & Direction:** `ar-SA` (RTL-first) | `en-US` (LTR-first)

---

## 1. Source Documents & Provenance

| Document | Path / Location | Version / Date | Language & Extraction Notes |
| :--- | :--- | :--- | :--- |
| `{{doc_name}}` | `source/{{file_name}}` | `v1.0 (YYYY-MM-DD)` | Digital text / OCR / Scanned. Clean extraction. |

---

## 2. Global Business Truth & Architecture Maps

### Core Cross-Cutting Analysis
- [Canonical Domain Glossary](analysis/glossary.md) — Source terms mapped to canonical English slugs.
- [Roles & Access Matrix](analysis/roles-matrix.md) — RBAC, actor hierarchy, and Guest Access boundaries.
- [Financial, Billing & Cancellation](analysis/financial-and-billing.md) — Fees, commissions, VAT, and refunds (if applicable).
- [Compliance & Store Guidelines](analysis/compliance-and-store.md) — Account deletion, permissions, and store review constraints.

---

## 3. Feature Contracts Registry

| Feature Slug | Business Domain | Access Gate | MVP Status | Business Spec |
| :--- | :--- | :--- | :---: | :--- |
| `{{feature_slug}}` | `{{domain}}` | `Guest Allowed / Auth Only` | `MVP` | [`features/{{feature_slug}}.md`](features/{{feature_slug}}.md) |

---

## 4. App Surfaces & Actor Journeys

| Surface Slug | Primary Actor | Main Journey Summary | Surface Spec |
| :--- | :--- | :--- | :--- |
| `{{surface_slug}}` | `Customer / Provider` | `Discovery → Checkout → Tracking` | [`app_surfaces/{{surface_slug}}.md`](app_surfaces/{{surface_slug}}.md) |

---

## 5. Agent Task Routing Table

Future AI agents must load only the targeted files matching their assignment:

| Task / Feature Area | Files to Ingest (Lean Loading) |
| :--- | :--- |
| Working on Authentication / Onboarding | `analysis/glossary.md`, `analysis/roles-matrix.md`, `features/authentication.md` |
| Working on Feature `{{feature}}` | `analysis/glossary.md`, `features/{{feature}}.md`, related `app_surfaces/{{surface}}.md` |
| Preparing Maestro QA Flows | `features/{{feature}}.md` (Acceptance Criteria section) |
| Investigating Financials / Payments | `analysis/financial-and-billing.md`, `features/checkout.md` |

---

## 6. Consolidated Ambiguity & TBD Register

All open questions, missing rules, and gaps identified across the business documents:

| ID | Category | Target Component | Description / Question | Owner / Action |
| :---: | :--- | :--- | :--- | :--- |
| TBD-01 | `TBD(product)` | `{{feature}}` | Missing cancellation fee policy. | Product Owner |
| TBD-02 | `TBD(design gap)` | `{{screen}}` | Screen requested by BRD but missing from Figma. | UI/UX Designer |
| TBD-03 | `TBD(backend gap)`| `{{endpoint}}` | Missing endpoint to support status transition. | Backend Team |
| TBD-04 | `TBD(compliance)` | Account Deletion | Required SLA for deleting PII data. | Legal / Ops |
