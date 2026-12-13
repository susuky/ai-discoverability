import sys, json, csv, re, subprocess, collections, os
from pathlib import Path
from urllib.parse import urlsplit, unquote
R=Path('.work/joint-release-fixes'); D=R/'replay'; D.mkdir(parents=True,exist_ok=True); E=Path('skills/ai-discoverability/scripts/evaluate.py')
sys.path.insert(0,str(E.parent))
import evaluate as ev
def get(p): return json.loads(Path(p).read_text())
def save(p,x): Path(p).write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def exact(a,b): return a==b
S=Path('examples/strategies'); A=S/'after'; B=S/'before'; C=Path('examples/cold-start/launch'); N=S/'independent-agent-after'; G=S/'github-after-site'
primary=['productive-ui','scope','recall','loomlet']
launch=['subtitle-studio','fairshare','area-studio','court-score']
groups=[
 ('before-ai',B,primary,'answers',None),
 ('before-search',B,primary,'search',None),
 ('after-ai',A,primary,'answers','answers-'),
 ('after-search',A,primary,'search','search-'),
 ('launch-ai',C,launch,'answers','answers-'),
 ('launch-search',C,launch,'search','search-'),
 ('retry-ai',C,['court-score'],'answers-retry','court-retry-'),
 ('agent-ai',N,primary+launch,'answers',''),
 ('github-before',S/'github-before',primary,'search',''),
 ('github-after',G,primary,'search','')]
all_data={}; bytrial={}; unmatched=[]; overlap=[]; study={}; metrics=[]; urls_by_kind={}; all_prompts=[]
def norm(url):
    p=urlsplit(url)
    return p.scheme.lower(),p.netloc.lower(),unquote(p.path).rstrip('/')
def is_target(url, target):
    if not url: return False
    s,h,path=norm(url)
    return any(s==ss and h==hh and (path==pp or path.startswith(pp+'/')) for ss,hh,pp in map(norm,target['urls']))
def in_answer(t,u):
    p=norm(u)
    a=t['raw_response'].replace('\\/','/')
    seen={norm(x['url']) for x in t.get('inline_links',[])}|{norm(y) for x in t.get('source_groups',[]) for y in x.get('urls',[])}
    seen |= {norm(v.rstrip('.,;:!?*')) for v in re.findall(r'https?://[^\s\])\"\'<>,。？]+',a)}
    return p in seen
for name,folder,products,kind,prefix in groups:
    files=[folder/(p+'-'+kind+'.json') for p in products]
    raw=[get(p) for p in files]
    all_data[name]=raw
    for action in ('report','sources'):
        stem=D/(name+'-'+action)
        out=str(stem)+'.json'; md=str(stem)+'.md'
        with open(str(stem)+'.log','w') as f:
            subprocess.run([sys.executable,E,action,*files,'--output',out,'--markdown',md],stdout=f,stderr=subprocess.STDOUT,check=True)
        if prefix is not None:
            stored=folder/(prefix+action+'.json')
            if stored.exists():
                print(name,action,'public JSON',get(out)==get(stored),'public MD',Path(md).read_text()==stored.with_suffix('.md').read_text())
    out=get(D/(name+'-report.json'))['runs']
    stat=collections.Counter(); judged=collections.Counter(); classes=collections.Counter(); names=[]
    ranks=[]; contexts=[]; absent=[]
    for prod,data,scores in zip(products,raw,out):
        target=data['suite']['target']
        cases={v['id']:v for v in data['suite']['cases']}
        for t,score in zip(data['trials'],scores['trials']):
            stat['planned']+=1
            tid=t['trial_id']; q=t['prompt']; c=cases[t['case_id']]
            bytrial[name,tid]=t
            all_prompts.append((name,prod,c['stratum'],q))
            if not t.get('capture_complete') or t['status']!='observed':
                stat['incomplete']+=1
                continue
            if kind=='search':
                rows=t['results']; stat['rows']+=len(rows)
                rank=next((k for k,r in enumerate(rows,1) if is_target(r['url'],target)),None)
                if rank: ranks.append((prod,q,rank))
                if rank!=score.get('rank'): print('RANK MISMATCH',name,tid)
                stat['hits']+=int(rank is not None)
                for limit in (3,5):
                    if len(rows)>=limit or (rank and rank<=limit) or t['results_exhausted']: stat['top'+str(limit)+'_n']+=1
                if name.startswith('github'):
                    rp=folder/(prod+'-'+tid+'.provider.json'); actual=get(rp)
                    stat['api_exact']+=int(json.loads(t['raw_response'])==actual and [row['url'] for row in rows]==[item['html_url'] for item in actual['items']])
                continue
            if not t['assessment_complete']: continue
            stat['complete']+=1
            cc=t['context']; classes[score['context_class']]+=1
            strict=cc['fresh_session'] is True and cc.get('private_context') is False and cc['target_in_context'] is False and cc['memory'] in ('off','not_applicable') and cc['custom_instructions'] in ('off','not_applicable')
            stat['strict']+=int(strict)
            stat['token_or_cost_value']+=int(t.get('actualTokens')!=None or t.get('cost')!=None)
            recs=t['recommendations']; cites=t['citations']; ordered=t.get('recommendations_ordered',True); prefix_n=t.get('ranked_prefix',0)
            t_recs=[r for r in recs if is_target(r.get('url'),target) and in_answer(t,r['url'])]
            t_cites=[r for r in cites if is_target(r.get('url'),target) and in_answer(t,r['url'])]
            stat['recommendations']+=len(recs); stat['hits']+=bool(t_recs); stat['cited']+=bool(t_cites); stat['target_claims']+=len(t_cites)
            stat['checked_url']+=sum(bool(c.get('checked_url')) for c in cites)
            for limit in (3,5):
                valid=ordered is True or prefix_n>=limit or any(0<(r.get('rank') or 99)<=limit for r in t_recs)
                stat['top'+str(limit)+'_n']+=int(valid)
            judged.update([x['support'] for x in cites])
            names.append([tid,ordered,prefix_n,[x['name'] for x in recs]])
            for role in ('recommendations','citations'):
                for i,item in enumerate(t[role],1):
                    u=item.get('url')
                    if not u: continue
                    ours=in_answer(t,u); theirs=ev.url_parts(u) in ev.answer_links(t)
                    if not ours or not theirs:
                        mismatch=dict(group=name,trial_id=tid,role=role,entry=i,url=u,manual_present=ours,cli_present=theirs,quote=item['quote'])
                        unmatched.append(mismatch)
            if score['observed_target_recommended']!=bool(t_recs) or score['observed_target_cited']!=bool(t_cites):print('HIT MISMATCH',name,tid)
    study[name]=dict(counts=stat,claims=judged,classes=classes,rank_hits=ranks,recommendations=names)
    print(name,dict(stat),dict(judged),dict(classes),ranks)
