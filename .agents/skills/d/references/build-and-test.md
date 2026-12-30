# Build and Test D Projects

Official references: https://github.com/ldc-developers/ldc ; https://github.com/bazel-contrib/rules_d ; https://dub.pm/ ; https://dlang.org/spec/unittest.html

## Build system selection

- Always use the build system already established by the repository.
- Never introduce `dub.json`/`dub.sdl` into a Bazel repository, and never introduce `BUILD.bazel`, CMake, Make, or Ninja into a project that uses another build system unless explicitly authorized.
- Inspect the configured toolchain (`MODULE.bazel`, `.bazelrc`, `dub.json`, `dub.sdl`, or `ldc2 --version`) before changing build flags or assuming language/compiler features. Do not install or upgrade system packages or dependencies silently.

## Bazel (`rules_d` and LDC)

- Maintain explicit `d_library`, `d_binary`, and `d_test` targets in `BUILD.bazel` whenever sources, ImportC translation units, headers, or module boundaries change.
- Keep core libraries separate from executables and development tooling, and keep optional integrations in independent targets so headless consumers do not link unnecessary subsystems.
- When consuming precompiled native SDKs or `rules_cc` targets through ImportC (`.c` sources) or `extern(C)`, ensure public header targets, include paths, shared/static library targets, runtime `data` runfiles, and shared-library search paths (`rpath`) remain synchronized across debug and release builds.
- Validate affected targets and full repository builds, including debug and release modes when configured:
  ```bash
  bazel build //...
  bazel test //...
  bazel build --config=debug //...
  bazel build --config=release //...
  bazel test --config=debug //...
  bazel test --config=release //...
  ```

## DUB and LDC

When working in a DUB-based D project:

- Preserve existing `dub.json` or `dub.sdl` structure, source paths, subpackages, configurations, and lockfiles (`dub.selections.json`). Do not add duplicate manifests or upgrade unrelated dependencies.
- Validate debug, release, and test configurations from the package or workspace root:
  ```bash
  dub build --compiler=ldc2
  dub build --compiler=ldc2 --build=release
  dub test --compiler=ldc2
  ```
- Test affected optional configurations (`--config=...`) separately; do not assume a default build exercises all optional subpackages.

## Test design and diagnostics

- Use D `unittest` blocks and the repository's established test modules. Exercise public contracts as well as nontrivial internal parsing, validation, lifetime, and boundary logic.
- Cover valid operations, invalid inputs, overflow/range limits, empty inputs, initialization failure, deterministic cleanup, and repeated lifecycle transitions as applicable. For native interop, test ABI layout, round-trip calls, native error translation, and callback/resource release.
- Prefer in-memory fakes or test doubles for isolated unit tests; keep live filesystem, database, windowing, and GPU integration tests clearly scoped to integration behavior.
- Test release builds separately because `assert`, contracts, and `invariant` checks may be omitted in optimized builds. Never put required runtime side effects inside `assert`.
- For compiler errors, inspect the first substantive diagnostic and the relevant source and build target before editing. For linker or runtime loader errors, check exported symbols (`nm -D`), `SONAME`/`NEEDED` entries (`readelf -d`), library order, and test runfiles rather than silencing checks.
- For performance work, benchmark optimized (`release`) builds with representative workloads, warmup, and multiple runs, and report concrete measurements. Use sanitizers (ASan/UBSan/TSan) where supported by the configured LDC and native dependency builds.
- Report exact commands executed, pass/fail results, and any unverified behavior. Never claim a build or test passed without running it.
