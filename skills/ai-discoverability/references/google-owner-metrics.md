# Read Google owner metrics

Primary documentation checked **2026-12-16, Asia/Taipei**. Use this when an owner supplies Search Console data or authorizes access through an existing connection.

## Choose the report

The [Search generative AI performance report](https://support.google.com/webmasters/answer/16984139) reports clicks, impressions and CTR for Search AI features. It covers AI Overviews and AI Mode; the Gemini app and Search Labs experiments are outside this report. Keep Discover's report separate. Record the property, period in Pacific Time, search type, filters and aggregation. A property total and the sum of page rows can differ because they aggregate differently.

The [Insights report](https://support.google.com/webmasters/answer/16308503?hl=en) shows AI query groups and impression share: the proportion of generative answers in a group linking to the property. Preserve the displayed 20-point interval. Current Help says at least 100 impressions; the [December 1 announcement](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights) says more than 100. Record the actual display and date rather than deriving its presence from the count. Availability also depends on rollout. A missing card supplies no measured zero.

## Use the existing API connection

Since the [December 9 API update](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms), the Search Analytics API accepts `scope: "generativeAi"`. Use the actual `siteUrl` returned by the owner's property listing. Website and verified platform properties have different identifiers.

Example request body for a connected property; replace the dates with the agreed comparison period:

```json
{
  "startDate": "2026-11-01",
  "endDate": "2026-11-30",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "aggregationType": "auto",
  "dataState": "final",
  "rowLimit": 100
}
```

The [API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) supports this scope for `web`, `webMultimodal` and `discover`, with data from May 18, 2026. For page grouping, use `auto`; `byProperty` is incompatible. Keep the request, returned rows and aggregation. With finalized data, check the last covered date before calling a requested period complete. The default `overall` scope already includes generative AI; adding both totals would double-count that subset. Average position is not returned for this scope. The API announcement also excludes individual-query breakdowns; the Insights query groups are a separate surface. Preserve missing fields as missing.

## Interpret a comparison

Use the same property, date duration, search type, filters and aggregation before and after. Note release dates and other concurrent changes. Retain preliminary-data flags and the observed row coverage. Recalculate a combined CTR from total clicks and impressions for the same aggregation, rather than averaging row percentages.

These are **illustrative numbers**, not observations from Productive UI or AI Discoverability:

| Input | Reportable result |
| --- | --- |
| 32 clicks and 400 impressions in one owner-report aggregation | CTR = 8% for that property, period and scope |
| Insights displays 40–60% for a query group | Keep 40–60%; neither an exact 50% nor a recommendation rate was observed |
| A separate fixed panel has 3 confirmed recommendations in 10 eligible answers | 3/10 for that panel, with its own provider, questions, context and dates |
| The API omits average position | Position is unavailable in this scope; retain the field as absent |

Keep owner performance beside the [answer and search measurements](measurement.md#read-the-denominators), with their distinct denominators. Owner impressions establish that links were shown. A recommendation requires the captured answer's wording and destination; claim support requires reading the cited source.
