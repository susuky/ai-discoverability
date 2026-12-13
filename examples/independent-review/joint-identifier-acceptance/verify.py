from cases import *
d=base/'flow'
m=base/'matrix'
b=base/'blocked-batch'
ct=b/'control'
ct.mkdir(exist_ok=True)
s=get(b/'ordinary/suite.json')
old=s['target']['urls'][2]
s['target']['urls'][2]='https://github.com/fogmill/millwork'
put(ct/'suite.json',s)
u=prepare(ct,run='external-control')
print('control prepare',u.returncode,u.stderr)
for a in ['import','report','sources']:
    args=['--run',ct/'run.json','--capture',b/'qualified/captures.json'] if a=='import' else [ct/'run.json','--output',ct/(a+'.json'),'--markdown',ct/(a+'.md')]
    r=cli(ct,a,*args)
    print('control',a,r.returncode,r.stderr)
checks=[]
def test(i,exp,act):
    p={'id':i,'expected':exp,'actual':act,'ok':exp==act}
    checks.append(p)
    if not p['ok']: print('DIFF',i,exp,act)
def units(g):
    return {k:[h['hits'],h['denominator']] for k,h in g['metrics'].items()}
for item,res in [('qualified',[0,4]),('control',[2,6])]:
    test(item,res,units(get(b/item/'report.json')['runs'][0]['spontaneous_recommendation'])['target_recommended'])
test('ordinary-batch',0,get(b/'ordinary/prepare.log.json')['code'])
suite=get(d/'suite.json')
run=get(d/'run.json')
replay=get(d/'replay/run.json')
caps=get(d/'captures.json')
rr=get(d/'report.json')['runs'][0]
src=get(d/'sources.json')
ex=get(d/'expected.json')
test('suite-retained',True,suite==run['suite'])
test('replay-under-new-id',True,replay['run_id']!=run['run_id'] and replay['suite']==suite and all(t['status']=='unobserved' and 'raw_response' not in t for t in replay['trials']))
test('no-classification-in-prompts',True,all(w not in (d/'prompts.md').read_text() for w in ['ambiguous_name','common','branded','https://plankyard.example','Synthetic']))
test('bodies',True,all(c['prompt'] in (d/'prompts.md').read_text() for c in suite['cases']))
test('answer-preserved',len(caps),sum(all(t.get(k)==v for k,v in c.items()) for c in caps for t in run['trials'] if t['trial_id']==c['trial_id']))
def items(data): return {t['trial_id'][:-3]:t for t in data['trials']}
st=items(src['runs'][0])
rt=items(rr)
for i,e in ex.items():
    a=rt[i]; q=st[i]
    if e['ineligible']:
        z=e['ineligible']
        test(i+'-eligibility','incomplete_capture' if z=='incomplete' else z,a['eligibility'])
        test(i+'-no-source',True,not q.get('recommendations') and not q.get('citations'))
        continue
    test(i+'-hit',[e['hit'],e['top3'],e['top5'],e['cited']],[a['observed_'+k] for k in ['target_recommended','top3','top5','target_cited']])
    if e['branded']: test(i+'-official',True,a['official_destination'])
    if i in ('unknown','personalized','supplied'): test(i+'-notcold',None,a['target_recommended'])
    for key,field in [('r','recommendations'),('c','citations')]:
        test(i+'-'+key,e[key],['target' if h['identity']=='confirmed' and h['target'] else h['identity'] for h in q[field]])
    test(i+'-unresolved-cites',[n for n,h in enumerate(e['c'],1) if h=='unresolved_url'],a['unresolved_citations'])
    test(i+'-unresolved-recs',[n for n,h in enumerate(e['r'],1) if h.startswith('unresolved_')],a['unresolved_entries'])
untraceable=[]
for url,rows in src['repeated_urls'].items():
    for entry in rows:
        k=entry['trial_id'][:-3]
        if ex[k]['r' if entry['role']=='recommendations' else 'c'][entry['entry']-1].startswith('unresolved_'):
            untraceable.append([url,entry])
test('no-unresolved-url-repeat',[],untraceable)
test('strict',{'target_recommended':[16,24],'top3':[8,22],'top5':[10,20],'target_cited':[6,24],'supported_citation':[4,23],'citation_precision':[4,5],'citation_review_coverage':[5,6]},units(rr['spontaneous_recommendation']))
for c in rr['observed_recommendation_by_context']:
    if c['context_class']!='cold_session': continue
    i=c['language']+'/'+c['stratum']
    if i=='zh-TW/category':
        test(i+'-zero',True,all(v['denominator']==0 and v['rate'] is None for v in c['metrics'].values()))
    if i=='en/category':
        test(i+'-partial',[[10,10],[3,9],[5,7]],[units(c)[k] for k in ['target_recommended','top3','top5']])
    if i=='en/task':
        test(i+'-captured-usable',[13,11],[c['status_counts']['observed'],c['metrics']['target_recommended']['denominator']])
test('markdown-captured-usable',True,'| synthetic / cold_session | en | task | 14 | 13 | 11 |' in (d/'report.md').read_text())
put(d/'comparisons.json',checks)
print('checks',len(checks),'differences',sum(1 for p in checks if not p['ok']))
print('matrix accepted',sum(h['actual']=='accept' for h in get(m/'actual.json')))
print('sources totals',sum(len(t.get('recommendations',[])) for t in st.values()),sum(len(t.get('citations',[])) for t in st.values()))

