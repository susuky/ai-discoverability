#!/bin/bash
set -eo pipefail
cd "$(dirname "$0")/.."
export TMPDIR="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1 RUN_LABEL=public
(
 cd clean-install
 SKILL_DIR=.agents/skills/ai-discoverability
 python3 "$SKILL_DIR/scripts/evaluate.py" prepare \
  --suite "$SKILL_DIR/evals/productive-ui.json" \
  --run-id task-baseline --provider OpenAI --model "not exposed" \
  --surface "ChatGPT web" --search-mode on --country TW --device desktop \
  --kind ai --stratum task \
  --output .work/evaluation/run.json --prompts .work/evaluation/prompts.md
 python3 "$SKILL_DIR/scripts/evidence.py" https://susuky.github.io/productive-ui/apps/recall/ --claim 'two French flashcards' --source french.csv --evidence 'le sentier,小徑' | tee ../actual/public/recall-evidence.json
)
export SKILL_DIR=clean-install/.agents/skills/ai-discoverability
for step in prepare analyze edges audit check;do
 python3 "commands/$step.py" | tee "actual/public/$step.log"
done
