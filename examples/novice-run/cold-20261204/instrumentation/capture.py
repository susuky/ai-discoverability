#!/usr/bin/env python3
"""Reproduce one local phase, including actual HTTP and browser observations."""
from pathlib import Path
import argparse,datetime,json,subprocess,sys,time,urllib.request
parser=argparse.ArgumentParser()
parser.add_argument('phase',choices=['before','after'])
args=parser.parse_args()
root=Path('.work/novice-one')
evidence=root/'evidence'
log=(evidence/(args.phase+'-server.log')).open('w')
start=datetime.datetime.now(datetime.timezone.utc)
server=subprocess.Popen([sys.executable,'-u',str(root/'serve.py')],stdout=log,stderr=log)
steps=[]
try:
    for i in range(50):
        try:
            urllib.request.urlopen('http://127.0.0.1:8876/fieldnotes/',timeout=1).close()
            break
        except OSError:
            time.sleep(0.1)
    else:
        raise RuntimeError('Local server did not start')
    commands=[
      [sys.executable,str(root/'input-skill/scripts/audit.py'),'http://127.0.0.1:8876/fieldnotes/','--max-pages','20','--output',str(evidence/(args.phase+'.json')),'--markdown',str(evidence/(args.phase+'.md'))],
      ['node',str(root/'observe.mjs'),args.phase]
    ]
    for command in commands:
        result=subprocess.run(command,capture_output=True,text=True,timeout=40)
        steps.append({'command':command,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr})
        print(result.stdout,flush=True)
        if result.returncode:
            raise RuntimeError(f'Command failed: {command[0]} ({result.returncode})')
finally:
    server.terminate()
    try:server.wait(timeout=5)
    except subprocess.TimeoutExpired:server.kill();server.wait()
    log.close()
    end=datetime.datetime.now(datetime.timezone.utc)
    (evidence/(args.phase+'-execution.json')).write_text(json.dumps({'started_at_utc':start.isoformat(),'ended_at_utc':end.isoformat(),'elapsed_seconds':(end-start).total_seconds(),'commands':steps},indent=2)+'\n')
