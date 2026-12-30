---
name: d
description: Develop, review, debug, and test D programming language code, native libraries, runtime modules, memory management, concurrency, performance, and C ABI interoperability. Consult the native interoperability reference for ImportC, extern(C) bindings, callbacks, foreign threads, and shared libraries, and the build reference for Bazel, DUB, LDC, and testing workflows.
---

# D Engineering

Apply the relevant rules below to the current D project. Use its configured compiler, build system, and established conventions; use LDC (`ldc2`) for new projects unless specified otherwise. The user's request and repository instructions take precedence if they impose a narrower scope or stricter rule.

## Workflow

1. Inspect the repository's existing build manifests (`BUILD.bazel`, `MODULE.bazel`, `dub.json`, `dub.sdl`), source files, tests, and public APIs before editing.
2. Establish the requested change, owning module, dependency direction, and resource lifetime. Reuse existing project and dependency capabilities. Do not create files, rename symbols, add unsolicited comments, or refactor unrelated code without authorization.
3. Follow the project's configured toolchain and build system (such as Bazel with `rules_d` and LDC, or DUB with LDC). Preserve established project configurations and verify actual installed compiler and dependency versions rather than assuming unverified features are available.
4. Implement the smallest coherent change. Test public behavior, error paths, and lifetime boundaries. Report commands actually run, results, blockers, and architectural decisions.

## Language and source organization

- Use modern D, not a transliteration of C++ or Java. Do not mandate BetterC, `@nogc`, OOP, or templates for every subsystem.
- Use lowercase module and package names, `PascalCase` for types, `lowerCamelCase` for methods and variables, and descriptive identifiers. Match established repository naming when extending existing code.
- Use braces for all control-flow bodies, including one-line branches. Prefer explicit and simple control flow over deeply nested branches, chained ternaries, or one-use helper functions. Extract shared functionality when it has a real reuse or ownership purpose.
- Declare a `module` matching its package path. Prefer explicit selective imports for nontrivial dependencies; avoid wildcard-like public re-exports unless they define an intentional public facade.
- Keep public interfaces small and purposeful. Use `private` and `package` visibility as appropriate; remember D `private` is module-level, not class-level. Do not expose implementation storage solely for convenience.
- Use `struct` for value semantics, compact records, and carefully designed deterministic owners. Use `class` for reference identity and polymorphic state. Use interfaces for genuine substitutability, templates for useful compile-time genericity, and composition over unnecessary inheritance.
- Avoid unnecessary allocation, boxing, reflection frameworks, dependency-injection containers, and layers that merely forward calls. Use explicit constructor dependencies. Validate invariants at construction and at external input boundaries.
- Prefer explicit types for public contracts. Use `auto` where the inferred type is clear. Use `const` for read-only access and `immutable` for genuinely immutable data; do not cast away qualifiers to silence compiler errors.
- Use D ranges and Phobos algorithms where they improve clarity without hidden lifetime or allocation costs. Avoid elaborate template metaprogramming where ordinary code suffices.

## Correctness and error handling

- Use `@safe` for code that can satisfy it, minimize `@system`, and isolate genuinely audited unsafe operations in narrow `@trusted` boundaries. Do not mark an entire wrapper trusted to suppress diagnostics.
- Use `scope`, `return`, and lifetime restrictions where supported and semantically correct. Check the configured compiler's lifetime analysis settings before relying on them. Never return a slice or pointer into expired storage.
- Use `nothrow`, `pure`, and `@nogc` only where their contracts are appropriate and actually enforceable. Do not use casts or compiler switches to evade the contracts.
- Use exceptions for recoverable failures when consistent with the existing D API; use explicit status values at native boundaries and where expected in hot paths. Preserve useful error context. Do not swallow failures or silently substitute successful results.
- Treat `assert`, contracts, and invariants as programmer checks, not validation of untrusted input or mandatory resource operations. Release builds may omit them. Never put required side effects inside assertions.
- Check integer conversions, bounds, size multiplication, and resource limits before allocating or passing sizes to native code. Use explicit units for time, angles, and distances. Handle invalid floating-point values where relevant.

