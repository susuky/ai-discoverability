"""Offline reimport and independent totals. Run with python3 examples/independent-review/recheck/replay.py."""
from pathlib import Path
import subprocess, sys, tempfile, shutil, json, re
from collections import Counter
from urllib.parse import urldefrag
root = Path(__file__).resolve().parents[3]
inputs = root / 'examples/discovery-study'
def read(p):
    return json.loads(p.read_text())
def totals(rows):
    return ' '.join(f'{n}={c}' for n,c in sorted(Counter(rows).items()))
with tempfile.TemporaryDirectory(dir=Path(__file__).parent) as d:
    tmp = Path(d)
    skill = tmp/'.agents/skills/ai-discoverability'
    shutil.copytree(root/'skills/ai-discoverability', skill, ignore=shutil.ignore_patterns('__pycache__'))
    def cli(*args):
        a = subprocess.run([sys.executable, skill/'scripts/evaluate.py',*args], cwd=tmp, capture_output=True, text=True)
        assert not a.returncode, (args,a.stderr)
    bank = skill/'evals/productive-ui-study.json'
    fixed_search = read(inputs/'productive-ui/search-before.json')['suite']['cases']
    fixed_answers = read(inputs/'productive-ui/answers-before.json')['suite']['cases']
    cases = read(bank)['cases']
    assert len(fixed_search)==14 and all(c['kind']=='search' for c in fixed_search)
    assert len(fixed_answers)==6 and all(c['kind']=='ai' for c in fixed_answers)
    assert Counter(c['prompt'] for c in cases if c['kind']=='search')==Counter(c['prompt'] for c in fixed_search)
    assert [c['prompt'] for c in cases if c['kind']=='ai']==[c['prompt'] for c in fixed_answers]
    print('Preserved baseline matched 14 search strings and 6 prompts exactly')
    paths, originals = [],[]
    for f in sorted(inputs.glob('*/*.json')):
        s=read(f)
        if 'trials' not in s: continue
        out=tmp/(s['run_id']+'.json')
        assert out not in paths
        kind=s['suite']['cases'][0]['kind']
        opts=[x for key,val in s['method'].items() for x in ('--'+key.replace('_','-'),val)]
        suite=bank if f.parent.name=='productive-ui' else f
        cli('prepare','--suite',suite,'--kind',kind,'--run-id',s['run_id'],*opts,'--output',out,'--prompts',out.with_suffix('.md'))
        assert read(out)['suite']['cases']==s['suite']['cases'] and read(out)['suite']['target']==s['suite']['target']
        assert all(c['prompt'] in out.with_suffix('.md').read_text() for c in s['suite']['cases'])
        cap=tmp/'cap.json'
        actual=[t for t in s['trials'] if t['status']!='unobserved']
        if actual:
            cap.write_text(json.dumps(actual,ensure_ascii=False))
            cli('import','--capture',cap,'--run',out)
        assert read(out)['trials']==s['trials']
        paths.append(out)
        originals.append((f,s))
    for mode in ('report','sources'):
        cli(mode,*paths,'--output',tmp/(mode+'.json'),'--markdown',tmp/(mode+'.md'))
        assert all(s['run_id'] in (tmp/(mode+'.md')).read_text() for _,s in originals)
    print('Temporary .agents install replayed',len(paths),'runs, including unused pilot slots. All imported trials equal original observations.')
    reports = read(tmp/'report.json')['runs']
    sources = read(tmp/'sources.json')['runs']
    for (f,s),r,src in zip(originals,reports,sources,strict=True):
        assert s['run_id']==r['run_id']==src['run_id']
        label=str(f.relative_to(inputs))
        count=Counter()
        reviewed=[]
        for t,score,idx in zip(s['trials'],r['trials'],src['trials'],strict=True):
            assert t['trial_id']==score['trial_id']==idx['trial_id']
            if t['status']=='unobserved':
                count['unobserved']+=1
                assert score['top3'] is score['top5'] is score['observed_target_recommended'] is None
                continue
            raw=t['raw_response']
            assert t['capture_complete']
            if 'results' in t:
                result=[(int(n),title,url) for n,title,url in re.findall(r'^(\d+)\. (.*)\n(https?://\S+)',raw,re.M)]
                assert s['method']['surface']=='ChatGPT public search aggregation system1'
                assert result==[(a['rank'],a['title'],a['url']) for a in t['results']]==[(a['rank'],a['title'],a['url']) for a in idx['results']]
                assert len(result)>=5 and not re.search(r'(?:github.com/susuky/|susuky.github.io/)',raw,re.I)
                assert score['rank'] is None and score['top3'] is score['top5'] is False
                count.update({'lists':1,'ordered_entries':len(result)})
                continue
            assert t['assessment_complete']
            assert all(a['quote'] in raw for a in t['recommendations']+t['citations'])
            urls={a['url'] for a in t['citations']}
            if 'source_groups' in t:
                original_urls={urldefrag(u).url for g in t['source_groups'] for u in g['urls']}|{a['url'] for a in t['inline_links']}
                assert urls==original_urls, urls^original_urls
            assert not any('susuky' in u.casefold() for u in urls|{a.get('url') or '' for a in t['recommendations']})
            assert 'susuky' not in raw.casefold()
            assert all(not e['target'] for e in idx['recommendations']+idx['citations'])
            assert score['observed_target_recommended'] is score['observed_target_cited'] is False
            private='pilot' in f.stem
            ordered=f.parent.name!='productive-ui' and label!='loomlet/answers-after.json'
            if label=='loomlet/answers-after.json':
                assert t['ranked_prefix']==1 and t['recommendations'][0]['rank']==1 and t['recommendations'][1].get('rank') is None
            if f.parent.name=='loomlet': assert s['suite']['target']['ambiguous_names']==[]
            if not private:
                ctx=t['context']
                assert (ctx['fresh_session'],ctx['target_in_context'],ctx['private_context'],ctx['memory'],ctx['custom_instructions'])==(True,False,False,'not_applicable','not_applicable')
                assert ctx['observed_label']=='Sign in to save activity' and ctx['group']=='signed_out_gemini_web'
                assert s['method']['surface']=='Gemini web, signed out' and 'fresh profile' in s['method']['device']
                assert all(c['checked_at']>t['observed_at'] for c in t['citations'] if c['support']!='unreviewed')
            assert t['recommendations_ordered'] is ordered
            assert (score['context_class'],score['target_recommended'],score['target_cited'])==(('private_context',None,None) if private else ('cold_session',False,False))
            assert score['observed_top3'] is score['observed_top5'] is (False if ordered else None)
            assert ([(a['name'],a.get('rank')) for a in idx['recommendations']]==[(a['name'],a.get('rank')) for a in t['recommendations']])
            count.update({'private' if private else 'strict':1,'rankable':int(ordered),'recommendations':len(t['recommendations'])})
            reviewed.extend(c['support'] for c in t['citations'])
        metrics=r['spontaneous_recommendation']['metrics']
        for k,v in metrics.items():
            n=0 if k in ('citation_precision','citation_review_coverage') else count['rankable'] if k in ('top3','top5') else count['strict']
            assert (v['hits'],v['denominator'])==(0,n)
        print(label,dict(count),totals(reviewed))
    print('All search and recommendation hits = 0. No target citation judgments. Google',read(inputs/'productive-ui/google-before.json')['status'])

