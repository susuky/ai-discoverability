# Productive UI: public release 34

Observed release: [e99f8b1](https://github.com/susuky/productive-ui/commit/e99f8b11d5dcba995e8307125dde4451c65cc329).

The [publication record](release-e99f8b1.json) captures 18 maintained URLs after the site's Check, Publish site and Publish install branch workflows succeeded. All 18 return HTTP 200, one matching canonical, a matching Open Graph URL and parseable JSON-LD. The public comparison catalogue contains 348 paired views and matches the deployed source.

| Actual observation | Result | Evidence |
| --- | --- | --- |
| Maintained public routes | 18/18 HTTP 200 with matching identity metadata | [Publication](release-e99f8b1.json) |
| Live bounded crawl | 12 fetched pages; 0 findings | [JSON](bounded-crawl.json) · [Readable report](bounded-crawl.md) |
| Latest changed case URL notification | HTTP 200 received; one URL | [R34 receipt](indexnow-response-e99f8b1.json) |
| Preceding four changed URLs | HTTP 200 received; four URLs | [R33 receipt](indexnow-response-a0fc2bc.json) |
| Direct unquoted Google query | Traffic-verification page; rank unobserved | [Browser observation](google-ui-followup-20261206-34.json) |
| First-organic acceptance | Not met | [Same observation](google-ui-followup-20261206-34.json) |
| AI answer citation | Unobserved in this release | [Audit outcome fields](bounded-crawl.json) |

The current crawl retains the original 12-page budget. It discovers 127 document URLs; its complete unvisited list is preserved. Navigation has evolved since the baseline, so this report records its actual coverage rather than claiming identical URL sets. The separate 18-route observation preserves the maintained-route comparison.

The direct Google observation is 2026-12-06T01:09:51.822643Z, query productive-ui without quotes, hl=zh-TW, gl=TW, pws=0. The private challenge image includes the executing network's address; the public record contains the query, time, status and outcome.

R34 IndexNow response is 2026-12-06T01:26:54.150249Z for the changed /cases/ URL, after its 348-view release was observed. The preceding R33 receipt is 2026-12-06T01:15:14.055478Z for /cases/, /demo/, /studies/current-input/ and the newly added frozen Stillwork32 route. The final route is an intentionally noindex historical artifact; the maintained entry is /demo/.

[Release 31](../publication-31/README.md), the [original live baseline](../README.md), original eight-result Google observations, previous receipts and controlled before/after fixture remain unchanged.
