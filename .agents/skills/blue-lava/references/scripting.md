# Scripting, native modules, and trust

Sulfur Embed owns language execution, marshalling, sandbox workers, and limits. Core owns script definitions, game and entity lifetimes, and which binding surfaces a script may see. Each provider registers its own surface (`input`, `ui`, `scene`, `physics`, and the others). Player and Server must not grow a private scripting system.

## Bindings

Use Sulfur's generic language API and the shared typed value model. Pass game-level handles. Do not pass native pointers, D class references, or Sulfur objects into a script.

Expose a capability through one consistent surface across JavaScript, WebAssembly, and the other enabled languages. Do not add a language-specific engine API. Integer `0`/`1` remains valid for existing yes/no bindings. Prefer a real boolean for new boolean results where the adapter supports it. Do not mass-convert old bindings in an unrelated change.

Script state that must survive a save uses the explicit capture and restore path. Ordinary variables are not persisted by accident.

## Time and failure

Account for execution time, memory, cancellation, and failure. A script must not stall an unrelated domain or the audio path. Unbounded loops belong under Sulfur's execution limits, not an ad-hoc Blue Lava watchdog.

## Trust

Discovery, authorization, registration, and execution are different steps. Loading a native module path must not run it until it is authorized.

- Installed first-party games may run. Official expansions need a verified manifest. Unverified expansions stay untrusted.
- Public mods are untrusted. Native modules, scripts, and executable shaders need a user authorization stored with preferences, not in the distributed game.
- Embedded document scripts run in Sulfur's sandbox unless disabled. An explicit global disable overrides stored allowances.

Specific-origin authorization overrides a global allowance. An explicit denial wins over an allowance for the same origin. Command-line choices override earlier stored choices. Official expansion verification is an Ed25519 signature over a canonical SHA-256 manifest. Private signing keys never ship with content.

A script or mod cannot grant itself a capability or raise its trust.
