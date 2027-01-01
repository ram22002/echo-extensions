#!/usr/bin/env python3
"""Validates echo_extensions.json against Echo's EchoExtensionStore schema."""

import json
import os
import sys
import urllib.error
import urllib.request

REQUIRED = ("id", "name", "version", "updateUrl")
ALLOWED = {
    "id",
    "packageId",
    "name",
    "version",
    "versionCode",
    "description",
    "runtime",
    "icon",
    "author",
    "category",
    "tags",
    "downloadUrl",
    "sha256",
    "repoUrl",
    "updateUrl",
    "adultContent",
}


def fail(message):
    print(f"error: {message}")
    sys.exit(1)


def load():
    with open("echo_extensions.json", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not isinstance(data.get("extensions"), list) or not data["extensions"]:
        fail("echo_extensions.json must be an EchoExtensionStore object with a non-empty 'extensions' array")
    return data["extensions"]


def check_shape(entries):
    seen = set()
    for index, entry in enumerate(entries):
        if not isinstance(entry, dict):
            fail(f"entry {index} is not an object")
        for key in REQUIRED:
            value = entry.get(key)
            if not isinstance(value, str) or not value.strip():
                fail(f"entry {index} is missing a non-empty {key!r}")
        unknown = set(entry) - ALLOWED
        if unknown:
            fail(f"entry {index} has unsupported keys: {sorted(unknown)}")
        if entry["id"] in seen:
            fail(f"duplicate id {entry['id']!r}")
        seen.add(entry["id"])
        url = entry["updateUrl"]
        if not url.startswith("https://github.com/"):
            fail(f"{entry['id']}: updateUrl must point at https://github.com/<owner>/<repo>")
    print(f"shape ok: {len(entries)} entries")


def check_releases(entries, token):
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    broken = []
    for entry in entries:
        repo_path = entry["updateUrl"].removeprefix("https://github.com/").rstrip("/")
        api_url = f"https://api.github.com/repos/{repo_path}/releases/latest"
        request = urllib.request.Request(api_url, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                release = json.load(response)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            broken.append(f"{entry['id']}: {error}")
            continue
        assets = [a.get("name", "") for a in release.get("assets", [])]
        if not any(name.endswith(".ewasm") for name in assets):
            broken.append(f"{entry['id']}: release {release.get('tag_name')} has no .ewasm asset ({assets})")
        else:
            print(f"{entry['id']}: {release.get('tag_name')} -> {assets[0]}")
    if broken:
        for line in broken:
            print(f"error: {line}")
        sys.exit(1)
    print(f"releases ok: {len(entries)} entries")


def main():
    entries = load()
    check_shape(entries)
    token = os.environ.get("GITHUB_TOKEN")
    if os.environ.get("SKIP_RELEASES") == "1":
        print("release check skipped")
        return
    check_releases(entries, token)


if __name__ == "__main__":
    main()
