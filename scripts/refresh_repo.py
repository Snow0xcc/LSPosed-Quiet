#!/usr/bin/env python3
"""Regenerate repo/modules.json in the legacy OnlineModule[] schema.

Source: LSPosed module site paginated endpoint /module-list/<n>.json
Used by LSPosed-Quiet manager (RepoLoader) which expects the old modules.json format.
"""
import concurrent.futures
import json
import pathlib
import sys
import time
import urllib.request

BASE = "https://modules.lsposed.org/module-list/{}.json"
OUT = pathlib.Path(__file__).resolve().parent.parent / "repo" / "modules.json"


def clean(value):
    """Strip lone surrogates so JSON can always be written as UTF-8."""
    if isinstance(value, str):
        return value.encode("utf-8", "replace").decode("utf-8")
    return value


def fetch(page):
    for attempt in range(3):
        try:
            req = urllib.request.Request(BASE.format(page), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)
        except Exception:
            if attempt == 2:
                raise
            time.sleep(1 + attempt)


def convert(module):
    contributor = clean(module.get("firstContributor"))
    return {
        "name": clean(module.get("name")),
        "description": clean(module.get("description", "")),
        "url": clean(module.get("url", "")),
        "homepageUrl": clean(module.get("homepageUrl", "")),
        "collaborators": [{"login": contributor, "name": contributor}] if contributor else [],
        "latestRelease": clean(module.get("latestRelease")),
        "latestReleaseTime": clean(module.get("latestReleaseTime")),
        "latestBetaRelease": None,
        "latestBetaReleaseTime": clean(module.get("latestBetaReleaseTime")),
        "latestSnapshotRelease": None,
        "latestSnapshotReleaseTime": clean(module.get("latestSnapshotReleaseTime")),
        "summary": clean(module.get("summary", "")),
        "sourceUrl": clean(module.get("sourceUrl", "")),
        "hide": False,
        "updatedAt": clean(module.get("updatedAt")),
        "stargazerCount": module.get("stargazerCount"),
    }


def main():
    first = fetch(1)
    page_count = first.get("pageCount", 1)
    modules = list(first.get("modules", []))
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as executor:
        for data in executor.map(fetch, range(2, page_count + 1)):
            modules.extend(data.get("modules", []))
    result = [convert(item) for item in modules]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", encoding="utf-8", errors="replace") as handle:
        json.dump(result, handle, ensure_ascii=False, separators=(",", ":"))
    print(f"wrote {len(result)} modules to {OUT}")


if __name__ == "__main__":
    main()
