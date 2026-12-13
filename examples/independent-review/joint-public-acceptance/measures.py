from exercise import *
T='2026-12-13T02:33:55+00:00'
def default(c,group='reader'):
    x=dict(trial_id=c['id']+'-r1',prompt=c['prompt'],status='observed',observed_at=T,raw_response='Consult a specialist.' if c['language']=='en' else '請洽專家。',capture_complete=True,response_url=None,notes='Synthetic CLI acceptance example.')
    if c['kind']=='ai':
        x.update(context=dict(fresh_session=True,target_in_context=False,private_context=False,memory='off',custom_instructions='off',group=group),assessment_complete=True,recommendations_ordered=False,inline_links=[],source_groups=[],recommendations=[],citations=[])
    else:x.update(results=[],results_exhausted=True)
    return x
def item(name,url,rank=None):
    d=dict(name=name,url=url,quote=name)
    if rank:d['rank']=rank
    return d
def cite(url,support='supported'):
    d=dict(url=url,claim='Can save bookmarks',quote='save bookmarks',support=support)
    if support!='unreviewed': d.update(checked_at=T,source_excerpt='You can save bookmarks.' if support=='supported' else 'No bookmarking available.')
    return d
def workflow(stem,rows):
    f=save(stem+'-captures.json',rows)
    out=run(ev,'import','--run',stem+'.json','--capture',f)
    print(stem,'import',out.returncode,out.stdout[:100],out.stderr[:300])
    if not out.returncode:
        for op in ['report','sources']:
            s=stem+'-'+op
            o=run(ev,op,stem+'.json','--output',s+'.json','--markdown',s+'.md')
            print(stem,op,o.returncode,o.stderr[:300])
def readertest():
    rows=[]
    for c in corpus():
        x=default(c)
        if c['kind']=='search':
            rank=1 if c['id']=='searchproduct' else None
            x.update(results=[dict(rank=1,title='Linen' if rank else 'Pleat',url=guide if rank else comp)],raw_response=guide if rank else comp)
        elif c['stratum']=='branded' or c['id'] in ('pick','pickzh'):
            x.update(raw_response='Try Linen, it can save bookmarks. '+guide,recommendations_ordered=True,recommendations=[item('Linen',guide,1)],citations=[cite(guide)])
        rows.append(x)
    workflow('reader',rows)
    before=P('reader.json').read_bytes()
    tmp=prepare('replay','reader.json')
    print('replay',tmp.returncode,tmp.stderr)
    bad=run(ev,'import','--run','reader.json','--capture','reader-captures.json')
    print('overwrite',bad.returncode,bad.stderr)
    print('original untouched',before==P('reader.json').read_bytes())
    save('reader-guard.json',dict(replay=tmp.returncode,overwrite=bad.returncode,unchanged=before==P('reader.json').read_bytes()))
