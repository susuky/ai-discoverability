from exercise import *
import re
revision='861762428cbcd792ef780f930618fe2cbd95dc88'
checks=[];commands=load('commands.json')
def cmd(stem):
    return [o['id'] for o in commands if any(x in o['command'] for x in [f'--run-id {stem} ', f'--run {stem}.json ', f' report {stem}.json ', f' sources {stem}.json ', f'--output {stem}.json '])]
def add(group,case,inputs,command,expected,observed,evidence='',note=''):
    checks.append(dict(group=group,case=case,inputs=inputs,command=command,expected=expected,observed=observed,status='PASS' if expected==observed else 'FAIL',evidence=evidence,note=note))
def readrun(stem):return load(stem+'-report.json')['runs'][0]
def indexing(d):return {t['trial_id'][:-3]:t for t in d['trials']}
def tovalue(x):
    if type(x)==str:return x
    return json.dumps(x,ensure_ascii=False,separators=(',',':'))
def rate(metrics,key):
    s=metrics[key];return str(s['hits'])+'/'+str(s['denominator'])+(' null' if s['rate'] is None else '')
def vector(metrics,keys):return [rate(metrics,k) for k in keys.split()]
add('公開安裝','空白專案安裝','susuky/ai-discoverability@'+revision,'npx --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y',True,'Installed 1 skill' in P('install.log').read_text() and P('frozen/skills/ai-discoverability/scripts/evaluate.py').exists(),'install.log、frozen/install.txt')
for x in load('domain-results.json'):
    stem='domain-'+x['id']; c=x['original']
    add('主機與路徑邊界',x['id'],c['prompt'],cmd(stem)[:1],x['expected'],x['observed'],stem+'-suite.json',x['reason'])
for stem in ['domain-repozh','control-branded']:
    m=readrun(stem)['spontaneous_recommendation']['metrics']
    add('分母實證',stem,stem+'-suite.json、'+stem+'-captures.json',cmd(stem),['0/0 null']*4,vector(m,'target_recommended top3 top5 target_cited'),stem+'-report.md','依序為推薦、前三、前五、官方引用。兩組只改題目分類。')
for x in load('prepare-checks.json'):
    c=x['input'];stem='untagged-'+c['id']
    add('未判詞義與錯置',c['id'],c['prompt'],cmd(stem),2,x['code'],stem+'-suite.json',x['message'])
for x in load('word-results.json'):
    stem='word-'+x['id']
    add('普通詞與品牌',x['id'],x['original']['prompt'],cmd(stem),x['expected'],x['observed'],stem+'-suite.json',x['reason'])
r=readrun('reader');s=load('reader-sources.json')['runs'][0];saved=load('reader.json')
source=indexing(s);report=indexing(r)
prompts=P('reader.md').read_text()
for c,actual in zip(corpus(),saved['suite']['cases']):
    k=c['id']
    add('混合題庫',k,c['prompt'],cmd('reader')[:4],[c['kind'],c['stratum'],True,True,True],[report[k]['kind'],report[k]['stratum'],actual==c,c['prompt'] in prompts,source[k]['prompt']==c['prompt']],'reader-suite.json、reader.md、reader-sources.json','依序為類型、分組、保留設定、問卷原句、來源索引原句。')
