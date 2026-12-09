# Keep a public claim attached to the version actually tested

Productive UI publishes a current Skill, operated product candidates and independent reviews. Its public evidence page and optional agent directory had drifted behind the release: both remained reachable, but several current claims described older package and review versions.

This case records the actual source correction in release 348, commit `80c97789791994b533057b95666bbb51d5001203`. It keeps the original review results and the earlier Google observation intact.

## Before and after

| Field | Earlier source | Release 348 source |
| --- | --- | --- |
| Installed package | 59 files; package 321 | 60 files; frozen package 342 and its executed workflow evidence |
| Atlas latest published evaluation | Source 312 / review 313; 7.91/10 | Source 325 / review 334; 90/100 |
| Kanso latest published evaluation | Source 308 / review 313; 8.32/10 | Source 335 / review 339; 84/100 |
| Film-shop evaluation | Absent from the current table | Source 329 / review 336; 84/100 |
| Latest published adoption decision | Package 285 / review 286 | Review 336 of the 330-era source: primary Yes, uninstall-all No |
| New operated candidates | Earlier 314 / 323 sources | Full 338 / 340 source and native inputs; independent review in progress at this release |

These rows describe the state at release 348. Each score belongs to the named tested source; the table does not transfer a historical score to an unreviewed candidate. Original sealed reviews remain linked and unchanged.

## Complete sources

- [Before agent directory](release/source-before/docs/llms.txt).
- [Before human evidence page](release/source-before/docs/evidence/index.html).
- [After agent directory](source-after/docs/llms.txt).
- [After human evidence page](source-after/docs/evidence/index.html).
- [Source change record](release/source-change-record.json).
- [Original focused publication check](release/static-check-result.json).

The human page and agent directory were updated together using the existing files. Their answers include the current package, the particular candidate under review, the evaluated source version, the actual result and links to the source artifacts.

The selected source at this release is archived in the [Productive UI commit](https://github.com/susuky/productive-ui/commit/80c97789791994b533057b95666bbb51d5001203).

## Published result

The same exact release's public URLs were requested with ordinary HTTP GET. Each complete response was compared directly with the exact-source build; the [raw receipt](release/public-http-changed.json) records all six responses.

| Public path under /productive-ui/ | Status | Received bytes | Complete bytes equal |
| --- | ---: | ---: | --- |
| llms.txt | 200 | 10,841 | Yes |
| evidence/ | 200 | 80,528 | Yes |
| reviews/v08/skill-evolution-342/README.md | 200 | 9,129 | Yes |
| reviews/v08/actual-refinement-338/REVIEWER-START.md | 200 | 2,687 | Yes |
| reviews/v08/novice-refinement-340/reviewer-entry.md | 200 | 2,248 | Yes |
| reviews/v08/kanso-cold-339/PUBLIC-MATERIALS.md | 200 | 3,983 | Yes |

The first publication script referenced the wrong 340 entry filename. It stopped before making an HTTP request. Its [original source](release/public-http-first-script.py) and [failure](release/public-http-first-log.txt) remain in the case. The corrected request follows the actual published `reviewer-entry.md`.

[GitHub workflow observations](release/github-runs-final.json) show successful Check, Publish site and Publish install branch runs for the exact commit. The subsequent Notify search engines run also succeeded.

## Notification and search outcome

Only the genuinely changed canonical evidence URL, `https://susuky.github.io/productive-ui/evidence/`, was submitted to the established IndexNow workflow. The [actual response](release/indexnow-response/indexnow-response.json) is HTTP 200 with outcome `received`; the [dispatch record](release/indexnow-dispatch.json) retains the selected scope.

The latest completed Google result remains the earlier eight-organic-entry observation with the owned targets absent. Subsequent challenge observations contain no new rank. This release performs no new Google or provider authentication, challenge interaction, Search Console action or SERP measurement. The rank-one target remains unmet and AI-answer citations remain unobserved.

## What the Skill now does

The core Skill now asks the agent to keep each review attached to its actual tested source and update the human page, initial HTML, README and maintained agent directory together. The implementation reference explains how to make that focused change in the existing content system and inspect the delivered answers and linked artifacts.

The added behavior responds to this observed stale-source defect. The existing auditor and provider controls are unchanged.

For Google Search, official [generative AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) emphasizes useful, current source content and ordinary search infrastructure. It states that llms.txt has no special ranking role. Here the agent directory serves its documented navigation purpose; the public human evidence page carries the inspectable answers.

## Reproduce the observation

Read the before/after sources and follow the version-specific links. Use the exact release to rebuild the site, then request the six paths listed in the raw receipt and compare their complete response bytes with that build. Preserve any later live content as a new observation instead of replacing this frozen case.

Publication artifacts and receipts retain their actual UTC observation times. The package and scores in this case are release-specific historical facts.
