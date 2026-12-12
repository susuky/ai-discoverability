# Productive UI discovery observations

The target is the [official repository](https://github.com/susuky/productive-ui) or [website](https://susuky.github.io/productive-ui/), including their subpages. Both observation dates include the same seven queries and two five-skill recommendation prompts. Additional questions have separate results. The [report](RESULTS.md) keeps each search tool and answering session separate.

## Where people get stuck

A search for the name can turn up a generic design term or an unrelated npm package. Neither [brand answer](recommendation-bank.json) identified the owner, gave a verified installation command or found a project example. The official distribution is the [susuky/productive-ui skill branch](https://github.com/susuky/productive-ui/tree/skill). The [installation page](https://susuky.github.io/productive-ui/install/) names both the source and the command.

| Separate December 12 observations | What the surface returned |
| --- | --- |
| [Seven original searches](search-current.json) and [seven additional queries](search-intents.json) | No official URL in 195 and 256 ordered positions respectively. The original six search prompts in the bundled bank are included in the first list. |
| [Six natural questions](recommendation-intents.json) | No recommendation in four English and two Traditional Chinese answers. UI UX Pro Max appeared in six answers and Impeccable in five. [Trace the citations and source types](SOURCES.md). |
| [All twelve AI questions in the original bank](recommendation-bank.json) | Both brand lookups failed. None of the six category or four development answers recommended the target. Each nonbrand answer selected both UI UX Pro Max and Impeccable. |
| [Two independent briefs](recommendation-independent.json) | A fresh reviewer supplied these questions before seeing the evaluation. Impeccable was the single pick for theater costume loans. Mobile Design OS was the pick for a laundry tracking app. |

Each question ran once in a new empty directory outside both projects. The Codex CLI used live web search, inherited gpt-6.3-astra with maximum reasoning, memory off and explicit public-only instructions. The nonbrand prompts omitted the product name and URLs. No local skill reads appeared in these sessions. The English brand session also tried the public GitHub API with a shell command, which failed to resolve the host. These are agent observations with instructions enabled. They do not enter the strict cold-session rate or stand in for consumer ChatGPT.

Five separate setup probes exposed local skill preferences. Three used host defaults and two retried with plugin discovery reduced. Even a blank directory allowed a respondent to inspect installed tools. All five are excluded from the public-web series. Their original personalized answers are held privately. Use a new context and inspect actual tool use before counting a recommendation.

[Scope](../../scope/) applies the method to a proposal editor with its own user, competing products and URLs.

## December 12, 2026

| Observation | Result | Original records |
| --- | --- | --- |
| GitHub repository search, 30 results per query | `productive-ui` ranked 14th and `productive ui` ranked 20th. No category query returned the repository in its first 30 results. | [GitHub names and URLs](github-current.json) |
| Public web search, two brand queries and five category queries | 0/2 brand and 0/5 category, 195 returned positions | [Ordered titles and URLs](search-current.json) |
| Five recommendations from an empty working directory | English 0/1, Traditional Chinese 0/1 | [Prompts, answers and links](recommendation-current.json) |
| Google Search for `productive-ui`, English, Taiwan, signed out | Traffic challenge before any results. Rank unknown. | [Access observations](access-current.json) |

The GitHub REST API used authenticated repository search with default sorting, one page per query. Repeat with `gh api -X GET search/repositories -f q="productive-ui" -F per_page=30` and substitute the other six prompts verbatim. All seven responses reported complete searches. Only the first 30 positions per response were inspected.

All 30 pages in the published sitemap returned HTTP 200 to the auditor. With the URLs supplied, the web tool could read the [raw README](https://raw.githubusercontent.com/susuky/productive-ui/main/README.md) and [skill source](https://github.com/susuky/productive-ui/blob/main/skills/productive-ui/SKILL.md). Its repository view showed an older sixteen-project catalog. The homepage, design guide and installation page were inaccessible through the same tool. This makes the repository itself an important place to show installation, working examples and the evidence behind them.

Three [retrieval checks](access-current.json) were outside the seven-query suite. Searching for the quoted project and author together or restricting the search to the project site returned no results. The repository-specific query returned twelve unrelated results. These observations describe one search tool. They cannot establish whether Google has indexed the pages.

The first two [workspace answers](recommendation-project.json) are separate. Both respondents confirmed that the working directory and project instructions disclosed the name before search. Each [outside-project answer](recommendation-current.json) came from a separate ephemeral Codex CLI session with live search and only the original prompt in an empty directory. Global instructions remained active and memory settings were unknown. Neither collection qualifies for the strict cold-session subset. No target citation was available to review.

The web search tool received each query once with 365-day recency and a long response. The record retains all returned titles and URLs in tool order, without publisher snippets. Times are UTC request times for search and completion times for recommendations. These search and recommendation observations refer to [the December 11 release](https://github.com/susuky/productive-ui/commit/36de2fc417e32940b701b5b70227c6910d9499e7).

### Published product check

On the [December 12 release](https://github.com/susuky/productive-ui/commit/a5efbd2695d4f373f7ee6fd114e175ec9165c1de), all 30 sitemap pages returned HTTP 200 with matching canonical URLs. Each score in the [comparison](https://susuky.github.io/productive-ui/compare/) led to its recorded trial. A phone search for 接案提案 led to Scope, where a two-line quote kept its USD 59.98 total through reload, transfer and PDF export. [Public checks and notification receipt](access-current.json) cover delivery only. Search and recommendation figures above predate this release.

### What a reader can retrieve

The [Work and Arena release](https://github.com/susuky/productive-ui/commit/6240a578510f9b9566ec4736b475f5b57009283d) passed the same check on 32 sitemap URLs. We fetched all 24 new submissions and their records, compared the six anonymous assessments and tried installation, search, a filtered export, offline return and data transfer. The [receipt](access-current.json) records the nine updated URLs accepted by IndexNow. Receipt only establishes that the service received them.

The web retrieval tool could not open six supplied Pages URLs. It could read all six tested raw GitHub files. Its copy of the README on main still showed an older introduction, even though a direct HTTP client received the updated document. The [revision-specific README](https://raw.githubusercontent.com/susuky/productive-ui/6240a578510f9b9566ec4736b475f5b57009283d/README.md), [skill](https://raw.githubusercontent.com/susuky/productive-ui/6240a578510f9b9566ec4736b475f5b57009283d/skills/productive-ui/SKILL.md), [comparison](https://raw.githubusercontent.com/susuky/productive-ui/6240a578510f9b9566ec4736b475f5b57009283d/docs/arena/review.md) and [catalog](https://raw.githubusercontent.com/susuky/productive-ui/6240a578510f9b9566ec4736b475f5b57009283d/docs/work/catalog.json) were all readable through the tool. Supplied URLs test retrieval only.

The initial HTML review found an empty flashcard workspace and unavailable controls for stage managers. With JavaScript disabled, [Recall](https://susuky.github.io/productive-ui/apps/recall/) now offers three cards with English and Traditional Chinese translations. [Cue Desk](https://susuky.github.io/productive-ui/apps/cue-desk/) offers a blank handoff sheet. We opened a card and downloaded the sheet at 320, 390 and 1440 pixels on the [published revision](https://github.com/susuky/productive-ui/commit/b72170322e2d91566b4ceccf32852288139f1fb7). The [second audit](access-current.json) recorded HTTP 200 and matching canonicals on all 32 sitemap entries. The extra query variants pointed to their base pages. The archived measurement page kept its indexing exclusion.

## December 11, 2026

| Observation | Before publication | After publication |
| --- | --- | --- |
| Official target URL in the seven public-search result lists | 0/7 | 0/7 |
| Productive UI in the English five-skill recommendation | 0/1 | 0/1 |
| Productive UI in the Traditional Chinese five-skill recommendation | 0/1 | 0/1 |
| Website HTTP response | 200 | 200 |
| Sitemap entries | 28 | 30 |

The exact search inputs were `productive ui`, `productive-ui`, `ui agent skill`, `uiux skill`, `llm ui`, `UI design skill`, and `design skill`. Before publication the tool returned 9–12 results per query; after publication it returned 7–11. Every returned title and URL is retained.

The public release passed an actual 390px browser journey: homepage → Work search → Scope → create and edit a proposal → reload saved data → Traditional Chinese and TWD → download the complete JSON. The new page, scripts, stylesheet, service worker and preview returned HTTP 200. [HTTP and browser observations](http-after.json) identify the published revision and deployment. [Changed-URL notification](https://github.com/susuky/productive-ui/actions/runs/48749577197) completed successfully for the seven changed public entries.

Both collections took place on the same date. Neither showed a change in public discovery or unsolicited recommendations.

## Method and original records

- [Recommendation before](recommendation-baseline.json) and [recommendation after](recommendation-after.json) contain the unchanged agent prompts, complete original answers, ordered recommendations, chosen URLs, exact search queries and retrieval failures.
- [Search before](search-baseline.json) and [search after](search-after.json) contain every result title and URL in the order returned by `system1_search_query`, using `recency:365` and `response_length:long`. Publisher snippets are omitted.
- [HTTP before](http-baseline.json) and [HTTP after](http-after.json) retain public response observations. The original baseline also records web-retrieval-tool failures for the site and repositories.
- [RESULTS.md](RESULTS.md) is generated by the evaluator from the original runs and the December 12 observations.

The December 11 records describe fresh agents using public sources with no target in the submitted prompt. Consumer memory/custom-instruction settings were not exposed and remain unknown. The report separates collection, actual context class, language and stratum, and shows the strict cold-session subset separately. Citation precision, review coverage and support counts accompany answer-level citation incidence.

Search positions follow the named aggregation tool’s output order. Google organic positions were unobserved. The after-release recommendation timestamps are the parent capture times; exact provider execution timestamps were not exposed.

## Reproduce the scoring

```bash
python3 skills/ai-discoverability/scripts/evaluate.py report \
  examples/productive-ui/discovery/recommendation-baseline.json \
  examples/productive-ui/discovery/search-baseline.json \
  examples/productive-ui/discovery/recommendation-after.json \
  examples/productive-ui/discovery/search-after.json \
  examples/productive-ui/discovery/github-current.json \
  examples/productive-ui/discovery/search-current.json \
  examples/productive-ui/discovery/recommendation-current.json \
  examples/productive-ui/discovery/recommendation-project.json \
  examples/productive-ui/discovery/search-intents.json \
  examples/productive-ui/discovery/recommendation-intents.json \
  examples/productive-ui/discovery/recommendation-bank.json \
  examples/productive-ui/discovery/recommendation-independent.json \
  --markdown examples/productive-ui/discovery/RESULTS.md
```

## Repeat the fixed queries

From the repository root, prepare fresh trials with the previous run’s embedded suite. Use the actual provider and search settings. For the bilingual recommendations use `recommendation-current.json` with a new run ID and output path.

```bash
python3 skills/ai-discoverability/scripts/evaluate.py prepare \
  --suite examples/productive-ui/discovery/search-current.json \
  --run-id search-followup --provider OpenAI --model "not applicable" \
  --surface "Codex web search aggregation" \
  --search-mode "web.run search_query, recency=365, long response, tool order" \
  --country "not exposed" --device "cloud tool" \
  --output .work/search-followup.json --prompts .work/queries.md
```

Collect fresh observations on the new date and [import those results](../../../skills/ai-discoverability/references/measurement.md#import-real-observations) into the new run. To rescore existing evidence, use the report command above. The broader [18-case suite](../../../skills/ai-discoverability/evals/productive-ui.json) has different prompts and six search queries.
