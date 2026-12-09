# Promote complete apps while preserving their public identity

Productive UI release362 updates Cue Desk and Shoe Bench to complete operated candidate346. Their existing maintained routes already contain discoverability metadata that the isolated application inputs do not carry.

## Actual compared sources

Each app has three complete HTML files under html/: maintained-before, isolated-candidate and published-build. metadata-comparison.json retains their entire extracted metadata objects. Both published application bodies equal the candidate bodies in full. The canonical, description, index directive, social metadata and complete SoftwareApplication objects equal the existing maintained route.

| Public route | Isolated candidate input | Actual published result |
|---|---|---|
| Cue Desk | Complete app; five established metadata groups absent | All five groups retained; candidate body preserved |
| Shoe Bench | Complete app; five established metadata groups absent | All five groups retained; candidate body preserved |

The preparation initially stopped on the head difference. The resulting merge keeps the candidate styles/scripts and application body while carrying forward the still-accurate public identity. Frozen source and original review scores remain unchanged.

## Operated deployment

The published build was served under /productive-ui/ and operated through native import/export. Cue Desk retains six shows and two drafts; Shoe Bench retains six records and one draft. Each complete exported object equals its full input, including existing history and media. At 1440, 390 and 320px both have zero horizontal overflow and retain their canonical and structured data. The browser and local server were then closed.

All 17 changed public responses return HTTP200 and equal the exact release build in full. The public install archive contains the expected complete 60-file Skill352. The five complete replay downloads return HTTP200 with matching published sizes.

- [Release and complete portable material](https://github.com/susuky/productive-ui/releases/tag/verified-candidates-362)
- [Original integration record](https://github.com/susuky/productive-ui/blob/ec3913c63bd83caae203ee4e93f6a56a5f0263c1/evidence/v08/release-checks/verified-candidates-362/runtime-integration.json)
- [Cue complete input](https://github.com/susuky/productive-ui/blob/ec3913c63bd83caae203ee4e93f6a56a5f0263c1/docs/reviews/v08/cue-shoe-refinement-346/cue/outputs/native-work.json)
- [Shoe complete input](https://github.com/susuky/productive-ui/blob/ec3913c63bd83caae203ee4e93f6a56a5f0263c1/docs/reviews/v08/cue-shoe-refinement-346/shoe/outputs/native-work.json)

## Replay the metadata comparison

From this repository root:

    python3 examples/productive-ui/promotion-362/inspect-html.py

The command reads the six complete HTML inputs included here and prints each source's full metadata. The complete browser workflow is retained in served-apps.mjs and its captured result; its application inputs come from the linked Productive UI release.

## Applied lesson

Merge a finished candidate with the live route's current public identity. Compare the complete head metadata and the actual application body, build the intended base path, operate the relevant native workflow, and fetch the promoted public responses.

This change updates the Skill and its implementation guidance. The audit implementation is unchanged. Google rank-one acceptance remains unmet; no new search or AI citation observation was made in this publication.

The three changed canonical URLs received IndexNow HTTP200; the full provider receipt is retained in indexnow-response.json.

Source commit: ec3913c63bd83caae203ee4e93f6a56a5f0263c1.
