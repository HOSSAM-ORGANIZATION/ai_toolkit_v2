# Unified BRD / PRD Analysis & Business Knowledge Base Workflow

> **Aliases:** `brd-analysis`, `prd-analysis`, `product-analysis`, `requirements-analysis`  
> **Master Workflow:** Transforms raw business requirement documents, proposals, product briefs, or PRDs into an AI-native business truth knowledge base under `ai_specs/brd/`.  
> **Synergy:** Acts as **Stage 0 (Business Truth)** that directly feeds [`design-analysis.md`](design-analysis.md) (Design Truth), [`../api-analysis/backend-contract.md`](../api-analysis/backend-contract.md) (API Truth), [`../feature-delivery/make-plan.md`](../feature-delivery/make-plan.md) (Execution Plans), and [`../qa-verification/autonomous-qa-loop.md`](../qa-verification/autonomous-qa-loop.md) (Autonomous E2E QA).

---

## 1. Purpose & Architecture

The BRD / PRD Analysis workflow establishes the **Single Source of Business Truth** for the application before code or design execution begins:
- Converts noisy, multi-lingual (Arabic/English), or scattered source documents into durable, version-controlled Markdown contracts under `ai_specs/brd/`.
- Prevents AI hallucination, unapproved feature creep, and premature technical decisions.
- Builds a unified **Canonical Domain Glossary** to prevent naming fragmentation across features, endpoints, and UI layers.
- Formulates a strict **Role & Access Matrix (RBAC & Guest Access)** to enforce authentication guards (`guest_guard.dart`).
- Extracts verifiable **Acceptance Criteria (Given / When / Then)** to directly power automated Maestro flows.
- Audits gaps against Figma designs (**Design-to-BRD Gap Audit**) and Backend contracts (**API Gap Audit**).

```mermaid
flowchart TD
    Raw["Raw Source (PDF, Doc, Notes, OCR)"] --> BRD["brd-analysis.md (Business Engine)"]
    
    subgraph BRDKB ["ai_specs/brd/ (Business Truth)"]
        BRD --> G["analysis/glossary.md (Domain Terms)"]
        BRD --> RBAC["analysis/roles-matrix.md (RBAC & Guest)"]
        BRD --> Fin["analysis/financial-and-billing.md (Billing & VAT)"]
        BRD --> Feat["features/*.md (Acceptance Criteria & Gates)"]
        BRD --> Surf["app_surfaces/*.md (Journeys & Screen Inventory)"]
        BRD --> Idx["INDEX.md (Routing & TBD Register)"]
    end

    BRDKB -->|Stage 1: Screen Matching| DA["design-analysis.md (Figma / Stitch)"]
    BRDKB -->|Stage 2: Schema & Endpoints| API["backend-contract.md (API Contracts)"]
    BRDKB -->|Stage 3: Business Gates| Plan["make-plan.md (Delivery Plan)"]
    BRDKB -->|Stage 4: Acceptance Criteria| QA["autonomous-qa-loop.md (Maestro QA)"]
```

---

## 2. When to Run

- **Project Kickoff:** An app repository has received client proposals, PRDs, RFP documents, or product briefs.
- **New Feature Addition:** A new business initiative or major epic is being introduced.
- **Specification Reconciliation:** Existing code or designs diverge from business expectations and require a canonical baseline.
- **Multi-Role Scoping:** The product involves distinct actor surfaces (Customer, Provider, Delivery, Admin) requiring clear boundaries.

---

## 3. Output Structure

Generates or updates the following standardized structure in the host app repository:

```text
ai_specs/brd/
  README.md                    # Overview of the business domain and source docs
  INDEX.md                     # Master navigation, task routing, and TBD register
  source/                      # Original files, exported text, or OCR dumps
    sources-catalog.md         # Source metadata, versions, and extraction notes
  analysis/
    glossary.md                # Canonical English slugs ↔ Arabic/Source terms
    roles-matrix.md            # RBAC, actor permissions & guest access gates
    financial-and-billing.md   # Fees, commission, VAT, refunds & payment gates (if applicable)
    compliance-and-store.md    # Account deletion, data privacy, and store justifications
  features/                    # Per-feature business contracts
    <feature_slug>.md          # Flow, business rules, validation, status enums & acceptance criteria
  app_surfaces/                # Per-actor journey and screen inventories
    <surface_slug>.md          # Actor journeys, screen inventory, and design-gap notes
```

---

## 4. Execution Workflow (10 Steps)

### Step 1: Ingest Sources & Detect Quality
1. Place source documents or exported texts into `ai_specs/brd/source/`.
2. Inspect source language (Arabic, English, mixed) and note quality (clean digital text, scanned OCR, conversational notes).
3. Record primary document language and limitations in `source/sources-catalog.md`.
4. *Rule:* Never assume Arabic source implies Arabic-only UI; separate business authoring language from app localization requirements.

### Step 2: Establish the Canonical Domain Glossary (`analysis/glossary.md`)
1. Extract recurring business terms, roles, entities, and actions before naming any feature.
2. Map Arabic/Source terms to a single, immutable **Canonical English Slug** (e.g. `مزود` / `مورد` → `provider`, `مندوب` → `courier`).
3. Record banned aliases to prevent agent naming drift across the codebase.
4. *Rule:* Every file path, class name, endpoint slug, and route must strictly adhere to this glossary.

