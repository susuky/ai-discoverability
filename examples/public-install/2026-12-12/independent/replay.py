#!/usr/bin/env python3
"""Replay signed-out Gemini and OpenAI search captures or the synthetic examples offline."""
import argparse
import json
from pathlib import Path
import shlex
import subprocess
import sys

here = Path(__file__).resolve().parent
inputs = here / "input"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sample", choices=("loomlet", "synthetic"))
    parser.add_argument("output", type=Path, help="New output directory")
    parser.add_argument("--skill", type=Path, default=Path(".agents/skills/ai-discoverability"))
    args = parser.parse_args()
    cli = args.skill / "scripts" / "evaluate.py"
    out = args.output
    out.mkdir(parents=True)
    log = []

    def execute(command, *options):
        argv = ["python3", str(cli), command, *map(str, options)]
        result = subprocess.run(argv, text=True, capture_output=True, encoding="utf-8")
        log.append(dict(argv=argv, exit=result.returncode, stdout=result.stdout, stderr=result.stderr))
        save(out / "cli.json", log)
        print(shlex.join(argv), "->", result.returncode, flush=True)
        if result.returncode:
            sys.exit(result.stderr or result.stdout or result.returncode)

    names = ("search", "answers") if args.sample == "loomlet" else ("synthetic",)
    runs = []
    for name in names:
        if name == "synthetic":
            suite = inputs / "synthetic-suite.json"
            method = read(inputs / "synthetic-method.json")
            capture = inputs / "synthetic-capture.json"
        else:
            suite = inputs / (name + "-after.json")
            raw = read(suite)
            method = raw["method"]
            capture = out / (name + "-capture.json")
            save(capture, raw["trials"])
        kind = "search" if name == "search" else "ai"
        run = out / (name + ".json")
        execute("prepare", "--suite", suite, "--run-id", "independent-" + name,
                "--provider", method["provider"], "--model", method["model"],
                "--surface", method["surface"], "--search-mode", method["search_mode"],
                "--country", method["country"], "--device", method["device"], "--kind", kind,
                "--output", run, "--prompts", out / (name + "-prompts.md"))
        execute("import", "--run", run, "--capture", capture)
        runs.append(run)
    for command in ("report", "sources"):
        execute(command, *runs, "--output", out / (command + ".json"),
                "--markdown", out / (command + ".md"))


if __name__ == "__main__":
    main()
