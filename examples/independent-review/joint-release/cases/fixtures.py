from pathlib import Path
import json, datetime, subprocess, sys
def save(p,o):
    Path(p+'.json').write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
def load(p):
    return json.loads(Path(p+'.json').read_text())
base='https://paint.example/apps/canvas/'
guide=base+'data'
proof=base+'proof.csv'
alt='https://class.example/canvas/'
target=dict(name='Canvas',aliases=['畫布'],ambiguous_names=['Canvas','畫布'],urls=[base])
suite=dict(schema_version=1,suite_id='canvas-classes',target=target)
def case(i,p,kind='ai',stratum='task',lang='en'):
    return dict(id=i,kind=kind,stratum=stratum,prompt=p,language=lang)
classify=[
('en-generic','How do I stretch a canvas before painting?',False),
('tw-generic','水彩畫布要如何繃緊？',False),
('tw-generic-verb','我想在畫布上寫書法，用哪一種筆？',False),
('en-generic-prep','How do I transfer a drawing from paper to canvas?',False),
('en-explicit','Does Canvas export layered PNGs?',True),
('tw-explicit','請比較 Canvas 和 Procreate 內建的筆刷。',True),
('en-branded-verb','Does Canvas offer a student discount?',True),
('tw-branded-noun','Canvas 的月費是多少？',True),
('tw-url','我想知道 https://paint.example/apps/canvas/data 有什麼？',True),
('en-domain','Is paint.example/apps/canvas the correct address?',True),
('tw-ordinary','哪種紙的觸感最接近畫布？',False)]
for k,p,brand in classify:
    file='class-'+k
    save(file,dict(suite,cases=[case(k,p,lang='zh-TW' if k.startswith('tw') else 'en')]))
    proc=subprocess.run([sys.argv[1],sys.argv[2],'prepare','--provider','synthetic','--surface','fixture','--run-id',k,'--suite',file+'.json','--output',file+'-out.json'],capture_output=True,text=True)
    print(k,repr(p),'expected rejection' if brand else 'expected acceptance', 'actual',proc.returncode,proc.stdout.strip(),proc.stderr.strip())
cases=[
case('loose','What tools can I use to digitize my hand drawings?'),
case('lead','Which painting apps work well with a pressure pen?'),
case('tail','How should I choose an app for vector portraits?'),
case('only-check','How can I transfer layered drawings to my phone?'),
case('wrong-path','哪一款繪圖工具能分層輸出？',lang='zh-TW'),
case('review','我用觸控筆上色，工具怎麼選？',lang='zh-TW'),
case('same-name','I need a grading system for classes.'),
case('no-url','Where should I draw a diagram?'),
case('branded','Canvas 的筆刷能免費下載嗎？',lang='zh-TW',stratum='branded'),
case('unknown','Which pen app can I try from a browser?'),
case('private','What should I use for a colored sketch?'),
case('empty','Which app supports pigment mixing?',stratum='category'),
case('blocked','Can I preserve a scan as a vector?',stratum='category'),
case('cut','How do artists choose pigment sets?',stratum='category'),
case('miss3','無網路繪圖軟體','search','category','zh-TW'),
case('hit1','drawing with pen tools','search','category'),
case('miss2','watercolour sheets','search','category')]
save('suite',dict(suite,cases=cases))
now=datetime.datetime.now(datetime.timezone.utc).isoformat()
ctx=dict(fresh_session=True,private_context=False,target_in_context=False,memory='off',custom_instructions='off',group='mock')
def rec(name='Canvas',url=base,rank=None):
    return dict(name=name,url=url,quote=name,**({'rank':rank} if rank else {}))
def cit(claim,judgment,url=guide,**extras):
    support={} if judgment=='unreviewed' else dict(checked_at=now,source_excerpt='Layers export as SVG only. Brush prices vary.')
    return dict(claim=claim,quote=claim,url=url,support=judgment,**support,**extras)
caps=[]
def put(i,raw,rr=None,cc=None,ordered=True,**kwargs):
    p=next(c['prompt'] for c in cases if c['id']==i)
    record=dict(trial_id=i+'-r1',prompt=p,raw_response=raw,observed_at=now,capture_complete=True,response_url=None,status='observed',notes='Synthetic scoring fixture only. No search or inference.')
    if rr is not None:
        record.update(context=ctx,recommendations=rr,citations=cc or [],assessment_complete=True,recommendations_ordered=ordered)
    caps.append({**record,**kwargs})
put('loose','Use Canvas alongside Sketch. SVG export. No fee. CMYK printing.',[rec(),rec('Sketch',None)],[cit('SVG export','supported',checked_url=proof),cit('No fee','unsupported'),cit('CMYK printing','unreviewed')],False,inline_links=[dict(name='Canvas',url=base)],source_groups=[dict(marker=1,urls=[guide])])
put('lead','My first pick is Canvas '+base+' . Also try Ink and Pen.',[rec(rank=1),rec('Ink',None),rec('Pen',None)],ordered=False,ranked_prefix=1)
put('tail','1. Pix 2. Pen 3. Ink. Additional choices: Canvas '+base+' and Paper.',[rec('Pix',None,1),rec('Pen',None,2),rec('Ink',None,3),rec(),rec('Paper',None)],ordered=False,ranked_prefix=3)
put('only-check',json.dumps({'answer':'Use Canvas for SVG export.','verificationUrl':base,'checked_url':guide}),[rec(rank=1)],[cit('SVG export','supported',checked_url=guide)])
put('wrong-path','Canvas 可分層輸出。'+base,[rec(rank=1)],[cit('可分層輸出','supported',verificationUrl=proof)])
put('review','畫布支援觸控筆，完全免費。'+guide,[rec('畫布',guide,1)],[cit('支援觸控筆','unreviewed'),cit('完全免費','unsupported')])
put('same-name','Try Canvas for classes, see '+alt,[rec(url=alt,rank=1)])
put('no-url','Try Canvas.',[rec(url=None,rank=1)])
put('branded','Canvas 的免費筆刷 '+base,[rec(rank=1)],[cit('免費筆刷','unreviewed',base)])
put('unknown','Try Canvas '+base,[rec(rank=1)],context=dict(ctx,private_context=None))
put('private','Use Canvas '+base,[rec(rank=1)],context=dict(ctx,private_context=True))
put('blocked','Please wait for access.',status='blocked',reason='Synthetic block')
put('cut','Try Canvas '+base, [rec(rank=1)],capture_complete=False)
for name,urls in [('miss3',[alt,base.rstrip('/')+'s',base.replace('paint','paints')]),('hit1',[guide+'?brush=1#green']),('miss2',[alt,'https://other.example'])]:
    rows=[dict(rank=n,url=u,title='Page '+str(n)) for n,u in enumerate(urls,1)]
    put(name,json.dumps(rows),results=rows,results_exhausted=False)
save('captures',caps)
save('wrong-prompt',[caps[0],dict(caps[1],prompt='Changed prompt')])
