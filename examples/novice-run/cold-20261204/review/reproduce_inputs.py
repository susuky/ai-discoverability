#!/usr/bin/env python3
"""Probe three actual parser failure cases through the existing local HTTP server."""
from pathlib import Path
import argparse,datetime,importlib.util,json,sys,traceback
ROOT=Path(__file__).resolve().parents[4]
sys.path.insert(0,str(ROOT/'tests'))
from fixture_server import FixtureServer
parser=argparse.ArgumentParser()
parser.add_argument('--output',type=Path,required=True)
args=parser.parse_args()
spec=importlib.util.spec_from_file_location('reviewed_audit',ROOT/'skills/ai-discoverability/scripts/audit.py')
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
cases=[
 ('malformed_link', '<title>Readable page</title><a href="http://[">Broken link</a><a href="guide.html">Guide</a>'),
 ('valueless_attributes', '<html><head><title>Readable page</title><meta name="robots" content><link rel="canonical" href></head><body><p aria-hidden>Visible answer</p><a href="guide.html">Guide</a></body></html>'),
 ('malformed_sitemap', '<title>Readable page</title><p>An available page with a malformed discovery input.</p>')
]
results=[]
for name,html in cases:
 with FixtureServer() as site:
  site.extra['/probe/']=(200,{'Content-Type':'text/html'},html)
  site.extra['/probe/guide.html']=(200,{'Content-Type':'text/html'},'<title>Guide</title><p>A working guide</p>')
  if name=='malformed_sitemap':
   site.extra['/probe/sitemap.xml']=(200,{'Content-Type':'application/xml'},'<urlset><url><loc>http://[</loc></url><url><loc>'+site.origin+'/probe/guide.html</loc></url></urlset>')
  try:
   result=audit.audit(site.origin+'/probe/')
   observation={'status':'report_produced','report':result}
  except Exception as exc:
   observation={'status':'exception','exception_type':type(exc).__name__,'message':str(exc),'traceback':traceback.format_exc()}
  results.append({'case':name,'input_html':html,'http_requests':site.requests,**observation})
record={'observed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'command':sys.argv,'results':results}
args.output.parent.mkdir(parents=True,exist_ok=True)
args.output.write_text(json.dumps(record,indent=2)+'\n')
for result in results:print(result['case'],result['status'],result.get('exception_type',''),result.get('message',''))
