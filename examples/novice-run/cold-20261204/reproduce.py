#!/usr/bin/env python3
"""Replay the preserved input or output locally without rewriting recorded evidence."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('phase', choices=['before', 'after'])
parser.add_argument('--output', type=Path, required=True, help='New directory for actual replay observations')
args = parser.parse_args()
output = args.output.resolve()
if output.exists():
    parser.error('--output must be a new directory so prior observations remain intact')
with tempfile.TemporaryDirectory(prefix='ai-discoverability-novice-') as temp:
    work = Path(temp) / '.work/novice-one'
    work.mkdir(parents=True)
    shutil.copytree(ROOT / ('original-site' if args.phase == 'before' else 'site'), work / 'site')
    shutil.copytree(ROOT / 'input-skill', work / 'input-skill')
    (work / 'evidence').mkdir()
    for name in ['serve.py', 'observe.mjs', 'capture.py']:
        shutil.copy2(ROOT / 'instrumentation' / name, work / name)
    result = subprocess.run([sys.executable, '.work/novice-one/capture.py', args.phase], cwd=temp)
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(work / 'evidence', output)
    print(f'Actual replay observations: {output}')
    sys.exit(result.returncode)
