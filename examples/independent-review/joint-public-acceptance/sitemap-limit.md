# AI Discoverability audit

Observed: 2026-12-13T03:49:46.490939+00:00

URL: http://127.0.0.1:33033/index.html

Coverage: 1 pages fetched; 1 discovered document URLs unvisited.

Method: initial server HTML. Search ranking, provider indexing, and AI citations are unobserved.

## Findings

- **review · missing_description** — http://127.0.0.1:33033/index.html: Write an accurate summary if a useful search snippet can be supplied.
- **review · little_server_html_text** — http://127.0.0.1:33033/index.html: Compare rendered content with this initial HTML; assess prerendering for the actual content.

## Sitemaps

| URL | HTTP | Result |
| --- | --- | --- |
| http://127.0.0.1:33033/one.xml | 200 | sitemapindex |
| http://127.0.0.1:33033/a.xml | 200 | urlset |
| http://127.0.0.1:33033/b.xml | 200 | urlset |

See `coverage.pending_sitemaps` for unchecked sitemap URLs (1).

## Page observations

| URL | HTTP | In sitemap | Title | Canonical | Server text characters |
| --- | --- | --- | --- | --- | --- |
| http://127.0.0.1:33033/index.html | 200 | unknown | Shore: bookmarks | http://127.0.0.1:33033/index.html | 46 |