### Step 3: Construct Roles & Access Matrix (`analysis/roles-matrix.md`)
1. Identify all system actors (Guest, Registered Customer, Service Provider, Courier, Support, Super Admin).
2. For every major capability, define the exact authorization gate:
   - `Public / Guest Allowed` (browse without login)
   - `Guest Restricted` (triggers `guest_guard.dart` bottom sheet / modal)
   - `Authenticated Only` (requires active token)
   - `Verified / KYC Only` (requires approved onboarding status)
   - `Role Restricted` (accessible only by specific role)

### Step 4: Define Localization, Formatting & Country Norms
1. Document default locale (`ar-SA`, `ar-EG`, `en-US`), text direction (`RTL-first`), and supported secondary locales.
2. Define currency symbol, decimal precision, and formatting conventions (e.g. `SAR`, `EGP`, 2 decimals vs whole numbers).
3. Define phone number specifications: country prefix (`+966`, `+20`), national digit length, and regex validation rules.

### Step 5: Extract Financial, Billing & Cancellation Rules (`analysis/financial-and-billing.md`)
*(Skip if application has no monetary transactions)*
1. Formalize billing equation: `Total = (Subtotal - Discounts) + Delivery Fee + VAT / Taxes`.
2. Define platform commission, escrow mechanisms, and settlement cycles.
3. Define strict cancellation and refund policies:
   - When can the customer cancel without penalty?
   - What happens after provider acceptance?
   - How are refunds processed (wallet credit vs payment gateway refund)?
4. Document supported payment methods (Mada, Apple Pay, Credit Card, COD, In-App Wallet).

### Step 6: Author Feature Business Contracts (`features/<feature_slug>.md`)
For each distinct business capability, instantiate `templates/brd/feature-business-spec.md`:
1. **Business Flow:** Happy path, branch conditions, and moderation checkpoints.
2. **Business Rules:** Explicit constraints, quotas, eligibility criteria, and ordering rules.
3. **Validation & Field Gates:** Required inputs, formatting regex, min/max lengths, and duplicate check rules.
4. **Status Transitions & Enums:** Canonical lifecycles (e.g. `Order: draft → pending → accepted → out_for_delivery → delivered | cancelled`). Formulate as exhaustive states ready for Dart 3 `sealed class`.
5. **Acceptance Criteria (Gherkin):** Write 2–5 `Given / When / Then` scenarios per feature. These directly feed automated QA.
6. **Scope Boundary:** Explicitly separate `MVP Scope` from `Future Scope`.

### Step 7: Map Actor Journeys & Screen Inventories (`app_surfaces/<surface_slug>.md`)
For each actor surface (e.g. `customer_portal`, `provider_app`, `admin_dashboard`):
1. Document primary user journeys from initiation to terminal goal.
2. Compile a business-level **Screen Inventory** (Screen name, Purpose, Entry trigger, Exit destination).
3. Create a **Journey-to-Screen Mapping**.

### Step 8: Perform Design-to-BRD Gap Audit
1. Cross-check the Screen Inventory against existing Figma / Stitch designs (`ai_specs/design/screens/`).
2. If a journey step requires a screen or dialog that does not exist in design:
   - Mark as `TBD(design gap): Screen <name> required by BRD flow but missing from Figma`.
3. If design shows screens with no business backing in the BRD:
   - Document as potential scope creep or raise `TBD(product)` for alignment.

### Step 9: Perform Backend Contract Gap Audit
1. Cross-check required validation fields and data entities against API endpoints (`ai_specs/api/`).
2. Mark missing endpoints or missing payload fields as `TBD(backend gap)` to feed [`../api-analysis/backend-contract.md`](../api-analysis/backend-contract.md).

### Step 10: Compile Master Index & TBD Register (`INDEX.md`)
1. Create task routing table pointing future agents to exact files based on feature task.
2. Consolidate all ambiguities into the structured **TBD Register**:
   - `TBD(product)`: Missing business rules, pricing decisions, or policies.
   - `TBD(backend)`: Data lifecycle, legacy payload, or persistence unknowns.
   - `TBD(design)`: Missing visual assets, edge-case dialogs, or unstyled states.
   - `TBD(compliance)`: Legal, tax, or store review questions.

---

## 5. Quality Rules & Guidelines

- **Zero Invention:** Never invent missing business behavior, API shapes, or error copy. If the document is silent, flag it as `TBD`.
- **RTL & Localization First:** Never assume English-first UI patterns when source context is Arabic. Retain Arabic nuances in glossary snippets.
- **Strict Scope Guard:** Words like "later", "phase 2", "optional", or "nice to have" must automatically be placed in `Future Scope`.
- **Conflict Transparency:** If two sections of the source document contradict each other, record both and escalate via `TBD(product conflict)` without arbitrarily picking a winner.
- **Lean Context Ready:** Ensure each feature contract is self-contained so agents can load `features/<feature>.md` without loading the entire repository context.
