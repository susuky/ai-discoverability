# Measure the actual outcome

Capture a baseline before editing and repeat the same method after deployment. Keep one evidence directory per project or release.

## Technical observations

Retain the audit's JSON and Markdown. Compare specific changes: a broken URL repaired, unintended noindex removed, canonical aligned, or answer present in initial HTML.

Default coverage: 20 document-like URLs from same-origin anchors and at most three sitemap documents. The seed's directory determines scope. Use --scope / to expand to the origin, --sitemap URL for an explicit same-origin sitemap, and --max-pages 1 for just the seed plus discovery. Responses over 2 MiB are labeled truncated.

External search fields remain unobserved until separately measured. Exit 0 means a report was produced for a reachable entry; findings can require work. Exit 2 means invalid arguments or an unavailable entry. Inspect findings, coverage, and statuses.

## Compare the same entry points

For a route or index-policy repair, capture each affected stable URL directly before editing and after publication, using the same auditor and arguments. Include an existing maintained entry whose indexability should remain unchanged. Derive these URLs from the current product and navigation; a sitemap-only sample can miss the very entry being added.

With --max-pages 1, the report fetches the seed and records robots/sitemap/link discovery. Compare that seed's HTTP status, index directives, canonical, description and relevant sitemap membership. Keep discovery counts and unvisited URLs in the raw reports. Describe distinct defects by URL: entry_unavailable and broken_internal_url can both describe the same failed HTTP response. Record concurrent edits to the comparison page, such as a catalogue link updated to the new stable route.

## Organic rank

Freeze the target before editing:

1. Engine and surface: ordinary web results, AI Mode, or another named surface.
2. Exact query and branded/category/task intent.
3. Language, country, visible location, device, signed-in/session state.
4. Target URLs and matching rule.
5. Maximum inspected organic results and capture time.

Open the actual engine in an authorized browser session. Save search URL, ordered titles/URLs, and screenshot or readable page evidence. Exclude ads; report AI panels and other modules separately. Count each ordinary organic result block once, with sitelinks belonging to its parent.

Set observed_rank when the target appears. If absent, use not_found_in_observed_results, record the inspected count, and leave rank null. A challenge is blocked with the observed reason. An unspecified search aggregation tool gets its own method name; its ordering is not labeled Google rank.

Preserve the original query. Quoted, site:, category, and exact-brand searches are separate records. Define repeated dates/locales in the acceptance contract before grading.

## AI citation

Fix provider, product/model label, search mode, locale, fresh-session state, prompt, and target claim. Use a fresh session without supplying the desired answer or target page unless testing supplied-source usage.

Save prompt, answer, cited URLs, citation text, and time:

| Observation | Meaning |
| --- | --- |
| Brand mentioned | Product is named |
| URL cited | A response citation links the target |
| Claim supported | The linked page supports the statement |
| Task completed | The reader can act successfully |

Retain every repeated trial and its denominator. Choose natural tasks for priority audiences instead of many near-duplicate keyword prompts.

## Owner reports

Export provider data with property, date range, filters, and timezone. Google's current Search generative AI report includes clicks, impressions, and CTR with page/country/date/device dimensions. An absent report can reflect insufficient impressions. [Google report](https://support.google.com/webmasters/answer/16984139)

Record URL Inspection and Bing indexing states exactly as reported. Submission receipt, indexing state, organic rank, and answer citation each have their own fields.

## Observation record

```json
{
  "schema_version": 1,
  "kind": "organic_search",
  "status": "unobserved",
  "observed_at": null,
  "engine": "Google",
  "surface": "web",
  "query": "productive-ui",
  "language": "en",
  "country": "TW",
  "visible_location": null,
  "device": "desktop",
  "session": "fresh signed-out session",
  "search_url": "https://www.google.com/search?q=productive-ui&hl=en&gl=tw&pws=0",
  "target_urls": [
    "https://susuky.github.io/productive-ui/",
    "https://github.com/susuky/productive-ui"
  ],
  "matching_rule": "Exact target URL or its normalized trailing-slash equivalent",
  "organic_results": [],
  "observed_rank": null,
  "inspected_count": 0,
  "evidence_files": [],
  "notes": "Template: no observation performed."
}
```

## Compare and act

Use four columns: goal, before, after, evidence. Distinguish preview from deployed URL. Date observations and identify the release.

For blocked crawling, repair access. For absent indexing, inspect discovery/canonical selection/provider diagnostics. For indexed pages losing relevant queries, compare the higher results' content, original evidence, and task completion. For weak citations, inspect the cited claims and evidence actually available.

Report observed changes. A causal claim needs an appropriate comparison design, recorded concurrent changes, and sufficient repeated observations.
