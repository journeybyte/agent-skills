# Icon themes (file and folder icons)

Data-only extension point: `contributes.iconThemes`. No wasm, no capabilities, no build step.

Checked against `crates/ide-host/src/plugins/icons.rs` (OpenIDEA v0.1.56).

## Manifest

```toml
engines.openidea = "^1.2"          # ^1.0 works; 1.2 needed once you set icon / icon-dark
categories = ["icon-themes"]       # marketplace category, not "themes"

[[contributes.iconThemes]]
id = "material"                    # a-z0-9._-, starts with letter/digit, <= 64 chars
label = "Material Icon Theme"
path = "icons/theme.json"
```

One plugin may contribute several icon themes. After install the user picks it under
Settings › Plugins (button **Apply** next to the icon theme) or under
Settings › Appearance & Behavior › Appearance › File icon theme. **Use Default Icons** reverts.

## theme.json

```json
{
  "iconDefinitions": { "rust": "icons/rust.svg", "folder-src": "icons/folder-src.svg" },
  "file": "file",
  "folder": "folder",
  "folderExpanded": "folder-open",
  "fileExtensions": { "rs": "rust", "d.ts": "typescript-def" },
  "fileNames": { "cargo.toml": "cargo" },
  "folderNames": { "src": "folder-src" }
}
```

`iconDefinitions` values are either a path string or `{ "light": "…", "dark": "…" }`.
Paths are relative to the package root and must stay inside it.

Matching order: full file name → longest extension (`a.test.ts` tries `test.ts`, then `ts`)
→ `file`. Folders: name → `folder` / `folderExpanded`. Names are case-insensitive.
Folders with a special role (source root, excluded, module) keep the built-in icon.

### Accepted fields (serde `deny_unknown_fields`)

`iconDefinitions`, `file`, `folder`, `folderExpanded`, `folderOpen`, `fileExtensions`,
`fileNames`, `folderNames`, `patterns`, `overrides`, `groups`, `choices`, `accent`, `settings`.

Anything else fails the check. In particular these **VS Code fields do not exist**:
`folderNamesExpanded`, `rootFolderNames`, `rootFolderNamesExpanded`, `rootFolder`,
`rootFolderExpanded`, `languageIds`, `light`, `highContrast`, `hidesExplorerArrows`.

### `patterns`

Ordered regexes, checked before `fileNames` / `fileExtensions`.

```json
{ "pattern": "^.*\\.spec\\.ts$", "icon": "test-ts", "ignoreCase": true }
{ "pattern": "/fixtures/", "icon": "fixture", "path": true, "group": "tests" }
{ "pattern": "^src$", "icon": "folder-src", "target": "folder", "openIcon": "folder-src-open" }
```

`target` is `file` (default) or `folder`; `path: true` matches the whole path instead of the name.
Patterns that can backtrack badly (repeated groups, lookarounds, inline flags, named groups)
are rejected. `openIcon` is the only way to give one folder a custom expanded icon.

### `overrides`, `groups`, `choices`, `accent`, `settings`

- `overrides` replaces built-in icons by name (`chevron-right`, `folder-source`, `symbol-class`, …).
- `groups` are user-toggleable pattern sets (`enabled` = default state); `choices` are variants
  whose `overrides` win over the top-level ones.
- `settings` describes the page shown under Settings › Plugins; `option` must be one of
  `hideFiles`, `hideFolders`, `hideUiIcons`, `hidePsiIcons`, `hollowFolders` (checkbox, `invert`
  means checked = off), `groups`, `choice`, `accent`, `monochrome`, `saturation`, `opacity`,
  `iconSize`, `rowHeight`. Values are stored per theme in `appearance.fileIconThemeOptions`.

## Hard limits

| Limit | Value |
|---|---|
| Icons per theme | 5000 |
| Mappings (extensions + file names + folder names + patterns + overrides) | 20 000 |
| SVG size | 64 KiB each |
| Icon id | `a-z0-9._-`, starts with letter/digit, ≤ 64 chars, **must not end with `_dark`** |
| Mapping keys | non-empty, no `/` or `\` |

`fileExtensions` keys are lowercased with a leading `.` stripped; `fileNames` and
`folderNames` are lowercased. Duplicates after lowercasing silently overwrite.

## SVG sanitisation

Every icon is rewritten at install time with an element/attribute allow-list:

- Allowed elements: `svg g path circle ellipse line polyline polygon rect defs lineargradient
  radialgradient stop clippath mask use symbol pattern text tspan filter fegaussianblur
  feoffset feblend fecolormatrix feflood fecomposite femerge femergenode fedropshadow`.
  `<title>`, `<desc>`, `<metadata>` are dropped with their content; `*:*` prefixed elements
  are dropped too.
- No `<script>`, `<style>`, `<image>`, `<foreignObject>`, DTDs, entities or CDATA.
- No `on*` attributes; no external `href` (only `#id`); `url()` only for local `#fragment`.
- Unknown attributes are an error, so strip editor leftovers (`paint-order`,
  `shape-rendering`, `image-rendering`, `text-rendering`); `xml:*` and `inkscape:*` are
  dropped silently.

`openidea-plugin check` runs exactly this, for the theme file and each SVG.

## Porting a VS Code icon theme

1. Take the published `.vsix`, not the repo: `dist/material-icons.json` is a build artifact.
   ```sh
   curl -L -o mat.vsix "https://marketplace.visualstudio.com/_apis/public/gallery/publishers/PKief/vsextensions/material-icon-theme/5.40.0/vspackage"
   python -c "import gzip,zipfile,io,pathlib;b=gzip.decompress(pathlib.Path('mat.vsix').read_bytes());zipfile.ZipFile(io.BytesIO(b)).extractall('mat')"
   ```
2. Convert `iconPath: "./../icons/x.svg"` to a package-relative `icons/files/x.svg` and copy the SVG.
3. Keep only the accepted fields; drop `folderNamesExpanded`, `light`, `languageIds`, …
4. Drop mapping keys containing `/` — OpenIDEA rejects the whole theme.
5. Sanitise every SVG (see above) and fail the build on any rejected element.
6. Validate before packing: `python tools/validate.py`.

`pack_openidea.py` reads `contributes.iconThemes`, parses `theme.json` and adds every
referenced SVG to both the zip and the BLAKE3 digest. Without that the package fails
`check` with a missing-file error even though the archive looks fine.

## Per-plugin icons for your own file types

If the plugin only needs icons for the file types it introduces, use `fileIcons` instead of a
whole icon theme — those icons show regardless of the user's chosen icon theme:

```toml
[[contributes.fileIcons]]
id = "graphviz"
patterns = ["*.dot", "*.gv"]        # file name globs, no directories
icon = "icons/graphviz.svg"
iconDark = "icons/graphviz_dark.svg"  # optional
```
