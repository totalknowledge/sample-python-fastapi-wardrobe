# Sulfur Project Context

This document defines project-specific goals, constraints, and design priorities for Sulfur. It supplements the general Engineering Standards and Testing Standards.

Use the C skill for language-specific guidance and the Sulfur skill for public API usage and integration guidance.

## Project Goals

- Provide a high-performance, modular foundation for graphical, scientific, simulation, and interactive applications.
- Support applications ranging from two-dimensional interfaces to complex three-dimensional environments.
- Maintain a Vulkan-first, compute-capable architecture.
- Provide foundational functionality without imposing application or game engine architecture on consumers.
- Support graphical and headless execution.
- Support heterogeneous hardware environments without requiring consumers to manage individual devices.
- Maintain consistent, generic public interfaces across supported platforms and technologies.
- Prioritize performance, portability, interoperability, and extensibility.

## Language and Build

- Use C23.
- Prefer Clang.
- Use Bazel.
- Maintain a unified cross-platform build architecture.
- Isolate platform-specific toolchains and implementation requirements.
- Do not introduce alternative build systems without explicit authorization.

## Vulkan First

- Vulkan is the only graphical rendering backend.
- Prefer native Vulkan capabilities before considering external libraries or alternative implementations.
- Use Vulkan hardware acceleration wherever applicable.
- Do not introduce OpenGL, DirectX, Metal, Cairo, or alternative rendering engines.
- Do not introduce independent software-rendering fallbacks.
- Headless rendering must use offscreen Vulkan resources.
- CPU-based preparation, parsing, geometry generation, mathematical operations, and hit testing are permitted.
- CPU graphical coverage output is not permitted.
- Preserve support for Vulkan-capable CPU and GPU devices through established device management.

## External Dependencies and Licensing

- Sulfur must remain suitable for distribution under the MIT license.
- Only suggest external libraries with MIT-compatible licensing and distribution requirements.
- Verify licensing compatibility before recommending an external dependency.
- Do not recommend external libraries to implement Sulfur's core foundational functionality.
- Prefer Vulkan, C23, established Sulfur functionality, and native platform capabilities before introducing dependencies.
- External dependencies may be appropriate for specialized non-core functionality, such as document parsing, compression, codecs, transport protocols, and native platform integration.
- Isolate external dependencies behind established subsystem boundaries.
- Do not expose external dependency implementation details through Sulfur's public interfaces unnecessarily.
- Do not introduce dependencies that impose additional licensing obligations on consuming applications without explicit authorization.
- Do not introduce proprietary or patent-encumbered media codecs without explicit authorization.

## Modular Architecture

- Maintain independent, clearly defined foundational libraries.
- Each library must own its designated responsibilities.
- Preserve explicit and minimal dependencies between libraries.
- Do not require graphical libraries for functionality that does not involve rendering.
- Do not require windowing, UI, or graphics initialization for headless operations that do not need those capabilities.
- Allow consumers to use individual libraries without initializing unrelated subsystems.
- Keep platform-specific implementations behind platform-independent interfaces.
- Keep format-specific implementations behind format-independent interfaces.
- Do not introduce application-specific or game-specific functionality into foundational libraries.
- Preserve the ability to use Sulfur independently of Blue Lava or any other consuming application.

## Asynchronous Execution

- All functionality that can reasonably execute asynchronously should support asynchronous execution.
- Prefer asynchronous execution for resource loading, network operations, media processing, device transfers, computational workloads, and other potentially expensive operations.
- Do not unnecessarily block calling threads while waiting for operations to complete.
- Do not implement asynchronous functionality by merely wrapping blocking operations without considering execution and resource management.
- Use established scheduling, event, and synchronization libraries.
- Actual synchronization must use Sulfur's established synchronization facilities.
- Do not independently implement synchronization mechanisms within individual subsystems.
- Do not introduce busy waiting, arbitrary sleeps, or polling loops as substitutes for synchronization.
- Preserve explicit completion, failure, cancellation, and resource lifecycle semantics.
- Synchronous execution is appropriate where immediate results are inherently required or asynchronous execution provides no meaningful benefit.

## Thread Safety

