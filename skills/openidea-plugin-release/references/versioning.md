# API versioning

## Two different versions exist

1. `engines.openidea` in `plugin.toml` declares which manifest API the plugin requires.
2. WASM components have an API determined by the SDK / WIT version used at build time.

Both must work with the target IDE.

## Declare the lowest sufficient manifest version

```toml
engines.openidea = "^1.2"
```

Choose the lowest version that covers used features:

| Feature | Minimum API |
|---|---|
| `icon`, `viewItem.context` menus | 1.2 |
| `project.write`, `fs.write:`, `on-event:files-changed`, endpoints, marker icons, commit checks, settings pages/groups/arrays, semantic tokens, diagnostics, hover, inlay hints, view groups/when/header, services views, file template variables | 1.3 |
| `net.http:`, `ipc:`, `ide.commands`, database sources, several lifecycle events, run configurations, snippets, MCP tools, command icons, run detectors with framework | 1.4 |
| `net:ask` | 1.5 |
| `on-event:websocket-ready`, background WebSocket | 1.6 |
| `description-file`, `change-notes-file`, project-closed, watched-files-changed, overlays, dialogs, run-anything, run detectors | 1.18 |
| Capability purpose explanations | 1.19 |

If a manifest uses a feature while claiming compatibility with older API, `openidea-plugin check` and installation both fail.

## Component API

`check` prints the component API:

```text
code: dist/plugin.wasm (…, plugin API 1.4)
```

The value is the highest `openidea:plugin/*` interface version imported or exported by the component. The IDE rejects components whose major version differs or whose minor version is newer than the IDE implements.

Build against the SDK tag of the oldest IDE version to support. `openidea-plugin new` pins the SDK to the CLI release tag. A component built from `main` uses unreleased APIs and will not load in released IDEs.

## Marketplace index versions

Each registry version records the engine requirement narrowed by the component API, for example `^1.0, ^1.4`. A plugin may list multiple versions. Each IDE installs the newest version it can load. Keep older versions needed by older IDEs.

## Compatibility guarantees

Published 1.x APIs only add host interfaces and functions. Published types, record fields, enum variants, function signatures, and plugin exports do not change incompatibly. New plugin-side features use new interfaces or optional worlds.
