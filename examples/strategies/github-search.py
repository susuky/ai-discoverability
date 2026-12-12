#!/usr/bin/env python3
"""Capture fixed queries on GitHub's repository search API using the configured gh CLI."""
import argparse
import datetime
import json
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlencode

root = Path(__file__).resolve().parents[2]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output", type=Path, required=True, help="New observation directory.")
parser.add_argument("--source-directory", type=Path, default=root / "examples/strategies/before")
parser.add_argument("--label", default="observation")
args = parser.parse_args()
out = args.output.resolve()
out.mkdir(parents=True, exist_ok=False)
source = args.source_directory.resolve()
cli = root / "skills/ai-discoverability/scripts/evaluate.py"
products = ["productive-ui", "scope", "recall", "loomlet"]
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat()

def save(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")

def evaluate(*argv):
    proc = subprocess.run([sys.executable, "-B", str(cli), *map(str, argv)], cwd=root, capture_output=True, text=True)
    print(proc.stdout.strip(), flush=True)
    if proc.returncode:
        print(proc.stderr, file=sys.stderr)
        raise SystemExit(proc.returncode)

save(out / "method.json", {
    "recordedBeforeCollection": now(),
    "surface": "GitHub REST API, search/repositories",
    "queries": "Exact prompts copied from the four existing search runs",
    "ordering": "GitHub default best match; first page, per_page=20",
    "request": "Configured gh CLI account. No conversation or project files are sent.",
    "capture": "Raw API response plus all returned titles and URLs in API order.",
    "rankInterpretation": "GitHub API repository results, separate from browser GitHub and all other platforms.",
    "blocked": "Keep the raw failure and exclude unavailable observations from ranking denominators."
})
for product in products:
    run = out / (product + "-search.json")
    evaluate("prepare", "--suite", source / (product + "-search.json"),
             "--run-id", "github-api-" + args.label + "-" + product,
             "--provider", "GitHub", "--model", "not applicable",
             "--surface", "GitHub REST repository search API",
             "--search-mode", "Literal query, best match, first page of 20",
             "--country", "not exposed", "--device", "gh CLI on Linux",
             "--kind", "search", "--output", run)
    data = json.loads(run.read_text())
    captures = []
    for trial in data["trials"]:
        prompt = next(case["prompt"] for case in data["suite"]["cases"] if case["id"] == trial["case_id"])
        stamp = now()
        command = ["gh", "api", "--method", "GET", "search/repositories",
                   "-f", "q=" + prompt, "-f", "per_page=20"]
        response = subprocess.run(command, cwd=root, capture_output=True, text=True, timeout=45)
        provider_file = out / (product + "-" + trial["trial_id"] + ".provider.json")
        row = dict(trial_id=trial["trial_id"], prompt=prompt, observed_at=stamp,
                   response_url="https://api.github.com/search/repositories?" + urlencode({"q": prompt, "per_page": 20}))
        if response.returncode:
            save(provider_file, dict(exit_code=response.returncode, stdout=response.stdout, stderr=response.stderr))
            row.update(status="blocked", notes="GitHub API unavailable; see " + provider_file.name,
                       raw_response=response.stdout + response.stderr, capture_complete=False)
            print(product, trial["trial_id"], "blocked", flush=True)
        else:
            raw = json.loads(response.stdout)
            save(provider_file, raw)
            items = raw.get("items", [])
            row.update(status="observed", notes="All first-page repository titles and URLs in API order; raw response in " + provider_file.name,
                       raw_response=response.stdout, capture_complete=not raw.get("incomplete_results", False),
                       results_exhausted=not raw.get("incomplete_results", False) and raw.get("total_count", 0) <= len(items),
                       results=[dict(rank=i+1, title=item["full_name"], url=item["html_url"]) for i,item in enumerate(items)])
            print(product, trial["trial_id"], len(items), "rows; total", raw.get("total_count"), flush=True)
        captures.append(row)
        save(out / (product + "-captures.json"), captures)
    evaluate("import", "--run", run, "--capture", out / (product + "-captures.json"))
runs = [out / (p + "-search.json") for p in products]
evaluate("report", *runs, "--output", out / "report.json", "--markdown", out / "report.md")
evaluate("sources", *runs, "--output", out / "sources.json", "--markdown", out / "sources.md")
print("Saved GitHub observations:", out)
