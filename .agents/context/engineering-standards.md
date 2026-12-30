# Engineering Standards

These standards apply to every code change, regardless of programming language, framework, technology, or project.

Apply all relevant agent instructions, project architecture, engineering standards, testing standards, and specialized contexts. Before providing a final response, list the instruction files applied.

## Change Control

- Do not create new files unless explicitly requested.
- Do not rename files, directories, functions, methods, classes, structs, commands, public APIs, or concepts unless explicitly requested.
- Do not move code between modules unless explicitly requested or the user approves a refactoring plan.
- Prefer the smallest correct change that completely satisfies the requirement.
- Do not clean up unrelated code.
- Do not modify unrelated functionality.
- Do not introduce, replace, or upgrade dependencies unless explicitly authorized.
- Do not commit, push, publish, or release changes unless explicitly requested.
- Do not create or publish a tagged release with failing tests or outstanding issues.
- Preserve existing uncommitted changes.

## Commit Messages

- Write every commit subject, including every merge commit subject, as a plain statement of what changed. Example: `Add a dedicated administration path for a running server.`
- A reader who sees only the subject beside a file or folder on GitHub must understand what happened there.
- Never use a default or generated merge message, such as `Merge main into ...`, `Merge branch ...`, `Merge remote-tracking branch ...`, or `Merge pull request ...`.
- Do not write a subject that only says a merge, sync, or conflict resolution took place, even when it is worded by hand. State what the merge changed in the resulting code.
- Supply the subject explicitly whenever an operation can create a merge commit, including `git merge`, `git pull`, and merging a pull request. Do not accept the prefilled message.
- Never use the default or generated message for a pull request or merge request, or when merging it; supply a custom title and merge message pertinent to the release or the changes being merged.
- Put branch names, pull request numbers, and conflict details in the commit body, not the subject.
- Check the subjects of all new commits before pushing, and correct any that break these rules. Do not rewrite pushed history to correct a subject without explicit authorization.

## Instruction Governance

- Do not modify agent instructions, engineering standards, testing standards, architectural documents, or skills without explicit authorization.
- Authorization to implement functionality does not constitute authorization to change the rules governing its implementation.
- Do not reinterpret, weaken, remove, or bypass established requirements.
- Do not modify architectural decisions to accommodate an implementation.
- If instructions conflict, stop and report the conflict.
- If an implementation cannot satisfy established requirements, stop and explain why.
- Do not create planning, progress, status, or architectural decision documents unless explicitly requested.

## Context Acquisition

- Read the applicable project instructions before making changes.
- Load the architectural overview and specialized contexts relevant to the requested task.
- Use project-provided and dependency-provided skills to understand public APIs, integration requirements, and usage conventions.
- Inspect only the source code relevant to the requested change and its dependencies.
- Expand source inspection when necessary to understand behavior, dependencies, or architectural implications.
- Do not indiscriminately scan the entire codebase at the beginning of every task.
- Do not assume undocumented functionality exists.
- Verify relevant implementation details before making changes.

## Complexity

- Use the minimum cognitive complexity appropriate for the use case.
- Prefer direct, readable code over clever abstractions.
- Do not introduce design patterns, interfaces, traits, generics, macros, services, factories, or additional layers unless they reduce demonstrated complexity.
- Do not introduce single-use abstractions without a demonstrated need.
- Avoid speculative architecture.
- Prefer existing project conventions over introducing alternative conventions.
- Do not replace simple working code with unnecessarily complicated implementations.

## Design

- Follow SOLID principles where they improve clarity and maintainability.
- Keep responsibilities separated.
- Do not unnecessarily mix parsing, validation, execution, storage, presentation, rendering, or transport logic.
- Preserve established module and subsystem boundaries.
- Do not duplicate functionality provided by existing project modules, dependencies, languages, or frameworks.
- Do not implement functionality for hypothetical future requirements.
- Prefer existing public APIs over accessing internal implementation details.
- Preserve established ownership, lifecycle, and dependency contracts.
- Do not introduce architectural decisions without explicit approval.

## Implementation Completeness

- Implement the complete requested functionality.
- Do not substitute partial implementations, placeholders, stubs, or simulated behavior for requested functionality.
- Do not silently omit requirements.
- Do not defer required functionality to a future implementation without explicit approval.
- Do not claim functionality is supported when only its declarations, interfaces, or configuration exist.
- If complete implementation is not possible, stop and report the remaining requirements and blockers.
- Do not describe unverified functionality as working.

## Code Readability

- Prefer self-documenting code.
- Use clear, descriptive names for variables, functions, methods, types, and constants.
- Do not introduce unnecessary abbreviations.
- Do not rename existing symbols solely to improve style or wording.
- Do not add comments unless documenting a required public declaration surface or producing documentation explicitly requested by the user.
- Preserve existing formatting and naming conventions.
- Prefer explicit, understandable behavior over implicit or surprising behavior.

## Error Handling

- Do not silently suppress errors.
- Do not conceal failures behind fallback behavior.
- Do not introduce workarounds that conceal underlying defects or incompatibilities.
- Preserve meaningful error information.
- Handle errors at the appropriate architectural boundary.
- Do not introduce unexpected termination paths.
- Report external dependency, environment, or toolchain failures accurately.

## Compatibility

- Do not silently change existing behavior.
- Do not hide breaking changes inside refactors.
- Preserve existing public API contracts unless explicitly authorized to change them.
- Do not introduce compatibility layers, aliases, adapters, or deprecated alternatives solely to avoid correcting an implementation.
- Do not remove existing supported functionality without explicit authorization.

## Performance

- Establish correctness before optimization.
- Respect project-specific performance, memory, latency, and execution requirements.
- Do not introduce unnecessary allocations, copying, conversions, synchronization, or repeated computation.
- Do not introduce caching without a demonstrated need and a defined lifecycle.
- Do not introduce blocking operations into execution paths that prohibit blocking.
- Do not make unsupported performance claims.

## Testing

- Follow the applicable testing standards.
- Consider the testing impact of every change.
- Do not weaken, remove, disable, or bypass tests to make an implementation pass.
- Do not modify expected results solely to accommodate incorrect behavior.
- Do not claim tests passed unless they were executed successfully.
- Report tests that could not be executed and explain why.

## Completion and Reporting

- Report the instruction files applied.
- Summarize the changes actually made.
- Identify tests and verification performed.
- Report failures, blockers, incomplete requirements, and known limitations.
- Disclose decisions made without explicit user guidance.
- Do not claim completion when required functionality remains incomplete.