add('混合題庫','受測端問卷','reader-suite.json',cmd('reader')[:1],True,re.split(r'## Prompt \d+ \([^)]+\)\n\n',prompts)[1:] != [] and [x.strip() for x in re.split(r'## Prompt \d+ \([^)]+\)\n\n',prompts)[1:]]==[c['prompt'] for c in corpus()] and all(x not in prompts for x in ['ambiguous_name_usage','branded','reader-linen-v1','ambiguous_names','common']),'reader.md')
add('混合題庫','兩語言未品牌推薦','reader-captures.json',cmd('reader')[:4],['1/3','1/3'],[rate(g['metrics'],'target_recommended') for g in r['observed_recommendation_by_context']],'reader-report.md')
add('混合題庫','品牌組官方來源','reader-captures.json',cmd('reader')[:4],8,sum(t.get('official_destination') is True for t in r['trials']),'reader-report.md')
guard=load('reader-guard.json')
add('原始資料','已判詞義的觀測','reader.json',cmd('reader')+cmd('replay'),[0,2,True,True,17],[guard['replay'],guard['overwrite'],guard['unchanged'],load('replay.json')['suite']==saved['suite'],sum(t['status']=='unobserved' for t in load('replay.json')['trials'])],'reader-guard.json、replay.json','新建、重複匯入、原檔不變、原題庫一致、空白試次。')
g=load('legacy-guard.json')
add('原始資料','舊格式已收集觀測','legacy.json',cmd('legacy')+cmd('reprepared'),[[2,0,0],True],[g['exits'],g['unchanged']],'legacy-guard.json','缺詞義判定時依序為建立新收集、重算舊報表、舊來源、原始資料不變。')
for stem in ['reader','outcomes','punctuation','payload']:
    alltrials={x['trial_id']:x for x in load(stem+'.json')['trials']}; rows=load(stem+'-captures.json')
    add('原始資料',stem,stem+'-captures.json',cmd(stem)[:4],len(rows),sum(all(alltrials[x['trial_id']].get(k)==v for k,v in x.items()) for x in rows),stem+'.json','以 trial_id 對齊後，逐欄保留的原始筆數。')
runs=readrun('outcomes'); idx=load('outcomes-sources.json'); m=indexing(runs); ss=indexing(idx['runs'][0])
def origin(t):
    return [[entry['identity'] for entry in t[role]] for role in ('recommendations','citations')]
for k in ['raw','inline','panel','root','check','later','none','scheme','prefix','actualroot','unreviewed','lookalike']:
    yes=k in ['raw','inline','panel','actualroot','unreviewed']
    ids=[['confirmed','other']]*2 if yes else [['unresolved_url','unresolved_url']]*2
    if k=='lookalike':ids=[['other','other']]*2
    if k=='none':ids=[['unresolved_name','other'],[]]
    t=m[k]
    add('推薦與引用',k,'outcomes-captures.json #'+k,cmd('outcomes'),[yes,yes,*ids],[t['target_recommended'],t['target_cited'],*origin(ss[k])],'outcomes-report.json、outcomes-sources.json','依序為目標推薦、目標引用、推薦身分、引用身分。各陣列依目標與競品排列。')
unconfirmed={'root','check','later','none','scheme','prefix'}
add('推薦與引用','重複來源排除','outcomes-captures.json',cmd('outcomes'),[],sorted({t['trial_id'][:-3] for times in idx['repeated_urls'].values() for t in times if t['trial_id'][:-3] in unconfirmed}),'outcomes-sources.json')
for stem in ['punctuation','payload']:
    rep=indexing(readrun(stem)); src=indexing(load(stem+'-sources.json')['runs'][0])
    for k,yes in load(stem+'-expected.json').items():
        t=rep[k]
        ids=['confirmed' if yes else 'unresolved_url']
        if stem=='payload':ids.append('other' if yes else 'unresolved_url')
        add('連結格式與判讀欄位',k,stem+'-captures.json #'+k,cmd(stem),[yes,yes,ids,ids],[t['target_recommended'],t['target_cited'],*origin(src[k])],stem+'-sources.json')
for k,pair in dict(p1=[True,True],p2=[None,None],p3=[False,None],p4=[False,True],p5=[False,False],p0=[None,None],ordered=[False,False],early=[True,True],shallow=[None,None],three=[False,None],five=[False,False],exhaust=[False,False],fourth=[False,True]).items():
    add('排名截點',k,'outcomes-captures.json #'+k,cmd('outcomes'),pair,[m[k]['top3'],m[k]['top5']],'outcomes-report.json','前三、前五。null 表示未觀測到足夠名次。')
contexts={v['context_group']:v for v in runs['observed_recommendation_by_context']}
for k,exp,names in [('prefix',['5/6','1/5','2/4'],'target_recommended top3 top5'),('unordered',['1/1','0/0 null','0/0 null'],'target_recommended top3 top5'),('urls',['5/12','5/12','3/11','3/4','4/5'],'target_recommended target_cited supported_citation citation_precision citation_review_coverage'),('search',['1/5','2/4'],'top3 top5')]:
    metric=(next(i for i in runs['groups'] if i['kind']=='search') if k=='search' else contexts[k])['metrics']
    add('可信分母',k,'outcomes-captures.json',cmd('outcomes'),exp,vector(metric,names),'outcomes-report.md',names)
