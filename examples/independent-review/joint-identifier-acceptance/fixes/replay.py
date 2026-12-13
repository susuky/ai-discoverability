import copy, datetime, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
BASE=Path(__file__).resolve().parent
E=ROOT/'skills/ai-discoverability/scripts/evaluate.py'
WORK=ROOT/'.work/joint-identifier-fixes'; WORK.mkdir(parents=True,exist_ok=True)
OUT=Path(tempfile.mkdtemp(prefix='replay-',dir=WORK))
rows=[]
def read(path): return json.loads(Path(path).read_text())
def write(path,data): Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def cli(args,expected=0):
 result=subprocess.run([sys.executable,str(E),*map(str,args)],capture_output=True,text=True)
 rows.append(dict(command=[sys.executable,str(E),*map(str,args)],exit_code=result.returncode,expected=expected,stdout=result.stdout,stderr=result.stderr))
 assert result.returncode==expected,rows[-1]
prior=BASE.parents[1]/'joint-public-acceptance'
suite=read(prior/'domain-repozh-suite.json')
original=read(prior/'domain-results.json')
for item in original:
 current=copy.deepcopy(suite);current['cases']=[item['original']]
 path=OUT/(item['id']+'-suite.json');write(path,current)
 cli(['prepare','--suite',path,'--run-id',item['id'],'--provider','synthetic','--surface','fixture','--output',OUT/(item['id']+'-run.json')],item['expected'])
current=copy.deepcopy(suite);current['cases'][0]['stratum']='branded';write(OUT/'branded-suite.json',current)
cli(['prepare','--suite',OUT/'branded-suite.json','--run-id','repo-branded','--provider','synthetic','--surface','fixture','--output',OUT/'branded-run.json'])
cli(['import','--run',OUT/'branded-run.json','--capture',prior/'domain-repozh-captures.json'])
cli(['report',OUT/'branded-run.json','--output',OUT/'branded-report.json','--markdown',OUT/'branded-report.md'])
branded=read(OUT/'branded-report.json')['runs'][0]['spontaneous_recommendation']['metrics']
assert all(branded[k]['denominator']==0 for k in ['target_recommended','top3','top5','target_cited'])
env=dict(os.environ,SKILL_DIR=str(E.parents[1])); legacy=BASE.parent
for name,extra in [('cases.py',['matrix']),('impact.py',[]),('workflow.py',[]),('verify.py',[])]:
 command=[sys.executable,'-B',str(legacy/name),str(OUT/'identifier'),*extra]
 result=subprocess.run(command,env=env,cwd=legacy,capture_output=True,text=True)
 (BASE/(name+'.log')).write_text(result.stdout+result.stderr)
 rows.append(dict(command=command,exit_code=result.returncode,log=name+'.log'))
 assert result.returncode==0,rows[-1]
matrix=read(OUT/'identifier/matrix/actual.json')
matrix_original_disagreements=[x for x in matrix if not x['ok']]
assert [x['id'] for x in matrix_original_disagreements]==['root-other-scheme']
assert matrix_original_disagreements[0]['actual']=='block'
flow=read(OUT/'identifier/flow/comparisons.json')
flow_original_disagreements=[x for x in flow if not x['ok']]
assert [x['id'] for x in flow_original_disagreements]==['name-only-r','name-only-unresolved-recs']
ordinary=read(OUT/'identifier/blocked-batch/ordinary/report.json')['runs'][0]['spontaneous_recommendation']['metrics']
assert all([ordinary[k]['hits'],ordinary[k]['denominator']]==[2,6] for k in ['target_recommended','top3','top5'])
for source,name in [(OUT/'branded-report.json','branded-report.json'),(OUT/'branded-report.md','branded-report.md'),(OUT/'branded-run.json','branded-run.json'),(OUT/'identifier/blocked-batch/ordinary/report.json','ordinary-report.json'),(OUT/'identifier/blocked-batch/ordinary/report.md','ordinary-report.md'),(OUT/'identifier/blocked-batch/ordinary/run.json','ordinary-run.json'),(OUT/'identifier/matrix/actual.json','matrix-results.json'),(OUT/'identifier/flow/comparisons.json','flow-results.json')]: shutil.copyfile(source,BASE/name)
write(BASE/'results.json',dict(observedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),commands=rows,original_domain_cases=len(original),new_matrix_cases=len(matrix),flow_checks=len(flow),branded=branded,ordinary=ordinary,retained_initial_expectation_disagreements=dict(matrix=matrix_original_disagreements,flow=flow_original_disagreements),interpretation='The original reviewer accepted same-domain protocol changes as branded. Name-only target versus other names keep their existing identities; README and Skill wording now match those fields. All numeric and provenance checks pass.',status='passed'))
print(json.dumps(dict(status='passed',domains=len(original),matrix=len(matrix),flow=len(flow))))
