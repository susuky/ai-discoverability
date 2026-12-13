from drive import *
site='https://folio.haus.example/kit/sheets'
repo='https://github.com/cherry-smith/papercut'
slug='cherry-smith/papercut'
target={'name':'Fold','aliases':['摺頁'],'ambiguous_names':['Fold','摺頁'],'urls':[site+'/',repo]}
def question(key,prompt,usage=None,kind='ai',stratum='task',language='en'):
    item={'id':key,'prompt':prompt,'language':language,'kind':kind,'stratum':('branded' if usage=='brand' else stratum)}
    if usage is not None:item['ambiguous_name_usage']=usage
    return item
def suite(key,items):return {'schema_version':1,'suite_id':key,'target':target,'cases':items}
controls=[
('ordinary-undecided','What size paper should I fold in half for an A5 zine?',None,2),
('brand-undecided','Our designer moved the source to Fold. Can we pause billing during winter?',None,2),
('zh-undecided','印刷廠建議雙面摺頁，出血要留幾毫米？',None,2),
('brand-misplaced','Could you show me the onboarding steps for Fold?', 'brand',2),
('common-flag-url','Please fold a sheet for '+site+'/guide','common',2),
('domain-zh','請問'+site+'/可以列印嗎？',None,2),
('domain-bare-zh','請問'+site.removeprefix("https://")+'支援雙面嗎？',None,2),
('domain-http-zh','測試'+site.replace('https:', 'http:')+'/guide能轉檔嗎？',None,2),
('repo-zh','請問'+slug+'有安裝教程嗎？',None,2),
('repo-url-zh','可以用'+repo+'來列印嗎？',None,2),
('repo-descendant','怎麼使用'+slug+'/issues查錯？',None,2),
('side-domain','請問https://other.haus.example/kit/sheets/能列印嗎？',None,0),
('suffix-domain','Inspect https://folio.haus.example.cat/kit/sheets/ for type design.',None,0),
('suffix-path','請評估'+site+'plus/的字距。',None,0),
('sibling-path','請評估https://folio.haus.example/kit/sheet/的字距。',None,0),
('sibling-slug','請評估'+slug+'ting的字距。',None,0),
('external-host','Could https://old.example/'+slug+' solve a printing problem?',None,0),
('external-path','能否用https://myguide.example/catalog/'+slug+'/print來代印？',None,0),
('external-bare','能否用docs.example.org/'+slug+'印明信片？',None,0),
('external-repo-link','請問https://github.com/bookish/format/tree/main/'+slug+'/怎麼套版？',None,0),
('external-mention','Can I adapt docs.example.org/pubs/'+slug+' to a new trim size?',None,0),
('owner-suffix','請問backcherry-smith/papercut有排版功能嗎？',None,0),
('official-punct','See ('+site+'?demo=9#hello) for labels.',None,2)]
plan=[]
for key,prompt,usage,code in controls:
    obj=question(key,prompt,usage,language='zh-TW' if any('一'<=c<='鿿' for c in prompt) else 'en')
    obj['stratum']='task'
    write('inputs/probe-'+key+'.json',suite('probe-'+key,[obj]))
    plan.append({'id':key,'prompt':prompt,'exit':code})
write('expected/probes.json',plan)
qs=[
('one','I have to fold 300 maps in thirds by Monday. What layout software handles fold marks?', 'common'),
('three','How do I assemble a fold-out invitation with the illustrations facing in?', 'common'),
('four','Which software will lay out a self-mailer that I can fold without a jig?', 'common'),
('two','Which tool can show the order of eight zine panels before I fold them?', 'common'),
('five','Choose apps for checking crop marks on a brochure before we fold it.', 'common'),
('unordered','Please suggest tools that keep map labels away from a fold.', 'common'),
('guide-missing','How can I preview a narrow accordion booklet?'),
('late','I need to prepare a four-page booklet to hand out at a community centre.'),
('names','How can I place artwork over the spine of a two-up sheet?'),
('cut','Which app could keep the perforation away from the binding?'),
('notread','What tools show the rear of a folded ticket?'),
('block','How can I move cut guides away from a border?'),
('planned','Which editor preserves spot colours in a fold guide?', 'common'),
('zh-list','雙面摺頁要怎麼先模擬展開方向？', 'common'),
('zh-cut','想做一份可以插在口袋的地圖，有哪些工具？'),
('zh-wait','如何讓摺頁的文案避開折線？','common'),
('brand-en','Could I start with a hand fold and then import the layout into Fold?', 'brand'),
('brand-zh','摺頁這個軟體可以合併兩份摺頁嗎？','brand'),
('named-web','請問'+site+'/能不能匯入 SVG？'),
('named-repo','怎麼從'+slug+'匯出印刷檔？'),
('zh-zero','請推薦幾款支援無邊印刷的摺頁排版工具。','common')]
cases=[]
for key,prompt,*usage in qs:
    cases.append(question(key,prompt,*usage,language='zh-TW' if any('一'<=c<='鿿' for c in prompt) else 'en',stratum='branded' if key.startswith('named-') else ('category' if key=='zh-zero' else 'task')))
for key,prompt in [('s1','zine imposition guide'),('s3','free offline booklet composer'),('s4','duplex leaflet visualizer'),('s5','check the spine before printing')]:
    cases.append(question(key,prompt,kind='search',stratum='category'))
write('inputs/suite.json',suite('fold-printing',cases))
write('expected/prompts.json',{kind:[c['prompt'] for c in cases if c['kind']==kind] for kind in ('ai','search')})