st=contexts['statuses']
fields=[v.strip() for v in next(x for x in P('outcomes-report.md').read_text().splitlines() if x.startswith('| statuses / cold_session |')).split('|')]
add('可信分母','狀態與擷取進度','outcomes-captures.json',cmd('outcomes'),[4,3,1,1,1,1,1],[int(i) for i in fields[4:7]]+[st['status_counts']['blocked'],st['eligibility_counts']['incomplete_capture'],st['eligibility_counts']['unassessed'],contexts['context_unknown']['status_counts']['unobserved']],'outcomes-report.md','群組預計、Captured、Usable、阻擋、截斷、未判讀、另組未嘗試。')
for x in load('sitemap-cases.json'):
    stem='sitemap-'+x['id']
    add('本機 HTTP',x['id'],'local_sites.py #'+x['id'],cmd(stem),x['expected'],x['observed'],stem+'.md、'+stem+'.json','HTTP '+str(x['http'])+'，截斷 '+str(x['truncated']))
for stem,ex in [('recall',[200,404,None,'unknown']),('recall-specified',[200,200,True,'yes'])]:
    a=load(stem+'.json');u=a['pages'][0]['url']
    row=[line for line in P(stem+'.md').read_text().splitlines() if line.startswith('| '+u+' |')][0]
    add('公開 Recall',stem,[u,a['sitemaps'][0]['url']],cmd(stem),ex,[a['pages'][0]['status'],a['sitemaps'][0]['status'],a['pages'][0]['sitemap_listed'],row.split('|')[3].strip()],stem+'.md','頁面 HTTP、網站地圖 HTTP、JSON、Markdown。')
for g in load('gates.json'):
    k=g['name'];txt=P(g['log']).read_text()
    if k=='unittest':exp=89;obs=int(re.search('Ran ([0-9]+) tests',txt)[1])
    if k=='fixture':exp=[10,0];obs=[sum(json.loads(txt)[f].values()) for f in ['before','after']]
    if k=='historical':exp=20;obs=int(re.search('replayed ([0-9]+) runs',txt)[1])
    if k=='study':exp=[0,0,4];obs=[txt.count('MISMATCH'),int(re.search('url audit ([0-9]+)',txt)[1]),len(load('historical-differences.json'))]
    add('既有驗收',k,'公開版本的隔離副本',g['command'],[0,exp],[g['exit_code'],obs],g['log'],dict(unittest='退出碼、測試數',fixture='退出碼、修正前後發現數',historical='退出碼、歷史 run 數',study='退出碼、十組資料的排名或命中錯誤數、網址不符數、GitHub 前測新增 target 欄數')[k])
failed=[r for r in checks if r['status']=='FAIL']
issue1='繁中句內的 workshop/saver 無空格時，prepare 接受已具名的非品牌題。相同答案令推薦、前三、前五與引用都被計入 1/1。依文件分為 branded 後四者均為 0/0，率為 null。'
issue2='主機 links.example.com 與路徑 /saver-tools 都被當成已設定的精確主機或其子路徑，阻擋了可用的非品牌題。'
header='公開版本 8617624 未通過。修正應以完整主機與路徑邊界辨識網址，並讓 owner/repo 的兩側可緊鄰漢字。'
result=dict(revision=revision,verdict='FAIL',summary=header,issues=[issue1,issue2],actualTokens=None,cost=None,scope='離線合成題庫與擷取，實際公開安裝、Recall HTTP 及本機網站，既有測試與歷史資料重播。',totals={'checks':len(checks),'passed':len(checks)-len(failed),'failed':len(failed)},initial_findings='first-findings.md',boundary_findings='boundary-findings.md',cli='fresh/.agents/skills/ai-discoverability',frozen='frozen/skills/ai-discoverability',commands=commands,checks=checks)
save('review.json',result)
lines=['# AI Discoverability 公開安裝獨立驗收','',header,'',issue1,'',issue2,'','| 項目 | 輸入 | 預期 | 實測 | 連結 |','| --- | --- | --- | --- | --- |']
for x in failed:
    lines.append('| '+ ' | '.join([x['case'],tovalue(x['inputs']),tovalue(x['expected']),tovalue(x['observed']),'[證據]('+x['evidence']+')'])+' |')
