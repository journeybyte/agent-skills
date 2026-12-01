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

## Plugin version cadence

Three numbers get confused; only the first is a release concern:

| Number | Lives in | Changes when |
|---|---|---|
| Plugin version | `plugin.toml` `version` | A release is actually published |
| Manifest API | `plugin.toml` `engines.openidea` | The plugin starts using a newer manifest feature |
| Component API | built `.wasm` | The SDK tag changes |

### Do not bump while iterating

Editing files is not a release. Change the theme JSON, the generator, the README, commit them — leave `version` untouched. A data-only plugin takes effect by reloading:

```text
Settings > Plugins > Reload Plugins        # themes and icon themes need no build
openidea-plugin link .                     # or keep the folder linked during development
```

Bumping the version to force a reload is the usual mistake: it turns one release into `1.0.1 → 1.0.2 → 1.0.3` for a single round of feedback, and every one of those numbers ends up in the git history, the package filenames, and the user's plugin directory.

### Bump once, and jump if you like

When the user asks to release:

1. Pick one number above the published one. `1.0.1` for a fix, `1.1.0` for a feature batch, `2.0.0` for a break. Skipping `1.0.2`, `1.0.3` is fine and keeps the grid clean.
2. Write `change-notes` for the whole accumulated batch, not for the last edit.
3. Package, sign, tag `v<version>`, then update the registry entry.

Only one version should sit above the published one at any time.

### Undoing a premature bump

If extra versions were pushed but nothing was released (no GitHub Release, no registry entry), collapse them:

```sh
git log --oneline -5              # find the last released commit
git reset --soft <released-sha>   # keeps the working tree, drops the commits
# set plugin.toml back to <released>+1, rewrite change-notes for the whole batch
git add -A && git commit -m "feat: …"
git push --force-with-lease origin main
```

Delete the now-orphaned packages from the build output so nobody installs them. A released version is immutable: once a tag, Release, or registry entry exists, move forward instead of rewriting it.
