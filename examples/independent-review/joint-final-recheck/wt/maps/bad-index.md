# AI Discoverability audit

Observed: 2026-12-13T03:40:10.007872+00:00

URL: http://127.0.0.1:46451/app/

Coverage: 1 pages fetched; 0 discovered document URLs unvisited.

Method: initial server HTML. Search ranking, provider indexing, and AI citations are unobserved.

## Findings

- **review · missing_description** — http://127.0.0.1:46451/app/: Write an accurate summary if a useful search snippet can be supplied.
- **fix · canonical_missing_or_ambiguous** — http://127.0.0.1:46451/app/: Choose one absolute preferred URL; resolve duplicate variants.
- **review · little_server_html_text** — http://127.0.0.1:46451/app/: Compare rendered content with this initial HTML; assess prerendering for the actual content.

## Sitemaps

| URL | HTTP | Result |
| --- | --- | --- |
| http://127.0.0.1:46451/sitemap.xml | 200 | Expected a sitemap record with one loc. |

## Page observations

| URL | HTTP | In sitemap | Title | Canonical | Server text characters |
| --- | --- | --- | --- | --- | --- |
| http://127.0.0.1:46451/app/ | 200 | unknown | Paint |  | 4 |
