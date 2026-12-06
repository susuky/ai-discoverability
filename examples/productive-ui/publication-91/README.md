# Productive UI: current public content and measured discovery

The current Productive UI release is [176db0e9](https://github.com/susuky/productive-ui/commit/176db0e9bb295a9075fc607f7d59b38d0ce32a94). Its public gallery, current product demonstrations, case catalogue and original independent reviews are published. This case records the actual public responses, the bounded crawler's coverage, the provider's notification receipt and the Google page that was visible.

## Observed results

| Observation | Recorded result | Direct evidence |
| --- | --- | --- |
| Maintained canonical pages | All 21 return HTTP 200, correct canonical URLs, titles and descriptions, more than 100 characters of initial HTML text, valid JSON-LD, Google/Bing indexability and no local-preview links | [Public responses](release/public-pages.json) |
| Same bounded crawl | 12 pages fetched; 159 document URLs discovered; 147 remain unvisited; 0 findings in the fetched scope | [JSON](release/bounded-crawl.json) · [Readable report](release/bounded-crawl.md) |
| Published replay/report sources | All 8 exact GitHub source URLs return200 | [Source observations](release/published-evidence-links.json) |
| llms.txt | HTTP 200; names the skill and current working gallery | [Actual response](release/llms.txt.observation.json) |
| Changed-page notification | IndexNow HTTP 200, outcome received, 7 actual changed canonical URLs | [Provider receipt](release/indexnow-response.json) · [Submitted URLs](release/changed-urls.txt) |
| Regression suite | 19 tests pass | [Complete output](unit-tests.log) |
| Last successfully observed Google result page | 8 organic text results; first result Behance; neither owned website nor repository appears in those8 | [Ordered observation](google-ui-observation.json) |
| Post-release Google attempt |Unusual-traffic verification with an unchecked reCAPTCHA; 0 result entries observable; rank unobserved | [Direct observation](release/google-observation.json) |
| Google/Bing provider indexing state and AI-answer citations |Unobserved | Retained explicitly in the crawler and observation records |

The current six-product catalogue exposes 428 matched views. The working gallery links ten interfaces, including the current Stillwork 43, bookshop 6 and MANRI 9. The public response checks identify the new screenshot paths, current bookshop route and download, the actual case report and its review text, and current source links on the comparison page. The catalogue total is verified on the comparison page, where it is actually rendered.

## What became publicly discoverable

The release publishes the actual Atlas 96 and Kanso 98 improvements, subsequent ordinary-product implementations, and the independent 99/100/95 review records. The case page delivers its current change, check, image and report link in initial HTML. The current gallery uses real implementation captures and opens working demonstrations. Each ordinary-product canonical route retains its existing identity, metadata and structured data while its implementation changes.

Readers and agents can follow the current product to the exact native replay and original score. Those records include full original multilingual content, IDs, ordering, relationships, real TXT/EML exports, fresh-workspace transfer and whole-browser offline use. The shipping skill's catalogue and rendered clipping audit improvements are also published in the lightweight install branch.

[Live gallery](https://susuky.github.io/productive-ui/work/) · [Cases](https://susuky.github.io/productive-ui/cases/) · [Current comparison](https://susuky.github.io/productive-ui/compare/) · [Integration and original review scope](https://github.com/susuky/productive-ui/blob/176db0e9bb295a9075fc607f7d59b38d0ce32a94/docs/reviews/v08/release-checks/integration-91/README.md)

Productive UI's Check, Publish site and Publish install branch workflows all succeeded for the exact release. The real public responses were observed after site publication.

## Fixed Google query

The query is unquoted **productive-ui**, with requested parameters **hl=en**, **gl=tw** and **pws=0**:

https://www.google.com/search?q=productive-ui&hl=en&gl=tw&pws=0

At 2026-12-06T17:18:50.019Z, the live Google result page exposed eight ordered organic text entries. The target was absent. At 2026-12-06T18:55:05.278Z, the post-release attempt showed the verification page and no result list. No CAPTCHA was attempted. The original ordered results and the later inaccessible result state both remain available.

**Organic position 1 remains unmet.** The notification outcome is received; provider indexing and AI citation outcomes remain unobserved.

## Before and after records

The root-level [initial 21-page observation](public-pages.json) and [initial 12-page crawl](bounded-crawl.json) preserve the preceding public release. The completed release observations live in the release/ directory. Both bounded crawls report 0 findings for their fetched pages; their exact discovery and unvisited lists are retained.

The original public-evidence observation includes five replay source files. The current observation includes those same five and three newly published review/implementation reports. Original optional llms-full.txt observations also remain: that unadvertised file returned 404, while the advertised llms.txt returned 200.

The first current observer expected the number 428 on the case page. That page renders the current case and 92.75 review text; the total appears on the comparison page. The corrected observer checks both markers on their actual surfaces. [Original failed observation](release/public-pages-first-marker-attempt.json), [original log](release/public-observation-first-marker-attempt.log) and [correction note](release/marker-observation-note.json) remain intact. Product source was unchanged for this correction.

## Reproduce the public observations

From this repository:

```bash
python3 examples/productive-ui/publication-91/observe-release.py 176db0e9bb295a9075fc607f7d59b38d0ce32a94
python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/ --max-pages 12 --output public-audit.json --markdown public-audit.md
python3 -m unittest discover -s tests -v
```

The first command observes the current live site and checks this release's actual page markers. Future site changes may change those markers. The bounded command records the URLs it fetched and the URLs it did not visit.

For notification, use the seven genuinely changed URLs in release/changed-urls.txt and the already-hosted key location from the retained receipt. The original request and response are recorded; rerunning a notification sends another real request.

The Google observations came from the visible browser interface. The HTTP audit does not assign a search rank.
