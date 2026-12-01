# Manifest and testing

## Manifest top-level fields

- Required: `id`, `name`, `version`, `engines.openidea`.
- Optional: `description`, `description-file`, `authors`, `homepage`, `license`, `change-notes`, `change-notes-file`, `categories`, `icon`, `icon-dark`, `wasm`, `activation`, `[capabilities]`, `[contributes]`.
- Unknown top-level fields fail validation.
- All paths are relative to the package root and cannot leave it.

`id` segments match `[a-z0-9][a-z0-9_-]*`, total length <= 64. The first segment is the publisher namespace.

`description-file` and `change-notes-file` are Markdown files under 256 KiB and require API 1.18. Localized companions use `<stem>.<tag>.<ext>`, for example `description.zh-CN.md`.

## Categories

Allowed: `languages`, `themes`, `icon-themes`, `linters`, `vcs`, `ai`, `frameworks`, `tools`, `other`.

At most three are used. Unknown categories and categories after the first three are ignored with a `check` warning. Without `categories`, theme/icon-theme/language plugins are classified automatically; others fall into `other`.

## Activation

`activation` requires `wasm`. With no activation, code loads on first command.

Events include `on-command:<id>`, `on-command:*`, `on-language:<id>`, `on-file:<glob>`, `on-view:<id>`, `on-schedule:<secs>`, `on-event:<kind>`, and `on-startup-finished`. Duplicate events fail.

Some events require newer APIs, such as `on-event:files-changed` at 1.3 and `project-closed` at 1.18.

## Capabilities

```toml
[capabilities]
required = ["project.read", "process:checkstyle"]
optional = ["net:api.openai.com", "secrets"]
```

- `required` capabilities are approved as a group at install time.
- `optional` capabilities can be denied individually. Plugin code must handle `Error::Denied`.
- High-risk capabilities include `process:`, `fs.read:`, `fs.write:`, `ipc:`, `ide.commands`, network scopes, and secrets.
- API 1.19 supports capability purpose explanations.
- Project plugins require a trusted project.

## Contributions

Contributions are tables or table arrays under `[contributes]`. They become active when the plugin is enabled, before code loads.

Common contribution points: `commands`, `menus`, `keymaps`, `statusBar`, `settings`, `secrets`, `providers`, `views`, `customEditors`, `fileIcons`, `themes`, `iconThemes`, `languages`, `snippets`, `mcpTools`.

Entry ids match `[a-z0-9][a-z0-9._-]*`, length <= 64. Menus, keymaps, and status-bar items may only reference commands declared by the plugin.

## Translations

No manifest declaration is needed. Put `locales/<tag>.json` in the package:

```json
{ "Count Words": "Count words in the editor" }
```

IDE applies translations to description, change notes, declared titles/categories/tags/tooltips, and view text. Runtime-generated strings are not translated automatically; use `host::locale()` in code.

## Testing WASM code with MockHost

`cargo test` runs against the SDK mock host, not the IDE.

MockHost can:

- restrict capabilities and return `Error::Denied`;
- maintain versioned editor documents and detect `Error::Stale`;
- add project files, directories, settings, locale, VCS state, and symbols;
- record notifications, status items, storage, subscriptions, tasks, fetches, logs, diagnostics, opened locations, terminals, and run targets;
- preset prompts, HTTP responses, and process output.

## `openidea-plugin check`

Run on folders and packages:

```sh
openidea-plugin check
openidea-plugin check path/to/plugin
openidea-plugin check acme.tools-1.0.0.oiplugin
```

It validates:

- manifest fields and all contributions;
- SVG sanitization;
- locale files;
- WASM component imports, exports, signatures, and plugin world;
- API compatibility.

It prints code size, API version, categories, activation events, contributions, and each capability with risk level.

## Logs and diagnostics

- `host::log(level, message)` writes plugin-tagged IDE logs.
- `eprintln!` also goes to logs; panics appear with crash details.
- Debug and trace logs require launching with `RUST_LOG=info,ide_plugin=trace`.
- Open the log directory from Help > Show Logs in Files / Explorer / File Manager.
- Settings > Plugins shows plugin status, failure reason, p95 latency, crashes, timed-out editor results, and idle evictions.

## Common runtime limits

- Commands time out after 5 seconds. Use `host::begin_task` for long work.
- Provider results over 50 ms are dropped; over 500 ms are interrupted. Cache results.
- A plugin that crashes three times is marked Failed. Fix, rebuild, then Restart or Reload from disk.
