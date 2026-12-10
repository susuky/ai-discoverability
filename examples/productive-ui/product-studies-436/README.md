# Readable product studies from original work — 436

Productive UI already had an interactive comparison viewer and substantial original product evidence. This change gives Training Atlas and Kanso maintained, readable stories at their own URLs. Each answers what changed, how it affects daily use, what complete work survived, and what an independent reviewer actually concluded.

The implementation is published at [Productive UI 6e43f20](https://github.com/susuky/productive-ui/commit/6e43f20aefb164fc88d1bfe668d8d5d65397388d).

## Same public URLs before and after

| Entry | Before | Published |
| --- | --- | --- |
| [Training Atlas study](https://susuky.github.io/productive-ui/cases/training-atlas/) | The new route returned 404 | HTTP 200; initial HTML contains actual images, measured changes, complete-work evidence and the exact 430 judgment |
| [Kanso study](https://susuky.github.io/productive-ui/cases/kanso/) | The new route returned 404 | HTTP 200; initial HTML contains matched measurements, original source links and the exact 431 judgment |
| Homepage | Existing product cards opened the comparison viewer | Existing cards open the relevant readable studies |
| Comparison viewer | Earlier 414/419 views were current | 428/427 comparisons are current; all historical views remain, 550 views across seven products |
| Agent directory | Earlier current-package/product references | Exact 429 package, 428/427 work and 430/431 independent outcomes |
| Sitemap | 26 entries | 28 entries, including both new studies |

The six public responses were captured with the same fetch method before and after publication; all twelve responses are complete. The two earlier 404s identify newly created routes. Existing navigation continued to work. [Before HTTP](before/http.json) · [After HTTP](after/http.json) · [Same-scope facts](comparison.json).

## What was implemented

A small renderer uses the comparison viewer's existing current-publication data to generate each story. The text, actual image, measured changes and source links are in initial HTML. Each page has its own title, description, canonical, social metadata and WebPage structured data. All five structured citations on each new study are visible source links.

Desktop and phone use the corresponding actual screen and comparison destination. The existing homepage cards, sitemap and optional agent directory connect the new entries. The deploy builder uses the sitemap's index policy, which includes the new pages.

Every score remains attached to its reviewed source: Atlas 428 / review 430 is 8.87/10; Kanso 427 / review 431 is 89.7/100. The separate Skill 429 source assessment is 8.8/10 and adopts it as the sole standing design Skill for the ordinary daily-product remit. Original product findings remain visible.

## Executed checks and retained corrections

The original Productive UI release records preserve the complete 550-view browser run, independent Atlas source reconstruction, JavaScript-disabled study checks at 1440/390/320px, and the actual Pages build at its /productive-ui/ base path.

The first narrow header wrapped an arrow and the phone comparison initially selected a desktop view. The current header and action resolve both. The first built Evidence check found structured citation URLs that differed from the visible source links; the corrected page exposes all seventeen exact source URLs. [Original failures and corrected replays](https://github.com/susuky/productive-ui/blob/main/docs/reviews/v08/release-checks/completed-reviews-434/README.md).

The unchanged auditor then inspected each study and the evidence page separately, with a one-page budget:

| Public page | HTTP | Explicit sitemap membership | Findings |
| --- | ---: | --- | ---: |
| Training Atlas | 200 | Yes | 0 |
| Kanso | 200 | Yes | 0 |
| Evidence | 200 | Yes | 0 |

The first default-discovery runs fetched each page but did not discover the project's /productive-ui/sitemap.xml. Their coverage records remain. The second runs explicitly supplied that sitemap and recorded all three entries as listed. This is a site hosted under a project path; the origin-root map and the project's map have different addresses.

[Original default-discovery runs](after/audit-execution.json) · [Explicit-sitemap runs](after/sitemap-audit-execution.json) · [Final factual summary](after/final-summary.json).

Reproduce one live check with:

    python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/cases/training-atlas/ --max-pages 1 --sitemap https://susuky.github.io/productive-ui/sitemap.xml --output atlas.json --markdown atlas.md

These runs fetch initial HTTP/HTML and retain response headers, redirects, robots controls, sitemap observations and exact coverage. Browser operation is in the linked Productive UI release.

## Guidance added to the Skill

The implementation reference now describes when an original comparison deserves a readable product story, how to reuse current source data, connect visible evidence, keep viewport-specific actions correct and inspect the actual built/public release. It also records the project-subpath sitemap choice demonstrated here. The main Skill and CLI implementation remain unchanged.

Google's [AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) supports original useful material, accurate current information, clear organization and relevant images. Its [JavaScript SEO guidance](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) explains the initial HTML and rendering path; [structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies) require accurate content visible to readers.

## Publication and search observations

Productive UI's [Check](https://github.com/susuky/productive-ui/actions/runs/48446396521), [site](https://github.com/susuky/productive-ui/actions/runs/48446396568) and [install](https://github.com/susuky/productive-ui/actions/runs/48446396616) workflows all succeeded. An actual public Codex installation received all 60 files / 705,228 bytes equal to frozen 429.

Google organic position one remains an unmet target. The retained completed unquoted productive-ui page has eight organic entries with the owned targets absent; subsequent challenge records add no rank. This case makes no new Google query. AI answer citations remain unobserved. [Original search observations](https://github.com/susuky/productive-ui/blob/main/docs/discoverability/README.md).
