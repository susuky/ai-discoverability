#!/usr/bin/env python3
"""Review or apply only the audited canonical parser and its focused unit cases."""
import argparse
import difflib
import json
from pathlib import Path

DIRECTORY = Path(__file__).resolve().parent


def promote(root=None, apply=False):
    root = Path(root) if root else DIRECTORY.parents[1]
    selections = [
        (DIRECTORY / "audit-v0.2.py", root / "skills/ai-discoverability/scripts/audit.py"),
        (DIRECTORY / "test_canonical.py", root / "tests/test_canonical.py"),
    ]
    patches, changed = [], []
    for source, destination in selections:
        before = destination.read_text(encoding="utf-8") if destination.exists() else ""
        after = source.read_text(encoding="utf-8")
        relative = destination.relative_to(root).as_posix()
        patches.append("".join(difflib.unified_diff(
            before.splitlines(keepends=True), after.splitlines(keepends=True),
            fromfile="a/" + relative if destination.exists() else "/dev/null",
            tofile="b/" + relative)))
        if apply:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(after, encoding="utf-8")
        changed.append(relative)
    return {"mode": "applied" if apply else "review", "files": changed, "patch": "".join(patches)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    result = promote(args.root, args.apply)
    if args.apply:
        print(json.dumps({"mode": result["mode"], "files": result["files"]}, indent=2))
    else:
        print(result["patch"], end="")


if __name__ == "__main__":
    main()
