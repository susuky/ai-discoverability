from drive import *
import re
checks=[]
def check(key,value,expected):
    ok=value==expected
    checks.append(dict(case=key,expected=expected,actual=value,ok=ok))
    if not ok:print('FAIL',key,value,expected)
observed={i['id']:i for i in map(json.loads,(actual/'commands.jsonl').read_text().splitlines())}
for row in read('expected/probes.json'):check('probe-'+row['id'],observed['probe-'+row['id']]['exit'],row['exit'])
suite=read('inputs/suite.json')
for kind,text in read('expected/prompts.json').items():
    run=read(actual/(kind+'.json'))
    replay=read(actual/('replay-'+kind+'.json'))
    check(kind+' suite and classifications',run['suite']=={**suite,'cases':[q for q in suite['cases'] if q['kind']==kind]},True)
    check(kind+' replay blank and same suite',replay['suite']==run['suite'] and all(t['status']=='unobserved' and not t.get('raw_response') for t in replay['trials']) and [r['case_id'] for r in replay['trials']]==[r['case_id'] for r in run['trials']],True)
    md=(actual/(kind+'.md')).read_text()
    check(kind+' literal prompts',re.split(r'^## Prompt \d+ \([^\n]+\)\n\n',md,flags=re.M)[1:]==[p+('\n\n' if i<len(text)-1 else '\n') for i,p in enumerate(text)],True)
    check(kind+' no classification',not any(t in md for t in ('ambiguous_name_usage','branded','common','fold-printing','cherry-smith/papercut' if kind=='search' else 'named-repo')),True)
    check(kind+' replay same text',md==(actual/('replay-'+kind+'.md')).read_text(),True)
    captures={r['trial_id']:r for r in read('inputs/answers-'+kind+'.json')}
    for r in run['trials']:
        if r['trial_id'] not in captures: continue
        original=captures[r['trial_id']]
        check(kind+' '+r['trial_id']+' originals',all(r.get(k)==v for k,v in original.items() if k in ['raw_response','prompt','source_groups','inline_links','recommendations','citations']),True)
report=read(actual/'report.json')['runs']
trials={t['trial_id'][:-3]:t for run in report for t in run['trials']}
for k,row in read('expected/cutoffs.json').items():check(k+' top3, top5',[trials[k]['top3'],trials[k]['top5']],row)
sources=read(actual/'sources.json')
entries={t['case_id']:t for run in sources['runs'] for t in run['trials']}
for file,role in [('identity','recommendations'),('citations','citations')]:
    for key,row in read('expected/'+file+'.json').items():
        check(key+' '+role,[[a['identity'],a['target']] for a in entries[key][role]],[['confirmed' if v=='target' else 'other' if v.startswith('other ') else v,v=='target'] for v in row])
check('names only',trials['names']['unresolved_entries'],[1,2])
check('third name without URL',entries['names']['recommendations'][2]['url'],None)
for key in ('late','guide-missing'):
    check(key+' unresolved positions', [trials[key][k] for k in ('unresolved_entries','unresolved_citations')],[[1,2],[1,2]])
check('cross-list overlap', len(sources['repeated_urls']['https://folio.haus.example/kit/sheets/guide']),7)
check('unresolved overlap',[entry for items in sources['repeated_urls'].values() for entry in items if entry['trial_id'] in ('late-r1','guide-missing-r1')],[])
labels={'presence':'target_recommended','top3':'top3','top5':'top5','cited':'target_cited','supported':'supported_citation','precision':'citation_precision','coverage':'citation_review_coverage'}
rates=read('expected/rates.json')
for k,row in rates.items():
    if k=='branded':
        for language,score in row.items():
            answers=[t['official_destination'] for t in report[0]['trials'] if t['language']==language and t['stratum']=='branded']
            check(language+' official_destination',[sum(answers),len(answers)],score)
        continue
    g=report[1]['groups'][0] if k=='search' else next(g for g in report[0]['observed_recommendation_by_context'] if g['language']+'-'+g['stratum']==k and g['context_group']=='fold-fixture')
    for label,value in row.items():
        if label=='captured':check(k+' '+label,g['status_counts']['observed'],value)
        elif label=='usable':check(k+' '+label,g['eligibility_counts'].get('eligible',0),value)
        else:
            metric=g['metrics'][labels[label]]
            check(k+' '+label,[metric['hits'],metric['denominator']],value)
            if not value[1]:check(k+' '+label+' null',metric['rate'],None)
md=(actual/'report.md').read_text()
for fragment in ['Captured | Usable','| en | task | 11 | 11 | 9 |','| zh-TW | category | 1 | 1 | 0 | — (0 valid)','| zh-TW | task | 3 | 3 | 1 | 1/1 (100.0%) | — (0 valid) | — (0 valid)']:check('markdown '+fragment,fragment in md,True)
edgeRows=read(actual/'sources-edges.json')['runs'][0]['trials']
expectedEdges=read('expected/edges.json')
for entry in edgeRows:
    key=entry['case_id']
    check('edge '+key,[entry[role][0]['identity'] for role in ('recommendations','citations')],[expectedEdges[key]]*2)
for tag,code,value,word in [('guessed',404,None,'unknown'),('explicit',200,True,'yes')]:
    audit=read(actual/('audit-'+tag+'.json'))
    check('Recall '+tag,[audit['pages'][0]['status'],audit['sitemaps'][0]['status'],audit['pages'][0]['sitemap_listed'],'| '+word+' |' in (actual/('audit-'+tag+'.md')).read_text()],[200,code,value,True])
write(actual/'comparisons.json',checks)
print('Passed',sum(t['ok'] for t in checks),'of',len(checks))
