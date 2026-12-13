#!/bin/bash
set -eu
cd "$(dirname "$0")"
p=isolated/ai-discoverability/examples/discovery-study
set -- "$p"/{productive-ui,recall,loomlet,scope}/{search-before,search-after,answers-before,answers-after,agent-pilot}.json
test "$#" = 20
ret=0
python3 consumer/.agents/skills/ai-discoverability/scripts/evaluate.py report "$@" --output raw/history.json --markdown raw/history.md >raw/history.stdout 2>raw/history.stderr || ret=$?
echo "$ret" >raw/history.exit
exit "$ret"
