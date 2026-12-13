#!/bin/bash
set -eu
root=$(cd "$(dirname "$0")" && pwd)
cd "$root/consumer"
cli=.agents/skills/ai-discoverability/scripts/evaluate.py
run(){
  label="$1"; shift
  printf '%q ' python3 "$cli" "$@" > "$root/raw/$label.command"
  printf '\n' >> "$root/raw/$label.command"
  result=0
  python3 "$cli" "$@" > "$root/raw/$label.stdout" 2> "$root/raw/$label.stderr" || result=$?
  echo "$result" > "$root/raw/$label.exit"
  echo "$label $result"
  if [ "$result" != 0 ]; then cat "$root/raw/$label.stderr"; return "$result"; fi
}
run prepare prepare --suite ../suite.json --run-id plant-care-diary-manual --provider 'OpenAI' --model 'Codex reviewer' --surface 'Web Search + reviewer'  --search-mode on --country unknown --device unknown --output ../run.json --prompts ../prompts.md
cp ../run.json ../prepared.json
run import import --run ../run.json --capture ../captures.json
run report report ../run.json --output ../report.json --markdown ../report.md
run sources sources ../run.json --output ../sources.json --markdown ../sources.md
