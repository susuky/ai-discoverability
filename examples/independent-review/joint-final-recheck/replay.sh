#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
E="${1:-../../skills/ai-discoverability}/scripts/evaluate.py"
O="${2:-wt}"
C=../../examples/independent-review/joint-release/cases
mkdir -p "$O"
python3 "$E" prepare --suite "$C/suite.json" --run-id baseline --provider fixture --surface offline --output "$O/run.json" --prompts "$O/prompts.md"
python3 "$E" report "$O/run.json" --output "$O/empty.json" --markdown "$O/empty.md"
python3 "$E" import --run "$O/run.json" --capture "$C/captures.json"
python3 "$E" report "$O/run.json" --output "$O/report.json" --markdown "$O/report.md"
python3 "$E" prepare --suite "$O/run.json" --run-id next --provider fixture --surface offline --output "$O/next.json"
python3 "$E" import --run "$O/next.json" --capture "$C/followup-capture.json"
python3 "$E" sources "$O/run.json" "$O/next.json" --output "$O/sources.json" --markdown "$O/sources.md"