- All Sulfur libraries and public interfaces must be thread-safe.
- Thread safety must be provided by Sulfur rather than imposed as an undocumented responsibility on consumers.
- Protect shared mutable state using established synchronization facilities.
- Preserve thread safety across callbacks, asynchronous operations, resource management, and subsystem boundaries.
- Account for concurrent resource access, modification, and destruction.
- Respect native platform and Vulkan thread-affinity and external synchronization requirements internally.
- Avoid unnecessary synchronization and lock contention.
- Do not serialize unrelated operations unnecessarily.
- Preserve parallel execution wherever dependencies and resource ownership permit it.
- Do not invoke consumer callbacks while holding internal locks when doing so could introduce deadlocks or reentrancy problems.

## Device Management and Scheduling

- Automatically discover available supported computational devices.
- Use established device management and scheduling facilities.
- Automatically distribute eligible workloads across appropriate available devices.
- Do not require consumers to manually select computational devices.
- Do not independently create or manage devices within individual libraries when established device management provides them.
- Preserve automatic cross-device resource interoperability.
- Account for device capabilities, workload characteristics, resource locality, transfer costs, and synchronization requirements.
- Avoid unnecessary transfers between devices.
- Preserve correct resource ownership and lifetime across asynchronous device operations.
- Do not assume that every operation benefits from GPU execution.

## Resource Management and Caching

- Maintain unified resource management across supported devices.
- Do not introduce separate CPU-only and GPU-only caching architectures.
- Manage resource placement, availability, transfers, and synchronization internally.
- Reuse resources where appropriate.
- Avoid unnecessary resource duplication and repeated uploads.
- Do not destroy or replace resources while outstanding operations still depend on them.
- Preserve consistent resource ownership and lifecycle semantics across libraries.
- Do not use Compute as a general-purpose resource caching mechanism.

## Mathematics and Compute

- Math owns high-level mathematical functionality.
- Compute provides low-level computational capabilities.
- Do not use Compute as a substitute for Math.
- High-level mathematical operations should use the established Math interfaces.
- Do not require consumers to construct computational workloads to perform ordinary mathematical operations.
- Preserve Compute as a low-level facility rather than coupling it to high-level scheduling requirements.
- Keep mathematical functionality independent of graphical rendering.
- Support efficient execution across appropriate available hardware.

### Math → Scheduler → Compute Stack & Graphics Interop

- **Execution Stack:** The intended dependency chain is strictly top-down: **`Math → Scheduler → Compute`** (Vulkan devices, memory, and sync). `Scheduler` is an internal orchestration layer—not a standalone user-facing API—that lets `Math` adaptively distribute bulk work across CPU and all discovered Vulkan devices via `Compute`. Do **not** "invert" this stack or invent a separate substrate layer solely to decouple `libsulfur-math` from `libsulfur-compute`.
- **Zero-Copy Math → Graphics Contract:** To eliminate host-pointer round-trips without breaking device-agnostic scheduling:
  - Keep `Math` buffers and completion tokens **opaque** (never expose `VkBuffer`, `VkSemaphore`, or `device_id` in the public `Math` API).
  - Use **consumer affinity hints** (e.g., associating work with a consuming `sulfur_graphics_context`) so `Scheduler` co-locates outputs on the consumer's device when that beats cross-device transfer cost, while still allowing multi-device distribution when beneficial.
  - Extend `sulfur_graphics_shader_inputs` with draw-time storage/uniform buffer bindings and GPU wait tokens, and add indirect-draw / buffer-driven instance transform streams to `sulfur_graphics_scene_renderer`.
  - Keep `sulfur_compute` strictly as the custom-SPIR-V escape hatch; common distributed workloads belong in `Math`.

## Graphics and Formats Boundaries

- Formats may read, decode, parse, interpret, and retain documents without a Graphics context.
- Graphics owns all vector and SVG rasterization, font and texture drawing, gradients, graphical clipping and masking, shadows, filters, compositing, and offscreen output.
- CPU geometry preparation and hit testing are allowed.
- CPU graphical coverage output is not allowed.
- SVG parsing must remain usable without initializing or linking Vulkan.
- Format adapters must not independently implement graphical rendering.
- Format adapters must use established foundational functionality for graphics, mathematics, audio, physics, animation, and other applicable capabilities.

## Generic Interfaces and Format Adapters

