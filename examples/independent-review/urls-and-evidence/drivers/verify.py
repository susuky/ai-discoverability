import json, pathlib, re, sys
D=pathlib.Path(sys.argv[1]).resolve()
read=lambda name:(D/name).read_text()
load=lambda name:json.loads(read(name+'.json'))
report=load('report')['runs'][0]
sources=load('sources')
rmd=read('report.md');smd=read('sources.md')
assert len(report['trials'])==len(sources['runs'][0]['trials'])==8
for trial,source in zip(report['trials'],sources['runs'][0]['trials']):
    key=trial['trial_id']
    assert key==source['trial_id']
    hit='-no-' not in key
    assert trial['target_recommended']==trial['target_cited']==hit
    if not key.startswith('colon-'):assert trial['official_destination']==hit
    assert trial['unresolved_citations']==([] if hit else [1])
    rows=source['recommendations']+source['citations']
    assert all(row['target']==hit and row['identity']==('confirmed' if hit else 'unresolved_url') for row in rows)
    section=smd.split('\n### '+key+'\n',1)[1].split('\n### ',1)[0]
    scored=re.findall(r'^\| \d+ \| (yes|unresolved|no) \|',section,re.M)
    assert scored==(['yes' if hit else 'unresolved']*len(rows)),(key,scored)
    print(key,'confirmed' if hit else 'unresolved',len(rows),'source entries matched in JSON and Markdown')
assert set(sources['repeated_urls'])=={'https://archipelago.example/tideseam/shore','https://archipelago.example/tideseam/salinity'}
assert 'Branded answers with an official destination 3/6 (50.0%).' in rmd
def check(g,counts,hits,total,label):
    yes,no,pending=counts
    assert g['target_citation_counts']==dict(supported=yes,unsupported=no,unreviewed=pending)
    text=[]
    for key,n,d in [('target_recommended',hits,total),('target_cited',hits,total),('supported_citation',hits,total),('citation_precision',yes,yes+no),('citation_review_coverage',yes+no,sum(counts))]:
        assert g['metrics'][key]==dict(hits=n,denominator=d,rate=n/d)
        text.append(f'{n}/{d} ({100*n/d:.1f}%)')
    if label:
        line='| '+label+' | '+' | '.join(text[1:])+' | '+' / '.join(map(str,counts))+' |'
        assert line in rmd,line
    print(label or 'all task trials',counts,text)
for g in report['groups']+report['observed_recommendation_by_context']:
    key=g['stratum'],g['language']
    label=' / '.join((g[k] for k in (['kind','stratum','language'] if 'kind' in g else ['context_group','context_class','language','stratum'])))
    check(g,*{('task','en'):((1,2,1),1,1),('task','zh-TW'):((3,1,2),1,1),('branded','zh-TW'):((3,0,0),3,6)}[key],label)
check(report['spontaneous_recommendation'],(4,3,3),2,2,None)
e=load('evidence')
assert e['linked'] and all(e[k]['found'] and e[k]['status']==200 for k in ('entry','document'))
print('HTTP evidence OK. All checks passed.')

