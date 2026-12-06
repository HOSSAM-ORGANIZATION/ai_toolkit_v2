# Feature Delivery: Make Plan Workflow

> Translates a feature spec or design into a verified specification and phased, checkable plan obeying context budget limits (< 8KB).

---

## 1. Preflight & Identity Checks
1. Ensure `project_profile.yaml` is validated. If missing, HALT and run `make toolkit-init`.
2. Inspect project architecture, state management, and design tokens declared in `project_profile.yaml`.
3. Ensure Git working directory is clean (`git status`).

---

## 2. Pre-Planning Discovery Interview (ACT Protocol)
**MANDATORY GATE:** Never jump straight into writing code or plans. The AI agent must act as an active architectural interviewer before drafting the plan.

Ask the developer **3 to 5 targeted, clarifying questions** covering:
1. **Edge Cases & Failure Modes:** How does the screen behave under network drop, empty data, or partial failure? (Reference [`screen-states-protocol.md`](screen-states-protocol.md)).
2. **State Management & UI States:** Which sealed state representations are needed? Is background refresh / pull-to-refresh supported?
3. **User Feedback & Errors:** How are errors displayed (Inline error card, SnackBar, or Full-screen state with retry)?
4. **Data Contracts & Scoping:** What are the exact inputs, outputs, and parameters? Are Dart 3 Records or distinct Models expected?
5. **Impact Analysis:** Does this feature touch existing shared repositories, routes, or global state?

*Wait for developer answers or confirmation before generating files.*

---

## 3. Dual-Document Architecture: Spec vs. Plan

To give the developer **100% end-to-end visibility** of the feature while keeping `plan.md` within strict token budgets:

### A. Full Feature Blueprint & Decisions (`ai_specs/features/<feature>/spec.md`)
- **Template:** [`templates/specs/feature-spec.template.md`](../../templates/specs/feature-spec.template.md)
- **Role:** Comprehensive, immutable single source of truth for the entire feature and every decision behind it.
- **Contents:**
  1. **Feature Overview & Scope:** Goal, entry/exit routes, explicit in-scope and out-of-scope boundaries.
  2. **User Flows & Screen States Matrix:** Happy path, edge cases, failure modes, and full screen state matrix.
  3. **Domain, Data & Presentation Contracts:** Entities, repository/use-case signatures, API/local DTOs, and `sealed class` state machine.
  4. **Unrequested Decisions & Implicit Assumptions:** Every decision, default, UX behavior, or technical choice the AI made that was **NOT** explicitly requested by the developer/BRD/design (with chosen default, rationale/impact, and reversibility).
  5. **Architecture Decisions & Trade-offs:** Chosen option, rationale, rejected alternatives, and accepted trade-offs (pros, cons, tech debt).
  6. **Blast Radius, Risks & Sign-Off:** Shared code touched, breaking-change check, and open items needing confirmation.
- **Rule:** This file is **NEVER** split or pruned; it remains readable across all phases and is delivered **together** with `plan.md`.

### B. Tactical Execution Plan (`ai_specs/features/<feature>/plan.md`)
- **Template:** [`templates/specs/feature-plan.template.md`](../../templates/specs/feature-plan.template.md)
- **Role:** Dynamic, checkable task checklist (< 8KB).
- **Contents:** Header & Context Pack, **Decisions & Trade-offs Snapshot** (concise summary of unrequested decisions + key architectural trade-offs, linked to `spec.md`), Screen States checklist, and Phased execution tasks.
- **Rule:** Completed phases are rotated to `history.md` via `bin/plan-splitter`, while the Header (including the **Decisions & Trade-offs Snapshot**) and **Completed Phases & Contracts Registry** remain preserved in `plan.md`.

---

## 4. Plan Structure Requirements
Write `ai_specs/features/<feature>/plan.md` using `templates/specs/feature-plan.template.md` with this strict structure:

1. **Header & Context Pack:**
   - Feature Name, Target Flavors, Primary Architecture Layer, link to `spec.md`.
   - Tag loadouts: `Load: [ui, state, data, ...]`.
2. **Decisions & Trade-offs Snapshot (Above `## Phase 1`):**
   - **Unrequested Decisions Made:** Concise bullet list (`D1`, `D2`, ...) of every implicit choice/default not asked for by the user, so the developer sees them immediately in `plan.md` without hunting.
   - **Key Architecture Decisions & Trade-offs:** Concise summary (`AD-1`, ...) + accepted trade-off, linking to `spec.md` for full alternatives and rationale.
3. **Screen States & Scenarios Checklist:**
   - Ingest from `workflows/feature-delivery/screen-states-protocol.md`.
   - List explicit states: Loading, Error, Loaded, Empty, Refreshing, Offline-first, Retry actions.
4. **Phased Execution Tasks:**
   - Break feature into 2 to 5 discrete phases:
     - *Phase 1: Domain & Contracts (Entities, Use Cases, Repositories)*
     - *Phase 2: Data Layer & Remote/Local Datasources*
     - *Phase 3: Presentation State & Controllers (Sealed classes, BLoC/Riverpod)*
     - *Phase 4: UI Screen & Widgets (Consuming Design System tokens only)*
     - *Phase 5: Navigation, Localization & Verification*
   - Each phase must have:
     - Checkable `- [ ]` tasks.
     - Explicit `Touches:` list of files to create/edit.
     - Explicit `Contract:` or `Rationale:` documenting key architectural decisions.

---

## 5. Spec & Plan Refinement (Devil's Advocate & Full-Visibility Gate)
Before presenting the plan for developer approval, run a critical refinement pass:
- **Zero Silent Assumptions:** Audit every detail of the feature. Did you choose a page size, debounce, cache TTL, retry behavior, error UI, empty state behavior, sort order, or naming convention that nobody asked for? If yes, document it in `spec.md` (Section 4) AND in `plan.md` (Decisions & Trade-offs Snapshot).
- **Full Feature Visibility:** Verify the developer can see every point of the feature end-to-end (flows, edge cases, contracts, UI states, shared code impact) in `spec.md` + `plan.md` before any code is written.
- **Architecture & Trade-offs Clarity:** Explicitly document rejected alternatives and accepted trade-offs (pros/cons/tech debt) in `spec.md` and summarize them in `plan.md`.
- **Breaking Changes & Design System:** Verify no unintended breaking changes to shared interfaces/tests, and all visual elements map to `AppColors` and `Dimensions`.
- **Co-Delivery:** Always output/present **both** `spec.md` and `plan.md` together for review before starting Phase 1.

---

## 6. Context Budget Guard
- Keep `plan.md` strictly under 8,192 bytes (8 KB).
- When phases complete in `workflows/feature-delivery/implement-phase.md`, run:
  ```bash
  python3 ai_toolkit/bin/plan-splitter ai_specs/features/<feature>/plan.md
  ```
- The splitter automatically archives completed task checklists to `history.md` while maintaining the **Contracts & Artifacts Registry** in `plan.md` so the agent always retains cross-phase context.
