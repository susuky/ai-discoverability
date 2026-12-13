import json,subprocess,sys,pathlib,threading,os
from http.server import BaseHTTPRequestHandler,HTTPServer
P=pathlib.Path
skill=P(sys.argv[1]) if len(sys.argv)>1 else P('../../skills/ai-discoverability')
d=P(sys.argv[2] if len(sys.argv)>2 else 'wt')/'maps'
d.mkdir(parents=True,exist_ok=True)
requests=[]
files={}
class Handler(BaseHTTPRequestHandler):
 def log_message(self,*a):pass
 def do_GET(self):
  requests.append(self.path)
  code,mime,b=files.get(self.path,(404,'text/plain','No such file'))
  body=b.encode()
  self.send_response(code)
  self.send_header('Content-Type',mime)
  self.send_header('Content-Length',str(len(body)))
  self.end_headers()
  try:self.wfile.write(body)
  except (BrokenPipeError,ConnectionResetError):pass
def setxml(link):return '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+link+'</loc></url></urlset>'
def index(*links):return '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<sitemap><loc>'+u+'</loc></sitemap>' for u in links)+'</sitemapindex>'
def run(id,expect,maps,roots=None):
 requests.clear()
 files.clear()
 robots='User-agent: *\nAllow: /\n'+''.join('Sitemap: '+u+'\n' for u in (roots if roots is not None else [origin+'/sitemap.xml']))
 files.update({'/app/':(200,'text/html','<html><head><title>Paint</title></head><body><h1>Demo</h1></body></html>'),'/robots.txt':(200,'text/plain',robots)})
 for k,v in maps.items():files[k]=(200,'application/xml',v)
 out=d/(id+'.json')
 md=d/(id+'.md')
 cmd=list(map(str,['python3',skill/'scripts/audit.py',page,'--max-pages','1','--timeout','3','--output',out,'--markdown',md]))
 r=subprocess.run(cmd,capture_output=True,text=True)
 if r.returncode:sys.exit((cmd,r.stdout,r.stderr))
 data=json.loads(out.read_text())
 if not rows: print(data,md.read_text())
 result=data['pages'][0]['sitemap_listed']
 attempted=[x for x in requests if x not in ['/robots.txt','/app/']]
 record=dict(id=id,command=' '.join(cmd),robots=robots,requests=requests.copy(),xml={k:v if len(v)<5000 else '2 MiB of XML padding, see map_probe.py' for k,v in maps.items()},expected=expect,actual=result,passed=result is expect and len(attempted)<=3)
 rows.append(record)
 print(id,expect,result,requests, 'ok' if record['passed'] else 'FAIL')
rows=[]
with HTTPServer(('127.0.0.1',0),Handler) as server:
 thread=threading.Thread(target=server.serve_forever,kwargs={'poll_interval':0.02})
 thread.start()
 try:
  origin='http://127.0.0.1:'+str(server.server_port)
  page=origin+'/app/'
  other='http://localhost:'+str(server.server_port)+'/foreign.xml'
  hit=setxml(page)
  miss=setxml(origin+'/somewhere/')
  a,b,c=(origin+'/'+x+'.xml' for x in 'abc')
  s='/sitemap.xml'
  children={'/a.xml':miss,'/b.xml':miss,'/c.xml':hit}
  run('missing',None,{})
  run('bad-xml',None,{s:miss[:-5]})
  run('wrong-root',None,{s:'<html><body>file missing</body></html>'})
  run('truncated',None,{s:miss.replace('</urlset>',' '*(2**21)+'</urlset>')})
  run('present',True,{s:hit})
  run('complete',False,{s:miss})
  run('bad-child',None,{s:index(a,b),'/a.xml':miss,'/b.xml':'<urlset>'})
  run('miss-child',None,{s:index(a,b),'/a.xml':miss})
  run('foreign-child',None,{s:index(a,other),'/a.xml':miss})
  run('foreign-declared',None,{s:miss},[origin+s,other])
  run('cap',None,{s:index(a,b,c),**children})
  run('cap-hit',True,{s:index(a,b,c),**children,'/b.xml':hit})
  run('child-hit-plus-failure',True,{s:index(a,b),'/b.xml':hit})
  run('read-all',False,{s:index(a,b),'/a.xml':miss,'/b.xml':miss})
  run('missing-loc',None,{s:'<urlset><url><lastmod>2026-01-01</lastmod></url></urlset>'})
  run('bad-loc',None,{s:setxml('not a URL')})
  run('bad-index',None,{s:'<sitemapindex><sitemap><lastmod>2026-01-01</lastmod></sitemap></sitemapindex>'})
  run('wrong-entry',None,{s:'<urlset><sitemap><loc>'+a+'</loc></sitemap></urlset>'})
  run('unannounced',None,{},[])
 finally:
  server.shutdown()
  thread.join()
print('PASS',sum(x['passed'] for x in rows),'/',len(rows),'thread_alive',thread.is_alive())
(d/'checks.json').write_text(json.dumps(rows,indent=2))
