from exercise import *
def words():
    results=[]
    for id,word,usage in [('embedded','怎麼用Fjordink匯入多年書籤？',None),('embeddedname','可以把書籤匯出到Linen嗎？',None),('url-zh','用https://makers.test/linen/會有什麼問題？','common'),('zh-ordinary','亞麻布的訂價怎麼算？','common'),('lower','how do I import a folder to linen?',None),('code','Which tool handles the word linen?','common'),('alias','Fjordink 工作區能不能搬到別台電腦？',None),('zhmix','我想把亞麻布設計稿 PDF 匯入亞麻，支援嗎？',None),('URL-uppercase','How do I visit HTTPS://MAKERS.TEST/linen/?','common'),('brandroot','What about https://makers.test/linen?ref=x','common'),('suffix','How to fix a hem on a linen skirt?','common'),('cloth-action','Can I transfer ink onto linen from an acetate sheet?', 'common'),('cloth-zh-action','如何從亞麻轉印圖案到另一塊棉布？','common'),('spell','Can Fjordink’s monthly charge be refunded?',None),('comp','Can I use linen to wrap a digital camera?',None)]:
        lang='zh-TW' if any(ord(x)>0x4e00 for x in word) else 'en'
        c=case(id,word,lang,usage=usage)
        stem='word-'+id
        r=prepare(stem,save(stem+'-suite.json',suite([c])))
        expected=0 if usage=='common' and '://' not in word else 2
        print(id,expected,r.returncode,r.stderr.strip()[:80])
        results.append(dict(id=id,original=c,expected=expected,observed=r.returncode,reason=r.stderr.strip()))
    save('word-results.json',results)
    historical=load('reader.json')
    for c in historical['suite']['cases']:c.pop('ambiguous_name_usage',None)
    historical['run_id']='legacy'
    orig=save('legacy.json',historical)
    before=P(orig).read_bytes()
    steps=[prepare('reprepared',orig)]
    for op in ['report','sources']:steps.append(run(ev,op,orig,'--output','legacy-'+op+'.json','--markdown','legacy-'+op+'.md'))
    print('legacy',[(i.returncode,i.stderr) for i in steps],before==P(orig).read_bytes())
    save('legacy-guard.json',dict(exits=[i.returncode for i in steps],unchanged=before==P(orig).read_bytes(),suite=load('reprepared.json')['suite']==historical['suite'] if P('reprepared.json').exists() else None))
if __name__=='__main__':words()
