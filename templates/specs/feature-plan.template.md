# Feature Plan: {{FEATURE_NAME}}

> **Tactical Execution Plan (< 8KB)** — Paired with full blueprint & decisions in [`spec.md`](spec.md).

- **Feature:** `{{FEATURE_SLUG}}`
- **Target Flavors:** {{TARGET_FLAVORS}}
- **Primary Layer:** {{PRIMARY_LAYER}}
- **Load:** `[{{LOAD_TAGS}}]`

## Decisions & Trade-offs Snapshot
> Full details, contracts, and rejected alternatives live in [`spec.md`](spec.md).

- **Unrequested Decisions Made (Review Before Coding):**
  - `D1:` {{UNREQUESTED_DECISION_1}}
  - `D2:` {{UNREQUESTED_DECISION_2}}
- **Key Architecture Decisions & Trade-offs:**
  - `AD-1:` {{ARCH_DECISION_1}} — *Trade-off:* {{TRADEOFF_1}}

## Screen States & Scenarios Checklist
- [ ] Loading (Skeleton / Shimmer)
- [ ] Loaded (Success)
- [ ] Empty (Actionable empty state)
- [ ] Error (Retry action)
- [ ] Refreshing / Pagination (if applicable)

---

## Phase 1: Domain & Contracts (Status: PENDING)
- **Load:** `[domain, clean-code]`
- **Touches:** `lib/features/{{FEATURE_SLUG}}/domain/...`
- **Contract:** {{PHASE_1_CONTRACT_AND_RATIONALE}}

- [ ] Define immutable domain entities & value objects
- [ ] Define repository interface & use case contracts

## Phase 2: Data Layer & Datasources (Status: PENDING)
- **Load:** `[data, network]`
- **Touches:** `lib/features/{{FEATURE_SLUG}}/data/...`
- **Contract:** {{PHASE_2_CONTRACT_AND_RATIONALE}}

- [ ] Implement DTO models & mappers
- [ ] Implement remote/local datasources & repository implementation

## Phase 3: Presentation State & Controllers (Status: PENDING)
- **Load:** `[state, presentation]`
- **Touches:** `lib/features/{{FEATURE_SLUG}}/presentation/controllers/...`
- **Contract:** {{PHASE_3_CONTRACT_AND_RATIONALE}}

- [ ] Define `sealed class` UI states
- [ ] Implement controller / Cubit / Notifier

## Phase 4: UI Screen & Widgets (Status: PENDING)
- **Load:** `[ui, design-system]`
- **Touches:** `lib/features/{{FEATURE_SLUG}}/presentation/pages/...`, `lib/features/{{FEATURE_SLUG}}/presentation/widgets/...`
- **Contract:** {{PHASE_4_CONTRACT_AND_RATIONALE}}

- [ ] Build screen & decomposed sub-widgets using design tokens only
- [ ] Wire all screen states (Loading, Loaded, Empty, Error, Overlays)

## Phase 5: Navigation, Localization & Verification (Status: PENDING)
- **Load:** `[ui, testing]`
- **Touches:** Router, ARB/JSON localization, tests
- **Contract:** {{PHASE_5_CONTRACT_AND_RATIONALE}}

- [ ] Register route & DI bindings
- [ ] Add localization keys & run `make analyze` / `make test`
