#!/usr/bin/env python3
"""Additional independent boundary cases with a raw provider payload and ordinary punctuation."""
from pathlib import Path
exec(Path(__file__).with_name('trials.py').read_text().split('cs,caps,oracle=collection()')[0])
cs,caps,oracle=collection()
a='Use Oxbow Weave. Reads contours.'
b='推薦彎灣織圖，可讀取等高線。'
records=[
('provider-probe',json.dumps(dict(text=a,probe=dict(verificationUrl=guide))),guide,False),
('provider-check',json.dumps(dict(text=a,checked_url=guide)),guide,False),
('provider-source',json.dumps(dict(text=a,source_groups=[dict(marker=1,urls=[guide])])),guide,True),
('provider-distinct',json.dumps(dict(text=a,url=other,verificationUrl=guide)),guide,False),
('provider-root',json.dumps(dict(text=a,url=home,verificationUrl=guide)),guide,False),
('provider-with-both',json.dumps(dict(text=a+' '+guide,verificationUrl=guide)),guide,True),
('url-in-label',a+' ['+guide+']('+other+')',guide,False),
('paren',a+' [v2]('+guide+'_(v2))',guide+'_(v2)',True),
('bracket',b+'詳見《'+guide+'》的範例。',guide,True),
('semicolon',b+'指南：'+guide+'；效果不錯。',guide,True),
('ledot',b+'指南：'+guide+'。',guide,True),
('twparen',b+'（'+guide+'）與其他資料。',guide,True),
('raw-json-url',json.dumps(dict(text=a+' '+guide)),guide,True),
('child',a+' '+guide+'/',guide,True),
('path-double',a+' '+home+'/guide',guide,False),
('inline',a,guide,True)]
for id,raw,url,positive in records:
    zh='推薦' in raw
    pair(id,raw,[rec(url, '彎灣織圖' if zh else brand)],[cite(url,quote='可讀取等高線' if zh else 'Reads contours')],positive,count=(int(positive),0,0),bad=[] if positive else [1],ri=['target' if positive else 'unresolved_url'],lang='zh-TW' if zh else 'en',inline_links=[dict(url=url)] if id=='inline' else [])
save('edges.expect.json',oracle)
batch('edges',target,cs,caps)
for t in json.load(open('edges.report.json'))['runs'][0]['trials']:
    id=t['trial_id'][:-3]
    print(id, 'expected',oracle[id]['present'],'got',t['target_cited'],'pass' if t['target_cited']==oracle[id]['present'] else 'FAIL')
