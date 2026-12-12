#!/usr/bin/env python3
"""Exercise the installed standalone CLI and separately read the local HTTP responses."""
from pathlib import Path
import html, http.server, json, os, shlex, subprocess, sys, threading, urllib.request
from urllib.parse import urljoin, urlsplit, urldefrag
from html.parser import HTMLParser
from contextlib import closing
os.chdir(Path(__file__).resolve().parent / sys.argv[1])
root=Path('http'); root.mkdir(exist_ok=True)
def save(path, value):
    (root/path).write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def page(body,head=''):
    return '<!doctype html><html lang="zh-TW"><head><meta charset="utf-8">'+head+'</head><body>'+body+'</body></html>'
claim='可匯出兩條河道'
en='Two river sections are available.'
body='編號,名稱\nA,溪頭\nB,南溪\n'
detail='B,南溪'
link='<a href="data/river.csv">查看河道資料</a>'
pages={
'/geo/data/river.csv':body,
'/geo/data/river-prev.csv':'編號,名稱\nA,溪頭\n',
'/geo/data/card.html':page('<p>Section B is open.</p>'),
'/geo/data/masked.html':page('<p>Section A is open.</p><span hidden>Section B is open.</span><template>Section B is open.</template>'),
'/geo/data/pairs.json':'{"sections":["溪頭","南溪"]}',
'/geo/data/csv.txt':body,
'/geo/data/wrapped.html':page('<p>河道名稱為<strong>南溪</strong>。</p>'),
'/geo/ok':page('<p>'+claim+'</p>'+link),
'/geo/no-claim':page('<p>提供檔案。</p>'+link),
'/geo/text-only':page(claim+' data/river.csv <span>查看河道資料</span>'),
'/geo/mislinked':page(claim+'<a href="data/river-prev.csv">data/river.csv</a>'),
'/geo/hidden-claim':page('<div hidden>'+claim+'</div><script>'+claim+'</script><template>'+claim+'</template>'+link,'<title>'+claim+'</title>'),
'/geo/hidden-link':page(claim+'<div hidden>'+link+'</div>'),
'/geo/html':page('<p>'+en+'</p><a href="data/card.html#b">Section B</a>'),
'/geo/masked':page('<p>'+en+'</p><a href="data/masked.html">Section B</a>'),
'/geo/json':page(claim+'<a href="data/pairs.json">JSON</a>'),
'/geo/text':page(claim+'<a href="data/csv.txt">Text</a>'),
'/geo/no-body':page(claim+'<a href="data/missing.csv">CSV</a>'),
'/geo/based':page(claim+'<a href="river.csv">換目錄</a>','<base href="/geo/data/">'),
'/geo/en':page('<p>Two <em>river</em> sections are available.</p>'+link),
'/geo/wrapped':page('可匯出<strong>兩條</strong>河道'+link),
'/geo/second':page(claim+'<a href="data/wrapped.html">HTML</a>'),
'/geo/utf':page(claim+'<a href="data/河道.csv">查看</a>'),
'/geo/data/%E6%B2%B3%E9%81%93.csv':body
}
cases=[
# id,page,claim,source,quoted evidence, visible claim, exact visible destination, source body contains passage, expected code
('csv','ok',claim,'data/river.csv',detail,True,True,True,0),
('absent','no-claim',claim,'data/river.csv',detail,False,True,True,1),
('unlinked','text-only',claim,'data/river.csv',detail,True,False,None,1),
('wrongpath','mislinked',claim,'data/river.csv',detail,True,False,None,1),
('wrongbody','mislinked',claim,'data/river-prev.csv',detail,True,True,False,1),
('hiddenclaim','hidden-claim',claim,'data/river.csv',detail,False,True,True,1),
('hiddenanchor','hidden-link',claim,'data/river.csv',detail,True,False,None,1),
('html','html',en,'data/card.html#b','Section B is open.',True,True,True,0),
('hiddenpassage','masked',en,'data/masked.html','Section B is open.',True,True,False,1),
('json','json',claim,'data/pairs.json','"溪頭","南溪"',True,True,True,0),
('text','text',claim,'data/csv.txt',detail,True,True,True,0),
('http404','no-body',claim,'data/missing.csv',detail,True,True,None,2),
('base','based',claim,'river.csv',detail,True,True,True,0),
('inline-en','en',en,'data/river.csv',detail,True,True,True,0),
('inline-zh','wrapped',claim,'data/river.csv',detail,True,True,True,0),
('inline-body','second',claim,'data/wrapped.html','河道名稱為南溪。',True,True,True,0),
('unicode-href','utf',claim,'data/河道.csv',detail,True,True,True,0)]
save('fixtures.json',pages); save('expected.json',cases)
events=[]
class Serve(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a): pass
    def do_GET(self):
        path=self.path
        status=200 if path in pages else 404
        typ={'.csv':'text/csv','.json':'application/json','.txt':'text/plain'}.get(Path(path).suffix,'text/html')
        raw=pages.get(path,'Missing source.')
        events.append(dict(path=path,status=status,agent=self.headers.get('user-agent'),content_type=typ,body=raw))
        self.send_response(status)
        self.send_header('Content-Type',typ+'; charset=utf-8')
        self.end_headers();self.wfile.write(raw.encode())
