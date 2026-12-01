#!/usr/bin/env python3
"""Fetch official OpenIDEA plugin docs with Scrapling FetcherSession."""
import argparse
from pathlib import Path

from scrapling.fetchers import FetcherSession

URLS = {
    "quickstart": "https://openidea.sh/zh/plugins/quickstart",
    "manifest": "https://openidea.sh/zh/plugins/manifest",
    "testing": "https://openidea.sh/zh/plugins/testing",
    "themes": "https://openidea.sh/zh/plugins/guides/themes",
    "versioning": "https://openidea.sh/zh/plugins/versioning",
    "capabilities": "https://openidea.sh/zh/plugins/capabilities",
    "packaging": "https://openidea.sh/zh/plugins/publishing/packaging",
    "marketplace": "https://openidea.sh/zh/plugins/publishing/marketplace",
    "policy": "https://openidea.sh/zh/plugins/publishing/policy",
    "self-hosted": "https://openidea.sh/zh/plugins/publishing/self-hosted",
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True, help="Output directory")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    with FetcherSession(impersonate="chrome") as session:
        for name, url in URLS.items():
            page = session.get(url, stealthy_headers=True)
            text = page.get_all_text(separator="\n") if hasattr(page, "get_all_text") else page.text
            (args.out / f"{name}.txt").write_text(text, encoding="utf-8")
            print(f"{name}: HTTP {page.status}, {len(text)} chars")


if __name__ == "__main__":
    main()
