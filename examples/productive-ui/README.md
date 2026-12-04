# productive-ui live baseline

**Observed:** 2026-12-05 02:21:32 Asia/Taipei (2026-12-04 18:21:32 UTC).

**Public URL:** https://susuky.github.io/productive-ui/

The baseline inspected 12 document URLs under /productive-ui/ and discovered 11 additional document URLs outside that budget. The 12 responses were HTTP 200. Findings included missing canonical declarations, shared titles on case-view variants, and a candidate page with little initial HTML text.

- [Raw JSON](baseline.json)
- [Readable report](baseline.md)

This capture precedes the coordinated productive-ui discoverability release. A later live audit belongs beside it as a separate dated observation; the original baseline should remain intact.

## Reproduce the same coverage contract

```bash
python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/ --max-pages 12 --output current.json --markdown current.md
```

The current site can change; the captured reports preserve what was observed at the stated time. Default scope remains /productive-ui/. The auditor reads https://susuky.github.io/robots.txt, which returned 404 in this baseline.

## External outcomes

The HTTP audit records provider indexing, Google organic rank, and AI answer citations as unobserved. Actual engine/browser observations use the method in [Measurement](../../skills/ai-discoverability/references/measurement.md) and are stored separately.

### Observed Google baseline

[Actual Google UI observation](google-browser-observation.json) was transcribed by the parallel productive-ui reviewer on December 5, 2026 (Asia/Taipei). The unquoted queries were productive-ui and productive ui skill, with hl=en, gl=tw, pws=0, signed out, and a visible Taipei City location.

The owned website/repository was absent from the eight ordinary organic results inspected for each query. The first-place target was not met in this observation. The record preserves displayed titles/domains and method; screenshots were shown in the originating conversation, and full result destination URLs were not captured in this transcription. A separate remote-browser attempt encountered a Google traffic challenge and supplied no rank observation.

## Published result

**Observed:** 2026-12-05 02:54 Asia/Taipei. Productive UI release [9ad24df](https://github.com/susuky/productive-ui/commit/9ad24df5e4f181d9b353db8c3745c331b8593230).

The same 12-page crawl budget produced **15 findings before and 5 after**. Navigation and sitemap discovery changed with the release, so the two bounded crawls contain different URL sets. Their full coverage and unvisited URLs remain in the reports.

| Bounded crawl | Before | Published |
| --- | ---: | ---: |
| Error findings | 0 | 0 |
| Fix findings | 12 | 1 |
| Review findings | 3 | 4 |
| Document budget | 12 | 12 |

- [Published JSON](published.json) and [readable report](published.md).
- [Exact baseline URL follow-up](matched-pages.json): all 12 original URLs fetched again, with canonical observations retained per URL.
- [All 10 sitemap pages](canonical-pages.json): HTTP 200, one matching absolute canonical, individual title and description, and visible-content JSON-LD.
- [Actual post-release Google observation](google-after-release.json): the owned site/repository remained absent from the eight standard organic results inspected for each of the original two queries.

The five remaining crawler findings concern one frozen benchmark candidate and the deliberate consolidation of case-view query variants onto /cases/. Benchmark inputs stay unchanged; their surrounding evidence page supplies context. Query variants share the case catalogue's title and canonical because they are alternate states of that catalogue.

The next provider-side action is to inspect ownership/indexing and the selected canonical in Search Console, submit the published sitemap, and repeat the fixed query after a confirmed crawl. No provider indexing or AI-citation result has been inferred from the HTTP checks.
