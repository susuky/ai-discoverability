# How we chose a first example for AI Discoverability

**December 15, 2026 UTC.** The candidate lets a reader [inspect an answer and its sources](README.md) before collecting any data. We also traced a real path through a third-party directory where two similarly named entries led to copies that could not run this example.

## What appeared in search?

We looked for [susuky/ai-discoverability](https://github.com/susuky/ai-discoverability) and its subpages on GitHub. The [ordered titles, destinations, request times and settings](search.json) cover every returned position. The three exploratory searches used ChatGPT public search aggregation, `system1_search_query`, one unquoted query per call, 365 days and long responses.

| Exact input | Rows | Where the first result led |
| --- | ---: | --- |
| `ai discoverability` | 10 | [Nyman Media](https://www.nyman.media/state-of-ai-discoverability) used the phrase for a study of websites and showed the method behind its findings. |
| `SEO AEO GEO skill AI search visibility audit GitHub agent skills` | 12 | [RankXAI](https://github.com/rankxai/seo-geo-skills) paired an install with a direct command and sample output. [B12Labs](https://github.com/B12Labs/skills/blob/main/skills/agentic-seo/SKILL.md) at position 2 mapped commands to jobs. |
| `How can I check whether AI answers recommend my product or just mention its name?` | 12 | [PromptScout](https://www.promptscout.app/guides/how-to-check-if-ai-recommends-your-brand) showed a dated answer with labels, then linked to a [check beginning with a website](https://www.promptscout.app/get-started). We inspected the entry without submitting a domain. |

These three queries returned **0/3 official hits**, **0/3 top three** and **0/3 top five**. All 34 rows are retained. The service did not declare exhaustion, so exact ranks are unknown for all three. The probes cover this repository only. The historical Productive UI questions, Google rankings and consumer AI answers have independent records.

## Which skill does the directory link to?

An extra search with the owner supplied, `susuky ai-discoverability GitHub`, returned six rows. The repository was absent, with top three and top five both 0/1 and exact rank unknown. The first result was the [SkillMD author profile](https://skillmd.com/u/susuky). Its search excerpt listed one other skill. Opening that link showed 16 entries, including two for AI Discoverability and 13 for Productive UI. Direct HTTP returned the same 16 destinations.

We inspected the source links in four entries. The two products illustrate different mistakes a user could make when choosing a copy.

| Directory entry | Linked source at inspection | What the reader gets |
| --- | --- | --- |
| [AI Discoverability](https://skillmd.com/skills/susuky/ai-discoverability) | [December 6 snapshot](https://github.com/susuky/ai-discoverability/tree/055dfeeb3a922dea5e241b0f5643f16c20666100/skills/ai-discoverability/scripts) | Audit and IndexNow scripts only |
| [AI Discoverability 2](https://skillmd.com/skills/susuky/ai-discoverability-2) | [December 7 snapshot](https://github.com/susuky/ai-discoverability/tree/9c40969c77272a8e3b5a813d519e9f2ac3466202/skills/ai-discoverability/scripts) | Same two scripts |
| [Productive UI](https://skillmd.com/skills/susuky/productive-ui) | [Queue experiment](https://github.com/susuky/productive-ui/tree/2b7998a3cf489ccecf94e2f1c4926685d402f78e/docs/arena/v08/feedback/queue-evolution/installed-skill) | Frozen study input |
| [Productive UI 13](https://skillmd.com/skills/susuky/productive-ui-13) | [Package folder at the same revision](https://github.com/susuky/productive-ui/tree/2b7998a3cf489ccecf94e2f1c4926685d402f78e/skills/productive-ui) | The package source at that revision. [Current installation](https://susuky.github.io/productive-ui/install/) uses the dedicated skill branch. |

For each AI Discoverability source, we extracted the linked revision's skill folder and ran the [same saved answer](../after/recall-answers.json) through `scripts/evaluate.py sources`. Both exited 2 because that file was absent. With the [official install](../../../README.md#use-the-skill) in an empty project, the same command exited 0 and produced seven citation rows across five URLs. This tests the directory's **source destinations**. We did not run its installer. The displayed suffix alone gives no dependable indication of which source to use.

## Why this change?

The [original instructions](https://github.com/susuky/ai-discoverability/blob/d57ea4598508d114bf06e3a7a0afba127c4c7659/README.md#measure-recommendations) prepared four empty trials. Import required the user's own `captures.json`. That is useful for a new measurement. A visitor investigating a single disputed citation first needed an answer to inspect. A saved run also lets someone test whether an installed copy has the required command.

[Google's AI search guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) favors original, useful material. [Bing's reporting guide](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) distinguishes cited pages and sampled retrieval queries from rank. [OpenAI](https://developers.openai.com/api/docs/bots) and [Anthropic](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) distinguish search crawlers, model training and user requests. We reviewed all four on December 15. The observed failure involved the source a person could use. It gave us no reason to change crawler preferences.

## Independent review

The [first reader](../../../research/reviews/mention-or-recommendation/) reproduced the installation, citations and offline handoff, then identified a reporting ambiguity: an explicit recommendation and a confirmed target identity are separate. The English and Traditional Chinese quick starts and the measurement guide now explain `Target=no`, `unresolved` and the confirmed-target count beside the first replay. The [next independent reader](../../../research/reviews/mention-or-recommendation/final-review/) replayed the two target configurations and source claims and approved the revised entry. The evaluator and original observations are unchanged.

## What would change the decision?

- **Usefulness.** A reader should identify the chosen app, explain why citation rows 2 and 4 differ, and reproduce the result without an account or a fresh answer. We ran the English and Traditional Chinese README commands against the published evaluator and recorded inputs. We also tried the local candidate skill in an empty project. The [actual backup](recall-backup.json) came from a 390 × 660 Chromium session after disconnecting the page from the network. A fresh 320 × 568 browser context imported it and retained the revealed card and review count after reload.
- **Discovery.** A direct GET of the GitHub repository returned 200 while the search tool could not open that same supplied URL, its [raw README](https://raw.githubusercontent.com/susuky/ai-discoverability/main/README.md) or the [revision-specific README](https://github.com/susuky/ai-discoverability/blob/d57ea4598508d114bf06e3a7a0afba127c4c7659/README.md). After publication, repeat the three queries and record the owner lookup separately. If official hits stay at zero, the example has not demonstrated a discovery gain on this surface. Check direct retrieval again before attributing the gap to copy or crawl policy.

## First observation after publication

The reviewed example was published in [f831dbb](https://github.com/susuky/ai-discoverability/commit/f831dbb). [Nine public raw files](publication.json), including both quick starts, the revised references, this example and its final independent review, returned HTTP 200. The [same three searches](search-after-publication.json) were requested at 18:59:47 UTC on December 15, using the same engine, 365-day filter, long responses and one query per call. They returned 31 rows: 11 for the name, 9 for the category and 11 for the problem. Official hits, top three and top five remained **0/3**, compared with **0/3** in the earlier 34-row sample. Exact ranks remain unknown.

The example has not demonstrated a discovery gain on this surface. These immediate results do not show whether the newly published material had been indexed. They do show that direct retrieval and useful installation can succeed while the supplied search list still omits the official project. Keep the working example and its measured usability improvement; use subsequent independent observations to test discovery. The separate owner-hint lookup and the fixed 14 + 6 query suites are unchanged.
