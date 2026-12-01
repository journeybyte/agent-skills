# Publishing to the OpenIDEA marketplace

## Flow

1. Public source repository under an open-source licence.
2. Signed `.oiplugin` attached to a GitHub Release.
3. PR to `l0ng-ai/openidea-plugins` adds publisher and plugin entries.
4. Registry CI validates the package and publishes `index.json`.
5. OpenIDEA release workflow merges community index into the default marketplace within about one hour.

IDE reads the index daily. Users can force a rescan from Settings > Plugins gear menu.

## Publisher entry

Path: `publishers/<publisher>.toml`

```toml
name = "journeybyte"
owners = ["journeybyte"]
keys = ["<base64 public key>"]
revoked-keys = []
```

`owners` contains GitHub accounts allowed to update the publisher and plugin entries.

## Plugin entry

Path: `plugins/<publisher>.<name>.toml`

```toml
repository = "https://github.com/journeybyte/openidea-dracula"

[[versions]]
version = "1.0.0"
package = "https://github.com/journeybyte/openidea-dracula/releases/download/v1.0.0/journeybyte.dracula-theme-1.0.0.oiplugin"
sha256 = "<SHA-256 of the signed package>"
```

Optional:

```toml
suggest = ["pom.xml", "build.gradle", "build.gradle.kts"]
```

A new version adds another `[[versions]]` table. Keep older versions that older IDEs still need.

## GitHub Release

- Tag: `v<version>`.
- Title: `v<version>`.
- Attach the signed `.oiplugin`.
- Body should mention plugin id, themes, capabilities, and SHA-256.
- Verify the asset URL with a HEAD request.

## PR requirements

- New publisher and new plugin receive maintainer review.
- Version updates need passing checks and owner verification.
- Public source repository under open-source licence.
- Package must be built from that source.
- README must explain what the plugin does and why any high-risk capability is needed.
- No obfuscated or minified code that is not built from source.
- CI downloads the package, checks SHA-256, runs `openidea-plugin check` against the latest OpenIDEA release, and verifies the signature.

## PR template

Use `assets/PR_body.md.tmpl`. Title format:

```text
Add <publisher>.<name> <version> and <publisher> publisher
```

Omit the publisher part for later versions.

## Update a package after CI failure

If a package is rebuilt, its SHA-256 changes.

1. Replace the GitHub Release asset or add a new version. Never silently change an already published version if users may have downloaded it.
2. Update `sha256` in `plugins/<id>.toml`.
3. Update the SHA-256 in the PR body.
4. Push a new commit to the fork. PR CI reruns automatically.
