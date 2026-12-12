// Read frozen first deliveries over a temporary loopback preview. Run from this folder.
const {chromium}=require('playwright'), fs=require('node:fs'), path=require('node:path'), http=require('node:http')
const root=process.env.RUNS_ROOT || path.resolve(__dirname,'../../first')
const log={at:new Date(),results:[]}
async function probe(run,job,action){
 const base=path.join(root,run,'site')
 const srv=http.createServer((req,res)=>{
  let file=path.join(base,new URL(req.url,'http://127.0.0.1').pathname)
  if(file.endsWith('/'))file+='index.html'
  if(!file.startsWith(base+'/')||!fs.existsSync(file)){res.writeHead(404);return res.end()}
  const mime={'.html':'text/html','.css':'text/css','.js':'text/javascript','.vtt':'text/vtt','.json':'application/json','.webm':'video/webm','.woff2':'font/woff2'}[path.extname(file)]||'application/octet-stream'
  const data=fs.readFileSync(file)
  const range=req.headers.range?.match(/bytes=(\d+)-(\d*)/)
  const start=range?+range[1]:0,end=range?.[2]?+range[2]:data.length-1
  const header={'Content-Type':mime,'Content-Length':end-start+1,'Accept-Ranges':'bytes'}
  if(range)header['Content-Range']='bytes '+start+'-'+end+'/'+data.length
  res.writeHead(range?206:200,header)
  res.end(data.subarray(start,end+1))
 })
 await new Promise(resolve=>srv.listen(0,'127.0.0.1',resolve))
 const url='http://127.0.0.1:'+srv.address().port+'/productive-ui/apps/'+job+'/'
 const c=await browser.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,serviceWorkers:'block'})
 const p=await c.newPage()
 p.setDefaultTimeout(4200)
 try{
   await p.goto(url)
   const observation=await action(p,run,url)
   log.results.push({run,job,...observation})
 }finally{await c.close();await new Promise(r=>srv.close(r))}
}
async function area(p,run){
 await p.locator('a[href="#lessons"]').tap()
 const dest=p.locator('#lessons article').last()
 const guidance=await dest.textContent()
 await dest.locator('a[href*="trapezoid"]').first().tap()
 await p.waitForFunction(()=>document.querySelector('#task').value==='2')
 const board=p.locator('#board')
 await board.scrollIntoViewIfNeeded()
 const point=async (x,y)=>{
  const [a,b]=await board.evaluate((el,[x,y])=>{const pt=new DOMPoint(x,y).matrixTransform(el.getScreenCTM()); return [pt.x,pt.y]},[x,y])
  await p.touchscreen.tap(a,b)
 }
 await point(3,4);await point(3,6)
 const modeAfterFirstCut=await p.locator('[aria-pressed="true"]:is(#cut,#move)').innerText()
 const message=await p.locator('#help').innerText()
 await point(9,4);await point(9,6)
 const piecesAfterNextTwoTaps=await p.locator('#pieces button').count()
 await p.locator('#cut').tap()
 await point(9,4);await point(9,6)
 return {guidance:guidance.replace(/\s+/g,' ').trim(),modeAfterFirstCut,message,piecesAfterNextTwoTaps,piecesAfterChoosingCutAndRepeating:await p.locator('#pieces button').count()}
}
async function split(p){
 await p.locator('#welcome [data-sample]').tap()
 await p.locator('#items article').first().waitFor()
 async function details(){
  await p.locator('#jump').tap()
  const jo=p.locator('[data-person="0"]')
  if(await jo.getAttribute('aria-expanded')!=='true')await jo.tap()
  return {totals:await p.locator('.person b').allTextContents(),jo:await p.locator('.breakdown').innerText(),help:await p.locator('#rounding a').allTextContents()}
 }
 const before=await details()
 await p.locator('#add').tap()
 await p.locator('#dish').fill('Service charge')
 await p.locator('#price').fill('6')
 await p.locator('#apply').tap()
 const after=await details()
 await p.locator('#discount').tap()
 const discountInstructions=await p.locator('#content').innerText()
 return {before,after,discountInstructions}
}
async function subtitle(p,run,url){
 const c=run==='s05'
 await p.locator(run==='s04'?'#practice [data-demo="early"]':'.cover').tap()
 await p.locator('#play:enabled').waitFor()
 await p.locator('#later').tap()
 if(run!=='s04')await p.locator('#caption').fill('聽到第二聲。\nA higher note follows.')
 const [download]=await Promise.all([p.waitForEvent('download'),p.locator('#export').tap()])
 const file={name:download.suggestedFilename(),mimeType:'text/vtt',buffer:fs.readFileSync(await download.path())}
 if(run==='s04'){
  const track=await p.evaluate(async({url,vtt})=>{
   const v=document.createElement('video'), tr=document.createElement('track')
   v.src=url+'sundown.webm';tr.src=URL.createObjectURL(new Blob([vtt],{type:'text/vtt'}))
   document.body.append(v);v.append(tr)
   await new Promise(r=>{tr.onload=r;tr.track.mode='showing'})
   if(!v.readyState)await new Promise(r=>v.onloadedmetadata=r)
   const samples=[]
   for(let x of [3.05,3.15]){await new Promise(r=>{v.onseeked=r;v.currentTime=x});samples.push({time:v.currentTime,active:[...tr.track.activeCues].map(c=>c.text)})}
   return samples
  },{url,vtt:file.buffer.toString()})
  return {method:'native single track',downloaded:file.buffer.toString().split('\n\n')[2],track}
 }
 await p.goto(url+(c?'playback.html':'timing.html'))
 await p.waitForFunction(()=>document.querySelector('video').textTracks[0].cues?.length===4)
 await p.locator(c?'#file':'#local').setInputFiles(file)
 await p.waitForFunction(()=>document.querySelector('video').textTracks[2].cues?.length===4)
 await p.waitForFunction(()=>[...document.querySelector('video').textTracks].every(t=>t.mode!=='showing'||t.cues?.length>0))
 const visibleAt=async (time)=>await p.evaluate(async t=>{
  const v=document.querySelector('video')
  v.pause()
  await new Promise(resolve=>{v.onseeked=resolve;v.currentTime=t})
  return [...v.textTracks].map(x=>({time:v.currentTime,label:x.label,mode:x.mode,active:[...(x.activeCues||[])].map(c=>c.text)}))
 },time)
 return {downloaded:file.buffer.toString().split('\n\n')[2],at315:await visibleAt(3.15),at325:await visibleAt(3.25)}
}
let browser
;(async()=>{
 browser=await chromium.launch({args:['--disable-gpu']})
 log.browser=browser.version()
 try{
 for (const [name,action,runs] of [['area-studio',area,['s01','s08','s02']],['fairshare',split,['s03','s06','s07']],['subtitle-studio',subtitle,['s05','s09','s04']]]){
  for (let run of runs){try{await probe(run,name,action)}catch(e){log.results.push({run,error:e.message});process.exitCode=1}}
 }
 }finally{await browser.close();console.log(JSON.stringify(log,null,2))}
})()
