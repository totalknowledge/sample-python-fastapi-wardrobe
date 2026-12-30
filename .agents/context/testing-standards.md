# Testing Standards

This document defines the preferred testing style across all projects.

These rules apply to every code change. Testing impact should be considered even when the task is not explicitly described as a testing task.

## Default Testing Style

The default test style is isolated unit testing.

A unit test should focus on the function, method, type, component, or module behavior under test.

Dependencies outside the unit under test should be mocked, faked, stubbed, or replaced with in-memory equivalents when practical.

Do not turn a unit test into an integration test just because calling the real dependency is easy.

## Test Execution Strategy

During implementation and debugging, use targeted testing.

- Run only the tests relevant to the functionality being implemented, modified, or debugged.
- When correcting a failing test, run that specific test or the nearest applicable test group.
- Expand targeted testing only when the change affects additional behavior or dependencies.
- Do not repeatedly execute the full test suite during iterative development.
- Do not execute full coverage analysis after every incremental change.

Once implementation is complete and targeted tests pass:

- Execute the full applicable test suite as a single final verification pass.
- Execute coverage analysis as part of final verification where applicable.
- If final verification reveals failures, return to targeted testing until those failures are resolved before repeating full verification.

If the user explicitly requests targeted testing only, do not execute the full test suite or full coverage analysis.

Avoid unnecessary test execution, compilation, coverage analysis, and token consumption without compromising final verification.

## Coverage Expectations

Projects should aim for at least 80% coverage across the applicable and supported coverage metrics.

Project-specific testing contexts may define the applicable metrics, tooling, and additional coverage requirements.

When modifying a file, try to improve or preserve that file's individual coverage.

Do not consume excessive tokens trying to exhaustively design coverage for unrelated code.

Focus coverage effort on the files and behavior directly touched by the change.

If coverage cannot reasonably be improved in the current task, state why briefly.

## Public Surface Tests

Public surfaces must be tested, but they are not the only valid test boundary.

Use public surface tests to verify:

- exported API behavior
- consumer-facing contracts
- public interfaces
- command behavior
- protocol compatibility
- end-to-end request routing
- cross-layer integration

Do not force all coverage through the public API when the behavior being tested lives deeper in the stack.

Lower-level modules should have direct tests when direct tests make the behavior clearer, faster, or better isolated.

## Internal Unit Tests

Internal functions, types, components, and modules may be tested directly when they contain meaningful behavior.

Direct internal tests are appropriate for:

- parsing
- validation
- routing and resolution
- data normalization
- data transformation
- encoding and decoding
- calculations and algorithms
- matching and filtering
- error handling

Do not hide important lower-level behavior behind only broad integration tests.

## Mocking and Fakes

Prefer mocking dependencies that are not the subject of the test.

Use mocks, fakes, stubs, or small test-only implementations to isolate:

- filesystem access
- network transport
- external service connections
- clocks
- randomness
- command executors
- storage backends
- external processes
- hardware-dependent operations

Mocks should verify interaction only when interaction is the behavior being tested.

Avoid over-mocking simple value transformations.

Use overrides only when explicitly justified.

## Disk I/O

Tests should avoid creating real on-disk files by default.

Prefer:

- in-memory buffers
- fake storage adapters
- temporary in-memory structures
- mocked filesystem boundaries
- test doubles around file access

Use real disk only when physical storage or filesystem behavior is specifically the subject of the test.

When disk is required, use isolated temporary locations and clean them up.

Do not depend on existing local filesystem state.

## Integration Tests

Integration tests are required where behavior crosses architectural or subsystem boundaries.

Use integration tests for:

- communication between components and subsystems
- public API integration
- command parsing and dispatch
- protocol serialization and deserialization
- consistency across supported execution environments
- resource lifecycle behavior
- persistence and recovery
- concurrency and synchronization behavior

Integration tests should be fewer, broader, and clearly separated from isolated unit tests.

Do not use integration tests as a substitute for precise unit tests.

## Command-Line Interface Tests

Where applicable, CLI tests should focus on CLI responsibilities:

- argument parsing
- command selection
- request construction
- input parsing errors
- output formatting
- exit and error behavior

CLI tests should not re-test underlying subsystem behavior except in explicit integration coverage.

When practical, mock the underlying service or client boundary when testing command construction.

Do not run or recommend shell-based CLI functional tests unless the user explicitly asks for functional testing, CLI release validation, or script-based test workflows.

## Regression Tests

Every bug fix should include a regression test when practical.

The regression test should target the smallest meaningful boundary that reproduces the bug.

Do not write a broad integration test when a focused unit test would catch the regression.

## Determinism

Tests must be deterministic.

Avoid hidden dependence on:

- test order
- wall-clock timing
- existing files
- random values
- network availability
- global mutable state
- uncontrolled external resources

Where unavoidable, isolate and control the dependency.

## Test Integrity

Do not weaken, disable, remove, or bypass tests to make an implementation pass.

Do not change expected results solely to accommodate incorrect behavior.

Do not mock the functionality that is actually being tested.

Do not claim tests passed unless they were executed successfully.

Do not create or publish a tagged release with failing tests or outstanding issues.

## Test File Creation

Do not create new test files or reorganize test modules unless explicitly requested.

Prefer extending the nearest existing test module.

If new files are needed, propose the file plan first.

## Before Completing Code Changes

For any code change, state the test impact briefly:

- whether tests should be added or updated
- which existing test module or file should be touched
- whether the change should preserve or improve coverage for modified files

Do not consume excessive tokens designing unrelated tests.

## Before Completing Test Changes

Verify:

- the behavior under test is isolated where practical
- dependencies are mocked or faked unless intentionally under test
- real disk I/O is avoided unless required by the behavior
- lower-level logic is not only covered through broad public-surface tests
- public API behavior still has explicit coverage
- regression coverage targets the smallest useful boundary
- tests are deterministic
- modified files preserve or improve their individual coverage when practical
- no new files were created without approval
- targeted testing was used during implementation and debugging
- full regression testing was performed at completion unless the user explicitly requested targeted testing only

Report tests executed, their results, and any verification that could not be performed.
