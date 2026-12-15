# Did discovery improve? · Synthetic owner report

**Google Search AI links earned 28 more clicks. The fixed panel still recommended the product in 2/7 eligible answers (28.6%) each period.** The [synthetic inputs](../owner-metrics-input.md) cover two consecutive 14-day periods in Pacific Time for `https://example.com/`. The release came halfway through the second period without a control, so its effect remains unknown.

| Web, by property | Impressions | Clicks | CTR |
| --- | ---: | ---: | ---: |
| Overall | 5,500 → 6,000 (+9.1%) | 220 → 240 (+9.1%) | 4% → 4% |
| Generative AI subset | 1,000 → 1,600 (+60%) | 20 → 48 (+140%) | 2% → 3% (+1 percentage point) |

The overall total already includes AI, so keep **6,000 impressions and 240 clicks**. [Search AI](https://support.google.com/webmasters/answer/16984139) covers AI Overviews and AI Mode. The standalone Gemini app, Search Labs experiments and Discover fall outside this report.

[Insights](https://support.google.com/webmasters/answer/16308503) recorded **700 impressions** for “equipment comparison.” **60–80%** of Google Search AI responses in that group linked to the property at least once. Google gives no exact percentage. Using 70% as a recommendation rate confuses link presence with endorsement. The missing earlier card leaves the trend unknown.

**Investigate `/comparison` first.** It received 900 of the 1,000 selected page impressions and 20 clicks (2.22%). `/guide` had 12/100 (12%). Pooling those rows gives **32/1,000 = 3.2%**. A simple mean (7.11%) gives the smaller page equal weight. This subset cannot replace the property CTR or tie either page to the query group. Check whether the comparison answers the buyer’s question, then compare its clicks and CTR over a full post-release window with matching page filters.

## Next Google AI page report

Use the owner’s authorized [Search Analytics connection](https://developers.google.com/webmaster-tools/v1/searchanalytics/query). No request was sent. Both dates are inclusive in Pacific Time.

```http
POST https://www.googleapis.com/webmasters/v3/sites/https%3A%2F%2Fexample.com%2F/searchAnalytics/query
Authorization: Bearer <access_token>
Content-Type: application/json
```

```json
{
  "startDate": "2026-12-01",
  "endDate": "2026-12-14",
  "type": "web",
  "scope": "generativeAi",
  "dimensions": ["page"],
  "aggregationType": "auto",
  "dataState": "final",
  "rowLimit": 25000
}
```

Check [finalized coverage](https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data) through December 14 before comparing. Keep the returned `responseAggregationType` (expected `byPage`). For each row, keep the URL (`keys[0]`), `clicks`, `impressions` and `ctr` (a fraction). Page coverage may be partial. [This scope](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms) omits `position` and individual queries. Leave position missing. Organic rank and citation accuracy remain unknown.
