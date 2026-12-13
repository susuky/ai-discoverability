from measures import *
def more():
    rows=[];cases=[];expects={}
    for id,raw,annotation,ok in [
      ('zh-parentheses','用亞麻存書籤（'+guide+'），支援分類。',guide,True),
      ('zh-angle','用亞麻存書籤，請看《'+guide+'》。',guide,True),
      ('zh-comma','用亞麻存書籤。'+guide+'，下次開啟。',guide,True),
      ('zh-fullstop','用亞麻存書籤。'+guide+'。',guide,True),
      ('query-wrap','用亞麻存書籤。https://reviews.test/articles?forward='+guide,guide,False),
      ('path-wrap','用亞麻存書籤。https://archive.test/20260101/'+guide,guide,False),
      ('mixed-host','用亞麻存書籤。https://MAKERS.test/linen/bookmarks/guide',guide,True),
      ('mixed-path','用亞麻存書籤。https://makers.test/linen/BOOKMARKS/guide',guide,False),
      ('raw-html','用亞麻存書籤。<a href="'+guide+'">教學</a>',guide,True),
      ('zh-bracket','用亞麻存書籤【'+guide+'】',guide,True),
      ('parentheses','用亞麻存書籤，[教學]('+guide+'(TW))',guide+'(TW)',True),
      ('substring','用亞麻存書籤。'+guide+'/extra',guide,False),
      ('verif-only','用亞麻存書籤。',guide,False),
      ('diffport','用亞麻存書籤。https://makers.test:3080/linen/bookmarks/guide',guide,False),
      ('inlinepanel','用亞麻存書籤。',guide,False),
    ]:
        c=case(id,'要怎樣管理大量中文書籤？','zh-TW')
        cases.append(c)
        x=default(c,'punctuation')
        x.update(raw_response=raw,recommendations_ordered=True,recommendations=[dict(name='亞麻',quote='亞麻',url=annotation,rank=1)],citations=[dict(url=annotation,quote='存書籤',claim='可存書籤',support='unreviewed')])
        if id=='verif-only':
            x['response_url']=guide
            x['recommendations'][0].update(checked_url=guide,verificationUrl=guide)
            x['citations'][0].update(checked_url=guide,verificationUrl=guide)
        if id=='inlinepanel':
            x['inline_links']=[dict(name='亞麻',url=base,verificationUrl=guide)]
            x['source_groups']=[dict(marker=1,urls=[base],checked_url=guide)]
        rows.append(x);expects[id]=ok
    save('punctuation-expected.json',expects)
    prep=prepare('punctuation',save('punctuation-suite.json',suite(cases)))
    print(prep.returncode,prep.stderr)
    if prep.returncode:return
    workflow('punctuation',rows)
    if P('punctuation-report.json').exists():
        for x in load('punctuation-report.json')['runs'][0]['trials']:
            code=x['trial_id'][:-3]
            print(code,'expected',expects[code],x['target_recommended'],x['target_cited'])
if __name__=='__main__':more()

