set -eu
python3 "$E" prepare --suite suite.json --run-id mock --provider synthetic --model mock --surface fixture --search-mode off --country TW --device desktop --output run.json --prompts prompts.md
python3 "$E" report run.json --output blank-report.json --markdown blank-report.md > /dev/null
python3 "$E" import --run run.json --capture wrong-prompt.json || echo "wrong prompt exit=$?"
python3 "$E" import --run run.json --capture captures.json
python3 "$E" import --run run.json --capture captures.json || echo "duplicate import exit=$?"
python3 "$E" report run.json --output report.json --markdown report.md
python3 "$E" sources run.json --output sources.json --markdown sources.md
python3 "$E" prepare --suite run.json --run-id second --provider synthetic --surface fixture --output second-run.json
