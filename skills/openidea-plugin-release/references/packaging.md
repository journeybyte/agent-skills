# Packaging and signing

## Official CLI path

```sh
openidea-plugin keygen journeybyte.key
openidea-plugin check .
openidea-plugin pack . --key journeybyte.key --publisher journeybyte
openidea-plugin check journeybyte.dracula-theme-1.0.0.oiplugin
```

`pack` creates `<id>-<version>.oiplugin`, runs `check`, collects manifest-referenced files, adds `LICENSE` and `README.md` when present, and writes `SIGNATURE.json` when `--key` and `--publisher` are supplied.

Use the CLI whenever possible. On Windows, no Windows CLI binary is attached to releases. Building `ide-host` from source requires Rust, MSVC build tools, and a long compile.

## Package contents

A valid `.oiplugin` is a zip containing:

```text
plugin.toml
<contribution-referenced theme/icon/language/wasm files>
LICENSE            # when present
README.md          # when present
SIGNATURE.json     # when signed
```

A missing `plugin.toml` causes:

```text
not an OpenIDEA plugin: no plugin.toml at its root or in its only folder
```

## Digest algorithm

Implementations must match `ide-extension/src/package.rs`.

1. Build `files` from every manifest-referenced file.
2. Append `plugin.toml`.
3. Sort and deduplicate by relative path.
4. For each file, update BLAKE3 with:
   - relative path using `/` separators,
   - byte `0x00`,
   - raw file bytes,
   - byte `0x00`.
5. Hex-encode the final BLAKE3 hash.

Exclude `LICENSE`, `README.md`, and `SIGNATURE.json` from the digest.

## Signature algorithm

Key file format: base64 of a 32-byte Ed25519 seed.

Public key format: base64 of the 32-byte Ed25519 verifying key.

Signed message:

```text
openidea-plugin/1
<plugin id>
<version>
<package digest>
```

`SIGNATURE.json`:

```json
{
  "publisher": "journeybyte",
  "key": "<base64 public key>",
  "signature": "<base64 Ed25519 signature>"
}
```

The publisher must own the plugin id prefix. Publisher `journeybyte` can sign `journeybyte.*` only.

## Fallback scripts

Dependencies:

```sh
python -m pip install --user cryptography blake3
```

Generate a key:

```sh
python scripts/keygen_openidea.py journeybyte.key
```

Pack and verify:

```sh
python scripts/pack_openidea.py path/to/plugin \
  --key journeybyte.key \
  --publisher journeybyte \
  --out journeybyte.dracula-theme-1.0.0.oiplugin
```

The packer prints BLAKE3 digest, package SHA-256, public key, and size. It self-verifies the signature after writing.

Keep the private key outside the plugin repository. Add it to `.gitignore` if it must live nearby.
