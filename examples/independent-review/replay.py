"""Offline reimport and independent totals. Run with python3 .work/independent-review/replay.py."""
from pathlib import Path
import subprocess, sys, tempfile, shutil, json, re
from collections import Counter
from urllib.parse import urldefrag
root = Path(__file__).resolve().parents[2]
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
    plan = (root.parent/'productive-ui/WORKING_PLAN.md').read_text().split('## 5. AI Discoverability',1)[1].split('## 6.',1)[0]
    exact = [s[2:] for s in plan.splitlines() if s.startswith('- ')]
    cases = read(bank)['cases']
    assert len(exact)==20 and Counter(c['prompt'] for c in cases if c['kind']=='search')==Counter(exact[:14]) and [c['prompt'] for c in cases if c['kind']=='ai']==exact[14:]
    print('Joint plan matched 14 search strings and 6 prompts exactly')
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
            ordered=f.parent.name!='productive-ui'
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