- Prefer the highest-level applicable generic public interface.
- Use generic lower-level interfaces when higher-level functionality is insufficient.
- Use format-specific interfaces only when functionality is inherently format-specific.
- Automatically detect supported resource and document formats.
- Automatically select the appropriate format adapter.
- Do not require consumers to register or select built-in format adapters.
- Keep format adapters thin and focused on translating format-specific representations into established Sulfur abstractions.
- Implement reusable functionality within the appropriate foundational library rather than individual format adapters.
- Preserve consistent resource and scene behavior across supported formats.
- Support X3D XML without introducing VRML or WRL support unless explicitly authorized.

## Scene and Spatial Functionality

- Maintain generic scene representations independent of source document formats.
- Preserve consistent coordinate systems, transformations, spatial relationships, and resource representations.
- Provide reusable geometry, animation, material, lighting, particle, and spatial functionality.
- Do not implement equivalent scene functionality separately for individual formats.
- Preserve separation between scene definitions and runtime scene state.
- Preserve independent scene instances and their associated runtime state.
- Support both two-dimensional and three-dimensional representations.

## Physics and Simulation

- Provide reusable physics and simulation functionality independent of application-specific behavior.
- Preserve separation between simulation and graphical rendering.
- Do not couple simulation progression to rendering frequency.
- Support headless simulation.
- Use established mathematical, scheduling, event, and synchronization facilities.
- Preserve consistent spatial and coordinate conventions across physics and graphics.
- Keep simulation functionality suitable for scientific applications as well as interactive applications.

## Windowing, Input, and UI

- Keep windowing, input, and UI responsibilities separated.
- Use native platform integration behind generic public interfaces.
- Use Wayland for Linux windowing.
- Preserve platform-independent event and input representations.
- Use established event mechanisms for input and UI interaction.
- Render UI exclusively through the Vulkan graphics architecture.
- Support scalable interfaces and customizable SVG-based control appearances.
- Reuse shared control, layout, pane, and modal functionality.
- Do not independently implement equivalent behavior across related UI controls.
- Keep application behavior outside foundational UI controls.

## Audio and Media

- Maintain generic audio and media interfaces independent of platform backends.
- Use PipeWire for native Linux audio integration.
- Use appropriate native platform audio facilities on other supported platforms.
- Preserve spatial audio integration with scene representations.
- Use hardware-accelerated media processing where supported and appropriate.
- Prefer open, royalty-free media formats and codecs.
- Do not introduce proprietary codecs or unnecessary alternative media formats.
- Keep audio and media processing independent of windowing and graphical presentation where possible.
- Preserve synchronization between audio, video, animation, and simulation where applicable.

## Networking

- Support HTTP-based resource retrieval.
- Use WebTransport for bidirectional application communication.
- Do not introduce WebSockets as an alternative without explicit authorization.
- Preserve support for bidirectional streams, unidirectional streams, and datagrams.
- Keep networking independent of graphical, windowing, and application-specific functionality.
- Use established asynchronous execution, event, and synchronization facilities.
- Preserve transport security, flow control, connection lifecycle, and error handling.

## Scripting

- Provide generic scripting interfaces across supported scripting languages.
- Keep language-specific runtime implementations behind established scripting interfaces.
- Preserve script isolation and controlled access to host functionality.
- Do not require consumers to implement language-specific integration for functionality available through generic scripting interfaces.
- Preserve support for explicitly serializable script state rather than attempting to capture arbitrary interpreter state.
- Keep scripting independent of graphical initialization unless the script specifically requires graphical functionality.

## Performance

- Prioritize predictable execution time, throughput, and efficient hardware utilization.
- Avoid recurring temporary allocations in performance-sensitive execution paths.
- Avoid unnecessary copying, conversions, device transfers, and synchronization.
- Reuse execution buffers and temporary storage where appropriate.
- Avoid blocking frame processing, simulation, audio processing, and other time-sensitive execution paths.
- Avoid unnecessary resource initialization and destruction during steady-state execution.
- Preserve meaningful performance benchmarks.
- Evaluate performance across graphical, computational, scientific, and headless workloads.

## Consumer Integration

- Maintain Sulfur as a collection of independently consumable foundational libraries.
- Preserve consistent public API and ABI contracts.
- Keep internal device management, scheduling, synchronization, resource placement, and adapter selection transparent to consumers.
- Maintain the Sulfur skill as the consumer-facing integration reference.
- Ensure authorized public API changes are reflected in the Sulfur skill and applicable public documentation.
- Consumers should not need to inspect Sulfur's internal implementation to integrate with it.
