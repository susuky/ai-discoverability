from pathlib import Path
from datetime import datetime,timezone
import importlib.util,json,sys,xml.etree.ElementTree as ET
A=Path(__file__).resolve().parents[3];O=Path(sys.argv[2]) if len(sys.argv)>2 else A/'examples/productive-ui/publication-114';O.mkdir(parents=True,exist_ok=True)
spec=importlib.util.spec_from_file_location('discoverability',A/'skills/ai-discoverability/scripts/audit.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
COMMIT=sys.argv[1]
base='https://susuky.github.io/productive-ui/'
robots=m.fetch('https://susuky.github.io/robots.txt',timeout=20);groups=m.robots_groups(robots['body']) if robots['status']==200 else []
site=m.fetch(base+'sitemap.xml',timeout=20);assert site['status']==200
urls=[n.text for n in ET.fromstring(site['body']).iter() if n.tag.endswith('}loc')]
expected={'work/': ['stillwork43.jpg', 'manri9.jpg', 'bookshop7.jpg', 'kanso105-writing.png', 'atlas104.png'], 'demo/': ['integration109'], 'studies/plain-brief-photography/': ['integration109', 'owner-config.js'], 'studies/plain-brief-bookshop/': ['refinement-7/', 'bookshop-refinement-7-offline.zip'], 'compare/': ['kanso-cold-106/phase2.md', 'skill-evolution-114/README.md', '436 matched real-product views'], 'cases/': ['88.5', 'iteration-104/README.md']}
pages=[]
for url in urls:
 response=m.fetch(url,timeout=30); report=m.html_report(response,groups,robots)
 checks={'status200':response['status']==200,'canonicalMatches':report['canonical']==[url],'hasTitle':bool(report['title']),'hasDescription':bool(report['description']),'hasServerText':report['server_html_text_characters']>100,'jsonLdValid':bool(report['json_ld']) and all(x['valid_json'] for x in report['json_ld']),'googleIndexable':not report['googlebot_noindex'],'bingIndexable':not report['bingbot_noindex'],'noLocalPreviewLinks':not report['local_preview_links']}
 checks['currentReleaseMarkers']=all(marker in response['body'] for marker in expected.get(url.removeprefix(base),[]))
 pages.append({'url':url,'status':response['status'],'finalUrl':response['final_url'],'checks':checks,'observation':report})
 print(url,all(checks.values()),flush=True)
record={'observedAt':datetime.now(timezone.utc).isoformat(),'environment':'Public HTTP responses; initial server HTML, packaged AI Discoverability parser','sourceCommit':COMMIT,'maintainedRoutes':len(urls),'allPassed':all(all(x['checks'].values()) for x in pages),'pages':pages}
(O/'public-pages.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
artifacts=['docs/reviews/v08/skill-evolution-114/README.md', 'docs/reviews/v08/skill-evolution-114/source.patch', 'evidence/v08/skill-evolution-114/verification.json', 'evidence/v08/skill-evolution-114/installed-cli-probes.json', 'docs/reviews/v08/kanso-cold-106/phase2.md', 'evidence/v08/kanso-cold-106/phase2/novice-final-result.json', 'docs/reviews/v08/release-checks/integration-108/README.md', 'docs/reviews/v08/kanso-evolution-105/INTEGRATION.md']
public=[]
for path in artifacts:
 url='https://raw.githubusercontent.com/susuky/productive-ui/'+COMMIT+'/'+path
 result=m.fetch(url,timeout=30);public.append({'url':url,'status':result['status'],'bytes':len(result['body'].encode()),'error':result['error'],'truncated':result['truncated']});assert result['status']==200 and not result['truncated']
(O/'published-evidence-links.json').write_text(json.dumps({'observedAt':datetime.now(timezone.utc).isoformat(),'files':public,'allPassed':True},indent=2)+'\n')
for name in ['llms.txt']:
 result=m.fetch(base+name,timeout=30);(O/(name+'.observation.json')).write_text(json.dumps({'url':base+name,'status':result['status'],'characters':len(result['body']),'mentionsWorkGallery':'/work/' in result['body'],'mentionsSkill':'productive-ui' in result['body'],'body':result['body']},ensure_ascii=False,indent=2)+'\n');assert result['status']==200
assert record['allPassed'],[(x['url'],x['checks']) for x in pages if not all(x['checks'].values())]
print('PUBLIC_DISCOVERABILITY_PASS',len(urls),len(public),flush=True)
