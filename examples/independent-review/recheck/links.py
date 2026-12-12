"""Synthetic URL evidence cases, each with rank 1 followed by an unranked alternative."""
import json, subprocess, sys, shutil, tempfile
from pathlib import Path
root=Path(__file__).resolve().parents[3]
actual=root/'examples/discovery-study/scope/answers-after.json'
suite=json.loads(actual.read_text())['suite']
url=suite['target']['urls'][0]
cases=[
   ('manual only',False,{}),
   ('response URL only',False,dict(response_url=url)),
   ('unreviewed judgment only',False,dict(citations=[dict(quote='Scope',claim='Scope',url=url,support='unreviewed')])),
   ('other app in sources',False,dict(source_groups=[dict(urls=[url.replace('scope','recall')])])),
   ('answer with bare URL',True,dict(text='Try Scope. '+url)),
   ('answer with markdown link',True,dict(text=f'Try [Scope]({url}).')),
   ('inline link',True,dict(inline_links=[dict(url=url,name='Scope')])),
   ('source group',True,dict(source_groups=[dict(urls=[url+'#:~:text=proposal'])])),
   ('answer with CJK full-width closing parenthesis',True,dict(text=f'推薦 Scope（{url}）。')),
   ('answer with backtick-wrapped URL',True,dict(text=f'Try Scope at `{url}`.')),
   ('answer with bold URL',True,dict(text=f'Try Scope at **{url}**.')),
]
with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as directory:
    wd=Path(directory)
    skill=wd/'.agents/skills/ai-discoverability'
    shutil.copytree(root/'skills/ai-discoverability',skill,ignore=shutil.ignore_patterns('__pycache__'))
    def cli(*args):
        out=subprocess.run([sys.executable,skill/'scripts/evaluate.py',*args],cwd=wd,capture_output=True,text=True)
        assert out.returncode==0,out.stderr
        return out.stdout
    cli('prepare','--suite',actual,'--run-id','urls','--provider','fixtures','--surface','fixtures','--repeats',str(len(cases)),'--output','run.json')
    samples=[]
    for i,(name,want,k) in enumerate(cases,1):
        response=k.pop('text','Try Scope.')+' Another option is Example.'
        capture=dict(trial_id=f'scope-one-r{i}',status='observed',prompt=suite['cases'][0]['prompt'],raw_response=response,observed_at='2026-12-12T05:00:00Z',response_url=None,capture_complete=True,assessment_complete=True,context=dict(fresh_session=True,private_context=False,target_in_context=False,memory='off',custom_instructions='off'),recommendations_ordered=False,ranked_prefix=1,recommendations=[dict(rank=1,name='Scope',quote='Scope',url=url),dict(name='Example',quote='Example')],citations=[])
        capture.update(k)
        samples.append(capture)
    (wd/'cap.json').write_text(json.dumps(samples))
    cli('import','--run','run.json','--capture','cap.json')
    rep=json.loads(cli('report','run.json'))['runs'][0]
    src=json.loads(cli('sources','run.json'))['runs'][0]
    for (name,want,_),t,s in zip(cases,rep['trials'],src['trials'],strict=True):
        ident=s['recommendations'][0]['identity']
        hit=t['target_recommended']
        assert (hit,t['rank'],t['top3'],t['top5'])==((True,1,True,True) if ident=='confirmed' else (False,None,None,None))
        print('OK' if hit==want else 'MISMATCH',name,ident,'presence',hit,'top3',t['top3'],'top5',t['top5'])
    print('Strict metrics including every assessed trial', {k:v for k,v in rep['spontaneous_recommendation']['metrics'].items() if k in ('target_recommended','top3','top5')})
