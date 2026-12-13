import json,sys,collections,csv
from pathlib import Path
def read(p): return json.loads(Path(p).read_text())
def save(p,d): Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
R=Path('.work/joint-release-review')
S=Path('examples/strategies')
A=S/'after';N=S/'independent-agent-after';C=Path('examples/cold-start/launch')
for d in (A,C):
    caps=read(d/'search-captures.json')
    compare=[]
    for c in caps:
        t=next(r for r in read(d/(c['product']+'-search.json'))['trials'] if r['trial_id']==c['trial_id'])
        compare.extend((x['rank'],x['title'],x['url'])==(y['rank'],y['title'],y['url']) for x,y in zip(c['results'],t['results'],strict=True))
    print(d,'rank, title and url match',sum(compare),len(compare),'source_ref retained in search-captures')
g=read(N/'captures-followup.json')
print('source refs, markers, urls',sum(len(x['native_source_refs']) for x in g),sum(len(x['source_groups']) for x in g),sum(len(y['urls']) for x in g for y in x['source_groups']))
print('group refs',sum(set(x['native_source_refs'])=={r for y in x['source_groups'] for r in y['native_refs']} for x in g),'of 13')
print('source count',len(set(u for x in g for y in x['source_groups'] for u in y['urls'])))
print('urls preserved',sum([k['url'] for k in i['citations']]==[k['url'] for k in j['citations']] for i,j in zip(read(N/'captures-assessed.json'),g)))
print('corrected events',list(csv.DictReader((N/'followup/corrected-events.csv').open()))[-1])
for row1,row2 in zip(read(S/'github-before/report.json')['runs'],read(R/'replay/github-before-report.json')['runs']):
    print(row1['run_id'],'changed keys', [x for x in sorted(row2) if row1.get(x)!=row2[x]])
for d in [Path('examples/strategy-benchmark'),Path('examples/strategy-benchmark/second')]:
    rev=read(d/'identity-reveal.json')
    print(d,str(rev)[:110])
    for p in sorted((d/'reviews').glob('*first-judgments.json')):
        a=read(p);print(p.name,a.get('order'),a.get('case'))
f=R/'cases'
data=read(f/'followup-sources.json'); x=data['runs'][0]['trials'][0]['recommendations'][0]
print('false overlap',x['identity'],data['repeated_urls'])
entries=[]
for key,expect in [('tw-generic-verb','unbranded'),('en-generic-prep','unbranded'),('tw-branded-noun','branded'),('en-branded-verb','branded')]:
    file='class-'+key+'.json'
    entries.append(dict(input=file,prompt=read(f/file)['cases'][0]['prompt'],expected=expect,actual_exit=0 if (f/('class-'+key+'-out.json')).exists() else 2,actual='accepted as unbranded' if (f/('class-'+key+'-out.json')).exists() else 'blocked as named product'))
issues=[
dict(issue='third-party-url',input=['followup.json','followup-capture.json'],actual_output=['followup-sources.json','followup-sources.md'],actual=dict(identity=x['identity'],mentioned_in_search_and_answer=x['url'] in data['repeated_urls']),expected=dict(identity='unresolved_url',mentioned_in_search_and_answer=False,retain_annotation_url=True,retain_original_citation='https://magazine.example/pen-review')),
dict(issue='ambiguous-name',actual_output=['classify.txt','class-tw-score.md'],cases=entries,expected='User can preserve verbatim generic wording and explicitly classify genuine ambiguities. Named questions must stay outside the unassisted denominator.'),
dict(issue='complete-vs-observed',input=['suite.json','captures.json'],actual_output=['report.md'],actual='cut-r1 is incomplete. Complete non-brand answers heading shows Observed 1.',expected='Show observed and assessed counts separately or clarify that Observed includes incomplete responses. No denominator change.')]
save(f/'expectations.json',issues)
