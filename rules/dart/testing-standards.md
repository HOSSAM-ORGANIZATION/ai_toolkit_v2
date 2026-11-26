## Agent card

**LOADMAP tags:** `test`, `testing`
**Read rest of this file:** no — this card contains the full enforceable rule.

### Must
- Mirror the `lib/` directory structure under `test/` (e.g. `lib/features/auth/domain/login_use_case.dart` -> `test/features/auth/domain/login_use_case_test.dart`).
- Follow the Arrange-Act-Assert (AAA) pattern strictly within every `test()` or `testWidgets()` block.
- Use `mocktail` for mocking repository and datasource dependencies without code generation.
- Test all exhaustive branches of Dart 3 `sealed class` UI states (Loading, Success, Failure, Empty).
- Use `blocTest` for BLoC/Cubit state transition assertions; use `ProviderContainer` for Riverpod notifiers.
- Register fallback values for custom types (`registerFallbackValue(FakeModel())`) in `setUpAll()`.
- Ensure all tests are hermetic and deterministic: 100% mocked I/O, zero live network calls.

### Must not
- Make live HTTP calls, access live cloud endpoints, or write to real device storage in unit tests.
- Use `tester.pumpAndSettle()` blindly when infinite animations (e.g. continuous shimmer or spinner) are active; use bounded `tester.pump(Duration)`.
- Write "happy path only" tests; every critical unit must have at least one success test and one failure/exception test.
- Check in commented-out tests or `@Skip` tags without documenting an issue number.

### When to load the rest
- Only when authoring custom test harnesses, Golden UI tests, or custom widget pumpers.

### Related (cards first)
- `+state` for state transitions; `+data` for repository mocks; `workflows/qa-verification/autonomous-qa-loop.md` for Maestro flows.

### Card protocol
- This card is the authoritative contract. Do not read past line 60 during feature implementation.

# Testing Standards & Hermetic Quality Assurance

## Purpose
Establishes reliable, non-flaky automated testing conventions for Flutter and Dart. Ensures regression prevention and exhaustive validation of business logic, state transitions, and error handling.

## Standard Unit Test Pattern (Mocktail)

```dart
void main() {
  late MockUserRepository mockRepository;
  late GetUserProfileUseCase useCase;

  setUp(() {
    mockRepository = MockUserRepository();
    useCase = GetUserProfileUseCase(mockRepository);
  });

  group('GetUserProfileUseCase', () {
    const tUserId = 'user_123';
    const tUser = UserEntity(id: tUserId, name: 'Hossam');

    test('should return UserEntity when repository call is successful', () async {
      // Arrange
      when(() => mockRepository.getUser(any()))
          .thenAnswer((_) async => const Result.success(tUser));

      // Act
      final result = await useCase(tUserId);

      // Assert
      expect(result, const Result.success(tUser));
      verify(() => mockRepository.getUser(tUserId)).called(1);
      verifyNoMoreInteractions(mockRepository);
    });
  });
}
```