## Memory, ownership, and performance

- Establish whether each object, handle, pointer, slice, or callback context is owned, borrowed, or shared. State who releases it and when. Preserve library-specific allocation and release pairs.
- Use GC allocation where it is appropriate for ordinary application objects and tooling. Do not rely on GC finalization to release native handles, GPU resources, file descriptors, sockets, or database handles at a predictable time.
- Use deterministic scope guards (`scope(exit)`, `scope(failure)`) and explicit cleanup APIs. Destroy dependents before their owners. Make partially initialized objects safe to clean up. Avoid double cleanup on copied resource-owning structs; disable copying or implement well-defined ownership semantics.
- Remember D dynamic arrays are slices that may alias backing storage; assignment does not deep-copy. Copy only when independent ownership is necessary. Consider allocation and alias invalidation when resizing or appending.
- In per-frame, fixed-update, audio, rendering preparation, and other hot paths, prefer reusable buffers, preallocation, and contiguous storage where beneficial. Measure allocation frequency, GC pauses, latency, and throughput before optimizing.
- `@nogc` prohibits GC allocation through the annotated function; it does not guarantee zero allocations or prevent collection triggered elsewhere. Do not disable the process GC as an incidental optimization.
- Use existing execution infrastructure before adding threads, pools, or queues. Synchronize shared mutable state explicitly; `shared` alone is not synchronization. Respect thread-affine contexts. Use atomics or locks with documented ownership and ordering, not casts removing `shared`.

## Native libraries and ABI

Read [references/native-interop.md](references/native-interop.md) before changing ImportC translation units, `extern(C)` bindings, native resource ownership, foreign callbacks, threading, or dynamically loaded modules.

- Consume authoritative public C headers directly via ImportC when supported by the project's toolchain and build rules; use explicit `extern(C)` declarations or narrow C shims only when direct header consumption is unsuitable. Do not duplicate library logic in wrappers.
- Match actual public headers, calling conventions, and memory layout. Verify binary layout and link compatibility with the actual native build.
- Keep D objects, delegates, slices, associative arrays, exceptions, and GC ownership internal to D. Use explicit C-compatible handles, pointer/length pairs, and status codes at public native ABI boundaries, and never allow D exceptions to unwind across C or other foreign frames.

## Modularity and architecture boundaries

- Keep reusable core libraries independent of executables, graphical frontends, and development-only tooling. Support headless execution without implicitly initializing windowing, graphics, audio, or optional subsystems unless requested.
- Reuse foundational libraries and project subsystems rather than reimplementing event loops, schedulers, scene representations, rendering backends, or persistence engines.
- Preserve license boundaries between redistributable runtime libraries and development-only tools.
- Design native plugin or module boundaries around versioned C-compatible interfaces when required, without prematurely introducing speculative plugin frameworks. Keep platform-specific code isolated behind appropriate boundaries.
- Keep local editor configuration, untracked external SDKs, build outputs, and ignored instruction files out of version control according to the repository's `.gitignore` policy.

## Build and validation

Read [references/build-and-test.md](references/build-and-test.md) when modifying build targets, package manifests, dependencies, compiler flags, or tests, or when diagnosing compiler and linker issues.

Run the build and test commands established by the repository (do not introduce a competing build system):

- **Bazel (`rules_d` with LDC)**:
  ```bash
  bazel build //...
  bazel test //...
  ```
- **DUB with LDC**:
  ```bash
  dub build --compiler=ldc2
  dub test --compiler=ldc2
  ```

- Add focused `unittest` blocks or integration tests following the repository's layout. Cover success, invalid input, boundary conditions, cleanup, and failure paths. Do not weaken or delete tests merely to make changes pass.
- Exercise native integration against actual linked libraries. Use measured benchmarks for performance claims. Keep isolated unit tests independent of windows, GPU devices, and external services where practical.
- Never claim compilation, test execution, visual verification, or performance improvements that were not actually performed. Do not commit or push unless asked.
