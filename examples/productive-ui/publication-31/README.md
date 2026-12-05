# Productive UI: public release 31

Observed release: [fbec87b](https://github.com/susuky/productive-ui/commit/fbec87bf7e948d0ff5e56096bc2ee65bc8096c16).

The exact [publication record](release-fbec87b.json) captures all 18 maintained routes after the Check, Publish site and Publish install branch workflows succeeded. Each route returned HTTP 200, the matching canonical and Open Graph URL, and parseable structured data.

| Observed outcome | Result | Evidence |
| --- | --- | --- |
| Maintained routes | 18/18 HTTP 200 with matching canonical and Open Graph URLs | [Publication record](release-fbec87b.json) |
| Changed case catalogue notification | HTTP 200 received for one changed URL | [Actual IndexNow response](indexnow-response-fbec87b.json) |
| Direct unquoted Google query | Traffic-verification page; organic rank unobserved | [Browser observation](google-ui-followup-20261205-31.json) |
| First-organic acceptance | Not met | [Same observation](google-ui-followup-20261205-31.json) |
| Separate search-provider retrieval | A GitHub topic page mentions the repository | [Provider observation](search-provider-followup-91df80e.json) |

The direct Google browser observation occurred at 2026-12-05T22:35:02.751567Z, using productive-ui, hl=zh-TW, gl=TW and pws=0. The original browser capture remains private because the challenge contains the executing network's address. Its public record retains the exact query, status, observation time and outcome.

The IndexNow receipt occurred at 2026-12-05T22:35:43.252247Z. Its only submitted URL was https://susuky.github.io/productive-ui/cases/ . Provider receipt, search-provider retrieval and actual Google position are recorded as separate observations.

The [previous implementation record](../publication-24/README.md) retains the preview-only image-link repair, complete before/after HTML, 16 passing tests and the seven-URL receipt from that release. The [original live baseline and every previous observation](../README.md) remain unchanged.