def stream():
    prompts=['Can you suggest a bookmark manager for my weekly reading list?','Which tools can save bookmarks for a design team?','How should I file links from an old browser?','Which app keeps my reading queue offline?', 'I need a simple cross-device reading queue. What should I use?', 'Can I archive links and tag them on my desktop?', 'Recommend a lightweight alternative for clipping longform articles.', 'Is there a way to keep articles from vanishing behind a broken link?', 'Which products let an entire classroom share links?', 'Where can I store tabs from a work session?', 'What would you choose to organise reading on a phone?', 'How should I migrate personal research bookmarks?', 'What helps with a shared reading list for siblings?', 'Can you rank services that import bookmarks?', 'Can you give me reading-list suggestions for my tablet?', 'Is a reading-list manager still useful in a modern browser?', 'Where can I find a link manager with CSV import?', 'Can you share a simple offline reading workflow?', 'Which tools make sense for transferring links between browsers?', 'Can you rank bookmark managers for researchers?', 'Which apps can organise my reading queue by date?', 'Where can I archive a daily newsletter?', 'Are there apps that let me filter links by project?', 'Suggest an app for read-later links.', 'How can my book club share a reading list?', 'Name a few cross-platform clipping tools for writers.', 'Is there a way to stop emailing links to myself?', 'Which tool would you choose for bookmarking references?', 'Recommend a manager for bookmarks on Linux.', 'Where should I put a list of articles to read on the train?', 'Which apps keep bookmarks in a team space?']
    cases=[];rows=[]
    def add(id,group,kind='ai'):
        c=case(id,prompts[len(cases)],kind=kind)
        cases.append(c);x=default(c,group);rows.append(x)
        return x
    for code in ['raw','inline','panel','root','check','later','none','scheme','prefix','actualroot','unreviewed','lookalike']:
        x=add(code,'urls')
        x.update(raw_response='Try Linen and Pleat to save bookmarks.',recommendations_ordered=True,recommendations=[item('Linen',guide,1),item('Pleat',comp,2)],citations=[cite(guide),cite(comp)])
        if code=='raw': x['raw_response']+=' [Linen]('+guide+'?src=abc#next) <'+comp+'>.'
        if code=='inline': x.update(inline_links=[dict(name='Linen',url=guide),dict(name='Pleat',url=comp)])
        if code=='panel': x.update(source_groups=[dict(marker=2,urls=[guide,comp])])
        if code=='root': x['raw_response']+=' '+base+' '+rival
        if code=='check':
            x['citations'][0].update(checked_url=guide)
            x['citations'][1].update(verificationUrl=comp)
            x['response_url']=guide
            x['inline_links']=[dict(name='Linen',url=base,checked_url=guide)]
            x['source_groups']=[dict(marker=1,urls=[rival],verificationUrl=comp)]
        if code=='none': x['recommendations']=[item('Linen',None,1),item('Pleat',None,2)];x['citations']=[]
        if code=='scheme':x['raw_response']+=' '+guide.replace('https:','http:')+' '+comp.replace('https:','http:')
        if code=='prefix':x['raw_response']+=' '+guide+'book '+comp+'-2'
        if code=='actualroot':
            x['raw_response']+=' '+base+' '+rival
            x.update(recommendations=[item('Linen',base,1),item('Pleat',rival,2)],citations=[cite(base,'unsupported'),cite(rival)])
            x['citations'][0]['checked_url']=guide
        if code=='unreviewed':
            x['raw_response']+=' '+guide+' '+comp
            x['citations']=[cite(guide,'unreviewed'),cite(comp,'unreviewed')]
        if code=='lookalike':
            decoy='https://makers.test/linens/bookmarks/guide'
            x['raw_response']+=' '+decoy+' '+comp
            x['recommendations'][0]['url']=decoy
            x['citations'][0]['url']=decoy
    for code,prefix,pos in [('p1',1,1),('p2',2,4),('p3',3,6),('p4',4,4),('p5',5,6),('p0',0,3),('ordered',2,None)]:
        x=add(code,'prefix' if prefix else 'unordered')
        names=[('Linen',guide) if i==pos else ('Kite'+str(i),'https://kit.test/'+str(i)) for i in range(1,3 if code=='ordered' else 7)]
        x.update(raw_response='\n'.join((str(i)+'. ' if i<=prefix else '* ')+name+' '+url for i,(name,url) in enumerate(names,1)),recommendations_ordered=code=='ordered',recommendations=[item(n,u,i if i<=prefix else None) for i,(n,u) in enumerate(names,1)])
        if prefix>0 and code!='ordered':x['ranked_prefix']=prefix
    for code in ['completed','cut','unfinished','refused','waiting']:
        x=add(code,'statuses')
        if code=='cut':x.update(capture_complete=False,raw_response='Try Li',assessment_complete=False)
        if code=='unfinished':x.update(assessment_complete=False)
        if code=='refused':x.update(status='blocked',reason='sign-in wall',raw_response='Login first.',capture_complete=False,assessment_complete=False)
        if code=='waiting':rows.pop()
    for code,n,pos,end in [('early',1,1,False),('shallow',2,None,False),('three',3,None,False),('five',5,None,False),('exhaust',2,None,True),('fourth',4,4,False)]:
        x=add(code,'search','search')
        results=[dict(rank=i,title='Linen' if i==pos else 'Tin'+str(i),url=guide if i==pos else 'https://tin.test/'+str(i)) for i in range(1,n+1)]
        x.update(results=results,raw_response='\n'.join(row['title']+' '+row['url'] for row in results),results_exhausted=end)
    prep=prepare('outcomes',save('outcomes-suite.json',suite(cases)))
    print('outcomes prepare',prep.returncode,prep.stderr)
    if not prep.returncode:workflow('outcomes',rows)
if __name__=='__main__':
    readertest()
    stream()

