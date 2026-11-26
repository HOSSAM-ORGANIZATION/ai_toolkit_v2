## Agent card

**LOADMAP tags:** `data`, `network`, `api`
**Read rest of this file:** no — this card contains the full enforceable rule.

### Must
- Separate raw Data Models (DTOs) from pure Domain Entities. Map DTOs to entities using `.toEntity()` or explicit mappers.
- Catch all transport exceptions (e.g. `DioException`) in datasources or repositories and convert them into typed domain `Failure` objects (e.g. `ServerFailure`, `NetworkFailure`, `UnauthorizedFailure`).
- Return typed `Result<T>` or `Either<Failure, T>` from repositories. Never let uncaught I/O exceptions bubble up directly to presentation controllers.
- Consume the central network client declared in `project_profile.yaml` (e.g. `DioHelper` / `DioClient`) with standard interceptors.
- Use explicit factory constructors or code generation (`freezed` / `json_serializable`) for type-safe JSON serialization.
- Isolate local storage (Hive, SharedPreferences, SecureStorage) behind repository interfaces.

### Must not
- Leak DTO models, raw JSON `Map<String, dynamic>`, or HTTP status codes into presentation or UI widgets.
- Use raw `print()` or `debugPrint()` for network errors or payload logging; use the project's configured logger.
- Catch generic `catch (e)` and swallow the error silently without returning a meaningful `Failure`.
- Hardcode base URLs, auth tokens, or API secrets inline; consume them from environment config or `Endpoints`.
- Import `package:flutter/...` (UI/widgets) inside data sources, DTOs, or repository implementations.

### When to load the rest
- Only when designing complex offline-first cache invalidation strategies or custom Dio interceptors.

### Related (cards first)
- `+domain` for business entities; `+clean-code` for SRP; `workflows/api-analysis/backend-contract.md` for API specs.

### Card protocol
- This card is the authoritative contract. Do not read past line 60 during feature implementation.

# Data Layer Architecture, DTOs & Defensive Networking

## Purpose
Establishes robust, fail-safe data layer conventions for network communication, local persistence, and data serialization. Guarantees that presentation layers receive pure domain entities and sealed failure types, preventing runtime crashes and contract leakage.

## Architecture & Data Flow

```text
Remote API / Local DB
      │
      ▼ (Raw JSON / Key-Value)
[Data Source]
      │
      ▼ (DTO Model e.g. UserDto)
[Repository Implementation]  <-- Converts DTO to Entity via .toEntity()
      │                      <-- Catches DioException & maps to Failure
      ▼ (Result<UserEntity, Failure>)
[Domain Use Case / Presentation State]
```

## Defensive Error Mapping Pattern

Always catch specific I/O exceptions and map to domain Failures:
```dart
try {
  final dto = await remoteDatasource.getUser(id);
  return Result.success(dto.toEntity());
} on DioException catch (e) {
  return Result.failure(ServerFailure.fromDio(e));
} catch (e, stack) {
  return Result.failure(UnknownFailure(e.toString()));
}
```
