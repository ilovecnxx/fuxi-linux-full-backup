#!/usr/bin/env python3
"""Compare the release's server-side SHA256 digests with the backup manifest."""

import argparse
import json
from pathlib import Path
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", default="ilovecnxx/fuxi-linux-full-backup")
    parser.add_argument("--tag", default="backup-20261114")
    parser.add_argument("--sums", type=Path, default=Path("SHA256SUMS"))
    args = parser.parse_args()
    # Draft releases are not exposed through the REST lookup-by-tag endpoint.
    release = json.loads(subprocess.check_output(
        ["gh", "release", "view", args.tag, "--repo", args.repo,
         "--json", "apiUrl,isDraft"], text=True))
    assets = json.loads(subprocess.check_output(
        ["gh", "api", release["apiUrl"] + "/assets?per_page=100"],
        text=True))
    by_name = {asset["name"]: asset for asset in assets}
    failed = False
    count = 0
    for line in args.sums.read_text().splitlines():
        expected, name = line.split("  ", 1)
        asset = by_name.get(name)
        if asset is None or asset.get("state") != "uploaded":
            print(f"FAIL missing or incomplete: {name}")
            failed = True
        elif asset.get("digest") != "sha256:" + expected:
            print(f"FAIL missing or mismatched server digest: {name}")
            failed = True
        else:
            print(f"OK {name}: {asset['size']} bytes")
        count += 1
    if not count:
        raise SystemExit("empty checksum manifest")
    print(f"Checked {count} assets; draft={release['isDraft']}")
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
