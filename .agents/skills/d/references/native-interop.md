# Native Interoperability

Use the authoritative public header and native library build as the source of truth. See https://dlang.org/spec/interfaceToC.html, https://dlang.org/spec/importc.html, and https://dlang.org/spec/attribute.html.

## ImportC and `extern(C)` bindings

- Prefer consuming public C headers directly via ImportC translation units (`.c` files importing `<header.h>`) when supported by the project's LDC toolchain and build rules, avoiding duplicated hand-maintained declarations.
- When direct ImportC consumption is unsuitable for a specific header or macro construct, use minimal `extern(C)` declarations or a narrow audited C shim. Never reimplement library algorithms inside shims or wrappers.
- Inspect actual exported symbols and header versions. Match function linkage and callback calling conventions, handling platform-specific calling conventions when headers require them.
- Use matching fixed-width integer types (`core.stdc.stdint`), `size_t`, `ptrdiff_t`, and `core.stdc.config.c_long`/`c_ulong` for C `long` types (D `long` is always 64-bit, unlike C `long`). Match signedness, `const` qualifiers, padding, unions, and alignment. Do not guess enum widths, C booleans, packed structs, or bitfields; verify against the target ABI.
- Declare incomplete C handles as opaque structs and pass pointers only; never construct or dereference opaque handles in D.
- D slices (`T[]`) and delegates are not C-compatible pointer types. Pass `ptr` plus explicit byte/element length, and use an `extern(C)` function pointer plus opaque `void*` user context for callbacks. Ensure C strings are NUL-terminated, reject embedded NUL bytes when appropriate, and keep backing storage alive for as long as native code borrows it.
- When maintaining manual `extern(C)` struct layouts, validate `.sizeof`, `.alignof`, and `.offsetof` against the C header compiled with the same target flags.

## Ownership and GC interaction

- Pair every native create/acquire operation with its exact matching destroy/release function from the same library. Never free native allocations with D's GC or an unrelated allocator, and never pass D GC memory to C `free()`.
- Use `scope(exit)` / `scope(failure)` for temporary native resources and explicit idempotent `close()`/`destroy()` methods for long-lived handles. Prevent double-destruction on copyable structs via `@disable this(this)` or explicit ownership transfer/reference counting.
- Borrowed pointers and slices must not outlive the native owner or invalidating call. Validate byte/element counts before slicing native pointers.
- Memory stored exclusively inside native C/Rust heap structures is invisible to D's garbage collector. Keep a live D-side reference for borrowed D objects during synchronous calls, allocate callback-owned payloads on the native heap when native code controls asynchronous release, or balance `core.memory.GC.addRoot`/`removeRoot` when native code retains a D object across calls.
- Keep callback user-context allocations alive until callbacks are unregistered and all in-flight invocations have completed. Never pass a stack address as a retained user context.

## Exceptions, callbacks, and threads

- Never let a D exception unwind across C, C++, or Rust stack frames. Catch recoverable `Exception`s inside `extern(C)` callbacks and entry points and translate them into documented native status codes and error structures. Remember `nothrow` enforces absence of `Exception` at compile time, not automatic translation.
- Determine whether a callback executes on a D-owned thread or a foreign native worker thread. Before using GC allocation or runtime facilities on a foreign thread, attach/detach via `core.thread` runtime APIs or avoid GC operations altogether in the callback (for example, using native heap buffers or lock-free/preallocated structures, especially in real-time audio or low-latency hooks). Do not assume `extern(C)` registers a foreign thread with the D runtime.
- Respect native thread-affinity and external-synchronization contracts (such as owner-thread event loops, scripting contexts, or GPU command recording).
- Ensure D runtime initialization and termination are handled properly in shared libraries and host-loaded modules without double-initializing the runtime, and never `dlclose` a shared library while any symbol, callback, object, or thread from it remains active.

## Versioned native module ABI

When defining a C-compatible plugin or module ABI, expose a small versioned entry point with explicit ABI version and `structure_size` fields, opaque instance/host handles, explicit function-pointer tables, and integer status codes. Define ownership, thread affinity, capability negotiation, and reverse teardown order. Never expose D classes, slices, delegates, or compiler-specific runtime objects across the ABI.

## Diagnostics

Use `nm -D`, `readelf -Ws`, `readelf -d`, `ldd` (on trusted binaries only), and compiler/linker diagnostics to inspect symbol visibility, `SONAME`/`NEEDED` dependencies, architecture, runtime library search paths, and debug/release ABI compatibility.
