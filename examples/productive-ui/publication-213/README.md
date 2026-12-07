# Productive UI — publication 213

**Frame Studio and Morrow Press now have working, indexable stable entries, with the gallery and sitemap pointing to the same intended URLs.**

[Published source 19b43c58](https://github.com/susuky/productive-ui/commit/19b43c5831fc40f641de760b7a85590944c31e90) contains the site change. The paired observations use the unchanged AI Discoverability auditor from [9c40969c](https://github.com/susuky/ai-discoverability/blob/9c40969c77272a8e3b5a813d519e9f2ac3466202/skills/ai-discoverability/scripts/audit.py).

- Before: 2026-12-07T18:39:10.845656+00:00.
- After: 2026-12-07T20:09:25.405701+00:00.
- Method: three separate public HTTP audits, one seed page each, with the same URL, scope, sitemap, page budget, timeout and auditor.

## The actual product gap

Frame was already a working product at its stable URL. Its public response returned HTTP 200 but included noindex,follow and supplied no canonical or description.

Morrow's gallery link opened the working fourth experiment. The chosen stable product route returned HTTP 404 because it had not been published. This change promotes that existing product to a stable entry and updates the gallery. The original gallery link was usable.

The site generates its maintained indexing policy from docs/sitemap.xml. Both intended product entries were absent from that inventory. The [source report](https://github.com/susuky/productive-ui/blob/19b43c5831fc40f641de760b7a85590944c31e90/docs/reviews/v08/release-checks/integration-213/SEO-PUBLICATION.md) records the build behavior, changes and operational evidence.

## Same URLs, observed before and after

| Observation | Before | Published |
| --- | --- | --- |
| Frame stable response | HTTP 200 | HTTP 200 |
| Frame Google / Bing noindex | true / true | false / false |
| Frame canonical | Absent | One matching absolute URL |
| Frame description | Absent | One product-specific description |
| Morrow selected stable response | HTTP 404 | HTTP 200 |
| Morrow stable canonical | No successful HTML response | One matching absolute URL |
| Work gallery response and indexability | HTTP 200; no noindex | HTTP 200; no noindex |
| Gallery's Morrow destination | refinement-4/ | Stable morrow-press/ |
| Maintained sitemap URLs | 21; both entries absent | 23; both entries present |

Both product entries also supply syntactically valid SoftwareApplication JSON-LD. The work gallery retains its matching canonical and description. Its Morrow link changes in this release, so the gallery comparison concerns continued indexability.

| Exact seed URL | Before report | After report |
| --- | --- | --- |
| [Frame Studio](https://susuky.github.io/productive-ui/studies/frame-studio/) | [JSON](before/frame.json) · [Markdown](before/frame.md) | [JSON](after/frame.json) · [Markdown](after/frame.md) |
| [Morrow Press](https://susuky.github.io/productive-ui/studies/morrow-press/) | [JSON](before/morrow.json) · [Markdown](before/morrow.md) | [JSON](after/morrow.json) · [Markdown](after/morrow.md) |
| [Work gallery](https://susuky.github.io/productive-ui/work/) | [JSON](before/work.json) · [Markdown](before/work.md) | [JSON](after/work.json) · [Markdown](after/work.md) |

The three after reports contain no findings in their inspected fields. Each report fetches one HTML page and records origin-root robots, sitemap discovery and all unvisited URLs. Morrow's original entry_unavailable and broken_internal_url codes describe the same 404 response.

## Reproduce the public measurement

From the AI Discoverability repository:

~~~bash
python3 skills/ai-discoverability/scripts/audit.py \
  https://susuky.github.io/productive-ui/studies/frame-studio/ \
  --scope /productive-ui/ --max-pages 1 \
  --sitemap https://susuky.github.io/productive-ui/sitemap.xml \
  --output current/frame.json --markdown current/frame.md
~~~

Repeat for the Morrow and work URLs in the table, using separate output filenames and the same arguments. The default timeout is 10 seconds and the recorded agent is AI-Discoverability-Audit/0.1. Current responses can advance after this release; the captured files preserve these observations.

## Preserve the working product

The [publication source record](https://github.com/susuky/productive-ui/blob/19b43c5831fc40f641de760b7a85590944c31e90/docs/reviews/v08/release-checks/integration-213/SEO-PUBLICATION.md) also links the stable Morrow route's full native import/reload and cold-offline export evidence at 1440, 390 and 320 pixels. The whole browser and owned server closed before the cold run. Original artwork decoded, with no page error or horizontal overflow. The first replay's cleanup failure and the corrected run remain separately recorded.

## Reusable Skill improvement

Choose maintained public entries from the actual product and navigation, then compare them with the sitemap and generated publication policy. This order exposes a current app omitted from the existing inventory.

For a versioned experiment becoming a maintained product, publish the intended version at its stable route with its required assets. Align the visible link, structured-data URL, canonical and sitemap. Inspect the generated response when source HTML and live index directives disagree. Repeat the same seed audits after the exact release reaches the public host.

These steps are now in the [Skill](../../../skills/ai-discoverability/SKILL.md), [implementation reference](../../../skills/ai-discoverability/references/implementation.md) and [measurement reference](../../../skills/ai-discoverability/references/measurement.md). Google documents the effect of [noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing), the alignment of [canonical signals](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), and intended public URLs in a [sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap).

## Search and AI outcomes

No Google result-page query or account sign-in was performed for this case. The [last completed ordinary-result observation](../google-browser-observation.json) contains eight organic entries with the owned targets absent. Later challenge records retain their original dates. The unquoted productive-ui position-one target remains unmet.

Provider indexing and AI answer citations remain unobserved in this paired HTTP case. The [publication164 record](../publication-164/README.md) retains the earlier catalogue-freshness and delivered-file checks.
