# Productive UI — publication 164

**The public catalogue now exposes its current case in the first HTTP response. Seven installed Skill files, eight public source/download deliveries, and six desktop/phone views were verified against the released source.**

[Productive UI release 0dd9732e](https://github.com/susuky/productive-ui/commit/0dd9732eb47cbe5796131c9017df07fb93b65bb7) was inspected at **2026-12-07 07:05:10 UTC**, as recorded by the [live observer](live-verification.json). [Publication 154](../publication-154/README.md) retains the preceding observation and its original download-observer failure.

## The concrete discoverability defect

The interactive catalogue had advanced to Atlas 153 and Kanso 155, while its initial HTML still described older cases. The existing static renderer was rerun against the current catalogue. The original metadata and the interactive product/view controls were preserved.

| Same catalogue inspection | Before | After |
| --- | ---: | ---: |
| Main-content characters without JavaScript | 2,374 | 2,366 |
| Current case change in initial HTML | No | Yes |
| Current validation text in initial HTML | Not asserted | Yes |
| Initial report destination | Older case | Atlas 153 |
| Interactive Kanso selection | Existing interface | Kanso 155, short viewport |

The [original initial HTML](case-initial-before.html), [updated initial HTML](case-initial-after.html), [direct rendering observation](static-case-render.json), and [existing renderer](render-case-index.mjs) preserve the inputs and result. The smaller character count accompanies a more current answer. Freshness was established by checking the actual case text, checks and report destination.

The published HTTP response then supplied the Atlas 153 report and image, plus an ordinary Kanso 155 source link with scripts disabled. The actual Kanso selector still opened its corresponding current image.

## Public operation and delivered files

The [full observation](live-verification.json) preserves every requested URL, byte count, metadata value and browser result:

- Seven installed files returned HTTP 200 and matched their complete local source bytes: the Skill entry, interaction, brand-production, frontend-engineering and layout references, the design-catalog script and the Hallmark license.
- Eight public deliveries include llms.txt, shared CSS, the current Stillwork cover, three complete sealed reports, the initial catalogue HTML and the actual Bookshop 12 download.
- The browser clicked the published Bookshop download anchor. The resulting ZIP was **567,128 bytes**, completely equal to the released archive. The Pages build points that anchor to the archive stored at the exact Git revision.
- Comparison, evidence and work pages were operated at **1440×960** and **390×844**. All six observations returned HTTP 200 with no page errors or root horizontal overflow. The phone comparison table remained within its viewport.

The comparison page exposes the original **Kanso 159 review: 83.86/100, daily adoption Yes, first sight Yes, sustained world-class No**. Atlas, Stillwork, Bookshop and MANRI retain the scores belonging to their separately named reviewed builds. Updated screenshots do not relabel an earlier score as a new review.

| Page | Desktop | Phone |
| --- | --- | --- |
| Comparison | [Screenshot](compare-1440.jpg) | [Screenshot](compare-390.jpg) |
| Evidence | [Screenshot](evidence-1440.jpg) | [Screenshot](evidence-390.jpg) |
| Work | [Screenshot](work-1440.jpg) | [Screenshot](work-390.jpg) |

[The executed live observer](verify-live-publication.py) records the release-specific assertions and real download action. Its paths refer to the Productive UI checkout where it ran. Run it there after inspecting and updating the intended revision; the preserved source records this observation exactly.

## Publication

All three workflows completed successfully at the exact release revision. The [original workflow response](release-workflows.json) retains the full records.

- [Check — 47767430427](https://github.com/susuky/productive-ui/actions/runs/47767430427)
- [Publish site — 47767430405](https://github.com/susuky/productive-ui/actions/runs/47767430405)
- [Publish install branch — 47767430520](https://github.com/susuky/productive-ui/actions/runs/47767430520)

## Search and AI outcomes

This release made no new Google result-page query. The [last completed ordinary-result observation](../google-browser-observation.json) contains eight organic entries with the owned targets absent. Subsequent challenge observations remain attached to their original records. The position-one target remains unmet. No new AI answer citation was observed.

The [publication 114 crawl](../publication-114/README.md) keeps its original 21-route/12-page scope, zero findings, 162 discovered URLs and 150 unvisited URLs. This release performed the narrower live operations above.

## Reusable Skill change

Regenerate initial evidence HTML whenever its source catalogue or cited result changes. Compare the current claim and destination in the raw response or JavaScript-disabled page with the interactive view, then operate the controls and download on the published page. Keep the change in the existing build; preserve the initial metadata and historical reports.

Google's [JavaScript SEO guidance](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics), reopened during this work, describes separate crawl/render/index stages and the value of server-rendered content for consumers that do not execute JavaScript. The case's freshness check is a practical consequence of maintaining two presentations of the same evidence.
