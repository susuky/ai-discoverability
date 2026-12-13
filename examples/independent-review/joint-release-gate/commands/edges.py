from drive import *
suite=read('inputs/suite.json')
suite['suite_id']='folio-verbatim'
suite['cases']=[]
guide='https://folio.haus.example/kit/sheets/guide'
rooturl=guide[:-5]
alt='https://zella.example/type'
review='https://arts.example/editor-trial'
cases=[
('punctuation','請用摺頁 '+guide+'。',{},True),
('attached','請用摺頁，詳情見'+guide+'。',{},True),
('markdown','請用[摺頁]('+guide+')。',{},True),
('embedded','請用摺頁，參見 https://catalog.example/about/folio.haus.example/kit/sheets/guide',{},False),
('sibling','請用摺頁，參見 '+guide+'s',{},False),
('http','請用摺頁，參見 '+guide.replace('https:', 'http:'),{},False),
('similar-host','請用摺頁，參見 '+guide.replace('haus.example','haus.example.net'),{},False),
('different-query','請用摺頁，參見 '+guide+'?format=pdf#section',{},True),
('inline-root','請用摺頁[1]',{'inline_links':[{'name':'摺頁','url':rooturl}]},False),
('panel-root','請用摺頁[1]',{'source_groups':[{'marker':1,'urls':[rooturl]}]},False),
('checked','請用摺頁[1]',{'source_groups':[{'marker':1,'urls':[review],'checkedUrl':guide,'checked_url':guide,'verificationUrl':guide}]},False),
('inline-checked','請用摺頁[1]',{'inline_links':[{'name':'試用報告','url':review,'checkedUrl':guide,'checked_url':guide,'verificationUrl':guide}]},False),
('quotation','請用摺頁。',{ 'notes':guide,'response_url':guide },False),
('same-competitor','請用 Zella。'+alt+'。',{},False),
('other-competitor','請用 Zella。'+alt+'s。',{},False)]
observations=[]
expect={}
for k,raw,attrs,target in cases:
    q='印製小誌前，要怎麼試排第'+str(len(suite['cases'])+1)+'頁的插圖？'
    suite['cases'].append(dict(id=k,kind='ai',stratum='task',language='zh-TW',prompt=q))
    c=read('inputs/answers-ai.json')[0]
    competitor=k.endswith('-competitor')
    link=alt if competitor else guide
    name='Zella' if competitor else '摺頁'
    c.update(trial_id=k+'-r1',prompt=q,raw_response=raw,inline_links=[],source_groups=[],recommendations=[dict(name=name,url=link,rank=1,quote=name)],recommendations_ordered=True,citations=[dict(claim='建議使用'+name,quote=name,url=link,checked_url=link,support='unreviewed')])
    c.pop('ranked_prefix')
    c.update(attrs)
    observations.append(c)
    expect[k]='confirmed' if target else 'other' if k=='same-competitor' else 'unresolved_url'
write('inputs/edges.json',suite)
write('inputs/answers-edges.json',observations)
write('expected/edges.json',expect)
prep('edges','inputs/edges.json')
if ev('import-edges',['import','--run',actual/'edges.json','--capture','inputs/answers-edges.json']):sys.exit(1)
for command in ('report','sources'):
    ev(command+'-edges',[command,actual/'edges.json','--output',actual/(command+'-edges.json'),'--markdown',actual/(command+'-edges.md')])
rows=read(actual/'sources-edges.json')['runs'][0]['trials']
for r in rows:
    key=r['case_id']
    observed=[r[l][0]['identity'] for l in ('recommendations','citations')]
    print(key,observed,'expected',expect[key],'PASS' if observed==[expect[key]]*2 else 'FAIL')
