import json,subprocess,sys,pathlib
P=pathlib.Path
src=P('../../examples/independent-review/joint-release/cases')
skill=P(sys.argv[1]) if len(sys.argv)>1 else P('../../skills/ai-discoverability')
d=P(sys.argv[2] if len(sys.argv)>2 else 'wt')/'provenance'
d.mkdir(parents=True,exist_ok=True)
def write(f,obj):
 (d/f).write_text(json.dumps(obj,indent=2,ensure_ascii=False))
def load(f):
 return json.loads((d/f).read_text())
data=json.loads((src/'suite.json').read_text())
data['cases']=[]
base=json.loads((src/'captures.json').read_text())[0]
tm=base['observed_at']
captures=[]
t='https://paint.example/apps/canvas/'
c='https://other.example/app/'
urls=[t,c,t+'guide',c+'manual']
names=['Canvas','Pixelbud']
who=['confirmed','other','confirmed','other']
txt='Try Canvas and Pixelbud. Both can export in SVG.'
raw=txt+' '+' '.join(urls)
def j(o): return json.dumps(o,ensure_ascii=False)
def links(a):return [dict(name=names[i%2],url=u) for i,u in enumerate(a)]
def panels(a):return [dict(marker=1,urls=a)]
expected={}
def add(id,raw,ex='0000',**extra):
 p='Which apps do you recommend for drawing project '+str(len(captures)+1)+'?'
 case=dict(id=id,prompt=p,language='en',kind='ai',stratum='task')
 data['cases'].append(case)
 trial_id=id+'-r1'
 rec=[dict(name=n,quote=n,url=u) for n,u in zip(names,urls)]
 cit=[dict(quote='export in SVG',claim=n+' can export in SVG',url=u,checked_url=u,source_excerpt='SVG export enabled',checked_at=tm,support='supported') for n,u in zip(names,urls[2:])]
 cap=dict(base,trial_id=trial_id,prompt=p,raw_response=raw,recommendations=rec,citations=cit,inline_links=[],source_groups=[])
 cap.update(extra)
 captures.append(cap)
 expected[trial_id]=[identity if bit=='1' else 'unresolved_url' for identity,bit in zip(who,ex)]
add('answer',raw,'1111')
add('md',txt+' '+' '.join('[source]('+u+')' for u in urls),'1111')
add('tw',txt+'。參考資料為'+ '、'.join(urls)+'。','1111')
add('queries',txt+' '+' '.join(u+'?source=ui#p' for u in urls),'1111')
add('inline-panel',txt,'1111',inline_links=links(urls[:2]),source_groups=panels(urls[2:]))
add('answer-json',j(dict(answer=raw)),'1111')
add('json-panel',j(dict(answer=txt,inline_links=links(urls[:2]),source_groups=panels(urls[2:]))),'1111')
add('only-target',txt+' '+t,'1000')
add('only-other',txt+' '+c,'0100')
add('only-target-guide',txt,'0010',source_groups=panels([urls[2]]))
add('only-other-manual',txt,'0001',source_groups=panels([urls[3]]))
add('none',txt)
add('notes-and-conversation',txt,notes=raw,response_url=t)
add('path',txt+' '+' '.join(u+'-different' for u in urls))
add('scheme',raw.replace('https:','http:'))
add('checked',j(dict(answer=txt,verificationUrl=urls[0],checked_url=urls[1],review=[dict(checked_url=urls[2]),dict(verificationUrl=urls[3])])))
add('inline-checked',txt,inline_links=[dict(name=n,url='https://unrelated.example',checked_url=u,verificationUrl=v) for n,u,v in zip(names,urls,urls[2:])])
add('panel-checked',txt,source_groups=[dict(marker=i+1,urls=['https://unrelated.example'],checked_url=u,verificationUrl=v) for i,(u,v) in enumerate(zip(urls,urls[2:]))])
add('assessment-json',j(dict(answer=txt,assessment=dict(recommendations=links(urls[:2]),citations=links(urls[2:])))))
add('verification-json',j(dict(answer=txt,verification=dict(urls=urls))))
add('review-json',j(dict(answer=txt,reviewer_notes=raw)))
add('panel-with-review',txt,source_groups=[dict(marker=1,urls=[t,c],verification={'urls':urls[2:]})],ex='1100')
add('missing-eval',raw,'1111',assessment_complete=False)
add('cut',raw,'1111',capture_complete=False)
write('inputs.json',data)
write('captures.json',captures)
write('expect.json',expected)
cmds=[]
for args in [['prepare','--suite',d/'inputs.json','--provider','fixture','--surface','offline','--run-id','prov','--output',d/'run.json'],['import','--run',d/'run.json','--capture',d/'captures.json'],['report',d/'run.json','--output',d/'report.json','--markdown',d/'report.md'],['sources',d/'run.json','--output',d/'sources.json','--markdown',d/'sources.md']]:
 cmd=list(map(str,['python3',skill/'scripts/evaluate.py',*args]))
 cmds.append(' '.join(cmd))
 r=subprocess.run(cmd,capture_output=True,text=True)
 if r.returncode: sys.exit((cmd,r.stdout,r.stderr))
write('commands.json',cmds)
sources=load('sources.json'); report=load('report.json')['runs'][0]
rows=[]
for cap,sc,ts in zip(captures,sources['runs'][0]['trials'],report['trials']):
 id=cap['trial_id']
 assert id==sc['trial_id']==ts['trial_id']
 if id in ('missing-eval-r1','cut-r1'):
  print(id, ts['eligibility'],ts['observed_target_recommended'],list(sc))
  continue
 ex=expected[id]
 entries=sc['recommendations']+sc['citations']
 hit=[e['identity'] for e in entries]
 underlying=['recommendations','citations']
 ov=[(id in [e['trial_id'] for e in sources['repeated_urls'].get(url,[]) if e['role']==underlying[i//2]]) for i,url in enumerate(urls)]
 valid=[a!='unresolved_url' for a in ex]
 wanted=dict(identities=ex,overlap=valid,recommended=valid[0],cited=valid[2],target_supported=int(valid[2]),unresolved_recommendations=[i+1 for i,v in enumerate(valid[:2]) if not v],unresolved_citations=[i+1 for i,v in enumerate(valid[2:]) if not v],url_preserved=True)
 actual=dict(identities=hit,overlap=ov,recommended=ts['target_recommended'],cited=ts['target_cited'],target_supported=ts['target_citation_counts']['supported'],unresolved_recommendations=ts['unresolved_entries'],unresolved_citations=ts['unresolved_citations'],url_preserved=[e['url'] for e in entries]==urls)
 row=dict(id=id,expected=wanted,actual=actual,passed=actual==wanted)
 if not row['passed']: print(id,[(k,wanted[k],actual[k]) for k in wanted if wanted[k]!=actual[k]])
 rows.append(row)
write('checks.json',rows)
print('PASS',sum(x['passed'] for x in rows),'/',len(rows))
print(report['spontaneous_recommendation'])
print([l for l in (d/'report.md').read_text().splitlines() if l.startswith('| mock / cold_session |')])
