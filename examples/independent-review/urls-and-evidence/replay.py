#!/usr/bin/env python3
"""Replay independent bilingual citation and public-evidence cases."""
import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--skill", type=Path, default=repo / "skills/ai-discoverability")
parser.add_argument("--output", type=Path, help="A new output directory; defaults to a temporary directory.")
parser.add_argument("--round", choices=["all", "first", "second", "third"], default="all")
args = parser.parse_args()
skill = args.skill.resolve()
out = args.output.resolve() if args.output else Path(tempfile.mkdtemp(prefix="discoverability-review-"))
if args.output:
    out.mkdir(parents=True, exist_ok=False)
drivers = here / "drivers"

def run(name, folder, *extra):
    proc = subprocess.run(
        [sys.executable, "-B", str(drivers / name), str(folder), *map(str, extra)],
        cwd=repo, capture_output=True, text=True,
    )
    (folder / (name + ".log")).write_text(proc.stdout + proc.stderr)
    print(name, "exit", proc.returncode)
    if proc.returncode:
        print(proc.stdout[-4000:] + proc.stderr[-2000:])
        raise SystemExit(proc.returncode)

if args.round in {"all", "first"}:
    folder = out / "first"
    installed = folder / ".agents/skills/ai-discoverability"
    shutil.copytree(skill, installed, ignore=shutil.ignore_patterns("__pycache__"))
    for name in ["trials.py", "edges.py", "http_check.py", "compare.py"]:
        run(name, folder)
    failures = json.loads((folder / "failures.json").read_text())
    if failures:
        raise SystemExit(f"{len(failures)} independent comparison failures; see {folder}")
if args.round in {"all", "second"}:
    folder = out / "second"
    folder.mkdir()
    run("independent.py", folder, skill)
    run("linked.py", folder, skill)
if args.round in {"all", "third"}:
    folder = out / "third"
    folder.mkdir()
    run("capture.py", folder, skill)
    run("verify.py", folder)
print("Independent replays passed:", out)