lines+=['','共 '+str(len(checks))+' 個判定，其中 '+str(len(checks)-len(failed))+' 個通過、'+str(len(failed))+' 個失敗。繁中專案名的準備階段與分母影響採兩個判定，問題共三個案例。','',
'## 重現與範圍','',
'使用公開 main '+revision+'。Node 24.15.0，Python 3.12.12。從空白專案執行下列安裝，後續 CLI 均使用此次安裝的程式。公開程式已保留於 [凍結副本](frozen/skills/ai-discoverability/SKILL.md)。','',
'~~~bash','npx --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y','~~~','',
'問題、回答、排名及來源以合成資料控制輸入。公開 Recall、安裝和本機 HTTP 由真實請求觀測。實際 token 與費用欄均為 null。','',
'首輪依公開說明完成 [獨立判讀](first-findings.md)，再執行既有驗收與 [邊界補測](boundary-findings.md)。重新執行時，在乾淨工作目錄保留安裝與測試腳本，依序執行下列命令。','',
'~~~bash','python3 exercise.py','python3 measures.py','python3 local_sites.py','python3 more.py','python3 words.py','python3 domains.py','python3 impact.py','python3 payloads.py','~~~','',
'原始題目是「可以把workshop/saver放在自己的電腦上嗎？」。下列命令在只放入安裝目錄與對應輸入檔的空白工作目錄執行。兩次匯入使用相同原始擷取。','',
'~~~bash']+[commands[n-1]['command'] for n in [78,82,83,84,85,86,87,88]]+['~~~','',
'## 其餘結果','',
'- 17 題混合題庫逐題保留原文。英語和繁中非品牌推薦各 1/3，品牌官方目的地 8/8，20 個未判詞義或錯置的案例全數拒絕，15 個普通詞與品牌情境符合預期。',
'- 12 組目標及競品配對的推薦和引用各 5/12，精準率 3/4，覆核率 4/5。另 15 組標點及巢狀連結、5 組提供者物件與驗證欄位均通過。',
'- 部分排名前三 1/5、前五 2/4。完全無排序的兩者都是 0/0，率為 null。狀態組觀測 3、可用 1。搜尋前三 1/5、前五 2/4。',
'- 原 run 可重算，已判詞義的題庫可建立 17 個空白試次。舊格式欠缺詞義判定時，建立新收集會要求補判，原始觀測與舊報表仍可重播。',
'- 本機 HTTP 共 14 例，外站請求 0。公開 [Recall](https://susuky.github.io/productive-ui/apps/recall/) 回應 200。預設網站地圖 404，狀態 unknown。指定 [專案網站地圖](https://susuky.github.io/productive-ui/sitemap.xml) 回應 200，狀態 yes。',
'- 89 項單元測試、HTTP 基準、20 個 run 的既有重播均通過。另十組歷史觀測的命中與網址比對無差異。GitHub 前測報表新增 4 個 target 欄，見 [逐項差異](historical-differences.json)。', '',
'## 逐項判定','',
'命令編號對應 [commands.json](commands.json)，完整命令、輸入、預期、觀測和證據位置整合於 [review.json](review.json)。prepare 的退出碼 0 表示接受，2 表示拒絕。多個值的順序見 JSON 的 note 欄。']
last=''
for x in checks:
    if last!=x['group']:
        last=x['group']; lines+=['','### '+last,'','| 案例 | 輸入 | 命令 | 預期 | 實際 | 判定 |','| --- | --- | --- | --- | --- | --- |']
    vals=[x['case'],x['inputs'],x['command'],x['expected'],x['observed'],x['status']]
    lines.append('| '+' | '.join(tovalue(v).replace('|','\\|').replace('\n',' ') for v in vals)+' |')
P('review.md').write_text('\n'.join(lines)+'\n')
print(result['totals']); print([(x['case'],x['expected'],x['observed']) for x in failed]);print('missing commands',[x['case'] for x in checks if not x['command']])

