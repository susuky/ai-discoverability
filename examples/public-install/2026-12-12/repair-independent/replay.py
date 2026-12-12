"""Run with python3 replay.py NEW_DIRECTORY. Only the two input studies are read."""
import json
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

INPUT = Path(__file__).resolve().parent.parent / 'independent' / 'original'
INSTALL = 'npx --yes skills add susuky/ai-discoverability --skill ai-discoverability --agent codex --yes --copy'
EVALUATE = 'python3 .agents/skills/ai-discoverability/scripts/evaluate.py'


def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def run(work, out):
    logs = []

    def cli(cmd, *args):
        argv = [*EVALUATE.split(), cmd, *args]
        result = subprocess.run(argv, cwd=work, capture_output=True, text=True)
        logs.append(dict(command=shlex.join(argv), exit_code=result.returncode,
                         stdout=result.stdout, stderr=result.stderr))
        save(out / 'cli.json', logs)
        result.check_returncode()

    first = '.work/evaluation/run.json'
    second = '.work/evaluation/oriole.json'
    for name, source, path in [('loomlet', 'loomlet/answers.json', first),
                               ('oriole', 'synthetic/synthetic.json', second)]:
        raw = json.loads((INPUT / source).read_text(encoding='utf-8'))
        suite = name + '.suite.json'
        captures = 'captures.json' if path == first else 'oriole.captures.json'
        prompts = '.work/evaluation/' + ('prompts.md' if path == first else 'oriole.prompts.md')
        save(work / suite, raw['suite'])
        method = [x for k, value in raw['method'].items() for x in ('--' + k.replace('_', '-'), value)]
        cli('prepare', '--suite', suite, '--run-id', raw['run_id'], *method, '--kind', 'ai',
            *(['--stratum', 'task'] if path == first else []), '--output', path, '--prompts', prompts)
        shutil.copyfile(work / path, out / (name + '.prepared.json'))
        shutil.copyfile(work / prompts, out / (name + '.prompts.md'))
        save(work / captures, [{k: v for k, v in t.items() if k not in ('case_id', 'repeat')}
                                for t in raw['trials']])
        cli('import', '--run', path, '--capture', captures)
        shutil.copyfile(work / path, out / (name + '.run.json'))
        if path == first:
            cli('report', first, '--output', 'report.json', '--markdown', 'report.md')
            cli('sources', first, '--markdown', '.work/sources.md', '--output', '.work/sources.json')
    cli('report', first, second, '--output', 'both.report.json', '--markdown', 'both.report.md')
    cli('sources', first, second, '--markdown', 'both.sources.md', '--output', 'both.sources.json')
    for base in ('report', '.work/sources', 'both.report', 'both.sources'):
        for suffix in ('.md', '.json'):
            shutil.copy(work / (base + suffix), out)


if __name__ == '__main__':
    project = Path(sys.argv[1]).resolve()
    project.mkdir(parents=True)
    install = subprocess.run(INSTALL.split(), cwd=project, capture_output=True)
    (project / 'install.stdout').write_bytes(install.stdout)
    (project / 'install.stderr').write_bytes(install.stderr)
    install.check_returncode()
    results = project / 'results'
    results.mkdir()
    run(project, results)
