# OpenIDEA plugin development

## Data-only theme plugin

A theme plugin has no WebAssembly, no capabilities, and no build step.

```text
my-theme/
├── plugin.toml
├── LICENSE
├── README.md
├── icons/
│   ├── icon.svg
│   └── icon_dark.svg
└── themes/
    ├── my-theme.theme.json
    └── my-theme.scheme.json
```

## Manifest example

```toml
id = "journeybyte.dracula-theme"
name = "Dracula Theme"
version = "1.0.0"
description = "Dracula and Dracula Theme Soft for OpenIDEA."
authors = ["Dracula Theme contributors", "OpenIDEA port"]
license = "MIT"
icon = "icons/icon.svg"
icon-dark = "icons/icon_dark.svg"
engines.openidea = "^1.2"
categories = ["themes"]

[[contributes.themes]]
path = "themes/dracula.theme.json"
editor-scheme = "themes/dracula.scheme.json"

[[contributes.themes]]
path = "themes/dracula-soft.theme.json"
editor-scheme = "themes/dracula-soft.scheme.json"
```

Rules:

- `id` must be `<publisher>.<name>`. The marketplace publisher owns that prefix.
- `icon` requires plugin API 1.2. `engines.openidea = "^1.2"` or newer.
- Icons are SVG text, not PNG. Keep each under 16 KiB.
- `categories` accepts up to three values: `languages`, `themes`, `icon-themes`, `linters`, `vcs`, `ai`, `frameworks`, `tools`, `other`.
- A theme contribution without `categories` is classified as `themes`.

## Theme files

`*.theme.json` holds UI tokens. `*.scheme.json` holds syntax, editor, ANSI, and terminal ANSI tokens. The scheme merges over the UI theme and wins on duplicate tokens.

```jsonc
{
  "id": "dracula",
  "name": "Dracula Theme",
  "kind": "dark",
  "tokens": {
    "--bg-app": "#282a36",
    "--accent": "#bd93f9"
  }
}
```

Scheme files only need `name` and `tokens`.

Comments are allowed. For strict JSON parsing, strip `//` and `/* */` comments outside strings.

## VS Code theme porting

VS Code theme files contain `type`, `colors`, and `tokenColors`.

Set `kind` from `type`, usually `dark`.

Representative `colors` mapping:

| OpenIDEA token | VS Code key |
|---|---|
| `--bg-frame` | `titleBar.activeBackground`, `activityBar.background` |
| `--bg-island`, `--bg-app` | `editor.background`, `sideBar.background` |
| `--bg-elev` | `sideBarSectionHeader.background`, `editorGroupHeader.tabsBackground` |
| `--bg-popup`, `--border-popup` | `editorWidget.background`, `editorWidget.border` |
| `--bg-hover` | `list.hoverBackground` |
| `--bg-selected` | `list.activeSelectionBackground` |
| `--border` | `panel.border`, `sideBar.border` |
| `--fg` | `foreground`, `sideBar.foreground` |
| `--accent` | `button.background`, or a palette-derived accent |
| `--link` | `textLink.foreground` |
| `--bg-input`, `--bg-field` | `input.background` |
| `--caret` | `editorCursor.foreground` |
| `--bg-current-line` | `editor.lineHighlightBackground` |
| `--bg-editor-selection` | `editor.selectionBackground` |
| `--fg-line-number` | `editorLineNumber.foreground` |
| `--ansi-*` | `terminal.ansiBlack` through `terminal.ansiBrightWhite` |

Representative TextMate scope mapping:

| OpenIDEA token | Scope |
|---|---|
| `--syn-keyword` | `keyword`, `storage.type`, `storage.modifier` |
| `--syn-string` | `string` |
| `--syn-escape` | `constant.character.escape` |
| `--syn-number` | `constant.numeric` |
| `--syn-comment` | `comment` |
| `--syn-doc-comment` | `comment.block.documentation` |
| `--syn-function` | `entity.name.function` |
| `--syn-function-call` | `meta.function-call` |
| `--syn-type` | `entity.name.type`, `entity.name.class` |
| `--syn-param` | `variable.parameter` |
| `--syn-builtin` | `support.function`, `support.variable` |
| `--syn-regexp` | `string.regexp` |
| `--syn-tag` | `entity.name.tag` |
| `--syn-attribute` | `entity.other.attribute-name` |
| `--syn-invalid` | `invalid` |

Map `fontStyle: "italic"` on comments to `"--syn-comment-style": "italic"`.

Preserve upstream licence text. If merging copyright lines, keep both upstream and port owners.

## Structural checks without the CLI

- Parse `plugin.toml` with `tomllib`.
- Confirm every `path` and `editor-scheme` exists.
- Confirm icon files are valid UTF-8 and parse as XML.
- Confirm every theme JSON has `id`, `name`, `kind`, and non-empty `tokens`.
- Confirm no token value contains `url(`, `image(`, `;`, braces, angle brackets, or backslashes.
- For reference-grade ports, assert the expected token set does not change when upstream files are replaced.

## Local install and dev loop

- Settings > Plugins > gear > Install Plugin from Disk, select the plugin folder.
- Or install from a package file: `plugin.toml`, folder zip, or `.oiplugin`.
- CLI dev loop:
  - `openidea-plugin link` writes the folder into `links.json` under the IDE plugins directory.
  - `openidea-plugin links` lists linked folders.
  - `openidea-plugin unlink` removes a link.
  - `$OPENIDEA_PLUGINS_DIR` overrides the plugins directory; otherwise use app data `ai.l0ng.openidea/plugins`.
- Code plugin edit loop: modify source, run `openidea-plugin build`, then click Reload from disk in Settings > Plugins or run Reload Plugins.
- Data-only theme edit loop: modify JSON, then Reload Plugins; no build is needed.
- Folder shortcut without CLI: put the folder under `<project>/.openidea/plugins/<plugin-id>/` in a trusted project.
- Apply from Settings > Plugins or Settings > Appearance > Theme.
- Use Default Theme to revert.
- Linked plugins appear under “linked for development” and require authorization. If missing, open or refresh Settings > Plugins, run `openidea-plugin links`, and confirm `$OPENIDEA_PLUGINS_DIR` points to the running IDE.
