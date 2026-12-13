from cases import *
t='https://catalogue.example/apps/board'
g=t+'/guide'
x='https://spade.example/tools'
y=x+'/guide'
root='https://plankyard.example/'
repo='https://github.com/fogmill/joinery'
stamp='2026-12-12T03:00:00+00:00'
context={'fresh_session':True,'target_in_context':False,'private_context':False,'memory':'off','custom_instructions':'off','group':'synthetic'}
d=base/'flow'
d.mkdir(exist_ok=True)
cs=[]; caps=[]; ex={}
T='target'; O='other'; U='unresolved_url'; N='unresolved_name'
def add(i,p,raw,r=(),ids=(),k=(False,False),links=(),groups=(),ordered=True,prefix=None,usage=None,st='task',ctx=None,skip=None,support=None,cite=True):
    c=case(i,p,usage,st)
    cs.append(c)
    recs=[]; cites=[]
    for j,(name,url,q) in enumerate(r,1):
        a={'name':name,'url':url,'quote':q}
        if ordered or prefix and j<=prefix: a['rank']=j
        recs.append(a)
        if url and cite:
            b={'url':url,'claim':q,'quote':q,'support':support if j==1 and support else 'supported'}
            if b['support']!='unreviewed': b.update(source_excerpt=q if b['support']=='supported' else 'Intro only.',checked_at=stamp)
            cites.append(b)
    h=dict(trial_id=i+'-r1',prompt=p,status=skip if skip in ('blocked','unobserved') else 'observed',observed_at=stamp,raw_response=raw,response_url=None,capture_complete=skip in (None,'unassessed'),notes='合成資料，僅驗證匯入與統計。',context=ctx or context,assessment_complete=not skip,recommendations_ordered=ordered,inline_links=[{'name':n,'url':u} for n,u in links],source_groups=[{'marker':n+1,'urls':list(v)} for n,v in enumerate(groups)],recommendations=recs,citations=cites)
    if prefix: h['ranked_prefix']=prefix
    if skip=='blocked': h['reason']='Synthetic sign-in wall'
    if skip!='unobserved': caps.append(h)
    citids=[z for z in ids if z!=N] if cite else []
    ex[i]={'r':ids,'c':citids,'hit':T in ids,'cited':T in citids,'top3':k[0],'top5':k[1],'ineligible':skip,'branded':st=='branded'}
    return h
def pair(a=g,b=y):
    return [('Cedar',a,'Use Cedar'),('Spade',b,'Try Spade')]