class Read(HTMLParser):
    # Independent fixture reader, preserves adjacency across inline changes.
    def __init__(self,address):
        super().__init__()
        self.base=address; self.skip=0;self.content='';self.dest=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=='base': self.base=urljoin(self.base,attrs['href'])
        if tag in ('base','meta'):return
        if self.skip or tag in ('script','template','head') or 'hidden' in attrs:self.skip+=1
        elif tag=='a':self.dest.append(urljoin(self.base,attrs['href']))
    def handle_endtag(self,t):
        if self.skip:self.skip-=1
    def handle_data(self,t):
        if not self.skip:self.content+=t
def independent(addr):
    addr=urldefrag(addr)[0]
    u=urlsplit(addr)
    q=urllib.parse.urlunsplit(u._replace(path=urllib.parse.quote(u.path,safe='/%')))
    try:
        with urllib.request.urlopen(q) as resp:
            b=resp.read().decode()
            r=Read(addr)
            if resp.headers.get_content_type()=='text/html':r.feed(b)
            else:r.content=b
            return r
    except urllib.error.HTTPError: return None
server=http.server.HTTPServer(('127.0.0.1',0),Serve)
threading.Thread(target=server.serve_forever,daemon=True).start()
url='http://127.0.0.1:%s/geo/'%server.server_port
rows=[]
try:
    for id,path,phrase,source,evidence,claim_hit,linked,passage,code in cases:
        entry=url+path
        start=len(events)
        response=independent(entry)
        dest=urljoin(response.base,source)
        links=response.dest
        article=independent(dest) if dest in links else None
        observed=[phrase in response.content,dest in links,evidence in article.content if article else None]
        iv=events[start:]
        expected=[claim_hit,linked,passage,code]
        start=len(events)
        cmd=['python3','-B','.agents/skills/ai-discoverability/scripts/evidence.py',entry,'--claim',phrase,'--source',source,'--evidence',evidence]
        result=subprocess.run(cmd,text=True,capture_output=True)
        ev=events[start:]
        x=json.loads(result.stdout or '{}')
        result_vals=[x.get('entry',{}).get('found'),x.get('linked'),(x.get('document') or {}).get('found'),result.returncode]
        ok=(observed==expected[:3] and result_vals==expected and x.get('source')==dest and [e['path'] for e in ev]==[e['path'] for e in iv])
        record=dict(id=id,expected=expected,reference=observed,reference_gets=iv,reference_text=response.content,reference_links=links,reference_source_text=article.content if article else None,cmd=shlex.join(cmd),output=result.stdout,err=result.stderr,tool_gets=ev,actual=result_vals,ok=ok)
        save(id+'.json',record)
        rows.append(dict(id=id,expected=expected,reference=observed,actual=result_vals,ok=ok))
        print(id,'pass' if ok else 'FAIL', 'expected',expected,'observed',observed,'CLI',result_vals)
finally:
    server.shutdown()
    server.server_close()
    save('requests.json',events)
    save('summary.json',rows)
print('Passed',sum(r['ok'] for r in rows),'of',len(rows))
