# Player, Server, sessions, and packaging

Shared application startup lives in `application/`. Player and Server both use it. Do not copy session, domain, persistence, or startup logic into either executable.

## Targets

| Binary | Bazel target | Role |
| --- | --- | --- |
| Windowed production Player | `//player:bluelava-player` | Presents a game. No cooking dependency. |
| Headless production Player | `//player:bluelava-player-headless` | No display server. |
| Development Players | `//player:bluelava-player-dev`, `//player:bluelava-player-dev-headless` | Cook and live-reload a project. |
| CLI | `//cli:bluelavacli` | GPL development tool. Delegates to cooking and the Players. |
| Designer | `//designer:bluelava-designer` | Graphical project and scene editor. Runs CLI commands as child processes. |
| Server Admin | `//admin:bluelava-admin` | Command, interactive and graphical administration over WebTransport on Linux. |
| Dedicated Server | `//server:bluelava-server` | Optional authoritative process. |

`bluelavacli run` cooks and launches a development Player. `bluelavacli build` assembles a production bundle: the MIT Player, shared libraries, cooked Wardrobe databases, built-in resources, and license notices. The bundle must not contain the CLI, the cooking library, or a shader compiler.

## Sessions

Core session management moves between menu and gameplay domains using existing domain, prefab, persistence, and resource facilities. The manifest defines startup and session behavior. Local play can be authoritative without a network. Dedicated and listen-server modes reuse that authority when the game selects them.

## What the executables own

- Player owns presentation, window identity, and development integration. It uses capability providers for graphics, audio, input, and UI. It must still run headless.
- Server owns deployment, connections, and authoritative simulation. It must not initialize windows or UI. Simulation timing is independent of any client frame rate.
- Designer is GPL authoring tooling. Keep project edits, undo/redo, component properties, the 2D–3D viewport and the interface canvas in the editor. Run, build and clean through the CLI. It is not part of a packaged game. Authored resources must load in the runtime through the same content model.

## Default locations

On Linux, preferences default to `${XDG_CONFIG_HOME:-$HOME/.config}/bluelava/<game>/preferences`. A game that declares a `saves` persistence scope gets `${XDG_DATA_HOME:-$HOME/.local/share}/bluelava/<game>/saves` unless `--save-store` already supplies `saves`. On Windows the equivalent roots are `%APPDATA%` for preferences and `%LOCALAPPDATA%` for saves, each followed by `bluelava/<game>/`. Installed content stays read-only. Preferences and saves are separate databases.

Packaged applications must run without Bazel, a compiler, or a Designer install. Do not ship unused capability libraries just because they exist in the repository.

## SDK distributions

Use the release configuration and `tools/package-release.py` with the inputs in `.github/workflows/release.yml`. Package the SDK, Designer, Player, Server, Server Admin and CLI separately. The SDK layout combines them with Classic Chess, the 3D Platformer and Causal Horizon. Keep development tools out of production bundles. Preserve third-party notices when staging libraries and workers.

Executable discovery starts in `bin/`. Installed resources are in `share/bluelava/resources/` beside the SDK's `VERSION` marker. Preserve explicit, environment, runfiles and game bundle precedence. Windows DLLs belong beside executables. Linux shared libraries and workers use `lib/` and `libexec/`.

Verify extracted archives away from Bazel. Only version tags publish after both platform jobs pass. The release tag, module and engine versions must agree. See `project.md` for the package map.
