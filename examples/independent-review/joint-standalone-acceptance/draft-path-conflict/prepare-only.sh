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
run prepare prepare --suite ../suite.json --run-id fern-diary-offline --provider Reviewer --model 'scripted offline sample' --surface 'manual fixture' --search-mode on --country TW --device desktop --output ../run.json --prompts ../prompts.md
cp ../run.json ../prepared.json
