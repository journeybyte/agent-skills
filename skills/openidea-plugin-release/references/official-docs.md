# Official documentation sources

Checked 2026-12-01. Pages were fetched with Scrapling `FetcherSession(impersonate="chrome")` and `stealthy_headers=True`; static HTTP fetchers do not need a browser install.

| Topic | URL |
|---|---|
| Quick start | https://openidea.sh/zh/plugins/quickstart |
| Manifest | https://openidea.sh/zh/plugins/manifest |
| Testing and debugging | https://openidea.sh/zh/plugins/testing |
| Themes | https://openidea.sh/zh/plugins/guides/themes |
| API versioning | https://openidea.sh/zh/plugins/versioning |
| Capabilities | https://openidea.sh/zh/plugins/capabilities |
| Packaging and signing | https://openidea.sh/zh/plugins/publishing/packaging |
| Marketplace publishing | https://openidea.sh/zh/plugins/publishing/marketplace |
| Review and security policy | https://openidea.sh/zh/plugins/publishing/policy |
| Self-hosted marketplace | https://openidea.sh/zh/plugins/publishing/self-hosted |
| Documentation index | https://openidea.sh/llms.txt |

## Refresh source snapshots

Install fetcher support:

```sh
python -m pip install --user "scrapling[fetchers]"
```

Run the bundled fetcher:

```sh
python scripts/fetch_openidea_docs.py --out /path/to/openidea-docs
```

The fetcher saves one UTF-8 text file per page. Use it when OpenIDEA release notes or manifest rules change.

## Key deltas captured from the docs

- The CLI install command from quick start accepts `--tag v<version>` to match a released IDE. Building from `main` can create components newer than released IDEs.
- `openidea-plugin build` targets `wasm32-wasip2`, copies output to `dist/plugin.wasm`, and runs `check`.
- `openidea-plugin link` is the documented folder-based dev loop. It writes `links.json` under `$OPENIDEA_PLUGINS_DIR` or app data.
- `openidea-plugin check` validates both folders and packages, including SVG sanitization, locale files, and component API imports.
- Manifest has strict top-level fields; unknown top-level fields fail. Paths must stay inside the package.
- `description-file` and `change-notes-file` require API 1.18. `icon` requires API 1.2.
- Translations live in `locales/<tag>.json` without manifest declarations.
- Component API is determined by the SDK tag used at build time. Keep the component API no newer than the oldest supported IDE.
