# App Surface Spec Template

> **Surface Slug:** `{{surface_slug}}`  
> **Target Audience / Actor:** `{{target_actor}}` (Customer | Provider | Courier | Admin)  
> **Platform Targets:** Mobile App (iOS / Android) | Web Dashboard  
> **Delivery Scope:** `MVP Scope` | `Future Scope`

---

## 1. Surface Purpose & Architecture

Describe the overarching mission of this app surface. What role does this application or portal play within the multi-app ecosystem?

---

## 2. Primary User Journeys

### Journey 1: `{{journey_name}}`
1. **Entry Point:** App Launch / Deep link / Push notification.
2. **Progression:** Step 1 → Step 2 → Step 3.
3. **Terminal Outcome:** Successful order placement / Account verified.
4. **Handoffs:** Dispatches event to Provider portal / Admin dashboard.

---

## 3. Business Screen Inventory & Navigation

List every required screen, bottom sheet, modal, or tab required by business logic:

| Screen / Modal Slug | Business Purpose | Entry Trigger | Exit / Next Target | Design Status (Figma) |
| :--- | :--- | :--- | :--- | :---: |
| `home_dashboard` | Catalog discovery & highlights | App launch / Auth | Product details, Cart | ✅ Available |
| `checkout_sheet` | Finalize payment and delivery | Cart tap | Payment gateway, Success | ✅ Available |
| `cancellation_dialog` | Collect reason for order cancellation | Cancel button tap | Order details (cancelled) | ⚠️ Missing (`TBD`) |

---

## 4. Design-to-BRD Gap Audit

Compare the business screen requirements above against the Figma design knowledge base:

| Screen Slug | BRD Requirement | Figma Status | Gap Classification & Action |
| :--- | :--- | :--- | :--- |
| `cancellation_dialog` | Mandatory prompt to capture reason | Missing in Figma | `TBD(design gap)` — Needs UI design |
| `dispute_submission` | Form to upload photos of damaged goods | Missing in Figma | `TBD(design gap)` — Defer to Phase 2 |

---

## 5. Shared Surface Rules & Policies

- **Offline Behavior:** Can the user browse cached items when disconnected?
- **Directionality & Locale:** RTL-first Arabic default with LTR fallback.
- **Session Timeout:** Automatic logout policy for inactive sessions.

---

## 6. Related Business Contracts

- Features bound to this surface: [`../features/{{feature_slug}}.md`](../features/{{feature_slug}}.md)
- Global Glossary: [`../analysis/glossary.md`](../analysis/glossary.md)
- Roles Matrix: [`../analysis/roles-matrix.md`](../analysis/roles-matrix.md)
