"""Safely prune explicitly superseded public MDM SystemCheck GitHub Releases.

Read-only by default. Requires GH_TOKEN (GitHub Actions contents: write) only for
--execute. Keeps the latest stable release per platform, including all assets.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.request

REPOSITORY = "ivanboi/MDM-SYSTEM-CHECK-SUPPORT"
OBSOLETE = frozenset({
    "v1.1.14",
    "windows-v1.1.16",
    "macos-v1.1.16",
    "linux-v1.1.16",
})
CURRENT = {
    "android": "v1.1.18",
    "windows": "windows-v1.1.18",
    "macos": "macos-v1.1.18",
    "linux": "linux-v1.1.18",
}
REQUIRED = {
    "android": {"app-release.apk", "SHA256SUMS.txt"},
    "windows": {"MDM-SystemCheck-Windows-x64.zip", "SHA256SUMS-windows.txt"},
    "macos": {"MDM-SystemCheck-macOS.zip", "SHA256SUMS-macos.txt"},
    "linux": {
        "MDM-SystemCheck-Linux-x64.AppImage",
        "MDM-SystemCheck-Linux-x64.deb",
        "MDM-SystemCheck-Linux-x64.tar.gz",
        "MDM-SystemCheck-public.asc",
        "SHA256SUMS-linux.txt",
        "SHA256SUMS-linux.txt.asc",
    },
}

def fetch_releases():
    releases = []
    for page in range(1, 21):
        req = urllib.request.Request(
            f"https://api.github.com/repos/{REPOSITORY}/releases?per_page=100&page={page}",
            headers={
                "Authorization": f"Bearer {os.environ['GH_TOKEN']}",
                "Accept": "application/vnd.github+json",
                "User-Agent": "mdm-systemcheck-release-retention",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            batch = json.load(resp)
        if not isinstance(batch, list):
            raise ValueError("Unexpected Releases response")
        releases.extend(batch)
        if len(batch) < 100:
            return releases
    raise RuntimeError("Release listing pagination limit reached")

def validate(releases, manifest):
    by_tag = {}
    for rel in releases:
        tag = rel.get("tag_name")
        if tag in by_tag:
            raise ValueError(f"Duplicate release tag {tag}")
        by_tag[tag] = rel
    keep_tags = set(CURRENT.values())
    if not keep_tags.issubset(by_tag):
        raise ValueError(f"Current release missing: {sorted(keep_tags - by_tag.keys())}")
    if not OBSOLETE.isdisjoint(keep_tags):
        raise ValueError("Invalid retention allowlist")
    for platform, tag in CURRENT.items():
        rel = by_tag[tag]
        if rel.get("draft") or rel.get("prerelease"):
            raise ValueError(f"Current release not stable: {tag}")
        assets = {asset["name"] for asset in rel.get("assets", [])}
        if not REQUIRED[platform].issubset(assets):
            raise ValueError(f"Current release incomplete: {tag}")
        entry = manifest["platforms"][platform]
        if entry["tag"] != tag:
            raise ValueError(f"Manifest does not point to current {platform} release")
        if not REQUIRED[platform].issubset({a["name"] for a in entry["assets"]}):
            raise ValueError(f"Manifest incomplete: {platform}")
        for asset in entry["assets"]:
            if asset["name"] not in assets:
                raise ValueError(f"Manifest asset no longer available: {asset['name']}")
            expected = f"https://github.com/{REPOSITORY}/releases/download/{tag}/{asset['name']}"
            if asset["url"] != expected:
                raise ValueError(f"Unexpected manifest URL: {asset['name']}")
    return sorted(OBSOLETE.intersection(by_tag))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    if os.environ.get("GITHUB_REPOSITORY") != REPOSITORY:
        raise SystemExit("Refusing to run outside the expected repository")
    manifest = json.load(open("releases.json", encoding="utf-8"))
    candidates = validate(fetch_releases(), manifest)
    print("Current releases protected:", ", ".join(CURRENT.values()))
    print("Superseded release tags:", ", ".join(candidates) or "none")
    if args.execute:
        for tag in candidates:
            print("Deleting verified obsolete release:", tag, flush=True)
            subprocess.run(
                ["gh", "release", "delete", tag, "--repo", REPOSITORY, "--yes", "--cleanup-tag"],
                check=True,
            )

if __name__ == "__main__":
    main()
