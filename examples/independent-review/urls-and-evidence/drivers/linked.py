import subprocess, sys, json, threading, http.server, urllib.parse
from pathlib import Path
D=Path(sys.argv[1]).resolve()
E=Path(sys.argv[2]).resolve()/'scripts/evidence.py'
start='<html lang="zh-Hant"><meta charset="utf-8"><body><p>支援<strong>繁中</strong>排版示例</p><a href="作品集/開幕(新版).html?主題=插畫#導讀">完整示例</a></body></html>'
target='<html lang="zh-Hant"><meta charset="utf-8"><body><p>精準<strong>繁中</strong>比對</p><p>See <em>field</em> notes.</p></body></html>'
(D/'entry.html').write_text(start);(D/'document.html').write_text(target)
dest='/exhibition/作品集/開幕(新版).html?主題=插畫'
history=[]
class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        history.append(dict(raw=self.path,decoded=urllib.parse.unquote(self.path)))
        payload={'/exhibition/':start,dest:target}.get(urllib.parse.unquote(self.path))
        if payload is None:self.send_error(404);return
        b=payload.encode('utf-8');self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def log_message(self,*a):pass
with http.server.HTTPServer(('127.0.0.1',0), Handler) as server:
    url='http://127.0.0.1:%d/exhibition/'%server.server_port
    threading.Thread(target=server.serve_forever,daemon=True).start()
    for id,claim,href,pas,ec in [('inline','支援繁中排版示例','作品集/開幕(新版).html?主題=插畫#導讀','精準繁中比對',0),('en','支援繁中排版示例','作品集/開幕(新版).html?主題=插畫#導讀','See field notes.',0),('missing-char','支援繁中排版示例','作品集/開幕(新版).html?主題=插畫#導讀','精準簡中比對',1),('wrong-fragment','支援繁中排版示例','作品集/開幕(新版).html?主題=插畫#續篇','精準繁中比對',1)]:
        history.clear()
        args=[sys.executable,'-B',str(E),url,'--claim',claim,'--source',href,'--evidence',pas]
        p=subprocess.run(args,text=True,capture_output=True)
        print(id,'EXPECTED',ec,'ACTUAL',p.returncode,history)
        (D/(id+'-evidence.json')).write_text(json.dumps(dict(args=args,expected=ec,actual=p.returncode,requests=history,stdout=p.stdout,stderr=p.stderr),ensure_ascii=False,indent=2))
    server.shutdown()

for p in D.glob('*-evidence.json'):
    record=json.loads(p.read_text())
    assert record['actual']==record['expected'], (p.name,record['actual'],record['expected'])
