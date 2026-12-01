#!/usr/bin/env python3
"""Generate an OpenIDEA publisher key (base64 32-byte Ed25519 seed)."""
import argparse
import base64
import os
from pathlib import Path

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("key_file", type=Path, help="Output key file; must not exist")
    args = parser.parse_args()

    if args.key_file.exists():
        raise SystemExit(f"{args.key_file} exists; refusing to overwrite")

    seed = os.urandom(32)
    private = Ed25519PrivateKey.from_private_bytes(seed)
    public = private.public_key().public_bytes(
        serialization.Encoding.Raw, serialization.PublicFormat.Raw
    )

    args.key_file.parent.mkdir(parents=True, exist_ok=True)
    args.key_file.write_text(base64.b64encode(seed).decode("ascii") + "\n", encoding="ascii")
    try:
        args.key_file.chmod(0o600)
    except OSError:
        pass

    print(f"public key: {base64.b64encode(public).decode('ascii')}")
    print(f"key file: {args.key_file}")
    print("Keep the key file secret; never commit it.")


if __name__ == "__main__":
    main()
