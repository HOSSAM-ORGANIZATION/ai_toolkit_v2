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

To eliminate "agent blindness" while maintaining token budgeting:

### A. Immutable Architecture Spec (`ai_specs/features/<feature>/spec.md`)
- **Role:** Immutable single source of truth for high-level architecture (< 2KB).
- **Contents:** Domain entities, repository interface signatures, state transition diagram, and key architectural trade-offs.
- **Rule:** This file is **NEVER** split or pruned; it remains readable across all phases.

### B. Tactical Execution Plan (`ai_specs/features/<feature>/plan.md`)
- **Role:** Dynamic, checkable task checklist (< 8KB).
- **Contents:** Phased execution tasks, files touched, and verification gates.
- **Rule:** Completed phases are rotated to `history.md` via `bin/plan-splitter`, leaving an active **Contracts & Artifacts Registry** in the header.

---

## 4. Plan Structure Requirements
Write `ai_specs/features/<feature>/plan.md` using this strict structure:

1. **Header & Context Pack:**
   - Feature Name, Target Flavors, Primary Architecture Layer.
   - Tag loadouts: `Load: [ui, state, data, ...]`.
2. **Screen States & Scenarios Checklist:**
   - Ingest from `workflows/feature-delivery/screen-states-protocol.md`.
   - List explicit states: Loading, Error, Loaded, Empty, Refreshing, Offline-first, Retry actions.
3. **Phased Execution Tasks:**
   - Break feature into 2 to 5 discrete phases:
     - *Phase 1: Domain & Contracts (Entities, Use Cases, Repositories)*
     - *Phase 2: Data Layer & Remote/Local Datasources*
     - *Phase 3: Presentation State & Controllers (Sealed classes, BLoC/Riverpod)*
     - *Phase 4: UI Screen & Widgets (Consuming Design System tokens only)*
     - *Phase 5: Navigation, Localization & Verification*
   - Each phase must have:
     - Checkable `- [ ]` tasks.
     - Explicit `Touches:` list of files to create/edit.
     - Explicit `Rationale:` or `Contract:` documenting key architectural decisions.

---

## 5. Spec & Plan Refinement (Devil's Advocate Gate)
Before approving the plan for execution, run a critical refinement pass:
- **Breaking Changes:** Will any interface change break existing code or mock tests?
- **State Exhaustiveness:** Are all possible states represented in Dart 3 sealed classes?
- **Design System Compliance:** Are all visual elements mapped to `AppColors` and `Dimensions` without hex literals?
- **Document Decisions:** Explicitly list 1-2 architectural trade-offs chosen for this feature.

---

## 6. Context Budget Guard
- Keep `plan.md` strictly under 8,192 bytes (8 KB).
- When phases complete in `workflows/feature-delivery/implement-phase.md`, run:
  ```bash
  python3 ai_toolkit/bin/plan-splitter ai_specs/features/<feature>/plan.md
  ```
- The splitter automatically archives completed task checklists to `history.md` while maintaining the **Contracts & Artifacts Registry** in `plan.md` so the agent always retains cross-phase context.