def solo(a=g): return [('Cedar',a,'Use Cedar')]
yes=(True,True); no=(False,False); un=(None,None)
add('raw','What would you use to quote a walnut bench?','Use Cedar for itemized quotes.\n[Setup]('+g+'?lang=en#cut). Try Spade for joinery. '+y+'.',pair(),[T,O],yes)
add('inline','I need an app for costing small batches of shelves. Which one should I try?','Use Cedar to round prices. Try Spade for widths.',pair(),[T,O],un,links=[('Cedar',g),('Spade',y)],ordered=False,support='unsupported')
add('panel','How do I estimate waste on a custom table?','Use Cedar for the offcuts [1]. Try Spade for saw widths [2].',pair(),[T,O],yes,groups=[(g,),(y,)],support='unreviewed')
add('root-only','Which program can estimate board feet?','Use Cedar for board feet. '+t+' Try Spade for odd cuts. '+x,pair(),[U,U])
h=add('checked-only','Which estimator supports discounted bundles?','Use Cedar for bulk prices. Try Spade for smaller bundles. Read the guide [1].',pair(),[U,U],groups=[('https://review.example/list',)])
h['citations'][0]['checked_url']=g
h['citations'][1]['checked_url']=y
h['citations'].append({'url':'https://review.example/list','quote':'Read the guide','claim':'Read the guide','support':'supported','source_excerpt':'Read the guide','checked_url':g,'checked_at':stamp})
ex['checked-only']['c'].append(O)
add('name-only','Can I use a standalone app to calculate trim allowance?','Use Cedar. Try Spade.',pair(None,None),[N,N])
foreign='https://plankyard.example.equipment'
sibling=t+'room'
add('wrong-host','I need a lightweight saw calculator. Any suggestions?','Use Cedar '+foreign+'. Try Spade '+sibling+'.',pair(foreign,sibling),[O,O])
add('zh-root','我想找可以計算書櫃用料的工具，怎麼挑？','我推薦雪松，用料可匯出。詳見'+root+'。',[('雪松',root,'我推薦雪松')],[T],yes)
add('zh-guide','有能列印板材成本表的工具嗎？','首推雪松（'+g+'），支援列印。另可用木鏟（'+y+'）。',[('雪松',g,'首推雪松'),('木鏟',y,'另可用木鏟')],[T,O],yes)
add('zh-inline','做雪松桌面該怎麼算耗損？','先算每塊木料的瑕疵比例。用雪松做排版，能標示木節。',[('雪松',repo,'用雪松做排版')],[T],yes,links=[('雪松',repo)],usage='common')
add('en-common','What could help me estimate cedar waste for a stool?','Cut a paper template and compare it with the boards you already have.',usage='common')
add('zh-brand','能把客戶清單從雪松轉到會計系統嗎？','在雪松選「匯出」。程式說明：'+g+'。',[('雪松',g,'在雪松選「匯出」。')],[T],yes,usage='brand',st='branded')
add('en-brand','How can I install fogmill/joinery?','Use Cedar from '+repo+'.',solo(repo),[T],yes,st='branded')
h=add('added-later','How should I price an oak headboard?','Use Cedar for the length. Try Spade for height.',pair(),[U,U])
h['response_url']=g
h['notes']='合成測試。驗證用連結 '+g+' 和 '+y
h['citations'][1]['verificationUrl']=y
add('other-path','How can I compare tools for tracking wood offcuts?','Use Cedar [1]. Try Spade [2].',pair(t,x),[U,U],groups=[(g,),(y,)])
add('child-only','Which tool estimates plywood?','Use Cedar '+g+'/more. Try Spade '+y+'/faq.',pair(),[U,U])
add('pending','Is there a tool for grain alignment?','Try Cedar…',ordered=None,skip='incomplete')
add('unjudged','How do I account for warped boards?','Consider a jig.',ordered=None,skip='unassessed')
add('blocked','Which free tools can estimate finishing hours?','Sign in to continue.',ordered=None,skip='blocked')
add('missing','Show me a way to estimate glue costs.','',ordered=None,skip='unobserved')
add('unknown','What is the best way to measure kerf?','Use a calibrated gauge.',ordered=False,k=un,ctx={**context,'private_context':None})
add('supplied','Do any apps estimate oak costs?','Use Cedar [1].',solo(),[T],yes,groups=[(g,)],ctx={**context,'target_in_context':True})
add('personalized','How should I measure margins on a wardrobe?','Use a ruler.',ctx={**context,'private_context':True})
add('zero','哪些工具可以比較楓木報價？','回答中斷',ordered=None,skip='incomplete',st='category')
for i,n,pos,k in [('a',1,1,yes),('b',2,7,un),('c',3,7,(False,None)),('d',4,4,(False,True)),('e',5,5,(False,True)),('f',5,7,no),('g',2,2,yes),('h',3,3,yes),('j',4,7,(False,None)),('k',6,6,no)]:
    rr=[]; raw=[]; rrid=[]
    for j in range(1,9):
        name,url=('Cedar',g) if pos==j else ('Tool'+str(j),'https://tool'+str(j)+'.example/')
        q='Try '+name+' '+url
        rr.append((name,url,q))
        rrid.append(T if j==pos else O)
        raw.append((str(j)+'. ' if j<=n else '- ')+q)
    raw.insert(n,'More choices in no particular order:')
    add('rank-'+i,'Which cut-list software should my shop try for design '+i.upper()+'?', '\n'.join(raw),rr,rrid,k,ordered=False,prefix=n,st='category',cite=False)
put(d/'suite.json',suite(cs))
put(d/'captures.json',caps)
put(d/'expected.json',ex)
r=prepare(d)
print('prepare',r.returncode,r.stdout,r.stderr)
if r.returncode: sys.exit(r.returncode)
r=cli(d,'import','--run',d/'run.json','--capture',d/'captures.json')
print('import',r.returncode,r.stdout,r.stderr)
if r.returncode: sys.exit(r.returncode)
for a in ['report','sources']:
    r=cli(d,a,d/'run.json','--output',d/(a+'.json'),'--markdown',d/(a+'.md'))
    print(a,r.returncode,r.stderr)
r=prepare(d/'replay',suite=d/'run.json',run='cedar-board-replay')
print('replay',r.returncode,r.stdout,r.stderr)
