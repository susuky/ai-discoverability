import collections
import json
from pathlib import Path
import datetime
def read(p):
    return json.loads(Path(p).read_text())
repo=Path('isolated/ai-discoverability')
s=read(repo/'skills/ai-discoverability/evals/productive-ui-study.json')['cases']
h=read('raw/history.json')['runs']
assert len(h)==20
runs={r['run_id']:r for r in h}
assert len(runs)==20
suite_counts=collections.Counter(t['kind'] for t in s)
assert suite_counts=={'search':14,'ai':6}
matrix={}
for stage in ('before','after'):
    totals=collections.Counter()
    for product in ('productive-ui','loomlet','recall','scope'):
        for kind,ask in [('search','search'),('answers','ai')]:
            d=read(repo/'examples/discovery-study'/product/(kind+'-'+stage+'.json'))
            raw=d['trials']
            r=runs[d['run_id']]
            if product=='productive-ui':
                assert [t['prompt'] for t in raw]==[t['prompt'] for t in s if t['kind']==ask]
            assert [t['trial_id'] for t in raw]==[t['trial_id'] for t in r['trials']]
            assert all(t['status']=='observed' and t['capture_complete'] and t['raw_response'] for t in raw)
            if ask=='ai':
                m=r['spontaneous_recommendation']['metrics']
                assert all(t['assessment_complete'] for t in raw)
                assert m['target_recommended']['denominator']==len(raw)
                totals['ai_answers']+=len(raw)
                totals['ai_mentions']+=m['target_recommended']['hits']
                totals['ai_entries']+=sum(len(t['recommendations']) for t in raw)
                for cutoff in ('top3','top5'):
                    totals['ai_'+cutoff]+=m[cutoff]['denominator']
                    assert m[cutoff]['hits']==0
            else:
                totals['search_lists']+=len(raw)
                totals['search_entries']+=sum(len(t['results']) for t in raw)
                for x,y in zip(raw,r['trials']):
                    assert len(x['results'])==y['inspected_count']
                    assert y['rank'] is None
                for g in r['groups']:
                    for cutoff in ('top3','top5'):
                        totals['search_'+cutoff]+=g['metrics'][cutoff]['denominator']
                        assert g['metrics'][cutoff]['hits']==0
    matrix[stage]=dict(totals)
pilot=collections.Counter()
for product in ('productive-ui','loomlet','recall','scope'):
    d=read(repo/'examples/discovery-study'/product/'agent-pilot.json')
    pilot.update(t['status'] for t in d['trials'])
    assert runs[d['run_id']]['spontaneous_recommendation']['metrics']['target_recommended']['denominator']==0
assert pilot=={'unobserved':8,'observed':1}
assert [matrix[t]['ai_top3'] for t in ['before','after']]==[3,2]
assert [matrix[t]['ai_top5'] for t in ['before','after']]==[3,2]
assert [matrix[t]['search_entries'] for t in ['before','after']]==[194,187]
assert [matrix[t]['ai_mentions'] for t in ['before','after']]==[0,0]
app=read('report.json')['runs'][0]
assert app['trials'][0]['rank']==3 and app['trials'][0]['inspected_count']==11
assert app['trials'][1]['context_class']=='target_disclosed'
assert app['spontaneous_recommendation']['metrics']['target_recommended']['denominator']==0
links=Path('sources.md').read_text()
assert 'results[3] #3' in links and 'recommendations[1] #1' in links and 'citations[1]' in links
source=read('captures.json')[0]['results'][2]['url']
assert source in links
codes={k.stem:int(k.read_text()) for k in Path('raw').glob('*.exit')}
assert len(codes)==9 and all(v==0 for v in codes.values())
workflow=(repo/'.github/workflows/check.yml').read_text()
commands=[Path('raw',t+'.command').read_text().strip() for t in ('unittest','fixture','replay')]
assert all('- run: '+c in workflow for c in commands)
review={'project':'AI Discoverability','task_id':'b0896cfff42d4e0883060511a000f47f','revision':'335d06cd824491026cf7d517622b4985785f83a9','url':'https://github.com/susuky/ai-discoverability','verdict':'pass','token':None,'cost':None,'reviewed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'pass_criteria':'公開版獨立安裝、三道原定命令、歷史題庫及分母重播、陌生產品操作與來源核對','commands':commands,'exit_codes':codes,'tests_passed':90,'runs':len(h),'prompts':suite_counts,'metrics':matrix,'pilot':dict(pilot),'consumer':{'name':'Plant Care Diary','source':source,'query':'陽台植物澆水記錄工具','inspected':11,'search_rank':3,'recommendation_entry':1,'citation_entry':1,'cold_denominator':0,'collection':'已先選擇目標，由驗收者讀取官網撰寫推薦。記錄 Web Search 的標題及網址。'},'product_failures':[],'harness':'重複選到草稿的 run.json 路徑，prepare 退出 2，隔離草稿後從全新路徑通過。遠端執行參數已調整為預設目錄與短等待。','evidence':['raw/environment.txt','raw/workflow.yml','raw/history.json','raw/history.md','raw/replay.stdout','raw/unittest.stderr','raw/fixture.stdout','raw/install.stdout','first-findings.md','suite.json','captures.json','report.md','sources.md']}
Path('review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(review,ensure_ascii=False,indent=2))