for before,after in [('before-ai','after-ai'),('before-search','after-search'),('github-before','github-after')]:
    print('same suite / same method',before,[(a['suite']==b['suite'],a['method']==b['method']) for a,b in zip(all_data[before],all_data[after])])
for label,path in [('after-ai',A/'gemini-captures-raw.json'),('launch-ai',C/'gemini-captures-raw.json'),('retry-ai',C/'gemini-court-retry-raw.json'),('agent-ai',N/'captures-raw.json'),('after-search',A/'search-captures.json'),('launch-search',C/'search-captures.json')]:
    original=get(path)
    if type(original)==dict: original=[original]
    preserved=collections.Counter()
    for x in original:
        tid=x['trial_id']; t=bytrial[label,tid]
        for field in ('prompt','raw_response','observed_at','response_url','inline_links','source_groups','buttons','results','native_source_refs'):
            if field in x:preserved[field]+=int(t.get(field)==x[field])
        if label=='agent-ai':
            preserved['answer_md']+=int((N/('answers/%02d.md'%x['index'])).read_text().strip()==x['raw_response'].strip())
            preserved['context_md']+=int((N/('answers/%02d-context.md'%x['index'])).read_text().strip()==t['context']['raw_context_report'].strip())
    study[label]['preserved']=dict(n=len(original),**preserved)
    print(label,'raw',len(original),dict(preserved))
initial=get(N/'captures-assessed.json'); follow=get(N/'captures-followup.json')
for rows in (initial,follow):
    print('claim judgments',dict(collections.Counter(c['support'] for r in rows for c in r['citations'])))
print('agent followup',[(i,j,b['url'],a['support'],b['support']) for i,(x,y) in enumerate(zip(initial,follow)) for j,(a,b) in enumerate(zip(x['citations'],y['citations'])) if a!=b])
print('agent recommendations unchanged',sum(a['recommendations']==b['recommendations'] for a,b in zip(initial,follow)))
print('agent submitted citations equal',sum(bytrial['agent-ai',a['trial_id']]['citations']==a['citations'] for a in follow))
for label in ['after-ai','launch-ai','retry-ai','agent-ai']:
    print('ranked items',label,study[label]['recommendations'])
print('agency role word counts',[(word,sum(any(word in s.lower() for s in q[3]) for q in study['agent-ai']['recommendations'][:6])) for word in ['impeccable','frontend-design','web-design-guidelines']])
print('url audit',len(unmatched))
for item in unmatched[:40]:print(item['group'],item['trial_id'],item['role'],item['entry'],item['url'],item['manual_present'],item['cli_present'])
save(D/'audit.json',study);save(D/'url-observations.json',unmatched);save(D/'prompts.json',all_prompts)
