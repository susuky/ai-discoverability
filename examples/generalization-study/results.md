# Generalization Study Results (Wave 7)

Live `audit.py` comparison across all three unfamiliar-site scenarios before and after applying the `ai-discoverability` skill. Run `python3 examples/generalization-study/verify_study.py` to reproduce every `audit-after.json` artifact locally.

| Scenario | Site Type | Baseline Findings | After Fix Findings | Key Fixes Applied |
|---|---|---:|---:|---|
| `scenario-1-ferrule-cli` | Open-source CLI landing page | 4 (`missing_description`, `canonical_missing_or_ambiguous`, `crawler_disallowed`, `little_server_html_text`) | 0 | Server-rendered install/usage docs + `SoftwareApplication` JSON-LD, self-referencing canonical, clean production sitemap, unblocked AI search crawlers in `robots.txt` |
| `scenario-2-kiln-and-crumb` | Local sourdough micro-bakery | 3 (`missing_description`, `canonical_points_elsewhere`, `little_server_html_text`) | 0 | Server-rendered pickup window, cutoff, Southeast Portland location & menu + `Bakery` JSON-LD, removed `/menu` disallow, populated `sitemap.xml` |
| `scenario-3-cronloom` | Local browser developer utility | 2 (`canonical_points_elsewhere`, `little_server_html_text`) | 0 | Replaced stale `old-playground.example.org` canonical, server-rendered explanation + worked example + `WebApplication` JSON-LD, linked & sitemap-listed `sample-schedules.json` and `benchmark-notes.md`, unblocked `ClaudeBot` |
| **Total** | **3 unfamiliar domains** | **9** | **0** | **100% deterministic finding resolution while preserving site authenticity** |

## Verification Commands

- `python3 examples/generalization-study/verify_study.py`
- `python3 -m unittest discover -s tests -q`
- `python3 tests/run_fixture_benchmark.py`
- `python3 examples/independent-review/recheck/replay.py`
