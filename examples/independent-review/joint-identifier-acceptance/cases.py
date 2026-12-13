import sys, os, subprocess, json, shlex, datetime
from pathlib import Path
here=Path.cwd()
sd=Path(os.environ['SKILL_DIR'])
base=Path(sys.argv[1]); base.mkdir(parents=True, exist_ok=True)
def put(p,o):
    Path(p).write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def get(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))
def execute(c,*cmd):
    a=list(map(str,cmd))
    with (base/'commands.sh').open('a') as f:
        print(shlex.join(a),file=f)
    r=subprocess.run(a,text=True,capture_output=True)
    record={'command':shlex.join(a),'stdout':r.stdout,'stderr':r.stderr,'code':r.returncode}
    put(c,record)
    return r
def cli(d,a,*args):
    return execute(d/f'{a}.log.json','python3','-B',sd/'scripts/evaluate.py',a,*args)
def prepare(d,suite=None,run='cedar-board',kind='ai'):
    d.mkdir(exist_ok=True,parents=True)
    return cli(d,'prepare','--suite',suite or d/'suite.json','--run-id',run,'--provider','Synthetic','--model','offline','--surface','synthetic-fixtures','--search-mode','off','--country','TW','--device','desktop','--kind',kind,'--output',d/'run.json','--prompts',d/'prompts.md')
def case(cid,p,usage=None,st='task',lang=None,kind='ai'):
    c={'id':cid,'kind':kind,'stratum':st,'language':lang or ('zh-TW' if any('\u4e00'<=x<='\u9fff' for x in p) else 'en'),'prompt':p}
    if usage: c['ambiguous_name_usage']=usage
    return c
def suite(cases,target=None):
    return {'schema_version':1,'suite_id':'cedar-board-qa','target':target or tgt,'cases':cases}
