---
name: blue-lava
description: Build games, simulations, and interactive applications on Blue Lava, and change the Blue Lava D engine. Use for Blue Lava capabilities, domains, entities, components, systems, Designer, Player, Server, Server Admin, SDK releases, cooking, Wardrobe game content, or Sulfur-backed scene, graphics, shaders, windows, input, UI, physics, math, audio, video, cutscenes, scripting, persistence, and networking.
---

# Blue Lava

Blue Lava is a modular D engine for games, scientific simulations, and interactive applications. Sulfur supplies native foundations. Wardrobe supplies installed content and durable storage. Blue Lava owns capability selection, gameplay and simulation orchestration, and application content.

Apply the core rules below on every Blue Lava task. Then read **only** the `references/*.md` file(s) named for the active subsystem before writing code. Also apply the D skill. Apply the Sulfur or Wardrobe skill when the change crosses that boundary. Do not read every reference, and do not scan the whole tree to rediscover these rules.

Authoritative decisions are in `ARCHITECTURE.md`. This skill is the working subset. Do not contradict an accepted decision to fit an implementation.

## Core rules

### 1. Select capabilities; do not assume a game

Applications declare the capabilities they need. Core activates that set atomically. Headless work must not link or initialize windows, input, or UI. Local play must not require a network or a separate Server process. Optional capabilities stay optional: physics, audio, video, scripting, persistence, graphics, and networking.

Capability names are stable strings such as `bluelava.scene`. The default native provider id ends in `.sulfur` (for example `bluelava.scene.sulfur`). When more than one provider is registered, select it with `--provider CAPABILITY=ID`. Report ambiguity. Never select a physical device; Sulfur owns device choice.

Core must not depend on Player, Server, or Designer. Shared engine behavior belongs in Core or in the module that owns the capability, not copied into each executable.

### 2. Sulfur and Wardrobe own foundations

Use Sulfur's highest-level generic API that satisfies the requirement. Do not reimplement graphics, math, physics, audio, video, windowing, input, UI, scheduling, synchronization, networking transport, format loading, or language execution. Do not parse X3D, glTF, GLB, or other formats Sulfur already loads. Do not add a second runtime, event bus, scheduler, cache architecture, or serializer.

Use Wardrobe for installed game content, preferences, and saves. Core stays storage-neutral. Do not invent another asset package format.

Missing foundation behavior is requested by opening a GitHub issue on [totalknowledge/sulfur](https://github.com/totalknowledge/sulfur) or [totalknowledge/wardrobe](https://github.com/totalknowledge/wardrobe). Search open issues first, and do not request behavior the current SDK already provides. Do not modify `../sulfur` or `../wardrobe` from this repository. Work that is waiting on an SDK must not break the normal build.

### 3. Own native resources explicitly

`EngineContext` owns native lifetime. Destroy dependents first: domain state, modules, the resource cache, providers, then the runtime. Cancel or finish asynchronous work before releasing what it uses. Destruction must be safe to repeat and must not ignore a failed release. Do not store live native handles or runtime entity ids in Wardrobe records. Scripts receive game-level handles, not native pointers.

### 4. Keep steady-state execution predictable

Do not allocate with the D garbage collector, block on disk or the network, or create and destroy resources on the steady-state simulation or frame path. Simulation stepping is independent of rendering frequency. Reuse query buffers, workers, and temporary storage. Do not create a thread per entity, component, or system. Do not add a competing scheduler. Engine interfaces and shared engine state must be safe for the threads that are allowed to call them.

### 5. Build and verify

Blue Lava 0.26.1223 targets Linux and native Windows x86-64 with Bazel 9.3.3 and LDC 1.43.0. On Linux acquire the modular Sulfur and Wardrobe client SDKs. On Windows use Git Bash, Visual Studio C++ Build Tools, the Windows SDK, LLVM and Rust MSVC. Bazel builds the native dependencies when no SDKs are staged. WebTransport and script sandbox workers are Linux-only.

```bash
# Linux
if [[ -d /media/windows/tmp && -w /media/windows/tmp ]]; then export TMPDIR=/media/windows/tmp; fi
./tools/acquire-sulfur.sh
./tools/acquire-wardrobe.sh
bazel build //...
bazel test //...

# Release build on either platform
bazel build --config=release //...
```

Run the affected target while iterating, then the broader suite the change can break. The public engine version is `BlueLavaEngineVersion` in `core/source/bluelava/core/module_descriptors.d` and the `version` in `MODULE.bazel`. Keep them the same and check the public version test in `core/source/bluelava/core/package.d`. See `project.md` for the SDK layout and release checks. Runtime libraries are MIT. Development tooling, including `//cli:bluelavacli` and `//cooking`, is GPL-3.0-or-later and must not be linked into a redistributable player.

## On-demand routing

| Task | Reference |
| --- | --- |
| Engine context, modules, domains, entities, components, systems, manifests, resources | [references/core.md](references/core.md) |
| Designer, Player, Server, Server Admin, sessions, release packaging, and CLI | [references/execution.md](references/execution.md) |
| Scene, scene presentation, graphics, shaders, windows | [references/presentation.md](references/presentation.md) |
| Input actions and native UI | [references/input-ui.md](references/input-ui.md) |
| Physics, math, compute, and audio | [references/simulation.md](references/simulation.md) |
| Video playback, presentation, recording, and cutscenes | [references/media.md](references/media.md) |
| Script bindings, native modules, and content trust | [references/scripting.md](references/scripting.md) |
| Saves, preferences, installed content, cooking, and packages | [references/persistence.md](references/persistence.md) |
| Networking, participants, and replication | [references/networking.md](references/networking.md) |

Examples under `examples/` must use these public capabilities. Do not add engine features that exist only for one example, and do not hide reusable engine behavior inside an example.
