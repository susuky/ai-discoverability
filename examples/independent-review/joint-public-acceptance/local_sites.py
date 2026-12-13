from exercise import *
import threading,contextlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
@contextlib.contextmanager
def local():
    seen=[];entries={}
    class Site(BaseHTTPRequestHandler):
        def log_message(self,*args): pass
        def do_GET(self):
            seen.append(self.path)
            status,body=entries.get(self.path,(404,'Unknown resource.'))
            self.send_response(status)
            self.send_header('Content-Type','application/xml' if self.path.endswith('.xml') else ('text/plain' if self.path.endswith('.txt') else 'text/html'))
            self.end_headers()
            try:self.wfile.write(body.encode())
            except (ConnectionResetError,BrokenPipeError):pass
    with ThreadingHTTPServer(('127.0.0.1',0),Site) as server:
        t=threading.Thread(target=server.serve_forever,daemon=True)
        t.start()
        try:yield ('http://127.0.0.1:'+str(server.server_port),seen,entries)
        finally:server.shutdown();t.join()
def xml(tag,*urls):
    leaf='url' if tag=='urlset' else 'sitemap'
    return '<'+tag+' xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<'+leaf+'><loc>'+u+'</loc></'+leaf+'>' for u in urls)+'</'+tag+'>'
def maps():
    summary=[]
    with local() as (other,outsides,away),local() as (site,seen,entries):
        home=site+'/index.html';url=site+'/one.xml';unrelated=site+'/two.html'
        A=xml('urlset',unrelated)
        Y=xml('urlset',home)
        away['/other.xml']=(200,Y)
        entries['/index.html']=(200,'<html lang="en"><title>Shore: bookmarks</title><link rel="canonical" href="'+home+'"><h1>Bookmarks</h1><p>Organise your tabs.</p></html>')
        entries['/robots.txt']=(200,'User-agent: *\nAllow: /\nSitemap: '+url+'\n')
        entries['/a.xml']=(200,A)
        entries['/b.xml']=(200,A)
        entries['/c.xml']=(200,Y)
        for label,status,content,want,count in [
          ('listed',200,Y,True,1),('absent',200,A,False,1),('missing',404,'Unavailable',None,1),('broken',200,'<urlset><url><loc>'+home+'</urlset>',None,1),('truncated',200,A+' '*2100000,None,1),
          ('limit',200,xml('sitemapindex',site+'/a.xml',site+'/b.xml',site+'/c.xml'),None,3),
          ('limit-listed',200,xml('sitemapindex',site+'/c.xml',site+'/a.xml',site+'/b.xml'),True,3),
          ('foreign',200,xml('sitemapindex',site+'/a.xml',other+'/other.xml'),None,2),
          ('foreign-listed',200,xml('sitemapindex',site+'/c.xml',other+'/other.xml'),True,2),
          ('broken-child',200,xml('sitemapindex',site+'/a.xml',site+'/dead.xml'),None,3),
          ('all-seen',200,xml('sitemapindex',site+'/a.xml',site+'/b.xml'),False,3),
          ('wrong-root',200,'<html><head/><body>Redirect</body></html>',None,1),
          ('child-noloc',200,'<sitemapindex><sitemap><lastmod>2026-02-02</lastmod></sitemap></sitemapindex>',None,1),
          ('invalid-url',200,'<urlset><url><lastmod>2026-02-02</lastmod></url></urlset>',None,1),
        ]:
            outsides.clear();seen.clear()
            entries['/one.xml']=(status,content)
            stem='sitemap-'+label
            result=run(audit,home,'--max-pages','1','--output',stem+'.json','--markdown',stem+'.md')
            if result.returncode:print(result.stderr); continue
            obj=load(stem+'.json');md=P(stem+'.md').read_text();obs=obj['pages'][0]['sitemap_listed']
            target='yes' if want is True else 'no' if want is False else 'unknown'
            row=[line for line in md.splitlines() if line.startswith('| '+home+' |')][0]
            actual=dict(listed=obs,label=row.split('|')[3].strip(),read=len(obj['sitemaps']),external=list(outsides))
            expected=dict(listed=want,label=target,read=count,external=[])
            summary.append(dict(id=label,**{'pass':actual==expected},expected=expected,observed=actual,requests=list(seen),http=[s.get('status') for s in obj['sitemaps']],truncated=[s.get('truncated') for s in obj['sitemaps']],input=content[:400]))
            print(label,actual==expected,actual,seen)
    save('sitemap-cases.json',summary)
if __name__=='__main__':maps()

