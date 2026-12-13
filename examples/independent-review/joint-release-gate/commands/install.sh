#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")/.."
root="$PWD"
mkdir clean-install
cd clean-install
export npm_config_cache="$root/npm-cache" TMPDIR="$root/tmp" DISABLE_TELEMETRY=1 SKILLS_NO_TELEMETRY=1
{
  pwd
  echo 'Contents before installing'
  ls -A
  node --version
  npm --version
  git ls-remote https://github.com/susuky/ai-discoverability.git refs/heads/main
} | tee "$root/actual/public/install-environment.txt"
script --quiet --return --command 'npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex' "$root/actual/public/install-transcript.txt"
