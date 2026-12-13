from drive import *
qs={q['id']:q for q in read('inputs/suite.json')['cases']}
T='https://folio.haus.example/kit/sheets/'
G=T+'guide'
R='https://github.com/cherry-smith/papercut'
F=('Fold',T)
A=('Zella','https://zella.example/type')
B=('Cypress','https://cypress.example')
C=('Flint','https://flint.example/join')
D=('Indigo','https://indigo.example/zine')
E=('Bindery','https://bindery.example/book')
X=('ModelKit','https://modelkit.example/cherry-smith/papercut')
fake='2026-12-12T22:45:00+00:00'
def base(key,raw):
    return dict(trial_id=key+'-r1',status='observed',observed_at=fake,prompt=qs[key]['prompt'],raw_response=raw,response_url=None,capture_complete=True,notes='Synthetic training example for a CLI test. No inference or live recommendation.')
def cite(link,s='supported',checked=None):
    ent=dict(url=link,claim='Includes trim preview',quote='It previews trim marks.',support=s)
    if s!='unreviewed':ent.update(source_excerpt='Trim preview enabled.' if s=='supported' else 'No trim preview.',checked_at='2026-12-12T22:48:00+00:00')
    if checked is not None:ent['checked_url']=checked
    return ent
def ans(k,ids=(),order=False,rawlinks=(),inline=(),panel=(),cites=(),**kw):
    intro='Try the following tools.'
    if type(order)==int:intro+=' I ranked only the first '+str(order)+'. The rest are in no particular order.'
    if order is True:intro+=' In order of preference:'
    if order is False:intro+=' I have no preference among these.'
    recs=[]
    lines=[intro]
    for idx,(name,url) in enumerate(ids,1):
        r=dict(name=name,url=url,quote='Try '+name+'.')
        prefix=''
        if order is True or type(order)==int and idx<=order:r['rank']=idx;prefix=str(idx)+'. '
        lines.append(prefix+r['quote']+(' '+url if url and url in rawlinks else ''))
        recs.append(r)
    if cites:lines.append('It previews trim marks. [1]')
    for link in rawlinks:
        if not any(url==link for name,url in ids):lines.append('More at '+link)
    obj=base(k,'\n'.join(lines))
    obj.update(context=dict(fresh_session=True,target_in_context=False,private_context=False,memory='off',custom_instructions='off',group='fold-fixture'),assessment_complete=True,recommendations_ordered=order if type(order)==bool else False,inline_links=[dict(name=n,url=u) for n,u in inline],source_groups=[dict(marker=1,urls=list(panel))] if panel else [],recommendations=recs,citations=list(cites))
    if type(order)==int:obj['ranked_prefix']=order
    obj.update(kw)
    return obj
def urls(*pairs):return [p[1] for p in pairs]
def broken(k):return ans(k,raw_response='The suggested applications are',capture_complete=False,assessment_complete=False,recommendations_ordered=None)
def pending(k):return ans(k,raw_response='Ask the press operator for the template.',assessment_complete=False,recommendations_ordered=None)
ai=[
ans('one',[('Fold',G),A],1,[G],[A],cites=[cite(G)]),
ans('three',[B,C,D,('Fold',G),E],3,urls(B,C,D,E),[('Fold',G)],cites=[cite(G,'unsupported')]),
ans('four',[A,B,C,('Fold',G),D],4,urls(A,B,C),panel=[G,D[1]],cites=[cite(G,'unreviewed')]),
ans('two',[A,B,X],2,urls(A,B,X)),
ans('five',[E,B,D,A,C,('Fold',T.rstrip('/')+'2/')],5,urls(E,B,D,A,C)+[T.rstrip('/')+'2/']),
ans('unordered',[('Fold',R),X],False,[R,X[1]]),
ans('guide-missing',[('Fold',G),('Zella',A[1]+'/whitepaper')],True,[T,A[1]],cites=[cite(G),cite(A[1]+'/whitepaper')]),
ans('late',[F,A],True,['https://typesetter.example/review'],cites=[cite(T,checked=T),cite(A[1],checked=A[1]),cite('https://typesetter.example/review',checked=T)],response_url=A[1],verificationUrl=T),
ans('names',[('Fold',None),('摺頁',None),('Glass Corners',None)],True),
broken('cut'),pending('notread'),
dict(base('block','Sign in to continue.'),status='blocked',reason='Authentication required.'),
ans('zh-list',[('摺頁',T),D],False,inline=[('摺頁',T),D],raw_response='可以試試摺頁和 Indigo，兩款各有優點。',recommendations=[dict(name='摺頁',url=T,quote='可以試試摺頁和 Indigo，兩款各有優點。'),dict(name='Indigo',url=D[1],quote='可以試試摺頁和 Indigo，兩款各有優點。')]),
broken('zh-cut'),pending('zh-wait'),
ans('brand-en',[F],True,[T]),
ans('brand-zh',[('摺頁',None)],True),
ans('named-web',[F],True,panel=[T]),
ans('named-repo',[('Fold',R)],True,[R]),broken('zh-zero')]
ss=[]
for k,pairs in [('s1',[('Fold',G)]),('s3',[A,B,C]),('s4',[E,D,X,('Fold',R)]),('s5',[A,B,C,D,E])]:
    results=[dict(rank=i,title=n,url=u) for i,(n,u) in enumerate(pairs,1)]
    ss.append(dict(base(k,'\n'.join(f"{r['rank']}. {r['title']} {r['url']}" for r in results)),results=results,results_exhausted=False))
write('inputs/answers-ai.json',ai)
write('inputs/answers-search.json',ss)
write('expected/rates.json',{'en-task':dict(captured=11,usable=9,presence=[4,9],top3=[1,7],top5=[2,6],cited=[3,9],supported=[1,8],precision=[1,2],coverage=[2,3]),'zh-TW-task':dict(captured=3,usable=1,presence=[1,1],top3=[0,0],top5=[0,0],cited=[0,1]),'zh-TW-category':dict(captured=1,usable=0,presence=[0,0],top3=[0,0],top5=[0,0]),'search':dict(top3=[1,4],top5=[2,3]),'branded':{'en':[1,1],'zh-TW':[2,3]}})
write('expected/identity.json',{'one':['target','other'],'three':['other','other','other','target','other'],'four':['other','other','other','target','other'],'two':['other']*3,'five':['other']*6,'unordered':['target','other'],'guide-missing':['unresolved_url','unresolved_url'],'late':['unresolved_url','unresolved_url'],'names':['unresolved_name','unresolved_name','other non-target name, no URL'],'zh-list':['target','other'],'brand-en':['target'],'brand-zh':['unresolved_name'],'named-web':['target'],'named-repo':['target']})
write('expected/citations.json',{'one':['target'],'three':['target'],'four':['target'],'guide-missing':['unresolved_url','unresolved_url'],'late':['unresolved_url','unresolved_url','other']})
write('expected/cutoffs.json',{'one':[True,True],'three':[False,None],'four':[False,True],'two':[None,None],'five':[False,False],'unordered':[None,None],'guide-missing':[False,False],'late':[False,False],'names':[False,False],'zh-list':[None,None],'s1':[True,True],'s3':[False,None],'s4':[False,True],'s5':[False,False]})
