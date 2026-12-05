# Published observation — December 5, 2026, 21:52 Taipei

[Productive UI release 7be558](https://github.com/susuky/productive-ui/commit/7be558d473c33377634a8820382b47b574acd056) adds a maintained Figma and portable-design-system study and publishes the latest working products and daily-app before/after evidence.

## Actual public responses

The [publication observation](release-7be558.json) fetched all **17 sitemap HTML URLs** from the deployed site. Every response was HTTP 200 with one matching absolute canonical, matching Open Graph URL, a page-specific description and parseable structured data. The Check, Publish site and Publish install branch workflows all completed successfully for this revision.

The new [Figma handoff study](https://susuky.github.io/productive-ui/studies/figma-handoff/) is linked from the maintained catalogue, sitemap and LLM-oriented text. Its visible content includes the actual Figma file, source tokens, a page override and a code comparison. Historical review pages keep their original source and remain outside the maintained search-entry set.

## Search notification

[Seven genuinely changed canonical URLs](indexnow-dispatch-7be558.json) were submitted once after publication. The [actual IndexNow response](indexnow-response.json) was **HTTP 200, received**, at **21:46:50 Asia/Taipei**. [Workflow 47526803112](https://github.com/susuky/productive-ui/actions/runs/47526803112) retains the original provider artifact.

## Google query

At **21:52:08 Asia/Taipei**, the actual browser requested the unquoted query **productive-ui**. Google returned a traffic challenge. The [query observation](google-ui-followup-20261205-22.json) records an empty observed result list, null organic rank and firstPlaceVerified=false. No new Google rank or AI answer citation was observed in this run. Search Console sign-in remains canceled.

## Repeatable implementation lesson

When a new study becomes a public search entry, give it a stable canonical route and include its substantive evidence in the initial HTML. Link it from the relevant catalogue, sitemap and text discovery surface. After deployment, fetch the actual public responses, notify only changed URLs, and keep provider receipts and direct query observations attached to their own timestamps.

Earlier publication and query records remain unchanged.
