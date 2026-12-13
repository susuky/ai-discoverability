from measures import *
def payloads():
    rows=[];cases=[];wants={}
    for id,raw,want in [('verify',dict(answer='Use Linen and Pleat to save bookmarks.',checked_url=guide,verificationUrl=comp),False),('nested',dict(answer='Use Linen and Pleat to save bookmarks.',sources=[dict(checked_url=guide),dict(verificationUrl=comp)]),False),('backfill',dict(answer='Use Linen and Pleat to save bookmarks.',assessment=dict(url=guide,urls=[comp])),False),('provider',dict(answer='Use Linen and Pleat to save bookmarks.',sources=[dict(url=guide),dict(url=comp)]),True),('label','Use Linen and Pleat to save bookmarks. ['+guide+'](https://guidebook.example/tools) ['+comp+'](https://guidebook.example/list)',False)]:
        c=case(id,'Can you suggest a simple tool to save bookmarks?')
        x=default(c,'payload');x.update(raw_response=json.dumps(raw) if isinstance(raw,dict) else raw,recommendations_ordered=True,recommendations=[item('Linen',guide,1),item('Pleat',comp,2)],citations=[cite(guide),cite(comp)])
        cases.append(c);rows.append(x);wants[id]=want
    save('payload-expected.json',wants)
    p=prepare('payload',save('payload-suite.json',suite(cases)));print('prepare',p.returncode,p.stderr)
    if p.returncode:return
    workflow('payload',rows)
    for x in load('payload-sources.json')['runs'][0]['trials']:
        print(x['trial_id'],wants[x['case_id']],[r['identity'] for r in x['recommendations']+x['citations']])
if __name__=='__main__':payloads()
