from pathlib import Path
import json,subprocess,shutil,datetime
R=Path('/home/nvidia/ping/ai-discoverability')
P=Path('/home/nvidia/ping/productive-ui')
E=P/'evidence/v08/release-checks/completed-reviews-386'
C=R/'examples/productive-ui/evidence-navigation-391'
revision='d3811e2bfbf7cd641ca1b72eee0b76c3188c4077'
public=json.loads((E/'public-first.json').read_text())
installed=json.loads((E/'install-first.json').read_text())
assets=json.loads((E/'assets-first.json').read_text())
receipt=json.loads((E/'indexnow-response/indexnow-response.json').read_text())
assert public['allWholeResponsesEqual'] and public['responses']==23
assert installed['allWholeFilesEqual'] and installed['files']==60
assert assets['allPublicLengthsEqual'] and assets['assets']==28
assert receipt['httpStatus']==200
assert receipt['urls']==['https://susuky.github.io/productive-ui/evidence/']
after=C/'after';assert not after.exists();after.mkdir()
rows=[]
for relative,name in [('evidence/index.html','evidence.html'),('llms.txt','llms.txt')]:
    shutil.copyfile(E/'public-first'/relative,after/name)
    row=next(x for x in public['results'] if x['path']==relative)
    rows.append({**row,'observedAt':public['observedAt']})
(after/'http.json').write_text(json.dumps(rows,indent=2)+'\n')
release=C/'release';release.mkdir()
for name in ['public-first.json','install-first.json','assets-first.json','release-publication.json','release-original-lookup-failure.json']:
    shutil.copyfile(E/name,release/name)
shutil.copyfile(E/'indexnow-response/indexnow-response.json',release/'indexnow-response.json')
runs=[]
for run in [48313090707,48313090784,48313090734,48316172551]:
    raw=json.loads(subprocess.check_output(['gh','api',f'repos/susuky/productive-ui/actions/runs/{run}'],cwd=P,text=True))
    row={k:raw.get(k) for k in ['id','name','event','status','conclusion','head_sha','html_url','created_at','updated_at','run_started_at']}
    assert row['head_sha']==revision and row['conclusion']=='success',row
    runs.append(row)
(release/'github-workflows.json').write_text(json.dumps(runs,indent=2)+'\n')
for item in json.loads((C/'source-comparison.json').read_text())['files']:
    actual=(C/'source-after'/item['path']).read_bytes()
    committed=subprocess.check_output(['git','show',revision+':'+item['path']],cwd=P)
    assert actual==committed,item['path']
before=json.loads((C/'before/http.json').read_text())
comparison={'sourceRevision':revision,'observedAt':public['observedAt'],'publicResponseCount':23,'installedFiles':60,'releaseAssets':28,'indexNowStatus':200,'googleAcceptanceMet':False,'googleObservation':'Existing completed Google first page: targets absent from eight organic results; no new position assigned.','urls':[{'url':row['url'],'beforeStatus':next(x['status'] for x in before if x['url']==row['url']),'afterStatus':row['status'],'beforeBytes':next(x['bytes'] for x in before if x['url']==row['url']),'afterBytes':row['bytes'],'wholePublishedResponseEqual':row['wholeFileEqual']}for row in rows]}
(C/'published-comparison.json').write_text(json.dumps(comparison,indent=2)+'\n')
readme=C/'README.md';text=readme.read_text()
old='source-before contains the exact source at the baseline revision; source-after contains the prepared changed files. source-comparison.json records actual byte/line counts. before/ preserves complete public responses from the maintained evidence and agent-directory URLs. Release verification and the same-URL after responses are added after publication.'
table='\n'.join('| '+row['url'].split('/productive-ui/')[-1]+' | '+str(row['beforeStatus'])+' / '+str(row['beforeBytes'])+' B | '+str(row['afterStatus'])+' / '+str(row['afterBytes'])+' B |' for row in comparison['urls'])
new='''[Source comparison](source-comparison.json) records the four exact before/after sources. Each after source equals its committed file in release [d3811e2](https://github.com/susuky/productive-ui/commit/d3811e2bfbf7cd641ca1b72eee0b76c3188c4077). The complete same-URL HTTP bodies remain in [before](before/http.json) and [after](after/http.json).

| Public URL | Before | Published |
| --- | --- | --- |
'''+table+'''

All **23 selected complete public responses** and **60 installed Skill files** equal their intended sources. The **28 published release assets** return successful public responses with their expected lengths. The original failed lookup of an unpublished draft tag and the subsequent successful publication through its existing release ID remain recorded.

The optional agent directory decreases from **17,016 to 9,161 bytes** while keeping direct links to the complete historical register. Historical review scores and criteria are unchanged; current work names its exact source and observed status.

The Check, Pages, install-branch and notification workflows all completed successfully. IndexNow returned **HTTP 200** for the one changed canonical evidence URL. [Workflow records](release/github-workflows.json), [publication checks](release/public-first.json), [installed files](release/install-first.json), [asset observations](release/assets-first.json), [IndexNow receipt](release/indexnow-response.json) and [published comparison](published-comparison.json) preserve the actual results. The [public materials](https://github.com/susuky/productive-ui/releases/tag/completed-reviews-386) include the original native work, source overlays, shared exercise catalog and raw evidence.'''
assert old in text;text=text.replace(old,new)
text=text.replace('original85.4','original 85.4').replace('subsequent394','subsequent 394').replace('fixed-root16','fixed-root 16')
readme.write_text(text)
paths=['README.md','README.zh-TW.md','skills/ai-discoverability/references/implementation.md']
saved=C/'repo-source-before';saved.mkdir()
for path in paths:
    t=saved/path;t.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/path,t)
p=R/'README.md';text=p.read_text()
anchor='## Keep release claims current\n\n'
addition='The [current-evidence navigation case](examples/productive-ui/evidence-navigation-391/README.md) brings the tested source, independent verdict and complete replay materials to the front of the maintained evidence page. It preserves every historical score, reduces the optional agent directory from 17,016 to 9,161 bytes, verifies 23 complete public responses and all 60 installed files, and retains the changed-page IndexNow HTTP 200 receipt.\n\n'
assert anchor in text;text=text.replace(anchor,anchor+addition,1);p.write_text(text)
p=R/'README.zh-TW.md';text=p.read_text()
anchor='## 看前後差異\n\n'
addition='[目前證據導覽案例](examples/productive-ui/evidence-navigation-391/README.md)將實際受評版本、獨立結論與完整重現材料放到公開證據頁前段，保留每份歷史評分。可選的 agent 導覽檔由 17,016 降至 9,161 bytes；23 個公開完整回應與 60 個安裝檔逐一吻合，更新頁面取得 IndexNow HTTP 200 回執。\n\n'
assert anchor in text;text=text.replace(anchor,anchor+addition,1).replace('Productive UI 最新正式網站案例','Productive UI 正式網站案例');p.write_text(text)
p=R/'skills/ai-discoverability/references/implementation.md';text=p.read_text()
anchor='After deployment, request the changed public answers and their cited artifacts.'
addition='Put the current answer and its replay materials before a long release chronology. Group historical entries under clear historical navigation while retaining their original criteria, scores and failures. Keep each cited source, complete native input and required media available through direct links; an original evidence download can hold large raw captures while compact cited observations remain easy to read. Check the human page and optional agent directory against the same source-version decisions. The [current-evidence navigation case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/evidence-navigation-391/README.md) retains full before/after responses and the published materials.\n\n'
assert anchor in text;text=text.replace(anchor,addition+anchor,1);p.write_text(text)
print(json.dumps(comparison,indent=2))
