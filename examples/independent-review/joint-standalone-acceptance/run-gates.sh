#!/bin/bash
set -eu
root=$(cd "$(dirname "$0")" && pwd)
cd "$root"
mkdir -p isolated raw consumer
repo="$root/isolated/ai-discoverability"
rev=335d06cd824491026cf7d517622b4985785f83a9
if ! test -d "$repo/.git"; then
  git clone -q --depth 1 --no-checkout https://github.com/susuky/ai-discoverability.git "$repo"
  git -C "$repo" cat-file -e "$rev^{commit}" || git -C "$repo" fetch -q origin "$rev" --depth=1
  git -C "$repo" checkout -q --detach "$rev"
fi
test "$(git -C "$repo" rev-parse HEAD)" = "$rev"
test "$(ls -A "$root/isolated")" = ai-discoverability
capture(){
  label="$1"; shift
  printf '%q ' "$@" > "$root/raw/$label.command"
  printf '\n' >> "$root/raw/$label.command"
  result=0
  "$@" > "$root/raw/$label.stdout" 2> "$root/raw/$label.stderr" || result=$?
  echo "$result" > "$root/raw/$label.exit"
  echo "$label $result"
}
cd "$root/consumer"
{ node --version; npm --version; } > "$root/raw/node.txt"
capture install npx --cache "$root/npm-cache" --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y
cd "$repo"
cp .github/workflows/check.yml "$root/raw/workflow.yml"
capture unittest python3 -m unittest discover -s tests -v
capture fixture python3 tests/run_fixture_benchmark.py
capture replay python3 examples/independent-review/recheck/replay.py
git status --porcelain > "$root/raw/after-gates.txt"
