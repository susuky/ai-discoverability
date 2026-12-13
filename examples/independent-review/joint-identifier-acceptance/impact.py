from cases import *
m=base/'matrix'
d=base/'blocked-batch'
d.mkdir(exist_ok=True)
cases=[get(m/i/'suite.json')['cases'][0] for i in ['material-en','material-zh','repo-external','repo-external-noscheme','neutral','neutral-zh']]
for x in ['ordinary','qualified']:
    out=d/x
    out.mkdir(exist_ok=True)
    put(out/'suite.json',suite(cases))
    r=prepare(out,run='external-collision')
    print(x,r.returncode,r.stdout,r.stderr,'run', (out/'run.json').exists(),'prompts',(out/'prompts.md').exists())
    for c in cases[2:4]:
        c['stratum']='branded'
    if r.returncode: continue
    caps=[]
    for c in cases:
        caps.append(dict(trial_id=c['id']+'-r1',prompt=c['prompt'],status='observed',observed_at='2026-12-12T03:00:00+00:00',raw_response='Use Cedar https://plankyard.example/.' if c['id'].startswith('repo-') else 'Use paper.',response_url=None,capture_complete=True,notes='合成資料，模擬誤歸到品牌後的統計。',context={'fresh_session':True,'target_in_context':False,'private_context':False,'memory':'off','custom_instructions':'off','group':'synthetic'},assessment_complete=True,recommendations_ordered=True,inline_links=[],source_groups=[],recommendations=[{'rank':1,'name':'Cedar','url':'https://plankyard.example/','quote':'Use Cedar'}] if c['id'].startswith('repo-') else [],citations=[]))
    put(out/'captures.json',caps)
    r=cli(out,'import','--run',out/'run.json','--capture',out/'captures.json')
    print('import',r.returncode,r.stdout,r.stderr)
    for a in ['report','sources']:
        r=cli(out,a,out/'run.json','--output',out/(a+'.json'),'--markdown',out/(a+'.md'))
        print(a,r.returncode,r.stdout,r.stderr)

