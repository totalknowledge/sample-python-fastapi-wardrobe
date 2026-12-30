# Blue Lava Project Context

This document identifies the project. Engine rules and subsystem constraints live in the Blue Lava skill so a task loads only the reference it needs.

Use the D skill for D. Use the Blue Lava skill for engine and application work. Use the Sulfur and Wardrobe skills when a change crosses those dependencies.

Before changing Blue Lava code, read `.agents/skills/blue-lava/SKILL.md` and only the `references/*.md` files named by that skill's routing table for the task. Do not read the other references, and do not treat this file as the full design manual.

## Project identity

- Blue Lava is a modular D engine for games, simulations, and interactive applications, built with Bazel. Release 0.26.1223 supports Linux and native Windows x86-64. See `project.md` for the release packages, SDK layout, Designer and example projects. WebTransport and sandbox workers are Linux-only.
- Sulfur supplies native foundations. Wardrobe supplies installed content and durable storage. Do not reimplement either, and do not modify their checkouts from this repository. Open a GitHub issue on [totalknowledge/sulfur](https://github.com/totalknowledge/sulfur) or [totalknowledge/wardrobe](https://github.com/totalknowledge/wardrobe) for missing foundation behavior. Search open issues first, and do not request behavior the current SDK already provides.
- Respect Sulfur's architectural rules (see `.agents/context/sulfur.md`): Vulkan is the only graphical and compute device backend (CPU execution runs on Vulkan CPU devices, not a non-Vulkan fallback), and Sulfur's execution stack is strictly top-down **`Math → Scheduler → Compute`**. Do not propose inverting that stack or introducing a separate substrate layer between `Math` and `Compute`. Headless execution is an optional mode/build alongside the windowed Player, not "headless-first".
- The redistributable runtime and reusable libraries are MIT. Development tooling, including the CLI, cooking, and Designer, is GPL-3.0-or-later and must not be required to run a packaged application.
- The public version is `BlueLavaEngineVersion` and the Bazel module `version`. Keep them the same.
- Authoritative decisions remain in `ARCHITECTURE.md`.