tgt={'name':'Cedar','aliases':['雪松'],'ambiguous_names':['Cedar','雪松'],'urls':['https://plankyard.example/','https://catalogue.example/apps/board/','https://github.com/fogmill/joinery','https://gitlab.com/fogmill/handoff']}
dist={**tgt,'name':'Fennoryll','aliases':['斐諾里'],'ambiguous_names':[]}
def matrix():
    table=[]
    def add(label,p,passed=False,u=None,st='task',target=None,kind='ai'):
        table.append({'case':case(label,p,u,st,kind=kind),'expected':'accept' if passed else 'block','target':target or tgt})
    add('material-en','Can I use cedar for outdoor benches without staining it?',True,'common')
    add('material-zh','雪松做浴室層架要先上保護漆嗎？',True,'common')
    add('material-en-pending','What glaze works over cedar?',False)
    add('material-zh-pending','想用雪松做寵物小屋，怎麼防潮？')
    add('brand-en','Will Cedar bill me again if I remove my team?',True,'brand','branded')
    add('brand-zh','能把客戶清單從雪松轉到會計系統嗎？',True,'brand','branded')
    add('brand-en-pending','Will Cedar bill me again if I remove my team?')
    add('brand-zh-pending','能把客戶清單從雪松轉到會計系統嗎？')
    add('brand-en-wrong','How do I upgrade Cedar to Pro?',False,'brand')
    add('brand-zh-wrong','如何買雪松的永久授權？',False,'brand')
    add('mixed','Can I price cedar shelving in Cedar?',True,'brand','branded')
    add('mixed-zh','把雪松的採購價填進雪松 App 要怎麼做？',True,'brand','branded')
    add('distinct-name','Can Fennoryll import invoices?',target=dist)
    add('distinct-zh','請問斐諾里適合團體採購嗎？',target=dist)
    add('distinct-name-sub','Which one includes a fennoryllium coating?',True,target=dist)
    add('neutral','Which tool can estimate cut lists from furniture sketches?',True)
    add('neutral-zh','家裡要做書櫃，如何從設計圖估算木材用量？',True)
    add('root-en','Can you explain https://plankyard.example?')
    add('root-zh','請看https://plankyard.example有免費估價嗎？')
    add('root-noscheme-en','Please read plankyard.example.')
    add('root-noscheme-zh','我在plankyard.example怎麼開發票？')
    add('root-zh-fullstop','推薦plankyard.example。')
    add('root-sub-zh','可以幫我看plankyard.example/start這頁嗎？')
    add('root-sub-query','Can you summarize https://plankyard.example/guide#invoice?')
    add('path-en','Please compare https://catalogue.example/apps/board.')
    add('path-noscheme','How do I enter cuts in catalogue.example/apps/board?')
    add('path-zh','怎麼使用https://catalogue.example/apps/board開單？')
    add('path-noscheme-zh','怎麼使用catalogue.example/apps/board開單？')
    add('path-noscheme-punc','幫我看（catalogue.example/apps/board），可以列印嗎？')
    add('path-descendant','請閱讀catalogue.example/apps/board/setup?v=2#cost後幫我開單。')
    add('repo-en','Can I download fogmill/joinery here?')
    add('repo-path-zh','想用fogmill/joinery做櫥櫃估價，怎麼開始？')
    add('repo-path-zh-dot','請讀fogmill/joinery。')
    add('repo-path-noscheme','能教我使用github.com/fogmill/joinery嗎？')
    add('repo-zh','請解釋https://github.com/fogmill/joinery提供的工具。')
    add('gitlab-path-zh','試過fogmill/handoff的人覺得怎麼樣？')
    add('repo-sub','Where is fogmill/joinery/releases mentioned?')
    add('repo-case','Please compare FOGMILL/Joinery.')
    add('repo-common','How do I price cedar at fogmill/joinery?',False,'common')
    add('url-common-zh','請用plankyard.example估雪松價格。',False,'common')
    add('domain-suffix','Please use https://plankyard.example.net/start to price this board.',True)
    add('domain-prefix','請查看https://myplankyard.example可否列印。',True)
    add('domain-sub','Compare https://other.plankyard.example to my quote.',True)
    add('path-sibling','請看catalogue.example/apps/boardroom可以列印嗎？',True)
    add('path-sibling-dash','Compare https://catalogue.example/apps/board-maker today.',True)
    add('path-sibling-parent','How can I use https://catalogue.example/apps?',True)
    add('path-wrong-host','Can I get this from https://external.example/apps/board?',True)
    add('repo-sibling','請查fogmill/joinery-lite能匯出報價單嗎？',True)
    add('repo-external','Does https://catalogue.example/fogmill/joinery accept discounts?',True)
    add('repo-external-noscheme','我在mirror.example/fogmill/joinery找不到報價單。',True)
    add('repo-suffix','Please compare windfogmill/joinery.',True)
    add('repo-prefix','Does fogmill/joinerykit handle taxes?',True)
    add('search-repo','如何安裝fogmill/joinery？',False,None,'category',kind='search')
    add('search-neutral','切料清單估算',True,None,'category',kind='search')
    add('search-brand','如何安裝fogmill/joinery？',True,None,'branded',kind='search')
    add('nonbrand-markdown','Do you have an alternative to [this](https://catalogue.example/apps/board)?')
    add('nonbrand-backtick','Check the docs at '+chr(96)+'plankyard.example'+chr(96)+'.')
    add('path-noscheme-period','Try catalogue.example/apps/board.')
    add('root-explicit-www','How much is https://www.plankyard.example?',True)
    add('root-other-scheme','What does http://plankyard.example offer?',True)
    m=base/'matrix'
    m.mkdir(exist_ok=True)
    put(m/'expected.json',table)
    output=[]
    for e in table:
        c=e['case']
        d=m/c['id']
        d.mkdir(exist_ok=True)
        put(d/'suite.json',suite([c],e['target']))
        r=prepare(d,kind=c['kind'])
        actual='accept' if r.returncode==0 else 'block'
        why=r.stderr.strip() or r.stdout.strip()
        p={'id':c['id'],'prompt':c['prompt'],'expected':e['expected'],'actual':actual,'exit_code':r.returncode,'ok':actual==e['expected'],'detail':why}
        if actual=='accept':
            prompts=(d/'prompts.md').read_text()
            run=get(d/'run.json')
            p['promptOK']=c['prompt'] in prompts and run['suite']['cases'][0]['prompt']==c['prompt']
            p['metadataOK']=all(k not in prompts for k in ['ambiguous_name_usage','ambiguous_names','"common"','"brand"','https://gitlab.com/fogmill/handoff'])
            p['ok']=p['ok'] and p['promptOK'] and p['metadataOK']
        output.append(p)
    put(m/'actual.json',output)
    print('matrix',len(output),'failures',sum(not x['ok'] for x in output))
    for x in output:
        if not x['ok']: print(x)
if __name__=='__main__' and sys.argv[2]=='matrix': matrix()
