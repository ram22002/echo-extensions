#!/usr/bin/env python3
"""Validates echo_extensions.json the way Echo reads it.

Checks the shape Echo requires (id, name, updateUrl), rejects duplicate ids and, when a
token is available, confirms that every updateUrl resolves to a release that actually
carries an apk asset.
"""

import json
import os
import sys
import urllib.error
import urllib.request

REQUIRED = ("id", "name", "updateUrl")
ALLOWED = {"id", "name", "subtitle", "iconUrl", "updateUrl", "type", "url"}


def fail(message):
    print(f"error: {message}")
    sys.exit(1)


def load():
    with open("echo_extensions.json", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list) or not data:
        fail("echo_extensions.json must be a non-empty JSON array")
    return data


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
        if not url.startswith("https://api.github.com/repos/"):
            fail(f"{entry['id']}: updateUrl must point at api.github.com/repos/<owner>/<repo>/")
        if not url.endswith("/releases/latest"):
            fail(f"{entry['id']}: updateUrl should end with /releases/latest")
    print(f"shape ok: {len(entries)} entries")


def check_releases(entries, token):
    headers = {"Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    broken = []
    for entry in entries:
        request = urllib.request.Request(entry["updateUrl"], headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                release = json.load(response)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as error:
            broken.append(f"{entry['id']}: {error}")
            continue
        assets = [a.get("name", "") for a in release.get("assets", [])]
        if not any(name.endswith("apk") for name in assets):
            broken.append(f"{entry['id']}: release {release.get('tag_name')} has no apk asset ({assets})")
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
