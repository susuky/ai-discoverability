# Productive UI: public release 70

The observed site contains 19 maintained canonical pages and 399 matched product views. [Published implementation and browser replay](https://github.com/susuky/productive-ui/blob/ed59af854f9da69b45ed483264b90c25772b64e1/docs/reviews/v08/release-checks/integration-70/README.md).

| Observation | Previous publication 40 | Publication 70 | Evidence |
| --- | --- | --- | --- |
| Maintained canonical pages | 18 | 19 | [All public responses](public-pages.json) |
| Matched product views | 376 | 399 | [Public cases](https://susuky.github.io/productive-ui/cases/) |
| Same crawl budget | 12 fetched, 0 findings | 12 fetched, 0 findings | [JSON](bounded-crawl.json), [readable report](bounded-crawl.md) |
| Changed canonical URLs submitted | 6 | 5 | [Exact selection](indexnow-dispatch.json) |
| IndexNow response | HTTP 200 | HTTP 200, received | [Receipt](indexnow-response-70.json) |
| Exact unquoted Google queries | Traffic challenge | Traffic challenges | [Actual browser observations](google-observation.json) |
| Google organic position | Unobserved | Unobserved | First-result target unmet |
| AI answer citations | Unobserved | Unobserved | No new citation experiment |

## Public evidence is part of the release

A clean checkout caught five report links that pointed at local working directories. Those links resolved during local inspection, while the referenced sources were omitted from the published repository. The correction copied the exact reviewed skill/official-source snapshots and finite completion log to stable evidence paths and updated the five links. The sealed UI judgments were left intact.

[Original failed Check](https://github.com/susuky/productive-ui/actions/runs/47641057858), [correction](https://github.com/susuky/productive-ui/commit/a6c2497aa3779f3c62de63d417f1c54fdbe9726f), [published source snapshots](https://github.com/susuky/productive-ui/tree/a6c2497aa3779f3c62de63d417f1c54fdbe9726f/evidence/v08/daily-cold-61/source-snapshots).

The skill now explicitly follows a cited artifact link on the public origin and checks that the source content was included in the release. This uses the existing deployed-page inspection step.

## Repeated observation

The crawl retains all 147 discovered document URLs and 135 unvisited URLs. Its fixed12-page budget is supplemented by the separate observation of all19 maintained routes. The sitemap gained the substantive bookshop case, with an immediately visible working screenshot and links to its original brief, local app and native-operation evidence.

The five changed routes are cases, the Stillwork workspace, compare, current-input and the bookshop case. [Executed notification](https://github.com/susuky/productive-ui/actions/runs/47642081718) returned HTTP200 at 2026-12-06T11:08:33.062091+00:00.

At 2026-12-06T11:05:21.995Z, fresh signed-out Chrome contexts opened productive-ui and productive ui skill with hl=en, gl=tw and pws=0. Both produced Google traffic-verification pages. The requested URLs, statuses and null rank fields are retained; temporary challenge tokens are omitted.

[Publication40](../publication-40/README.md) and [the original Google baseline](../README.md#observed-google-baseline) remain unchanged.
