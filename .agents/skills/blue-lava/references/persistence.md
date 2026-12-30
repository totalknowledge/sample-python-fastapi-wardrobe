# Persistence, content, and cooking

Core coordinates persistence scopes, schema versions, restore order, and migrations. Storage providers own transactions, durability, and checked close. Do not flush or checkpoint from application code to compensate for a provider. A remote replica must not write the authoritative save.

Optional modules persist their own state through participants and rebuild native resources on restore. Do not serialize Sulfur handles, entity pointers, or other transient runtime values. Use the same type metadata for persistence, scripting, replication, and tools.

## Databases

Installed game content is an embedded Wardrobe database opened read-only, including shared readers when more than one context uses it. User preferences and save games are different databases and different directories. Local applications must not require a Wardrobe server.

Manifests, prefabs, scripts, shaders, cutscenes, input maps, and UI descriptions are Wardrobe records. Bytes such as meshes, audio, and video are ordinary resources. Use singular drawer and resource names. Nested values without `_id` stay embedded. Do not split ordinary fields into extra drawers or stringify objects into JSON columns.

## Cooking

`//cooking` is the GPL library behind `bluelavacli`. It validates a project and writes cooked databases. Production players refuse `--project` and `--dev-trust`. Development players cook to `build/` and can reload while running.

Project sources live under the content layout (`configuration`, `prefab`, `entity`, `script`, `shader`, `domain`, `input`, `ui`, `cutscene`, `component`, `system`, `persistence`, and scene assets). `bluelavacli validate` checks that tree without writing. `bluelavacli clean` removes generated `build` and `bundle` output only.

Script build hooks, when present, run only with `--dev-trust` on a project the user has trusted.

## Saves

A manifest scope whose provider is `saves` needs a writable store. The Player creates the default store when the user did not pass `--save-store saves=PATH`. Save and preference writes stay off the steady-state simulation path. Schema migrations belong to the participant that owns the data.
