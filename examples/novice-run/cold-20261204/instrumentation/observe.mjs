import {spawn} from 'node:child_process';
import {mkdir,writeFile} from 'node:fs/promises';
import {resolve} from 'node:path';
const phase=process.argv[2];
if(!['before','after'].includes(phase)) throw Error('Use before or after');
const root=resolve('.work/novice-one');
const out=resolve(root,'evidence',phase+'-browser');
await mkdir(out,{recursive:true});
const base='http://127.0.0.1:8876';
const responses=[];
for(const path of ['/fieldnotes/','/fieldnotes/guide.html','/fieldnotes/missing.html','/robots.txt','/fieldnotes/sitemap.xml']){
  const response=await fetch(base+path);
  const body=await response.text();
  responses.push({url:response.url,status:response.status,headers:Object.fromEntries(response.headers),body});
}
await writeFile(resolve(out,'http.json'),JSON.stringify({observed_at_utc:new Date().toISOString(),responses},null,2));
const chrome=spawn('/usr/bin/google-chrome',['--headless=new','--no-sandbox','--disable-gpu','--remote-debugging-port=9876','--remote-allow-origins=*','--user-data-dir='+resolve(root,'chrome-profile'),'about:blank'],{stdio:['ignore','ignore','pipe']});
let errors=''; chrome.stderr.on('data',d=>errors+=d);
let ws;
try{
  let pages;
  for(let i=0;i<50;i++){
    try{pages=await(await fetch('http://127.0.0.1:9876/json')).json();if(pages.length) break;}catch{}
    await new Promise(r=>setTimeout(r,100));
  }
  const page=pages?.find(p=>p.type==='page');
  if(!page) throw Error('Chrome page unavailable: '+errors);
  ws=new WebSocket(page.webSocketDebuggerUrl);
  await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;});
  let id=0;const pending=new Map();
  ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id){const p=pending.get(m.id);pending.delete(m.id);if(m.error)p.reject(Error(JSON.stringify(m.error)));else p.resolve(m.result);}};
  const call=(method,params={})=>new Promise((resolve,reject)=>{const n=++id;pending.set(n,{resolve,reject});ws.send(JSON.stringify({id:n,method,params}));});
  const evaluate=async expression=>(await call('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true})).result.value;
  await call('Page.enable');
  await call('Network.enable');
  await call('Network.setCacheDisabled',{cacheDisabled:true});
  const observations=[];
  for(const [device,width,height,mobile] of [['desktop',1440,900,false],['mobile',390,844,true]]){
    await call('Emulation.setDeviceMetricsOverride',{width,height,deviceScaleFactor:1,mobile});
    await call('Page.navigate',{url:base+'/fieldnotes/'});
    await new Promise(r=>setTimeout(r,400));
    const landing=await evaluate(`({url:location.href,title:document.title,text:document.body.innerText,viewport:{width:innerWidth,height:innerHeight,scrollWidth:document.documentElement.scrollWidth},links:[...document.querySelectorAll('a')].map(a=>({text:a.innerText,url:a.href,rect:(()=>{const r=a.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height}})()}))})`);
    const shot=await call('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
    await writeFile(resolve(out,device+'.png'),Buffer.from(shot.data,'base64'));
    await writeFile(resolve(out,device+'.html'),await evaluate('document.documentElement.outerHTML'));
    const clicked=await evaluate(`(()=>{const a=[...document.querySelectorAll('a')].find(a=>a.textContent.trim()==='Get started');if(!a)return false;a.click();return true;})()`);
    await new Promise(r=>setTimeout(r,400));
    const primary=await evaluate('({url:location.href,title:document.title,text:document.body.innerText})');
    observations.push({device,landing,primary_action_clicked:clicked,primary_action_result:primary});
  }
  await writeFile(resolve(out,'observations.json'),JSON.stringify({observed_at_utc:new Date().toISOString(),browser:'Google Chrome headless via CDP; isolated profile',observations},null,2));
  console.log(JSON.stringify(observations,null,2));
}finally{if(ws)ws.close();chrome.kill('SIGTERM');await writeFile(resolve(out,'chrome-stderr.txt'),errors);}
