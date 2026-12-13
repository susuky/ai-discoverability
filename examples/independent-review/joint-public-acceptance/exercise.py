from pathlib import Path as P
import subprocess as sp,json,sys,shlex,datetime,os,copy
os.chdir(P(__file__).absolute().parent)
skill='fresh/.agents/skills/ai-discoverability'
ev=skill+'/scripts/evaluate.py'
audit=skill+'/scripts/audit.py'
settings=['--provider','Synthetic','--model','scripted','--surface','offline constructed examples','--search-mode','off','--country','TW','--device','desktop']
def save(name,data):
    P(name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    return name
def load(name):
    return json.loads(P(name).read_text())
def run(*args):
    p=sp.run(['python3',*args],text=True,capture_output=True)
    with open(os.environ.get('JOURNAL','operations.jsonl'),'a') as f:
        print(json.dumps(dict(command=shlex.join(p.args),status=p.returncode,stdout=p.stdout.strip(),stderr=p.stderr.strip()),ensure_ascii=False),file=f)
    return p
def prepare(name,suite,options=[]):
    return run(ev,'prepare','--suite',suite,'--run-id',name,*settings,'--output',name+'.json','--prompts',name+'.md',*options)
def case(id,prompt,lang='en',strat='task',kind='ai',usage=None):
    d=dict(id=id,kind=kind,stratum=strat,language=lang,prompt=prompt)
    if usage: d['ambiguous_name_usage']=usage
    return d
base='https://makers.test/linen/'
guide=base+'bookmarks/guide'
rival='https://other.test/pleat'
comp=rival+'/faq'
target=dict(name='Linen',aliases=['亞麻','Fjordink'],urls=[base,'https://github.com/weavers/linen-app'],ambiguous_names=['Linen','亞麻'])
def suite(cases,t=target):
    return dict(schema_version=1,suite_id='reader-linen-v1',target=t,cases=cases)
def corpus():
    return [
        case('cloth','How can I transfer a pencil sketch from linen to silk without smearing?',usage='common'),
        case('fabric','用亞麻縫窗簾，裁剪前要先下水嗎？','zh-TW',usage='common'),
        case('pricecloth','What should I pay for a metre of washed linen for summer trousers?',usage='common'),
        case('clothprice','買三碼亞麻布要花多少錢？','zh-TW',usage='common'),
        case('transfer','Can I move all my Pocket bookmarks over to Linen in one go?',strat='branded',usage='brand'),
        case('movezh','要怎樣把書籤從亞麻搬回瀏覽器？','zh-TW','branded',usage='brand'),
        case('price','How much would a team of five pay per seat for Linen?','en','branded'),
        case('pricezh','亞麻有沒有給非營利組織年繳折扣？','zh-TW','branded'),
        case('mixed','I research linen textiles. Will Linen sync my saved articles?','en','branded'),
        case('unique','Where can I download Fjordink?','en','branded'),
        case('namedurl','怎麼使用 '+guide+'?src=TW#open 存下剪報？','zh-TW','branded'),
        case('repo','How do I install weavers/linen-app?','en','branded'),
        case('pick','I keep losing bookmarks on my commute. What should I try offline?'),
        case('pickzh','手機和桌機的書籤散在各處，有什麼整理方法？','zh-TW'),
        case('searchcloth','linen weave density per inch','en','category','search','common'),
        case('searchproduct','亞麻 教育版訂閱','zh-TW','branded','search','brand'),
        case('searchtask','offline bookmark manager for cyclists','en','category','search')]
def controls():
    cases=corpus()
    d=save('reader-suite.json',suite(cases))
    r=prepare('reader',d)
    print('reader',r.returncode,r.stderr)
    tests=[]
    for c in cases:
        if 'ambiguous_name_usage' in c or c['id'] in ('price','pricezh','unique','namedurl','repo','mixed'):
            c=c.copy()
            c['stratum']='task' if c['kind']=='ai' else 'category'
            c.pop('ambiguous_name_usage',None)
            tests.append(c)
    tests.extend([case('unsure','What about Linen for my studio?'),case('unsurezh','這次用亞麻好嗎？','zh-TW'),case('url-common','How do I use '+base+' for my wardrobe?',usage='common'),case('unique-common','請說明 Fjordink 的退訂步驟。','zh-TW',usage='common'),case('repocommon','How do I install weavers/linen-app?',usage='common'),case('brand-task','Does Linen support article tags?',usage='brand')])
    out=[]
    for c in tests:
        stem='untagged-'+c['id']
        rr=prepare(stem,save(stem+'-suite.json',suite([c])))
        out.append(dict(input=c,expected='reject',code=rr.returncode,message=rr.stderr.strip() or rr.stdout.strip()))
        print(stem,rr.returncode,rr.stderr[-160:].strip())
    save('prepare-checks.json',out)
if __name__=='__main__':
    controls()

