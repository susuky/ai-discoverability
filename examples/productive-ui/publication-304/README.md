# Live indexing intent: Productive UI

The expanded public crawl exposed an auditor classification problem. Productive UI deliberately keeps historical experiments outside search, while its maintained product pages remain indexable. The original auditor labelled every noindex response as an error.

## Observed public site

Both 200-page runs fetched the same URLs. Status, title, description, canonical, index directives, server text count and text excerpt are equal for every page. All 200 responses returned HTTP 200. The crawl covers all 24 sitemap entries and discovers 334 document URLs; 134 remain outside this bounded run.

The [first 20-page sample](live-audit.md) reported no findings. The [expanded original audit](full-live-audit.md) exposed 67 noindexed historical HTML pages, missing metadata in those artifacts and deliberately consolidated query variants. All 24 sitemap entries have a matching canonical and remain indexable. Borrowed's small initial HTML remains a rendered-content review.

The published [build policy](https://github.com/susuky/productive-ui/blob/0fdb5623d05bd211c7ca5063230f8522e940cdaa/scripts/build-pages.py) applies noindex,follow to HTML outside the maintained sitemap. The historical pages retain that policy.

## Auditor change

- Each page now reports whether the fetched sitemap lists its requested or final URL.
- A sitemap-listed page serving noindex remains an error, with the two concrete choices: make the intended entry indexable or remove an intentional archive from the sitemap.
- A noindex response outside the fetched sitemap prompts a policy review. Current navigation and newly promoted entries determine intent.
- Missing canonical metadata on a document excluded from both Google and Bing, outside the sitemap, becomes a review. Indexable pages and provider-specific exclusions retain their actionable canonical checks.

| Report classification | Original auditor | Revised auditor |
|---|---:|---:|
| Error | 134 | 0 |
| Fix | 45 | 0 |
| Review | 67 | 246 |
| Observed page values changed | — | 0 |

These are changes to the auditor's interpretation. The same public responses and all 246 findings remain available. No indexing directive was removed in this comparison. Google ranking, provider indexing and AI answer citations were not observed during this run.

## Reproduction and regression

[Four HTTP cases](../../../tests/test_indexing_intent.py) cover a historical archive, a sitemap-listed noindex entry, a newly published page absent from the sitemap, and a Google-specific exclusion with Bing still eligible. The original code fails three cases; the revised complete suite passes all 24 tests.

```sh
python3 -m unittest discover -s tests -v
python3 skills/ai-discoverability/scripts/audit.py \
  https://susuky.github.io/productive-ui/ \
  --scope /productive-ui/ --max-pages 200 --timeout 12 \
  --sitemap https://susuky.github.io/productive-ui/sitemap.xml \
  --output report.json --markdown report.md
```

The first expanded command requested 250 pages and was rejected by the existing 200-page CLI bound before making requests. Its command and error are retained. The two qualified expanded runs use 200 pages.

## Evidence

- [Original 20-page JSON](live-audit.json)
- [Original expanded JSON](full-live-audit.json) and [report](full-live-audit.md)
- [Revised expanded JSON](classified-live-audit.json) and [report](classified-live-audit.md)
- [Direct observation comparison and process results](comparison.json)
- [Original failed regression](indexing-intent-before.log)
- [Complete passing suite](tests-after.log)
- [Original expanded command](full-command.json)
- [First rejected command](full-first-invalid-limit-command.json) and [error](full-first-invalid-limit.log)
- [Source revisions](source-release.json)
- [Primary sources and applied guidance](primary-sources.json)

Google's [sitemap guidance](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) asks for the intended search URLs. Its [noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing) explains deliberate exclusion. Its [canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) supports consistent preferred URLs for duplicate variants.
