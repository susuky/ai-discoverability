import json, os, sys, subprocess, time
from pathlib import Path
from datetime import datetime, timezone

root = Path.cwd()
case = root / "examples/productive-ui/product-studies-436"
work = root / ".artifacts/product-studies-436"
case.mkdir(parents=True, exist_ok=True)
work.mkdir(parents=True, exist_ok=True)

def save(name, value):
    target = case / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def event(kind, **values):
    with (case / "actions.ndjson").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "kind": kind, **values}, ensure_ascii=False) + "\n")

def run(name, argv, cwd=None):
    target = case / "execution" / (name + ".log")
    target.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    with target.open("w", encoding="utf-8") as stream:
        command = subprocess.run(argv, cwd=cwd or root, stdout=stream, stderr=subprocess.STDOUT)
    receipt = {"name": name, "argv": argv, "exitCode": command.returncode, "milliseconds": round((time.monotonic() - start) * 1000), "log": str(target.relative_to(root))}
    event("command-exit", **receipt)
    return receipt

print(json.dumps({"ready": True, "pid": os.getpid(), "root": str(root), "python": sys.version.split()[0]}), flush=True)
for incoming in sys.stdin:
    if not incoming.strip():
        continue
    request = json.loads(incoming)
    try:
        event("action-start", id=request["id"], code=request["code"])
        result = None
        exec(compile(request["code"], request["id"], "exec"), globals())
        event("action-end", id=request["id"], success=True)
        print(json.dumps({"id": request["id"], "ok": True, "result": result}, ensure_ascii=False), flush=True)
    except Exception as error:
        event("action-end", id=request["id"], success=False, error=repr(error))
        print(json.dumps({"id": request["id"], "ok": False, "error": repr(error)}, ensure_ascii=False), flush=True)
    if request.get("close"):
        break
