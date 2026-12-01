# Troubleshooting

## API and build compatibility

### `engines.openidea "…" does not match this IDE's plugin API`

Lower the manifest requirement or update the IDE. Use the lowest API covering the features actually used.

### `the component was built for plugin API 1.x, newer than this IDE's 1.y: update OpenIDEA`

Rebuild with the SDK tag of the oldest IDE to support. Do not build release packages from OpenIDEA `main`.

### `… is new in plugin API 1.x: set engines.openidea to "^1.x"`

Raise `engines.openidea`. Common thresholds: icon 1.2, `net.http`/`ipc`/`ide.commands` 1.4, `description-file` 1.18.

### `Error::Denied("…")`

Declare the capability and handle user denial. Optional capabilities can be rejected individually.

### `Error::Stale`

The editor document changed after it was read. Re-read or use the API that retries automatically.

### Command times out after 5 seconds

Move long work into `host::begin_task` and report progress.

### Editor provider result invisible

Provider results over 50 ms may be dropped and over 500 ms interrupted. Cache or precompute.

## Manifest and icons

### `icon is new in plugin API 1.2`

Set:

```toml
engines.openidea = "^1.2"
```

### `icon.png: not UTF-8 text`

OpenIDEA reads plugin icons as UTF-8 SVG text. Replace PNG with SVG and point `icon` / `icon-dark` at the SVG files.

- 16x16 viewBox.
- No scripts, external references, or `foreignObject`.
- Keep each file under 16 KiB.

## Package

### `oiplugin is not an OpenIDEA plugin: no plugin.toml`

The zip lacks the manifest. Add `plugin.toml` to both the archive and the BLAKE3 digest.

This happens when a custom packer hashes/zips only contribution files. Licence and README are zipped but not hashed. Manifest and contribution files are hashed.

### Signature verification fails

Check:

- Signed message uses the exact prefix `openidea-plugin/1`.
- Message contains id, version, and digest on separate lines.
- Digest includes `plugin.toml`.
- Digest uses sorted relative paths with `/` separators.
- Key file is the 32-byte Ed25519 seed in base64, not a PEM file.
- Publisher prefix matches the plugin id prefix.

## Git and GitHub

### `ssh: connect to host github.com port 22: Connection refused`

Prefer HTTPS:

```sh
git remote set-url origin https://github.com/<owner>/<repo>.git
```

Alternative SSH over 443:

```sshconfig
Host github.com
  HostName ssh.github.com
  Port 443
  User git
```

SSH still requires the public key to be registered on GitHub. Verify with:

```sh
curl https://api.github.com/users/<user>/keys
```

### `Updates were rejected because the remote contains work`

```sh
git pull --rebase origin main
git push origin main
```

Resolve add/add conflicts deliberately:

- For `LICENSE`, preserve both copyright lines when upstream and port licences both apply.
- For `README.md`, keep the useful project README rather than the registry stub.

### Accidentally closed a PR

Open the PR and click **Reopen pull request**. Commits and CI history remain.

### PR description shows template comments

Replace the entire body with the prepared PR body. The first line should be `## What changed`.

## CLI build on Windows

- Release assets provide `openidea-plugin-linux-x86_64.gz` but no Windows CLI.
- Windows portable IDE zip does not include the CLI.
- `cargo install --git ... ide-host --bin openidea-plugin` compiles a large workspace.
- Git Bash can pick `/usr/bin/link`, breaking MSVC linking. Run cargo from PowerShell with MSVC `bin` first in `PATH`.
- Building the full CLI can take a long time or stall. Prefer the documented fallback packer when only packaging is needed.

## Marketplace CI

### Package rebuilt after PR submission

Update both the registry TOML and the PR body with the new SHA-256. Push to the fork. CI reruns.

### Review status

New publishers and new plugins require maintainer review. Passing CI is necessary but not sufficient for listing.
