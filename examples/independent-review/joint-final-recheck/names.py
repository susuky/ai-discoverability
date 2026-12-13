import json,subprocess,sys,pathlib,os
P=pathlib.Path
src=P('../../examples/independent-review/joint-release/cases')
skill=P(sys.argv[1]) if len(sys.argv)>1 else P('../../skills/ai-discoverability')
d=P(sys.argv[2] if len(sys.argv)>2 else 'wt')/'names'
d.mkdir(parents=True,exist_ok=True)
data=json.loads((src/'suite.json').read_text())
data['target']['urls'].append('https://github.com/palette-lab/canvas')
checks=[]
for f in sorted(src.glob('class-*.json')):
 if f.stem.endswith(('-capture','-prep','-out','-score')): continue
 c=json.loads(f.read_text())['cases'][0]
 checks.append((c['id'],c['prompt'], ('common' if ('generic' in c['id'] or 'ordinary' in c['id']) else 'brand'), None))
for expected,prompts in [('common',[
 'How do I transfer a pencil sketch from tracing paper onto canvas for acrylic paint?',
 'Can I use canvas for watercolors if I prime it with gesso?',
 'Is canvas cheaper by the yard than linen?',
 'How can I keep my canvas from sagging on its wooden stretcher?',
 'Does canvas need to be primed before oil painting?',
 'Which canvas should I buy for my first oil portrait?',
 'What is the price of a 12-inch stretched canvas?',
 '我想把素描從紙上轉印到畫布，要準備哪些材料？',
 '這塊畫布的價格會受厚度影響嗎？',
 '畫布適合拿來畫水彩嗎？',
 '如何把畫布釘到木框上？',
 '畫布的紋理要怎麼磨平才容易上色？',
 '棉質畫布每公尺多少錢？',
 '我該如何把鉛筆稿描到畫布上？',
 '哪種膠可以把油畫布固定在木板上？']),('brand',[
 'How can I export a layered PDF from Canvas?',
 'How much is a Canvas Pro subscription per month?',
 'Does Canvas charge per user or per team?',
 'How much does Canvas cost per seat each year?',
 'What does Canvas charge for a yearly subscription?',
 'Can Canvas export SVG files on its free plan?',
 'Is there a student plan for Canvas?',
 'Where can I cancel my Canvas subscription?',
 'What is the monthly price of Canvas?',
 'Canvas 每位使用者的年費是多少？',
 '畫布的付費方案可以匯出 SVG 嗎？',
 '我可以從畫布匯出分層 PSD 檔嗎？',
 '如何取消 Canvas 的訂閱？',
 '請問畫布專業版每個月收費多少？',
 'Canvas 的免費版支援匯出 PDF 嗎？',
 'Canvas 可以把專案匯出成 SVG 嗎？',
 '畫布有學生訂閱優惠嗎？',
 '畫布的月費可以年繳嗎？',
 '團隊購買 Canvas 每人每月多少錢？',
 'Which export options are in palette-lab/canvas?',
 '如何下載 https://paint.example/apps/canvas/guide 的範例？'])]:
 for n,p in enumerate(prompts,1):checks.append((f'new-{expected}-{n:02}',p,expected,None))
for usage,p,expected in [('common','What is Canvas worth?','common'),('brand','What is Canvas worth?','brand'),('common','下載 palette-lab/canvas 的範例','brand'),('common','為什麼 https://paint.example/apps/canvas/guide 打不開？','brand')]:
 checks.append((f'decision-{len(checks)}',p,expected,usage))
rows=[]
for id,p,expect,usage in checks:
 c=dict(id=id,kind='ai',stratum='task',prompt=p,language='zh-TW' if any('\u4e00'<=ch<='\u9fff' for ch in p) else 'en')
 if usage: c['ambiguous_name_usage']=usage
 def trial(group):
  (d/'last.md').unlink(missing_ok=True)
  path=d/(id+'-'+group+'.json')
  data['cases']=[dict(c,stratum=group)]
  path.write_text(json.dumps(data,ensure_ascii=False,indent=2))
  cmd=['python3',str(skill/'scripts/evaluate.py'),'prepare','--suite',str(path),'--run-id',id,'--provider','fixture','--surface','offline','--output',str(d/'last.json'),'--prompts',str(d/'last.md')]
  r=subprocess.run(cmd,capture_output=True,text=True)
  val=r.returncode==0 and p in (d/'last.md').read_text()
  if (d/'last.json').exists(): (d/'last.json').unlink()
  return dict(command=' '.join(cmd),ok=val,exit=r.returncode,stderr=r.stderr.strip())
 t=trial('task'); b=trial('branded')
 actual='common' if t['ok'] else 'brand' if b['ok'] else 'error'
 rows.append(dict(id=id,prompt=p,usage=usage,expected=expect,actual=actual,task=t,branded=b,passed=expect==actual and b['ok']))
 if not rows[-1]['passed']: print(id,p,usage,expect,actual,t['stderr'],b['stderr'])
print('PASS',sum(i['passed'] for i in rows), '/',len(rows))
(d/'results.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2))
