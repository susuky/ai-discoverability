# AI Discoverability audit

Observed: 2026-12-04T18:21:02.105071+00:00

URL: http://127.0.0.1:42319/before/

Coverage: 3 pages fetched; 0 discovered document URLs unvisited.

Method: initial server HTML. Search ranking, provider indexing, and AI citations are unobserved.

## Findings

- **fix · missing_title** — http://127.0.0.1:42319/before/: Add a specific page title that identifies this page and its purpose.
- **review · missing_description** — http://127.0.0.1:42319/before/: Write an accurate summary if a useful search snippet can be supplied.
- **fix · canonical_missing_or_ambiguous** — http://127.0.0.1:42319/before/: Choose one absolute preferred URL; resolve duplicate variants.
- **error · googlebot_noindex** — http://127.0.0.1:42319/before/: Remove the applicable noindex only if this is intended to be a public search landing page.
- **review · little_server_html_text** — http://127.0.0.1:42319/before/: Compare rendered content with this initial HTML; assess prerendering for the actual content.
- **fix · invalid_json_ld** — http://127.0.0.1:42319/before/: Repair JSON syntax and validate visible-content agreement with the relevant provider tool.
- **review · missing_description** — http://127.0.0.1:42319/before/guide.html: Write an accurate summary if a useful search snippet can be supplied.
- **fix · canonical_missing_or_ambiguous** — http://127.0.0.1:42319/before/guide.html: Choose one absolute preferred URL; resolve duplicate variants.
- **review · little_server_html_text** — http://127.0.0.1:42319/before/guide.html: Compare rendered content with this initial HTML; assess prerendering for the actual content.
- **error · broken_internal_url** — http://127.0.0.1:42319/before/missing.html: HTTP 404 from a discovered in-scope URL.

## Page observations

| URL | HTTP | Title | Canonical | Server text characters |
| --- | --- | --- | --- | --- |
| http://127.0.0.1:42319/before/ | 200 |  |  | 45 |
| http://127.0.0.1:42319/before/guide.html | 200 | Lumen |  | 35 |
| http://127.0.0.1:42319/before/missing.html | 404 |  |  |  |
