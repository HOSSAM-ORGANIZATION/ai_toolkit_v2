# Templates: BRD & Business Knowledge Base (`templates/brd/`)

## Purpose

Reusable skeletons for application-specific Business Requirements Document (BRD / PRD) knowledge bases. Copy these into the app repository under `ai_specs/brd/` and populate them with project-specific business truth.

## Directory Structure

```text
ai_specs/brd/
  README.md
  INDEX.md                   # From brd-index.md
  source/
    sources-catalog.md
  analysis/
    glossary.md              # From glossary.md
    roles-matrix.md          # From roles-matrix.md
    financial-and-billing.md # Optional financial model
    compliance-and-store.md  # Optional store compliance
  features/
    <feature_slug>.md        # From feature-business-spec.md
  app_surfaces/
    <surface_slug>.md        # From app-surface-spec.md
```

## Template Inventory

| Template | Purpose |
| :--- | :--- |
| [`brd-index.md`](brd-index.md) | Master index, routing table, and consolidated TBD register. |
| [`glossary.md`](glossary.md) | Source-term (Arabic) to canonical English slug taxonomy. |
| [`roles-matrix.md`](roles-matrix.md) | Role-based access control (RBAC), guest access, and authorization gates. |
| [`feature-business-spec.md`](feature-business-spec.md) | Per-feature contract with Given/When/Then acceptance criteria and status enums. |
| [`app-surface-spec.md`](app-surface-spec.md) | Per-surface user journeys, screen inventory, and design-gap notes. |

## Upstream & Downstream Integration

- **Workflow:** [`../../workflows/product-analysis/brd-analysis.md`](../../workflows/product-analysis/brd-analysis.md)
- **Feeds Design:** [`../../workflows/product-analysis/design-analysis.md`](../../workflows/product-analysis/design-analysis.md)
- **Feeds API:** [`../../workflows/api-analysis/backend-contract.md`](../../workflows/api-analysis/backend-contract.md)
- **Feeds Delivery:** [`../../workflows/feature-delivery/make-plan.md`](../../workflows/feature-delivery/make-plan.md)
- **Feeds QA:** [`../../workflows/qa-verification/autonomous-qa-loop.md`](../../workflows/qa-verification/autonomous-qa-loop.md)
