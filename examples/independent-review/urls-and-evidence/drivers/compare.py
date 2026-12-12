#!/usr/bin/env python3
"""Compare frozen outcomes to the real installed CLI, including both exports."""
from pathlib import Path
import os,sys,json,re
os.chdir(Path(__file__).resolve().parent/sys.argv[1])
def read(s):return json.loads(Path(s).read_text())
def val(v): return (int(bool(v)),int(v is not None))
def ratio(n,d): return dict(hits=n,denominator=d,rate=(n/d if d else None))
def fmt(n,d): return f'{n}/{d} ({n/d:.1%})' if d else '— (0 valid)'
def save(s,v):Path(s).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n')
alltests={}
errors=[]
def eq(field,expected,actual):
    if expected!=actual:errors.append(dict(field=field,expected=expected,actual=actual))
def finish(group,id):
    alltests.setdefault(group,{})[id]=dict(passed=not errors,errors=errors.copy())
    errors.clear()
def mdrow(md,prefix):
    return next((line for line in md.splitlines() if line.startswith(prefix)),None)
for group in ['ai','harbor','edges','search']:
    expect=read(group+'.expect.json')
    captures=read(group+'.captures.json')
    r=read(group+'.report.json')['runs'][0]
    s=read(group+'.sources.json')
    rmd=Path(group+'.report.md').read_text()
    smd=Path(group+'.sources.md').read_text()
    original=read(group+'.json')['trials']
    for t,x,cap,imp in zip(r['trials'],s['runs'][0]['trials'],captures,original,strict=True):
        id=x['case_id'];e=expect[id];tid=id+'-r1'
        eq('trial_id',[tid]*4,[a['trial_id'] for a in (t,x,cap,imp)])
        eq('raw_response',cap['raw_response'],imp['raw_response'])
        section=smd.split('### '+tid+'\n')[1].split('\n### ')[0]
        if group=='search':
            eq('cutoff',e,[t['top3'],t['top5']])
            for i,result in enumerate(x['results'],1):
                hit=result['url'].startswith('https://maps.example.org/oxbow/')
                eq('target',hit,result['target'])
                eq('results.md',True,('| %s | %s | <%s> |'%(i,'yes' if hit else 'no',result['url'])) in section)
            finish(group,id);continue
        yes,no,pending=e['counts']
        cit=sum(e['counts'])>0
        support=True if yes else (None if pending else False)
        recommended=e['present']
        eq('top3/top5',[e['k3'],e['k5']],[t['top3'],t['top5']])
        eq('recommended',recommended,t['target_recommended'])
        eq('cited',cit,t['target_cited'])
        eq('supported',support,t['supported_citation'])
        eq('counts',e['counts'],[t['target_citation_counts'][k] for k in ('supported','unsupported','unreviewed')])
        eq('unresolved_citations',e['unresolved'],t['unresolved_citations'])
        if t['stratum']=='branded':
            eq('official_destination',cit or recommended,t['official_destination'])
            eq('branded.md',True,'Branded answers with an official destination 1/2 (50.0%)' in rmd)
        else:
            by=next(c for c in r['observed_recommendation_by_context'] if c['context_group']==id)
            metrics={k:val(v) for k,v in dict(target_recommended=recommended,top3=e['k3'],top5=e['k5'],target_cited=cit,supported_citation=support).items()}
            metrics.update(citation_precision=(yes,yes+no),citation_review_coverage=(yes+no,yes+no+pending))
            eq('metrics',{k:ratio(*v) for k,v in metrics.items()},by['metrics'])
            recmd='| '+id+' / cold_session | '+t['language']+' | task | 1 | 1 | '
            citmd='| '+id+' / cold_session / '+t['language']+' / task | '
            texts=[fmt(*v) for v in metrics.values()]
            eq('report.md rec',recmd+' | '.join(texts[:3])+' |',mdrow(rmd,recmd))
            eq('report.md citation',citmd+' | '.join(texts[3:])+' | '+ ' / '.join(map(str,e['counts']))+' |',mdrow(rmd,citmd))
        eq('report.md unresolved',bool(e['unresolved']),tid+' '+str(e['unresolved']) in rmd)
        for role in ('recommendations','citations'):
            rows=section.split('#### '+role.title()+' ·')[1].split('\n#### ')[0]
            for i,(item,input_item) in enumerate(zip(x[role],cap[role],strict=True),1):
                if role=='recommendations':
                    if e['rec_identity']: identity=e['rec_identity'][i-1].replace('target','confirmed')
                    else: identity='confirmed' if input_item.get('url') and recommended else 'other'
                elif i in e['unresolved']:identity='unresolved_url'
                else:identity='confirmed' if cit else 'other'
                field=role+'['+str(i)+']'
                eq(field+'.url',input_item['url'],item['url'])
                eq(field+'.identity',identity,item['identity'])
                eq(field+'.target',identity=='confirmed',item['target'])
                text={'confirmed':'yes','other':'no'}.get(identity,'unresolved')
                eq(field+'.md',True,('| %d | %s | '%(i,text)) in rows)
                if identity=='unresolved_url':
                    eq(field+'.repeated',False,any(v['trial_id']==tid and v['role']==role and v['entry']==i for vs in s['repeated_urls'].values() for v in vs))
        finish(group,id)
    assert len(alltests[group])==len(expect)
for id,accepted in read('names.expect.json').items():
    output=read('name-'+id+'-prepare.log.json')
    eq('prepare',0 if accepted else 2,output['code'])
    if not accepted:eq('why',True,'target leaked' in output['err'])
    finish('names',id)
for row in read('http/summary.json'):
    eq('independent GET',row['expected'][:3],row['reference'])
    eq('CLI output',row['expected'],row['actual'])
    eq('GETs, destination and output',True,row['ok'])
    finish('http',row['id'])
save('checks.json',alltests)
failed={}
for group,test in alltests.items():
    fail=[k for k,v in test.items() if not v['passed']]
    print(group,len(test)-len(fail),'/',len(test),fail)
    if fail: failed[group]={k:test[k] for k in fail}
save('failures.json',failed)
sys.exit(int(bool(failed)))
