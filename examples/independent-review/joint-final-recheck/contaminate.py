import pathlib,sys,json,subprocess
P=pathlib.Path
base=P('../../examples/independent-review/joint-release/cases')
skill=P(sys.argv[1]) if len(sys.argv)>1 else P('../../skills/ai-discoverability')
out=P(sys.argv[2] if len(sys.argv)>2 else 'wt')
d=out/'impact'
d.mkdir(parents=True,exist_ok=True)
leaks=[r for r in json.loads((out/'names/results.json').read_text()) if not r['passed']]
if not leaks:sys.exit()
sample=json.loads((base/'captures.json').read_text())[1]
test=json.loads((base/'suite.json').read_text())
test['cases']=[]
caps=[]
for row in leaks:
 case=json.loads((out/'names'/(row['id']+'-task.json')).read_text())['cases'][0]
 test['cases'].append(case)
 caps.append(dict(sample,trial_id=case['id']+'-r1',prompt=case['prompt'],raw_response='I recommend Canvas https://paint.example/apps/canvas/ for its student subscription.',recommendations_ordered=True,recommendations=sample['recommendations'][:1]))
 caps[-1].pop('ranked_prefix',None)
for f,obj in zip(['suite.json','captures.json'],[test,caps]):
 (d/f).write_text(json.dumps(obj,ensure_ascii=False,indent=2))
cmds=[]
for args in [['prepare','--suite',d/'suite.json','--run-id','impact','--provider','fixture','--surface','offline','--output',d/'run.json','--prompts',d/'prompts.md'],['import','--run',d/'run.json','--capture',d/'captures.json'],['report',d/'run.json','--output',d/'report.json','--markdown',d/'report.md']]:
 cmd=list(map(str,['python3',skill/'scripts/evaluate.py',*args]))
 cmds.append(' '.join(cmd))
 p=subprocess.run(cmd,capture_output=True,text=True)
 if p.returncode:sys.exit((cmd,p.stderr))
(d/'commands.json').write_text(json.dumps(cmds,indent=2))
print(json.loads((d/'report.json').read_text())['runs'][0]['spontaneous_recommendation'])
