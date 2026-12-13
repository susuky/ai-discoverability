from pathlib import Path
import json, subprocess, sys, shlex, os, datetime
root=Path(__file__).resolve().parent.parent
os.chdir(root)
skill=Path(os.environ.get('SKILL_DIR','../../skills/ai-discoverability'))
actual=Path('actual')/os.environ.get('RUN_LABEL','local')
actual.mkdir(parents=True,exist_ok=True)
def write(path, obj):
    Path(path).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def read(path):return json.loads(Path(path).read_text())
def run(tag,argv,expected=0,cwd=root):
    args=[str(x) for x in argv]
    cmd=shlex.join(args)
    record={'id':tag,'cwd':str(cwd),'command':cmd,'expected_exit':expected,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    p=subprocess.run(args,stdin=subprocess.DEVNULL,capture_output=True,cwd=cwd,text=True)
    (actual/(tag+'.stdout')).write_text(p.stdout)
    (actual/(tag+'.stderr')).write_text(p.stderr)
    record['exit']=p.returncode
    with (actual/'commands.jsonl').open('a') as stream:print(json.dumps(record,ensure_ascii=False),file=stream)
    print(tag,'exit',p.returncode,'expected',expected,'PASS' if p.returncode==expected else 'FAIL',p.stderr.strip()[:300],flush=True)
    return p.returncode
def ev(tag,args,expected=0):return run(tag,['python3',skill/'scripts/evaluate.py',*args],expected)
def prep(tag,path,expected=0,kind='ai'):
    return ev(tag,['prepare','--suite',path,'--run-id',tag,'--provider','synthetic','--model','manually-authored','--surface','local fixture','--search-mode','off','--country','TW','--device','desktop','--kind',kind,'--output',actual/(tag+'.json'),'--prompts',actual/(tag+'.md')],expected)
