import json, datetime, pathlib, subprocess, shutil, sys, http.server, threading, functools
root=pathlib.Path(sys.argv[2]).resolve()
D=pathlib.Path(sys.argv[1]).resolve()
s=root/'scripts'
def dump(name,obj):
    (D/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def cli(tool,*args):
    p=subprocess.run([sys.executable,str(s/tool),*args],cwd=D,capture_output=True,text=True)
    print(tool,*args,'exit',p.returncode)
    if p.stderr: print(p.stderr)
    if p.returncode: print(p.stdout);sys.exit(p.returncode)
    return p.stdout
t=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
base='https://archipelago.example/tideseam'
brand='Tideseam Atlas'
suite=dict(schema_version=1,suite_id='intertidal-records',target=dict(name=brand,aliases=['潮縫圖誌'],urls=[base]),cases=[])
captures=[]
def record(case,language,prompt,raw,url,claims,branded=False):
    suite['cases'].append(dict(id=case,language=language,kind='ai',stratum='branded' if branded else 'task',prompt=prompt))
    citations=[]
    for phrase,support,excerpt in claims:
        c=dict(claim=phrase,quote=phrase,url=url,support=support)
        if excerpt:c.update(source_excerpt=excerpt,checked_at=t)
        citations.append(c)
    captures.append(dict(trial_id=case+'-r1',prompt=prompt,status='observed',observed_at=t,response_url=None,raw_response=raw,capture_complete=True,assessment_complete=True,context=dict(fresh_session=True,target_in_context=branded,private_context=False,memory='off',custom_instructions='off'),recommendations=[dict(name=brand,rank=1,quote=brand,url=url)],citations=citations))
zh=[('能繪製藻場樣帶','supported','藻場樣帶可沿岸繪製。'),('可附潮位照片','supported','潮位紀錄可附照片。'),('有離線圖層','supported','支援離線圖層。'),('能自動預測颱風','unsupported','本工具不提供颱風預報。'),('支援聲納圖','unreviewed',None),('可匯出標籤','unreviewed',None)]
en=[('records salinity','supported','Each log includes salt concentration.'),('syncs by satellite','unsupported','Only WiFi synchronization is available.'),('prints waterproof maps','unsupported','There is no print function.'),('sends daily alerts','unreviewed',None)]
record('colon-zh','zh-TW','想做潮間帶樣帶調查，推薦一款可帶到岸邊的工具。','推薦潮縫圖誌 Tideseam Atlas，詳見 '+base+'/shore：這一頁列出觀測功能。'+'、'.join(c[0] for c in zh)+'。',base+'/shore',zh)
record('colon-en','en','Which tool can I use to log marine salinity in the field?',brand+' '+base+'/salinity：鹽度觀測功能詳見此處。 It '+', '.join(c[0] for c in en)+'.',base+'/salinity',en)
for tag in ('parentheses','markdown','json'):
    for positive in (True,False):
        url=base+dict(parentheses='/survey(rock)',markdown='/guide',json='/catalogue')[tag]
        alt='https://foghorn.example/survey'
        phrase='支援礁岸樣帶'
        lead=brand+' '+phrase+'。'
        if tag=='parentheses': raw=lead+'(手冊 '+(url if positive else url+'/appendix')+')。'
        if tag=='markdown': raw=lead+('['+alt+']('+url+')' if positive else '['+url+']('+alt+')')
        if tag=='json': raw=json.dumps({'answer':lead,'sources':[{'url':url if positive else alt}],'review':{'checked_url':url,'url':url}},ensure_ascii=False)
        record(tag+('-yes' if positive else '-no'),'zh-TW','Tideseam Atlas 支援礁岸樣帶嗎？請附上'+{'parentheses':'手冊','markdown':'指南','json':'目錄'}[tag]+'。',raw,url,[(phrase,'supported','可繪製礁岸樣帶。')],True)
dump('suite.json',suite)
dump('captures.json',captures)
print(cli('evaluate.py','prepare','--suite','suite.json','--output','prepared.json','--prompts','prompts.md','--run-id','tide-test','--provider','Synthetic','--model','fixture','--surface','offline','--search-mode','off','--country','TW','--device','desktop'))
shutil.copyfile(D/'prepared.json',D/'run.json')
print(cli('evaluate.py','import','--run','run.json','--capture','captures.json'))
for op in ('report','sources'):
    print(cli('evaluate.py',op,'run.json','--output',op+'.json','--markdown',op+'.md'))
web=D/'http'
web.mkdir(exist_ok=True)
(web/'index.html').write_text('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><title>潮縫</title></head><body><p>海岸調查可<strong>離線</strong>繪製樣帶。</p><a href="離線調查紀錄.html">開啟紀錄</a></body></html>')
(web/'離線調查紀錄.html').write_text('<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><title>潮位</title></head><body><p>潮池區在<strong>無網路</strong>時完成六條樣帶。</p></body></html>')
with http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(http.server.SimpleHTTPRequestHandler,directory=str(web))) as server:
    threading.Thread(target=server.serve_forever,daemon=True).start()
    evidence=cli('evidence.py',f'http://127.0.0.1:{server.server_port}/','--claim','海岸調查可離線繪製樣帶。','--source','離線調查紀錄.html','--evidence','潮池區在無網路時完成六條樣帶。')
    (D/'evidence.json').write_text(evidence)
    server.shutdown()

