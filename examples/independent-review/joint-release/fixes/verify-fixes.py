import json, sys, subprocess, datetime, shutil, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
E=ROOT/'skills/ai-discoverability/scripts/evaluate.py'
BASE=Path(__file__).resolve().parent
CASE=BASE.parent/'cases'
WORK=ROOT/'.work/joint-release-fixes'; WORK.mkdir(parents=True,exist_ok=True)
OUT=Path(tempfile.mkdtemp(prefix='cli-',dir=WORK))
sys.path.insert(0,str(E.parent)); import evaluate as ev
def read(p): return json.loads(Path(p).read_text())
commands=[]
def command(args, expected=0):
 p=subprocess.run([sys.executable,str(E),*map(str,args)],capture_output=True,text=True)
 commands.append(dict(argv=[sys.executable,str(E),*map(str,args)],exit_code=p.returncode,expected=expected,stdout=p.stdout,stderr=p.stderr))
 assert p.returncode==expected,commands[-1]
command(['prepare','--suite',CASE/'followup.json','--provider','synthetic','--surface','fixture','--run-id','followup','--output',OUT/'run.json'])
command(['import','--run',OUT/'run.json','--capture',CASE/'followup-capture.json'])
command(['sources',OUT/'run.json','--output',OUT/'sources.json','--markdown',OUT/'sources.md'])
source=read(OUT/'sources.json'); assert 'https://class.example/canvas/' not in source['repeated_urls']
for case in ['tw-generic-verb','en-generic-prep','tw-branded-noun','en-branded-verb']:
 suite_path=CASE/('class-'+case+'.json')
 if 'branded' not in case:
  suite=read(suite_path); suite['cases'][0]['ambiguous_name_usage']='common'
  suite_path=OUT/(case+'-reviewed-suite.json'); suite_path.write_text(json.dumps(suite,ensure_ascii=False,indent=2))
 command(['prepare','--suite',suite_path,'--provider','synthetic','--surface','fixture','--run-id',case,'--output',OUT/(case+'.json')],2 if 'branded' in case else 0)
command(['report',CASE/'run.json','--output',OUT/'report.json','--markdown',OUT/'report.md'])
assert '| Captured | Usable |' in (OUT/'report.md').read_text()
assert 'Complete non-brand answers' not in (OUT/'report.md').read_text()
old=read(ROOT/'examples/discovery-study/productive-ui/agent-pilot.json')
old_sources=ev.sources([old]); unresolved=[]
for run in old_sources['runs']:
 for trial in run['trials']:
  for role in ['recommendations','citations']:
   for i,item in enumerate(trial.get(role,[]),1):
    if item.get('identity')=='unresolved_url': unresolved.append(dict(trial_id=trial['trial_id'],role=role,entry=i,url=item.get('url')))
assert len(unresolved)==6,unresolved
for name in ['sources.json','sources.md','report.json','report.md']:
 shutil.copyfile(OUT/name,BASE/('fixed-'+name))
(BASE/'case-results.json').write_text(json.dumps(dict(observedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),commands=commands,historical_unresolved=unresolved),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(commands=len(commands),historic_unresolved=len(unresolved),status='passed')))
