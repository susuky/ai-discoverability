# Generalization Study: 3 Unfamiliar-Site Fixtures (2026-12-18)

Reproducible local fixture scenarios for evaluating `ai-discoverability` generalization on unfamiliar websites/products per `WORKING_PLAN.md` §6 (baseline vs. remediated, paired with blind Stateless Reviewer evaluation).

## Scenarios & Live `audit.py` Baseline Findings

Each scenario directory contains its plain-language novice user prompt (`request.txt`), baseline site files (`index.html`, `robots.txt`, `sitemap.xml`, plus unlinked evidence assets in Scenario 3), and a live `audit-baseline.json` captured by running `skills/ai-discoverability/scripts/audit.py` against a local HTTP server.

| Scenario | Domain Type | Planted Defects | Live `audit.py` Baseline Codes |
| --- | --- | --- | --- |
| `scenario-1-ferrule-cli/` | Brand-new open-source CLI/library (`Ferrule`) | `PerplexityBot` & `GPTBot` disallowed; missing canonical & description; JS-only README shell (2 words static); stale staging sitemap | `missing_description`, `canonical_missing_or_ambiguous`, `crawler_disallowed`, `little_server_html_text` |
| `scenario-2-kiln-and-crumb/` | Under-exposed local/indie micro-bakery (`Kiln & Crumb`) | Vague `<title>Home \| Home</title>` & `<h1>Welcome!</h1>`; menu/hours/prices locked in `<script>` without `<noscript>`; missing `Bakery`/`LocalBusiness` JSON-LD; `Disallow: /menu`; empty `sitemap.xml` | `missing_description`, `canonical_points_elsewhere`, `little_server_html_text` |
| `scenario-3-cronloom/` | Interactive browser utility (`CronLoom`) | Off-domain canonical (`old-playground.example.org`); 10-char thin description; `ClaudeBot` disallowed; missing `WebApplication` JSON-LD; unlinked `sample-schedules.json` & `benchmark-notes.md` | `canonical_points_elsewhere`, `little_server_html_text` |

## Blind Evaluation Protocol

See [`rubric.md`](rubric.md) for the 6-dimension Stateless Reviewer scoring rubric (0–3 per dimension, 18 max, pass threshold >= 14 with zero 0s and zero hallucinated facts).
