#!/usr/bin/env python3
"""Build and self-verify a signed OpenIDEA .oiplugin package.

Fallback for environments without openidea-plugin CLI. It mirrors the package
format in ide-extension/src/package.rs: BLAKE3 over referenced files plus
plugin.toml, Ed25519 over `openidea-plugin/1\\n{id}\\n{version}\\n{digest}`.
"""
import argparse
import base64
import hashlib
import json
import tomllib
import zipfile
from pathlib import Path
from typing import Iterable

import blake3
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

MANIFEST = "plugin.toml"
SIGNATURE = "SIGNATURE.json"
EXTRA_FILES = ("LICENSE", "LICENSE.md", "LICENSE.txt", "NOTICE", "NOTICE.md", "COPYING", "README.md")


def manifest_paths(root: Path, manifest: dict) -> list[Path]:
    paths: list[Path] = []

    def add(value: object) -> None:
        if isinstance(value, str) and value:
            paths.append(Path(value))

    add(manifest.get("wasm"))
    add(manifest.get("icon"))
    add(manifest.get("icon-dark"))
    add(manifest.get("description-file"))
    add(manifest.get("change-notes-file"))

    contributes = manifest.get("contributes", {})
    if not isinstance(contributes, dict):
        return paths

    for declaration in contributes.get("themes", []) or []:
        if isinstance(declaration, dict):
            add(declaration.get("path"))
            add(declaration.get("editor-scheme"))

    for key in ("languages", "code-snippets", "debuggers"):
        for declaration in contributes.get(key, []) or []:
            if isinstance(declaration, dict):
                add(declaration.get("path"))

    # Icon themes: the theme file plus every SVG it references.
    for declaration in contributes.get("iconThemes", []) or []:
        if not isinstance(declaration, dict):
            continue
        theme_rel = declaration.get("path")
        add(theme_rel)
        if not isinstance(theme_rel, str) or not theme_rel:
            continue
        theme_path = root / theme_rel
        if not theme_path.is_file():
            continue
        theme = json.loads(theme_path.read_text(encoding="utf-8"))
        for definition in (theme.get("iconDefinitions") or {}).values():
            if isinstance(definition, str):
                add(definition)
            elif isinstance(definition, dict):
                for value in definition.values():
                    add(value)

    # fileIcons: per-plugin icons for its own file types.
    for declaration in contributes.get("fileIcons", []) or []:
        if isinstance(declaration, dict):
            add(declaration.get("icon"))
            add(declaration.get("iconDark"))

    return paths


def normalize(rel: Path) -> str:
    return "/".join(rel.parts)


def digest_files(root: Path, files: Iterable[Path]) -> str:
    hasher = blake3.blake3()
    for rel in sorted(set(files), key=normalize):
        path = root / rel
        if not path.is_file():
            raise SystemExit(f"missing referenced file: {rel}")
        hasher.update(normalize(rel).encode("utf-8"))
        hasher.update(b"\x00")
        hasher.update(path.read_bytes())
        hasher.update(b"\x00")
    return hasher.hexdigest()


def read_key(path: Path) -> Ed25519PrivateKey:
    seed = base64.b64decode(path.read_text(encoding="ascii").strip())
    if len(seed) != 32:
        raise SystemExit("key file must contain a base64 32-byte Ed25519 seed")
    return Ed25519PrivateKey.from_private_bytes(seed)


def verify_signature(signature: dict, plugin_id: str, version: str, digest: str) -> None:
    message = f"openidea-plugin/1\n{plugin_id}\n{version}\n{digest}".encode("utf-8")
    key = base64.b64decode(signature["key"])
    sig = base64.b64decode(signature["signature"])
    Ed25519PublicKey.from_public_bytes(key).verify(sig, message)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("plugin_dir", type=Path)
    parser.add_argument("--key", type=Path, required=True)
    parser.add_argument("--publisher", required=True)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    root = args.plugin_dir.resolve()
    manifest_path = root / MANIFEST
    if not manifest_path.is_file():
        raise SystemExit(f"missing {MANIFEST}")

    manifest = tomllib.loads(manifest_path.read_text(encoding="utf-8"))
    plugin_id = manifest["id"]
    version = manifest["version"]
    if not plugin_id.startswith(args.publisher + "."):
        raise SystemExit(f"publisher {args.publisher!r} cannot sign {plugin_id!r}")

    referenced = manifest_paths(root, manifest)
    digest_set = set(referenced) | {Path(MANIFEST)}
    digest = digest_files(root, digest_set)

    private = read_key(args.key)
    public = private.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )
    message = f"openidea-plugin/1\n{plugin_id}\n{version}\n{digest}".encode("utf-8")
    signature = {
        "publisher": args.publisher,
        "key": base64.b64encode(public).decode("ascii"),
        "signature": base64.b64encode(private.sign(message)).decode("ascii"),
    }

    zip_files = set(digest_set)
    zip_files.update(
        Path(name) for name in EXTRA_FILES if (root / name).is_file()
    )

    out = args.out or Path(f"{plugin_id}-{version}.oiplugin")
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as package:
        for rel in sorted(zip_files, key=normalize):
            package.write(root / rel, normalize(rel))
        package.writestr(SIGNATURE, json.dumps(signature, indent=2) + "\n")

    with zipfile.ZipFile(out) as package:
        written = json.loads(package.read(SIGNATURE))
    verify_signature(written, plugin_id, version, digest)

    payload = out.read_bytes()
    print(f"package: {out}")
    print(f"digest: {digest}")
    print(f"public key: {signature['key']}")
    print(f"sha256: {hashlib.sha256(payload).hexdigest()}")
    print(f"bytes: {len(payload)}")
    print("signature: valid")


if __name__ == "__main__":
    main()
