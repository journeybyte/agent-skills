#!/usr/bin/env python3
"""Create or update a GitHub Release asset using cached Git credentials.

The token is read from `git credential fill` and is never printed.
External changes require --confirm.
"""
import argparse
import hashlib
import json
import ssl
import subprocess
import urllib.error
import urllib.request
from pathlib import Path


def get_token() -> str:
    proc = subprocess.run(
        ["git", "credential", "fill"],
        input="protocol=https\nhost=github.com\n\n",
        text=True,
        capture_output=True,
        check=True,
    )
    credential = dict(
        line.split("=", 1) for line in proc.stdout.splitlines() if "=" in line
    )
    token = credential.get("password", "")
    if not token:
        raise SystemExit("no cached GitHub credential found")
    return token


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--owner", required=True)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--tag", required=True, help="Release tag, e.g. v1.0.0")
    parser.add_argument("--asset", type=Path, required=True)
    parser.add_argument("--body-file", type=Path, default=None)
    parser.add_argument("--target-commitish", default="main")
    parser.add_argument(
        "--replace",
        action="store_true",
        help="Delete an existing asset with the same name before upload",
    )
    parser.add_argument(
        "--confirm",
        action="store_true",
        help="Required confirmation for external changes",
    )
    args = parser.parse_args()

    if not args.confirm:
        raise SystemExit("refusing external change without --confirm")
    if not args.asset.is_file():
        raise SystemExit(f"asset not found: {args.asset}")

    token = get_token()
    headers = {
        "Authorization": f"token {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "openidea-plugin-release",
    }
    context = ssl.create_default_context()

    def request(url: str, method: str = "GET", data: object = None, raw: bytes | None = None,
                content_type: str = "application/json") -> object | None:
        request_headers = dict(headers)
        body = None
        if data is not None:
            body = json.dumps(data).encode("utf-8")
        elif raw is not None:
            body = raw
        if body is not None:
            request_headers["Content-Type"] = content_type
        req = urllib.request.Request(url, data=body, headers=request_headers, method=method)
        with urllib.request.urlopen(req, timeout=120, context=context) as response:
            payload = response.read()
        return json.loads(payload) if payload else None

    base = f"https://api.github.com/repos/{args.owner}/{args.repo}"
    releases = request(f"{base}/releases") or []
    release = next((item for item in releases if item.get("tag_name") == args.tag), None)

    body = ""
    if args.body_file:
        body = args.body_file.read_text(encoding="utf-8")

    if release is None:
        release = request(
            f"{base}/releases",
            method="POST",
            data={
                "tag_name": args.tag,
                "name": args.tag,
                "body": body,
                "target_commitish": args.target_commitish,
                "draft": False,
                "prerelease": False,
                "generate_release_notes": False,
            },
        )
        print(f"release created: {release['html_url']}")
    else:
        print(f"release exists: {release['html_url']}")

    name = args.asset.name
    existing = [item for item in release.get("assets", []) if item.get("name") == name]
    if existing and not args.replace:
        print(f"asset exists: {existing[0]['browser_download_url']}")
        return
    if existing:
        for item in existing:
            request(f"{base}/releases/assets/{item['id']}", method="DELETE")
        print(f"deleted existing asset: {name}")

    upload_url = (
        f"https://uploads.github.com/repos/{args.owner}/{args.repo}/releases/"
        f"{release['id']}/assets?name={name}"
    )
    asset = request(
        upload_url,
        method="POST",
        raw=args.asset.read_bytes(),
        content_type="application/octet-stream",
    )
    checksum = hashlib.sha256(args.asset.read_bytes()).hexdigest()
    print(f"asset uploaded: {asset['browser_download_url']}")
    print(f"sha256: {checksum}")


if __name__ == "__main__":
    main()
