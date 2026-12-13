import sys,json,copy,datetime
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'skills/ai-discoverability/scripts')); import evaluate as ev
original=BASE.parent/'wt/names'
rows=json.loads((original/'results.json').read_text()); evidence=[]
opts=dict(run_id='meaning',provider='synthetic',model='fixture',surface='offline',search_mode='off',country='TW',device='desktop')
for item in rows:
 suite=json.loads((original/(item['id']+'-task.json')).read_text()); case=suite['cases'][0]
 try:
  ev.prepare(suite,**opts); initial='accepted'
 except ValueError as error: initial=str(error)
 if item['expected']=='brand':
  assert initial!='accepted',item
  case['stratum']='branded'
 else:
  case['ambiguous_name_usage']='common'
 prepared=ev.prepare(suite,**opts)
 assert prepared['suite']['cases'][0]['prompt']==item['prompt']
 assert all(t['status']=='unobserved' for t in prepared['trials'])
 evidence.append(dict(id=item['id'],prompt=item['prompt'],expected=item['expected'],initial=initial,frozen_case=prepared['suite']['cases'][0]))
# The six previously leaking pricing questions now form a branded run.
ids={'new-brand-02','new-brand-07','new-brand-09','new-brand-10','new-brand-17','new-brand-19'}
suite['cases']=[x['frozen_case'] for x in evidence if x['id'] in ids]
run=ev.prepare(suite,**opts)
captures=json.loads((BASE.parent/'wt/impact/captures.json').read_text())
run=ev.import_captures(run,captures,ROOT)
assert sum(t['status']=='observed' for t in run['trials'])==6
result=ev.report(run)
(BASE/'corrected-run.json').write_text(json.dumps(run,ensure_ascii=False,indent=2)+'\n')
(BASE/'corrected-report.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
(BASE/'corrected-report.md').write_text(ev.markdown([result]))
assert result['spontaneous_recommendation']['metrics']['target_recommended']['denominator']==0
assert all(c['stratum']=='branded' for c in run['suite']['cases'])
(BASE/'meaning-results.json').write_text(json.dumps(dict(observedAt=datetime.datetime.now(datetime.timezone.utc).isoformat(),cases=evidence,previously_leaking_cases=run['suite']['cases'],strict_spontaneous=result['spontaneous_recommendation'],status='passed'),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(cases=len(evidence),previously_leaking_branded=len(run['suite']['cases']),status='passed')))
