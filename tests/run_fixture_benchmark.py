#!/usr/bin/env python3
"""Run the real local HTTP before/after fixture and save the measured reports."""
from collections import Counter
import json
from pathlib import Path
from test_audit import audit, FixtureServer

root = Path(__file__).parents[1]
out = root / "examples/fixture-benchmark"
out.mkdir(parents=True, exist_ok=True)
with FixtureServer() as site:
    reports = {label: audit.audit(site.origin + f"/{route}/") for label, route in (("before", "before"), ("after", "after"))}
for label, report in reports.items():
    (out / f"{label}.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    (out / f"{label}.md").write_text(audit.markdown(report))
before, after = reports["before"], reports["after"]
result = {
    "kind": "controlled_local_http_fixture",
    "observed_at_utc": after["observed_at_utc"],
    "before": dict(Counter(f["level"] for f in before["findings"])),
    "after": dict(Counter(f["level"] for f in after["findings"])),
    "fixed_codes": sorted({f["code"] for f in before["findings"]} - {f["code"] for f in after["findings"]}),
    "google_organic_rank": "unobserved",
    "ai_answer_citations": "unobserved",
    "reproduce": "python3 tests/run_fixture_benchmark.py"
}
(out / "comparison.json").write_text(json.dumps(result, indent=2) + "\n")
print(json.dumps(result, indent=2))
