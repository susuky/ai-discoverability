# Productive UI — measured public release114

**All 21 maintained canonical routes and all 8 selected exact-version evidence URLs pass the public checks for [release d724f3cc](https://github.com/susuky/productive-ui/commit/d724f3ccd43e3a7c57f68321a2dcc1beda29ef98).** The same 12-page crawl records 0 findings, 162 discovered document URLs and 150 unvisited URLs.

Public responses were observed at **2026-12-06T21:30:56.002310+00:00**. The crawl was observed at **2026-12-06T21:30:52.300571+00:00**. This case uses the packaged AI Discoverability parser and preserves the [previous observation](../publication-91/README.md).

## Matched observations

| Measure | Previous recorded release | This recorded release |
| --- | ---: | ---: |
| Maintained canonical routes checked |21|21|
| Matching canonical, title/description, initial server text and valid JSON-LD |21/21|21/21|
| Google/Bing indexing directives allow indexing |21/21|21/21|
| Current six-product matched views |428|436|
| Bounded crawl budget and fetched pages |12|12|
| Discovered document URLs |159|162|
| Unvisited document URLs |147|150|
| Findings in fetched scope |0|0|
| Selected exact-version public replay/report sources |8/8|8/8|

The two 8-source lists identify different release-specific reports. Their exact URLs remain in each observation. The crawl retains all fetched and unvisited URLs, so readers can inspect the actual coverage rather than infer a full-site crawl.

[All 21public responses](public-pages.json) · [Bounded JSON](bounded-crawl.json) · [Readable crawl](bounded-crawl.md) · [Exact source URLs](published-evidence-links.json) · [llms.txt response](llms.txt.observation.json) · [Release-marker scope](observation-scope.json)

## Published material readers and agents can follow

The gallery opens ten working interfaces. The canonical examples include Stillwork 44, bookshop 7 and MANRI 10. The case catalogue exposes 436 matched views, including actual Training Atlas104 and Kanso105 frontend changes.

The new source material includes the independently frozen Kanso 106 package judgment, its actual novice-intent experiment and the formal Skill 114 correction. The catalog now binds an installed version to the named framework and recognizes the observed Chinese community-repair intake request. The public report retains the original React Native 19 HTTP404, the matched CLI requests, the installed probes and the failed source-table extraction with its bounded correction.

The public case page carries its actual current report and 88.5 review text in initial server HTML. The comparison page carries the 436 total and the new package-review/correction links. Each release marker is checked on the surface where it is actually rendered.

[Live gallery](https://susuky.github.io/productive-ui/work/) · [Cases](https://susuky.github.io/productive-ui/cases/) · [Comparison](https://susuky.github.io/productive-ui/compare/) · [Frozen package review](https://github.com/susuky/productive-ui/blob/d724f3ccd43e3a7c57f68321a2dcc1beda29ef98/docs/reviews/v08/kanso-cold-106/phase2.md) · [Catalog correction](https://github.com/susuky/productive-ui/blob/d724f3ccd43e3a7c57f68321a2dcc1beda29ef98/docs/reviews/v08/skill-evolution-114/README.md)

All three Productive UI workflows succeeded for this exact commit: Check, Publish site and Publish install branch. Their observed workflow IDs and outcomes are retained in [site-ci.json](site-ci.json).

## Actual Google outcome

The fixed acceptance query is unquoted **productive-ui**, with `hl=en`, `gl=tw` and `pws=0`.

The last successful direct Google result-page observation remains **2026-12-06T17:18:50.019Z**: eight organic text entries, Behance first, and neither owned target in those eight entries. The later 18:55 attempt displayed unusual-traffic verification and no result list. These two original observations remain separate:

- [Ordered actual Google results](../publication-91/google-ui-observation.json)
- [Later verification-page observation](../publication-91/release/google-observation.json)

**The organic-position-one criterion remains unmet.** No new Google rank or AI-answer citation is assigned in this HTTP observation. The earlier [seven-URL IndexNow HTTP 200 receipt](../publication-91/release/indexnow-response.json) remains the recorded notification outcome; this case does not issue another notification.

## Reproduce

Use a new output directory for a fresh live observation:

```bash
python3 examples/productive-ui/publication-114/observe-public.py d724f3ccd43e3a7c57f68321a2dcc1beda29ef98 /tmp/productive-ui-public-observation
python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/ --max-pages 12 --output /tmp/productive-ui-crawl.json --markdown /tmp/productive-ui-crawl.md
```

The live site may advance to another release; the fixed version markers identify the input expected by this observer. The source URL observations use the exact recorded Git revision.
