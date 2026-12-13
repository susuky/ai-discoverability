#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1
mkdir -p actual/with-plan tmp/productive-ui
clone=$(find tmp -maxdepth 1 -name 'skills-*' -type d | head -1)
git -C "$clone" rev-parse HEAD | tee actual/public/installer-revision.txt
curl --max-time 20 -fLsS 'https://raw.githubusercontent.com/susuky/productive-ui/main/WORKING_PLAN.md' -o tmp/productive-ui/WORKING_PLAN.md -w '%{http_code} %{url_effective}\n' | tee actual/with-plan/public-plan.txt
(
 cd "$clone"
 python3 examples/independent-review/recheck/replay.py
) >actual/with-plan/replay.stdout 2>actual/with-plan/replay.stderr
