"""Synthetic evaluator probes only. All runs and temporary installation are removed on exit."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
import copy, json, shutil, sys
base=Path(__file__).resolve().parents[2]
def read(p):
    return json.loads(p.read_text())
def write(p,v):
    p.write_text(json.dumps(v,ensure_ascii=False))
with TemporaryDirectory(dir=Path(__file__).parent) as d:
    wd=Path(d)
    install=wd/'.agents/skills/ai-discoverability'
    shutil.copytree(base/'skills/ai-discoverability',install,ignore=shutil.ignore_patterns('__pycache__'))
    def cli(*args,ok=True):
        p=run([sys.executable,install/'scripts/evaluate.py',*args],cwd=wd,text=True,capture_output=True)
        assert not ok or p.returncode==0, p.stderr
        return p
    def prepare(suite,i,n=1):
        out=wd/f'run-{i}.json'
        write(wd/'suite.json',suite)
        ret=cli('prepare','--suite','suite.json','--output',out,'--provider','fixtures','--surface','fixtures','--run-id',str(i),'--repeats',str(n),ok=False)
        return ret,out
    def get(name):
        return read(base/f'examples/discovery-study/{name}/answers-before.json')['suite']
    samples=[
        ('scope',False,'Price the scope of work for a site redesign.'),
        ('scope',False,'Recommend a project scope app for freelancers.'),
        ('recall',False,'Which active recall app works offline?'),
        ('recall',False,'How can I improve my recall of Chinese characters?'),
        ('recall',True,'Can Recall import CSV files?'),
        ('scope',True,'Does Scope export PDFs?'),
        ('scope',True,'Compare Scope with ProposalForge.'),
        ('recall',True,'Compare Recall and Anki for flashcards.'),
        ('scope',True,'Scope 能匯出 PDF 嗎？'),
        ('recall',True,'請比較 Recall 和 Anki 的 CSV 匯入。'),
        ('scope',True,'Install Scope.'),
        ('scope',True,'Open https://susuky.github.io/productive-ui/apps/scope/'),
        ('recall',True,'Is susuky/productive-ui useful?'),
        ('loomlet',True,'Can Loomlet track my rows?'),
    ]
    for i,(name,branded,prompt) in enumerate(samples):
        s=get(name)
        s['cases'][0]['prompt']=prompt
        ret,_=prepare(s,i)
        assert ret.returncode==0 or 'target leaked' in ret.stderr
        reject=ret.returncode!=0
        print('OK' if reject==branded else 'MISMATCH',name, 'brand expected' if branded else 'ordinary expected','rejected' if reject else 'accepted',prompt)
    s=get('scope')
    prompt=s['cases'][0]['prompt']
    url=s['target']['urls'][0]
    options=[
        ('name only',dict(url=None)),
        ('other project',dict(url='https://scope.example.org/')),
        ('known rank 1',dict(prefix=1)),
        ('unknown order',dict(ordered=None)),
        ('unordered',dict(ordered=False)),
        ('unknown private',dict(private_context=None)),
        ('private',dict(private_context=True)),
        ('unassessed',dict(assessed=False)),
        ('partial',dict(complete=False)),
        ('unknown memory',dict(memory='unknown')),
        ('target disclosed',dict(target_in_context=True)),
        ('missing private',dict(omit_private=True)),
        ('prior',dict(fresh_session=False)),
        ('unreviewed',dict(support='unreviewed')),
        ('unsupported',dict(support='unsupported')),
        ('supported',dict(support='supported')),
        ('metadata URL only',dict(metadata_only=True)),
    ]
    result,path=prepare(s,'batch',len(options)+2)
    assert not result.returncode
    batch=read(path)
    captures=[]
    for (label,k),t in zip(options,batch['trials']):
        context=dict(group='same',memory='off',custom_instructions='off',fresh_session=True,private_context=False,target_in_context=False)
        context.update({key:k[key] for key in context.keys() & k.keys()})
        if k.get('omit_private'): del context['private_context']
        link=k.get('url',url)
        text='Try Scope.'
        item=dict(name='Scope',url=link,quote=text)
        if link and not k.get('metadata_only'): text+=' '+link
        t.update(status='observed',context=context,response_url=None,prompt=prompt,observed_at='2026-12-12T06:00:00Z',capture_complete=k.get('complete',True),assessment_complete=k.get('assessed',True),recommendations=[item],recommendations_ordered=k.get('ordered',not k.get('prefix')),citations=[])
        if t['recommendations_ordered'] or k.get('prefix'): item['rank']=1
        if k.get('prefix'):
            t['ranked_prefix']=1
            t['recommendations']+= [dict(name='Other',quote='Or try Other.')]
            text+=' Or try Other.'
        if k.get('support'):
            text+=' Exports PDF.'
            c=dict(quote='Exports PDF.',claim='Exports PDF.',support=k['support'],url=url)
            if k['support']!='unreviewed': c.update(checked_at=t['observed_at'],source_excerpt='Fixture only')
            t['citations'].append(c)
        t['raw_response']=text
        captures.append(t)
    captures.append(dict(trial_id=batch['trials'][-2]['trial_id'],status='blocked',prompt=prompt,raw_response='blocked',reason='Blocked',response_url=None,observed_at='2026-12-12T06:00:00Z'))
    write(wd/'captures.json',captures)
    cli('import','--capture','captures.json','--run',path)
    rep=json.loads(cli('report',path).stdout)['runs'][0]
    src=json.loads(cli('sources',path).stdout)['runs'][0]
    for (label,k),t,idx in zip(options,rep['trials'],src['trials']):
        print(label,t['context_class'],t['eligibility'],'strict',t['target_recommended'],'observed',t['observed_target_recommended'],'top3',t['top3'],'top5',t['top5'],[r['identity'] for r in idx.get('recommendations',[])])
    print('blocked/unobserved',[(t['status'],t['top3'],t['target_recommended']) for t in rep['trials'][-2:]])
    print('strict precision/coverage',[(key,rep['spontaneous_recommendation']['metrics'][key]) for key in ('citation_precision','citation_review_coverage')])
