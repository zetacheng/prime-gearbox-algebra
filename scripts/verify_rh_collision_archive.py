"""Check archived Git blobs and reproduce the inherited T1.14–T1.17 outputs."""

import hashlib
import os
import subprocess
import sys
from pathlib import Path


def output(root, suffix):
    env = dict(os.environ)
    helper = Path("archive/rh-pr64-reviewed/scripts").resolve()
    env["PYTHONPATH"] = str(helper)
    return subprocess.check_output(
        [sys.executable, str(root / "scripts" / f"claude_t1_{suffix}.py")], env=env
    )


def main():
    root = Path("archive/rh-collision")
    for record in (root / "blob-manifest.txt").read_text().splitlines():
        sha, path = record.split("  ", maxsplit=1)
        data = (root / path).read_bytes()
        blob = f"blob {len(data)}\0".encode() + data
        assert hashlib.sha1(blob).hexdigest() == sha, path
    print("Archived Git blobs match their pinned source IDs")
    for n, suffix in (
        (14, "structural_divisibility"),
        (15, "carry_asymptotics"),
        (16, "collision_hybrid"),
        (17, "partial_marking"),
    ):
        observed = output(root, f"{n}_{suffix}")
        if n == 14:
            observed += b"--- partner support ---\n" + output(root, "14_partner_support")
        path = root / "explorations" / f"claude-t1-{n}-{suffix.replace('_', '-')}-output.txt"
        assert observed == path.read_bytes(), path
        print(f"T1.{n} archived output reproduced byte-for-byte")


if __name__ == "__main__":
    main()
