# Feature Spec: {{FEATURE_NAME}}

> **Full Feature Blueprint, Unrequested Decisions & Architectural Trade-offs**
> Companion to [`plan.md`](plan.md) (`< 8KB` execution checklist). Read this document to see the entire feature end-to-end before approving implementation.

- **Feature Slug:** `{{FEATURE_SLUG}}`
- **Target Flavors:** {{TARGET_FLAVORS}}
- **Primary Layer / State Management:** {{ARCHITECTURE_AND_STATE}}
- **Status:** Draft <!-- Draft | Approved | In Progress | Done -->

---

## 1. Feature Overview & Scope

### Goal & User Value
{{FEATURE_GOAL}}

### Entry Points & Navigation
- **Triggered From:** {{ENTRY_POINTS}}
- **Exit / Next Routes:** {{EXIT_ROUTES}}

### Scope Boundaries
- **In Scope:**
  - {{IN_SCOPE_ITEM}}
- **Out of Scope (Non-Goals):**
  - {{OUT_OF_SCOPE_ITEM}}

---

## 2. User Flows & Screen States Matrix

### Primary & Edge-Case Flows
1. **Happy Path:** {{HAPPY_PATH_FLOW}}
2. **Edge Cases & Failure Modes:**
   - Network drop / timeout: {{NETWORK_FAILURE_BEHAVIOR}}
   - Empty data: {{EMPTY_DATA_BEHAVIOR}}
   - Partial failure / validation error: {{VALIDATION_OR_PARTIAL_FAILURE}}
   - Session / auth expiry (if applicable): {{AUTH_EXPIRY_BEHAVIOR}}

### Screen States Coverage
| Screen / Flow | Loading | Loaded | Empty | Error (Retry) | Refreshing | Offline / Cached | Overlays (Dialog / Sheet / Toast) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| `{{MAIN_SCREEN_NAME}}` | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | {{OVERLAYS_SUMMARY}} |

---

## 3. Domain, Data & Presentation Contracts

### Domain Entities & Value Objects
- `{{EntityName}}`: {{FIELDS_AND_INVARIANTS}}

### Repository & Use Case Signatures
- `{{RepositoryInterface}}`:
  - `{{METHOD_SIGNATURE}}` -> returns `{{RETURN_TYPE}}`

### API / Local Data Contracts
- **Endpoint / Source:** `{{ENDPOINT_OR_SOURCE}}`
- **Request / Params:** {{REQUEST_SHAPE}}
- **Response / Mapping:** {{RESPONSE_SHAPE}}

### Presentation State Machine (`sealed class`)
- `{{FeatureState}}`:
  - `Initial` / `Loading`
  - `Loaded({{DATA}})`
  - `Empty`
  - `Error({{FAILURE}})`

---

## 4. Unrequested Decisions & Implicit Assumptions
> **Rule:** Every decision, default value, UX behavior, or technical choice made by the AI that was **NOT** explicitly requested by the developer/BRD/design MUST be listed here so nothing is hidden or silently assumed.

| # | Category | Decision / Assumption (Not Explicitly Requested) | Chosen Default | Why / Impact | Reversibility |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `UX` / `State` / `Data` / `Error` / `Perf` | {{WHAT_WAS_DECIDED}} | {{CHOSEN_DEFAULT}} | {{WHY_AND_IMPACT}} | Easy / Medium / Hard |

---

## 5. Architecture Decisions & Trade-offs

### AD-1: {{DECISION_TITLE}}
- **Context:** {{WHY_THIS_DECISION_WAS_NEEDED}}
- **Chosen Option:** {{CHOSEN_OPTION}}
- **Rationale:** {{TECHNICAL_REASON}}
- **Alternatives Considered & Rejected:**
  - *{{ALT_OPTION_1}}:* Rejected because {{REASON}}.
- **Trade-offs & Accepted Cost:**
  - **Pros:** {{PROS}}
  - **Cons / Tech Debt:** {{CONS_OR_DEBT}}

---

## 6. Blast Radius, Risks & Sign-Off

### Impacted Shared Code
- **Shared Repositories / Providers / Routes:** {{SHARED_FILES_TOUCHED}}
- **Breaking Changes:** None / {{DETAILS}}

### Open Questions / Needs Developer Confirmation
- [ ] {{QUESTION_OR_CONFIRMATION_NEEDED}}
