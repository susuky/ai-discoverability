#!/usr/bin/env python3
"""Independent synthetic observations. No live provider data. Run from a clean installation."""
import json, sys, os, subprocess, shlex, shutil
from pathlib import Path
os.chdir(Path(__file__).resolve().parent / sys.argv[1])
base = Path('.agents/skills/ai-discoverability/scripts')
def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
def cli(tag, *args):
    cmd = ['python3','-B',str(base/'evaluate.py'),*map(str,args)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    save(f'{tag}.log.json',dict(cmd=shlex.join(cmd),code=result.returncode,out=result.stdout,err=result.stderr))
    return result.returncode
def case(id, lang, prompt, kind='ai', stratum='task'):
    return dict(id=id,kind=kind,stratum=stratum,language=lang,prompt=prompt)
def prep(id,suite,kind='ai'):
    save(f'{id}.suite.json',suite)
    return cli(id+'-prepare','prepare','--suite',id+'.suite.json','--output',id+'.json','--prompts',id+'.prompts.md','--run-id',id,'--provider','independent-fixture','--model','synthetic','--surface','offline replay','--search-mode','off','--country','TW','--device','desktop','--kind',kind)
def batch(id,target,cases,captures,kind='ai'):
    save(id+'.captures.json',captures)
    if prep(id,dict(schema_version=1,suite_id=id,target=target,cases=cases),kind):
        print(id,'prepare failed'); return
    shutil.copyfile(id+'.json',id+'.blank.json')
    if cli(id+'-import','import','--run',id+'.json','--capture',id+'.captures.json'):
        print(id,'import failed'); return
    for mode in ['report','sources']:
        if cli(id+'-'+mode,mode,id+'.json','--output',id+'.'+mode+'.json','--markdown',id+'.'+mode+'.md'):
            print(id,mode,'failed')
    print(id,len(cases),'ran')
brand='Oxbow Weave'
home='https://maps.example.org/oxbow/'
guide=home+'guide'
target=dict(name=brand,aliases=['oxbow-weave','彎灣織圖'],urls=[home])
other='https://index.example.net/oxbow/'
date='2026-10-07T01:10:00+00:00'
en='Which tools would you pick for converting old river maps to editable layers?'
tw='我有幾張舊河道手繪圖，想轉成可修改的圖層，推薦用哪些工具？'
be='Does Oxbow Weave support reading contours?'
def rec(url,name=brand,rank=None):
    r=dict(name=name,url=url,quote=name)
    if rank is not None:r['rank']=rank
    return r
def cite(url,support='supported',quote='Reads contours',**kw):
    c=dict(claim=quote,quote=quote,url=url,support=support,**kw)
    if support!='unreviewed':c.update(source_excerpt='Reads contours / 可讀取等高線' if support=='supported' else 'Raster files only.',checked_at=date)
    return c
def cold(id):
    return dict(group=id,fresh_session=True,target_in_context=False,private_context=False,memory='off',custom_instructions='off')
def common(id,prompt,raw):
    return dict(trial_id=id+'-r1',status='observed',observed_at=date,prompt=prompt,raw_response=raw,response_url=None,capture_complete=True,notes='Independent synthetic test fixture')
def pair(id,raw,R,C,p=False,k3=None,k5=None,count=(0,0,0),bad=(),ri=(),lang='en',stratum='task',ordered=False,**kw):
    prompt=be if stratum=='branded' else (en if lang=='en' else tw)
    cs.append(case(id,lang,prompt,'ai',stratum))
    x=common(id,prompt,raw)
    x.update(context=cold(id),assessment_complete=True,recommendations_ordered=ordered,inline_links=[],source_groups=[],recommendations=R,citations=C)
    x.update(kw);caps.append(x)
    oracle[id]=dict(present=p,k3=k3,k5=k5,counts=count,unresolved=bad,rec_identity=ri)
def collection():
    return [],[],{}
cs,caps,oracle=collection()
yes=(1,0,0);ok=['target'];no=['unresolved_url']
a='Use Oxbow Weave. Reads contours.'
b='推薦彎灣織圖，可讀取等高線。'
c='可讀取等高線'
pair('actual',a+' [docs]('+guide+'?lang=en#intro)',[rec(guide)],[cite(guide)],True,count=yes,ri=ok)
pair('inline',b,[rec(guide,'彎灣織圖')],[cite(guide,quote=c)],True,count=yes,ri=ok,lang='zh-TW',inline_links=[dict(name='彎灣織圖',url=guide)])
pair('panel',b+'[2]',[rec(guide,'彎灣織圖')],[cite(guide,quote=c)],True,count=yes,ri=ok,lang='zh-TW',source_groups=[dict(marker=2,urls=[other,guide])])
pair('late',a,[rec(guide)],[cite(guide)],bad=[1],ri=no)
pair('rootonly',a+' '+home,[rec(home)],[cite(guide)],True,bad=[1],ri=ok)
pair('otherpage',a+' '+home+'guide-archive',[rec(guide)],[cite(guide)],bad=[1],ri=no)
pair('onlychecked',a+' '+other,[rec(guide)],[cite(other,checked_url=guide),cite(guide,checked_url=guide)],bad=[2],ri=no)
pair('probe',a+' [3]',[rec(guide)],[cite(guide)],bad=[1],ri=no,source_groups=[dict(marker=3,urls=[other],verificationUrl=guide)],inline_links=[dict(name=brand,url=other,checked_url=guide)],response_url=guide,probe=dict(url=guide),notes=guide)
pair('rawchecked',a+' '+other,[rec(other)],[cite(other,verificationUrl=guide)],ri=['other'])
pair('similar',a+' '+other,[rec(other)],[cite(other)],ri=['other'])
pair('unlinked',a,[rec(None)],[],ri=['unresolved_name'])
pair('prefix',a+' https://maps.example.org/oxbowtool/guide',[rec('https://maps.example.org/oxbowtool/guide')],[cite('https://maps.example.org/oxbowtool/guide')],ri=['other'])
pair('explicit','#1 Oxbow Weave '+home+'; #2 Tall Oak. Also consider Swift Tile.',[rec(home,rank=1),rec(None,'Tall Oak',2),rec(None,'Swift Tile')],[],True,True,True,ranked_prefix=2)
pair('two','#1 Tall Oak, #2 Swift Tile. Other options include Bend Map.',[rec(None,'Tall Oak',1),rec(None,'Swift Tile',2),rec(None,'Bend Map')],[],ranked_prefix=2)
pair('twotail','#1 Tall Oak, #2 Swift Tile. Other options include Oxbow Weave '+home,[rec(None,'Tall Oak',1),rec(None,'Swift Tile',2),rec(home)],[],True,ranked_prefix=2)
pair('three','#1 Tall Oak, #2 Swift Tile, #3 Storm. Other options include Oxbow Weave '+home,[rec(None,'Tall Oak',1),rec(None,'Swift Tile',2),rec(None,'Storm',3),rec(home)],[],True,False,None,ranked_prefix=3)
pair('full','1. Tall Oak\n2. Swift Tile',[rec(None,'Tall Oak',1),rec(None,'Swift Tile',2)],[],False,False,False,ordered=True)
pair('mixed',a+' Can export KML. Can read LAS. '+guide,[],[cite(guide),cite(guide,'unsupported','Can export KML'),cite(guide,'unreviewed','Can read LAS')],count=(1,1,1))
pair('unsupported',b+guide,[],[cite(guide,'unsupported',quote=c)],count=(0,1,0),lang='zh-TW')
pair('unreviewed',b+guide,[],[cite(guide,'unreviewed',quote=c)],count=(0,0,1),lang='zh-TW')
pair('branded',a+' '+guide,[],[cite(guide)],count=yes,stratum='branded')
pair('brandedlate',a+' '+home,[],[cite(guide)],bad=[1],stratum='branded')
pair('redirect',a+' https://links.example.org/leave?dest='+guide,[rec(guide)],[cite(guide)],bad=[1],ri=no)
pair('pathcase',a+' '+home+'Guide',[rec(guide)],[cite(guide)],bad=[1],ri=no)
pair('scheme',a+' '+guide.replace('https:','http:'),[rec(guide)],[cite(guide)],bad=[1],ri=no)
pair('punct',b+'說明文件：'+guide+'。',[rec(guide,'彎灣織圖')],[cite(guide,quote=c)],True,count=yes,ri=ok,lang='zh-TW')
save('ai.expect.json',oracle)
batch('ai',target,cs,caps)
cs,caps,oracle=collection()
home2='https://dock.example.com/harbor/'
H=dict(name='Harbor Kit',urls=[home2],aliases=['harbor-kit'])
for id,url in [('linked',home2+'guide'),('root',home2)]:
    raw='Use Harbor Kit. Reads contours. '+url
    pair(id,raw,[rec(url,'Harbor Kit')],[cite(home2+'guide')],True,count=yes if id=='linked' else (0,0,0),bad=[] if id=='linked' else [1],ri=ok)
save('harbor.expect.json',oracle)
batch('harbor',H,cs,caps)
cs,caps,oracle=collection()
for id,urls,exhausted,k3,k5 in [('first',[guide,other],False,True,True),('two',[other,other+'x'],False,None,None),('three',[other,other+'x',other+'y'],False,False,None),('exhausted',[other,other+'x'],True,False,False),('four',[other,other+'x',other+'y',home],False,False,True)]:
    prompt='old cartography river vectorizer'
    cs.append(case(id,'en',prompt,'search','category'))
    caps.append(dict(**common(id,prompt,'\n'.join(urls)),results=[dict(rank=i,title='Result '+str(i),url=url) for i,url in enumerate(urls,1)],results_exhausted=exhausted))
    oracle[id]=[k3,k5]
save('search.expect.json',oracle)
batch('search',target,cs,caps,'search')
bridge=dict(name='Bridge',aliases=['橋梁'],urls=[home],ambiguous_names=['Bridge','橋梁'])
named=[
 ('caps',target,'en','Can OXbOw WEAVE export GIS layers?',False),
 ('dash',target,'en','Can oxbow-weave export GIS layers?',False),
 ('alias',target,'zh-TW','請比較彎灣織圖與 QGIS 的圖層匯出。',False),
 ('brand-url',target,'zh-TW','可以用 https://maps.example.org/oxbow/guide 做圖嗎？',False),
 ('unrelated-url',target,'en','Use https://maps.example.org/oxbowtools/ to convert maps.',True),
 ('word',bridge,'en','How do I record a bridge inspection using my phone?',True),
 ('verb',bridge,'en','How can I bridge two maps with different projections?',True),
 ('zh-word',bridge,'zh-TW','如何在河道圖上標記橋梁與樹木的位置？',True),
 ('explicit',bridge,'en','Can Bridge export GeoJSON layers?',False),
 ('into',bridge,'en','How can I import the scanned map into Bridge?',False),
 ('from',bridge,'zh-TW','如何從 Bridge 匯出圖層？',False),
 ('zh-product',bridge,'zh-TW','如何從橋梁匯出圖層？',False),
 ('longnoun',bridge,'en','Which Bridge Inspection worksheets can I edit on a phone?',True),
 ('dash-noalias',dict(name=brand,aliases=[],urls=[home]),'en','Can Oxbow-Weave import elevation rasters?',False),
 ('near',target,'en','Which products can import files from the Oxbow Weavers Guild?',True),
 ('phrase',bridge,'en','Can I draw a bridge in a map editor?',True)]
save('names.expect.json',{id:expected for id,t,l,q,expected in named})
for id,t,l,q,expected in named:
    result=prep('name-'+id,dict(schema_version=1,suite_id='name-'+id,target=t,cases=[case('test',l,q)]))
    print(id,expected,'pass' if (result==0)==expected else 'FAIL',result)
