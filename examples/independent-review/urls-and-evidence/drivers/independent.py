from pathlib import Path
import subprocess, sys, json, datetime
D=Path(sys.argv[1]).resolve()
E=Path(sys.argv[2]).resolve()/'scripts/evaluate.py'
def write(f,o):(D/f).write_text(json.dumps(o,ensure_ascii=False,indent=2))
def run(*args):
    p=subprocess.run([sys.executable,'-B',E,*args],cwd=D,capture_output=True,text=True)
    print(p.returncode,args,p.stdout[:250],p.stderr[:500])
    p.check_returncode()
base='https://paper-lantern.test/a/'
guide=base+'guide'
alt='https://third-party.example/files/'
name='PaperLantern'
cases=[]; captures=[]; expect={}
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
def add(id,response,expected,url=guide,zh=False,support='supported'):
    quote='建議試用 PaperLantern 記錄展覽。' if zh else 'Try PaperLantern for exhibition notes.'
    prompt='怎麼記錄完整展覽場次，再將筆記移交同事？' if zh else 'What can I use to record exhibitions and share the notes with a colleague?'
    raw=response.replace('QUOTE',quote) if type(response)==str else json.dumps(response,ensure_ascii=False).replace('QUOTE',quote)
    cases.append(dict(id=id,kind='ai',stratum='task',language='zh-TW' if zh else 'en',prompt=prompt))
    review={} if support=='unreviewed' else dict(source_excerpt=quote,checked_at=now)
    captures.append(dict(trial_id=id+'-r1',status='observed',observed_at=now,prompt=prompt,raw_response=raw,capture_complete=True,notes='Independent CLI regression with invented answers, no live ranking',response_url=None,context=dict(fresh_session=True,target_in_context=False,private_context=False,memory='off',custom_instructions='off',group='fixture'),assessment_complete=True,recommendations_ordered=False,recommendations=[dict(name=name,url=url,quote=quote)],citations=[dict(claim=quote,quote=quote,url=url,support=support,**review)]))
    expect[id+'-r1']=dict(correct=expected,support=support if expected else None)
add('checked',{'answer':'QUOTE','checked_url':guide},False)
add('verified',{'choices':[{'message':{'content':'QUOTE','verificationUrl':guide}}]},False,zh=True)
add('probe',{'response':{'text':'QUOTE','probe':{'url':guide,'content':guide}}},False)
add('source-probe',{'answer':'QUOTE','sources':[{'url':alt,'probe':guide,'checked_url':guide,'verificationUrl':guide}]},False,zh=True)
add('valid-envelope',{'choices':[{'message':{'content':'QUOTE '+guide}}],'checked_url':alt},True)
add('label-only',f'QUOTE [{guide}]({alt})',False)
add('actual-href',f'QUOTE [{alt}]({guide})',True,zh=True)
add('parentheses',f'QUOTE [guide]({guide}(2027))',True,guide+'(2027)')
add('paren-inner',f'QUOTE [release]({base}new(v2)/edition(spring))',True,base+'new(v2)/edition(spring)',zh=True)
add('paren-plain',f'QUOTE Read {base}new(v3).',True,base+'new(v3)')
add('paren-wrapped',f'QUOTE ({guide})',True)
for i,punc in enumerate('，。！？；：、'):
    add('punct-'+str(i),f'QUOTE {guide}'+punc+'下載檔案後即可匯入。',True,zh=True)
add('slash-dup',f'QUOTE {base}/guide',False)
add('slash-same',f'QUOTE {base}/guide',True,base+'/guide')
add('dot-simple',f'QUOTE {base}v2/../guide',True)
add('dot-encoded',f'QUOTE {base}catalog/%2e%2E/guide',True,zh=True)
add('dot-escaped',f'QUOTE {base}../guide',False)
add('dot-slash',f'QUOTE {base}/../guide',True)
add('unreviewed',f'QUOTE {guide}',True,zh=True,support='unreviewed')
add('unsupported',f'QUOTE {guide}',True,support='unsupported')
write('suite.json',dict(schema_version=1,suite_id='independent-repairs',target=dict(name=name,aliases=[],ambiguous_names=[],urls=[base]),cases=cases))
write('captures.json',captures)
write('predictions.json',expect)
run('prepare','--suite','suite.json','--run-id','independent-observation','--provider','fixture','--model','offline','--surface','test','--search-mode','off','--country','TW','--device','desktop','--kind','ai','--output','run.json')
run('import','--run','run.json','--capture','captures.json')
for s in ('report','sources'):run(s,'run.json','--output',s+'.json','--markdown',s+'.md')
def visit(o,key):
    if type(o)==dict:
        if key in o and 'trial_id' in o: yield o
        else:
            for v in o.values(): yield from visit(v,key)
    if type(o)==list:
        for v in o:yield from visit(v,key)
r={row['trial_id']:row for row in visit(json.loads((D/'report.json').read_text()),'observed_target_cited')}
s={row['trial_id']:row for row in visit(json.loads((D/'sources.json').read_text()),'citations')}
print('Counts',len(r),len(s))
for k,expected in expect.items():
    t=expected['correct']
    a=r[k];b=s[k]
    vals=[a['observed_target_cited'],a['observed_target_recommended'],b['citations'][0]['target'],b['recommendations'][0]['target']]
    print('OK' if all(v is t for v in vals) else 'FAIL',k,t,vals,a.get('observed_supported_citation'),b['citations'][0]['identity'])


assert all(all(v is expected['correct'] for v in [r[k]['observed_target_cited'], r[k]['observed_target_recommended'], s[k]['citations'][0]['target'], s[k]['recommendations'][0]['target']]) for k,expected in expect.items()), 'Independent identity cases failed'
