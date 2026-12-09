from pathlib import Path
import json,subprocess,urllib.request,datetime,shutil
R=Path('/home/nvidia/ping/ai-discoverability')
PUI=Path('/home/nvidia/ping/productive-ui')
C=R/'examples/productive-ui/evidence-navigation-391'
baseline='eb0737f76f2def1b7880f9d3f2451b70f14d3856'
assert not (C/'source-before').exists()
records=[]
for relative in ['README.md','README.zh-TW.md','docs/llms.txt','docs/evidence/index.html']:
    old=subprocess.check_output(['git','show',baseline+':'+relative],cwd=PUI)
    new=(PUI/relative).read_bytes()
    for folder,body in [('source-before',old),('source-after',new)]:
        target=C/folder/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(body)
    records.append({'path':relative,'beforeBytes':len(old),'afterBytes':len(new),'beforeLines':len(old.splitlines()),'afterLines':len(new.splitlines())})
(C/'source-comparison.json').write_text(json.dumps({'baselineRevision':baseline,'files':records},indent=2)+'\n')
before=C/'before';before.mkdir()
http=[]
for name,url in [('evidence.html','https://susuky.github.io/productive-ui/evidence/'),('llms.txt','https://susuky.github.io/productive-ui/llms.txt')]:
    req=urllib.request.Request(url,headers={'User-Agent':'AI-Discoverability-Publication-391'})
    with urllib.request.urlopen(req,timeout=30) as response:
        body=response.read()
        item={'url':url,'finalUrl':response.url,'status':response.status,'bytes':len(body),'observedAt':datetime.datetime.now(datetime.timezone.utc).isoformat(),'headers':{k:v for k,v in response.headers.items() if k.lower() in ['content-type','cache-control','last-modified','x-robots-tag']}}
    (before/name).write_bytes(body);http.append(item)
(before/'http.json').write_text(json.dumps(http,indent=2)+'\n')
(C/'README.md').write_text("""# Put current evidence first

This case updates the current public answer for Productive UI while retaining every historical review and failed observation. It uses the existing canonical evidence page and agent directory.

## Observed problem

The earlier delivery described older candidates in current examples. New independent judgments and new completed work had accumulated behind a long release chronology. A reader needed to identify which source a score actually tested before deciding what to install or inspect.

## Changes

- Present current source-specific results together: Kanso379 / review382, Cue380 / review388, and the separately named original Atlas369 / review381 and Silver Room351 / review375.
- Describe completed Atlas384 and Silver Room383 work using its actual review status.
- Keep the original scores, criteria, native work, failures and historical register accessible.
- Place current work and direct replay/download links first; group older publication chronology under historical sections.
- Keep the optional agent directory concise through links to the full register.
- Supply exact source overlays, complete native materials and a shared original exercise-image catalog. Original raw captures are available in a single evidence download; compact cited material stays in the repository.
- Preserve a newly identified measurement-method difference: reviewer388's fixed-text probe also doubled the root font. The original85.4 score remains sealed, and the actual fixed-root16 case belongs to the subsequent394 run.

## Measurement

source-before contains the exact source at the baseline revision; source-after contains the prepared changed files. source-comparison.json records actual byte/line counts. before/ preserves complete public responses from the maintained evidence and agent-directory URLs. Release verification and the same-URL after responses are added after publication.

The existing search observation remains the last completed fixed Google query: the owned targets were absent from eight inspected organic results. This publication case does not assign a new Google position or an AI-citation result.

## Why this change

Google's current [generative AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) emphasizes original useful content, accurate current facts, clear organization for readers and the existing crawling/indexing foundation. The same guide describes llms.txt as an optional file for other consumers that Google Search ignores.

The working hypothesis here is concrete: a reader can find the current result, see its exact tested source and obtain the material needed to inspect it. The optional directory follows the same source/version decisions as the human page.

## Reproduce

Read source-comparison.json, compare the complete before/after HTTP bodies, follow the current review and material links, and inspect the exact shipping Skill files and CI receipts. Every public assertion should name the source actually operated.
""")
print(json.dumps({'case':str(C),'sourceComparison':records,'beforeHttp':http},indent=2))
