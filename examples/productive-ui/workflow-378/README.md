# Faster publication of current product evidence

Two actual Productive UI workflow runs spent most of their time checking out files unrelated to the job. Limiting each checkout to its consumed files reduced the search notification checkout from **335s to 1s**, and the Skill publisher's source checkout from **259s to 2s**.

## Observed before and after

| Workflow | Before checkout | After checkout | Before whole job | After whole job |
| --- | ---: | ---: | ---: | ---: |
| Notify search engines | 335s | 1s | 342s | 9s |
| Publish install branch | 259s | 2s | 264s | 9s |

These are the provider's timestamps for one retained before/after run of each workflow. [Complete calculation and scope](benchmark.json). The original job responses include every step, conclusion and timestamp.

- Search notification: [before run](https://github.com/susuky/productive-ui/actions/runs/48261742623), [after run](https://github.com/susuky/productive-ui/actions/runs/48268668446).
- Install publication: [before run](https://github.com/susuky/productive-ui/actions/runs/48258819761), [after run](https://github.com/susuky/productive-ui/actions/runs/48267219977).
- [Published source change](https://github.com/susuky/productive-ui/commit/eb0737f76f2def1b7880f9d3f2451b70f14d3856).

## Change and result

The notification job reads only scripts/submit-indexnow.py and docs/discoverability/indexnow.json. Its checkout now selects those two files. The install publisher selects skills/productive-ui/ and LICENSE for its source checkout. Both use the existing actions/checkout@v4 with sparse-checkout-cone-mode: false; the install branch's destination checkout is unchanged.

[Before workflow sources](before/) and [published workflow sources](after/) retain the full configuration. [GitHub's checkout documentation](https://github.com/actions/checkout#fetch-only-a-single-file) describes file patterns and non-cone mode.

The maintained evidence page had changed. After the Pages release completed, the existing workflow submitted that one URL. Its [actual response](release/indexnow-response.json) is HTTP 200, received. The notification step itself remained one second; removing unnecessary checkout work removed the delay before that request.

The delivered release was also read from its public origin:

- **18 complete HTTP responses** equal the intended site build, including the evidence page, agent navigation, installation instructions, sealed review criteria, scores and reports.
- **60 public Skill files** equal the source package in full, with no extra files. The published installation revision remains 818e04d1cdb20ea6f590d74df15583ec1f4c3b13.
- Both complete independent-review replay downloads return HTTP 200 with their published lengths.

The [public response records](release/public-http-changed.json), [remaining Kanso reports](release/public-http-kanso-phase2.json), [package comparison](release/public-install-comparison.json) and [download observations](release/release-http-availability.json) retain all individual results.

## Apply the lesson

Inspect actual workflow step timings when a current answer is slow to reach the public site or a notification service. List the files consumed by the slow checkout, narrow that checkout, then operate the original workflow and inspect its delivered package or provider response. Keep the ordinary build and application checks at their required scope.

This case adds a delivery-time observation. The retained Google query record remains the earlier eight organic results with the owned targets absent; AI answer citations remain unobserved. The full source Check workflow was still checking out its normal repository scope at the first post-release observation; its completion is tracked in the Productive UI release receipt.