from datetime import datetime
from email.utils import parsedate_to_datetime
def dt(s):return datetime.fromisoformat(s.replace('Z','+00:00'))
sides=['before','after']
published=[read(inputs/f'public-{phase}.json') for phase in sides]
for left,right in zip(*published,strict=True):
    assert left['http']==right['http']==200
    assert left['url']==left['canonical']==right['url']==right['canonical']
    assert dt(left['retrieved_at'])<parsedate_to_datetime(right['last_modified'])<dt(right['retrieved_at'])
times={}
for phase,pages in zip(sides,published):
    times[phase]=[]
    for f in inputs.glob(f'*/[as]*-{phase}.json'):
        run=read(f)
        twin=read(f.with_name(f.stem.split('-')[0]+'-before.json'))
        assert run['method']==twin['method'] and run['suite']==twin['suite']
        times[phase].extend(dt(t['observed_at']) for t in run['trials'])
    google=read(inputs/f'productive-ui/google-{phase}.json')
    assert google['status']=='blocked' and google['organic_rank'] is None and google['query']=='productive-ui'
    times[phase].append(dt(google['observed_at']))
    print(phase,'UTC',min(times[phase]),max(times[phase]))
    assert max(dt(p['retrieved_at']) for p in pages)<min(times[phase])
    aggs=[t for f in inputs.glob(f'*/answers-{phase}.json') for t in read(f)['trials']]
    print('Gemini',len(aggs),'recommendations',sum(len(t['recommendations']) for t in aggs),'claim checks',totals(c['support'] for t in aggs for c in t['citations']))
    print('Search',sum(len(t['results']) for f in inputs.glob(f'*/search-{phase}.json') for t in read(f)['trials']))
assert max(times['before'])<min(parsedate_to_datetime(p['last_modified']) for p in published[1])
print('Post-publication Last-Modified range',min(p['last_modified'] for p in published[1]),max(p['last_modified'] for p in published[1]))
before=read(inputs/'loomlet/answers-before.json')['trials'][0]
assert 'Beadloo' not in before['raw_response'] and 'separate incomplete' in before['notes']
assert [t['status'] for t in read(inputs/'setup-gemini.json')['attempts'] if 'Beadloo' in t['raw_response']]==['partial_sources']
assert [t['status'] for t in read(inputs/'setup-gemini-after.json')['attempts']]==['not_submitted']*2
print('Beadloo attribution, before/after method and suite equality, latest release window, Google blocked, source coverage and context checks passed.')
