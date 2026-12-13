set -e
E=skills/ai-discoverability/scripts/evaluate.py
D=.work/joint-release-review/replay
python3 "$E" report examples/strategies/after/productive-ui-answers.json \
  examples/strategies/after/scope-answers.json \
  examples/strategies/after/recall-answers.json \
  examples/strategies/after/loomlet-answers.json \
  --output "$D/after-answers.json" --markdown "$D/after-answers.md"
python3 "$E" sources examples/strategies/independent-agent-after/productive-ui-answers.json \
  examples/strategies/independent-agent-after/court-score-answers.json \
  --output "$D/native-sources.json" --markdown "$D/native-sources.md"
python3 examples/strategy-benchmark/second/recompute.py > "$D/benchmark-second.json"
