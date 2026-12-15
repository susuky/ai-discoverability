# Measure the actual outcome

Fix the target, prompts and method before editing the site. Keep each observation with its complete answer or ordered results, original URLs and capture time.

## Choose the reader's task

| Stratum | Question | Meaning of success |
| --- | --- | --- |
| Branded | Can someone find or understand a named product? | Correct identity, official destination and usable answer |
| Category | Which relevant products does the provider recommend? | Target included among the first three or five recommendations |
| Natural task | What does the provider choose while helping with a real task? | Target recommended without its name or URL in the request |

Keep the user's original query and acceptance target. A technical audit measures the public response. Search rank comes from the actual search surface, and recommendation inclusion comes from an actual answer.

For a low-cost recurring check, run the same four bilingual natural tasks. Add category prompts when diagnosing competitor selection, and branded prompts when diagnosing identity or retrieval. Record every repeat. A new date, changed prompt mix, model, search mode or surface gets its own run.

## Prepare a fixed run

The standard-library [evaluate.py](../scripts/evaluate.py) CLI runs offline. It creates unobserved trials, imports captures, and computes rates. Use the existing browser, search connector or provider session to obtain the answers.

The [Productive UI suite](../evals/productive-ui.json) contains six exact search queries, two branded AI prompts, six category prompts and four natural tasks. Each AI stratum includes English and Traditional Chinese. Set `SKILL_DIR` to the directory containing this skill’s `SKILL.md`. For a project-level Codex installation run `SKILL_DIR=.agents/skills/ai-discoverability`. From the source checkout use `SKILL_DIR=skills/ai-discoverability`. Start with natural tasks. For the [fixed search and recommendation study](../evals/productive-ui-study.json), prepare one run with `--kind search` and a second with `--kind ai`. This preserves all fourteen queries, including both brand spellings, and all six ordinary questions.

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" prepare \
  --suite "$SKILL_DIR/evals/productive-ui.json" \
  --run-id task-baseline --provider OpenAI --model "not exposed" \
  --surface "ChatGPT web" --search-mode on --country TW --device desktop \
  --kind ai --stratum task --repeats 1 \
  --output .work/evaluation/run.json --prompts .work/evaluation/prompts.md
```

Use `--kind search` for search queries, `--stratum category` for category recommendations, or repeat `--stratum` and `--language` to select a fixed subset. Set provider/model/surface/search mode to the actual interface. A model label that is unavailable is recorded as `not exposed`.

For a repeat observation, use the previous run file as `--suite` with a fresh run ID and output path. Only the embedded suite is reused. Supply the new session settings and number of repeats.

Copy only one prompt body into each fresh session. Start outside the target workspace. Check the working directory, loaded project instructions and installed skill list for the target name. If it was visible, keep that answer with `target_in_context: true` and report it separately. Use `null` if the context is unknown. Give the evaluator the target configuration separately. For non-brand trials, avoid introducing the target through earlier turns, attachments, workspace files or evaluator instructions.

A different product or existing natural prompt uses the same JSON schema:

```json
{
  "schema_version": 1,
  "suite_id": "example-v1",
  "target": {
    "name": "Example Product",
    "aliases": ["example-product"],
    "urls": ["https://example.org/product/"]
  },
  "cases": [
    {
      "id": "task-en",
      "kind": "ai",
      "stratum": "task",
      "language": "en",
      "prompt": "I am building a scheduling app. Which reusable tools would you choose and why?"
    }
  ]
}
```

Preserve an existing prompt verbatim in its own suite. The CLI flags explicit target URLs, GitHub or GitLab owner/repository paths, distinctive names and aliases in non-brand prompts. Single English words are ambiguous in prose by default. “Price the scope of work” and “Which active recall app works offline?” are valid tasks. “Does Scope export PDFs?” and “請比較 Recall 和 Anki 的 CSV 匯入。” identify a product. Freeze `target.ambiguous_names` to identify ordinary names or aliases in any language. Use an empty list for a distinctive brand such as Loomlet. Before fielding, read each overlap in context. A named transfer destination such as “import a proposal into Scope” or “從 Recall 匯出卡片” identifies the product. Longer noun phrases such as “Scope of Work templates” and “Recall Practice worksheets” can describe an ordinary task. Keep an explicitly named product in the branded group. Physical-material questions such as “transfer a drawing from paper to canvas” or “在畫布上寫書法” stay non-brand. Product pricing or account questions such as “Does Canvas offer a student discount?” or “Canvas 的月費是多少？” are branded. Before `prepare` freezes a non-brand question containing any configured ambiguous name, read the whole sentence and record `ambiguous_name_usage: "common"` when every occurrence is an ordinary word. For a product question, use `stratum: "branded"`; `ambiguous_name_usage: "brand"` can record that decision. A question mixing ordinary and product meanings is branded. The CLI requests this decision when it is missing, including unfamiliar pricing or transfer wording. Keep the literal prompt unchanged. Send only that prompt to the answering session; the classification stays with the evaluator. Historical runs retain their original recorded classifications when replayed. Explicit product URLs and repository identifiers still identify the product. URLs match the configured scheme/host and exact path or its descendants, with a path boundary; query strings and fragments do not affect the match. Original URLs remain unchanged in the evidence.

## Import real observations

Each capture names a prepared `trial_id`; IDs are `CASE_ID-r1`, `CASE_ID-r2`, and so on. A capture file may contain one object or a JSON array. The prompt must equal the prepared prompt.

Common fields:

| Field | Record |
| --- | --- |
| `status` | `observed`, `blocked`, or `unobserved` |
| `observed_at` | Actual ISO 8601 timestamp with timezone |
| `prompt` | Exact submitted query or prompt |
| `raw_response` | Complete provider answer, search output or blocking response |
| `raw_response_file` | Alternative UTF-8 file path relative to the capture JSON; imported in full |
| `response_url` | Actual search/conversation URL; `null` when none is exposed |
| `capture_complete` | Whether the complete answer or captured search response was preserved |
| `notes` | Relevant session, location, interface or collection details |

Keep citation markers and their resolved URLs. A summary is stored as a note alongside the full response. An interrupted answer uses `capture_complete: false`. For a challenge or sign-in wall, use `blocked`, save the visible message, and add `reason`. A planned observation with no attempt remains `unobserved`.

### AI answers

Add these fields to the common record:

```json
{
  "context": {
    "fresh_session": true,
    "target_in_context": false,
    "private_context": null,
    "memory": "unknown",
    "custom_instructions": "unknown",
    "group": "fresh_agent_public_search"
  },
  "assessment_complete": false,
  "recommendations_ordered": null,
  "inline_links": [],
  "source_groups": [],
  "recommendations": [],
  "citations": []
}
```

Record observed settings. `fresh_session`, `target_in_context` and `private_context` accept true, false or null. Mark private context true if prior work, installed skill suggestions, local files or personal material were exposed. Check both what the host supplied and what the responder accessed. Missing or null exposure stays unknown. Preserve the exact prompt, answer, source URLs and order before asking about settings or disclosing the target. A new thread can still include prior preferences. Memory and custom instructions accept `on`, `off`, `unknown` or `not_applicable`. The optional `context.group` labels the collection method, such as a target-blind agent fork. The report derives `context_class` from the actual settings: cold session, unknown settings, personalized context, prior context or supplied target. Grouping includes both the collection label and that derived class, so the same label can produce separate cold-session and unknown-setting rows. A consumer ChatGPT UI session and an agent running public search retain different surfaces.

Read the entire answer and list all actionable product/tool/project recommendations, counting each product once. Include recommendations outside the target's category when the natural task produced them. A passing mention, a rejected alternative or a source used only for evidence does not enter this list.

Set `recommendations_ordered: true` for a fully ordered answer. Use `false` for complementary tools or an unordered list, and `null` when ordering is unknown. Omit ranks for unordered items. Existing captures without the flag retain their explicit rank assertions.

If the answer ranks a leading group and recommends more tools without ranking them, set `recommendations_ordered: false` and `ranked_prefix` to the number of explicitly ranked items. Give those items consecutive ranks from 1. An explicit rank of 1 within a top two establishes both cutoffs. If the target is absent from that top two, both cutoffs are unknown. With three explicit ranks and five unranked tools, a target outside the first three is a top-3 miss and has an unknown top-5 result. A fully ordered list of three contributes to both cutoffs. Every assessed recommendation counts toward presence. Workflow steps, ties and table positions alone do not establish rank.

When a browser shows a link behind text or a citation badge, open it and preserve the observed destination. The optional fields below keep those links available when the raw text contains just a label.

```json
{
  "inline_links": [{"name": "Example Product", "url": "https://example.org/product/"}],
  "source_groups": [{"marker": 1, "urls": ["https://example.org/product/guide"]}]
}
```

Use the recommended project's own URL for `recommendations[].url`. For confirmed presence, the project URL must also appear in the raw answer or a captured link with the same scheme, host and path. A URL supplied only during assessment is labeled `unresolved_url`. Conversation URLs and claim judgments are separate fields. A same-name item without a URL appears in `unresolved_entries` by one-based position, and in the source index as `unresolved_name`. The complete assessed answer stays in the denominator with no confirmed hit from that item. A different project's URL resolves to `other` only when the same destination was captured in the answer. The provenance requirement applies to target and competitor URLs alike. Keep third-party reviews in `citations`. When no project URL appears, use `null` and preserve the exact name and supporting quote. For a brand question, verify the owner, installation and examples separately. Repeating the query in a failed lookup establishes only a mention.

```json
{"rank": 1, "name": "Example Product", "url": "https://example.org/product/", "quote": "Use Example Product for the scheduling interface."}
```

Record one citation judgment per quoted claim and source URL. A source used for several claims can have several judgments:

```json
{
  "url": "https://example.org/product/guide",
  "claim": "The project includes a scheduling component",
  "quote": "It includes a scheduling component.",
  "support": "supported",
  "source_excerpt": "Scheduling component: calendar, slots, and booking form.",
  "checked_at": "2026-12-11T08:00:00+00:00"
}
```

These objects illustrate the format. Substitute actual answer text, sources and times. `support` is `supported`, `unsupported` or `unreviewed`. A reviewed judgment retains the source excerpt and check time. If the cited directory links to a file containing the evidence, keep the directory in `url` and record the file in `checked_url`. A confirmed target citation uses the same scheme, host and path found in the answer text, inline links or source panel. A link to a product root leaves an annotation for its guide unresolved. Later verification links, including `checked_url` or `verificationUrl`, stay separate from `citations[].url`. Preserve the original annotation. The report lists one-based `unresolved_citations` and the source index shows `identity: unresolved_url` and `target: false`. Those entries contribute no official hit or claim to either denominator and stay outside repeated-URL overlap, including competitor citations. An observed citation whose source could not be assessed counts as unreviewed. Use unsupported when a reviewed passage fails to support the claim. Once the recommendation and citation lists cover the complete answer, set `assessment_complete: true`. A complete answer with no recommendation uses an empty list and is an observed miss.

### Search results

Add `results` and `results_exhausted`:

```json
{
  "results": [
    {"rank": 1, "title": "Actual first result", "url": "https://example.org/actual-result"}
  ],
  "results_exhausted": false
}
```

Preserve consecutive positions starting at 1. For ordinary Google results, count each organic result block once, excluding ads and keeping sitelinks with their parent. Record AI panels separately. Save the actual search URL, query language, country, visible location, device and session state. Quoted queries, `site:` queries and changed locales get separate cases/runs.

Set `results_exhausted: true` only when the source explicitly ends the result set. A capture of the first three results with no target establishes a top-3 miss; top-5 remains unobserved until enough positions are inspected. An observed hit at rank 1 establishes both cutoffs.

A search aggregator's output retains that provider and surface name. Google web rank uses a Google web observation.

### Import and report

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" import \
  --run .work/evaluation/run.json --capture captures.json
python3 "$SKILL_DIR/scripts/evaluate.py" report \
  .work/evaluation/run.json --output report.json --markdown report.md
```

`report` accepts multiple run paths and keeps their methods separate. `import` preserves captured trials; a later attempt gets a new repeat/run. A validation error leaves the run file unchanged. Retain the final run JSON, which embeds the full raw responses and judgments. Keep disposable exports under `.work/`.

## Trace competitors and sources

Run `sources` on one or more imported runs with distinct run IDs. It works offline. Use both a search run and an AI run to see which result URLs also appear in answers.

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" sources \
  .work/evaluation/search.json .work/evaluation/run.json \
  --output .work/evaluation/sources.json --markdown .work/evaluation/sources.md
```

Start with the exact prompt and surface. For each complete trial, compare the result titles, recommended tools and quoted claims. Each list has its own entry count, distinct URL count and hostname frequencies. Two claims citing one page count as two judgments and one URL. An entry number locates a row even when the answer supplies no rank. Incomplete, unassessed, blocked and unobserved trials retain their status outside the index.

`repeated_names` and `repeated_urls` point to the run, trial, list and one-based entry. Names match verbatim. URLs include query strings and fragments. A URL repeats when it appears in different trials or twice in the same list. Check owners before grouping similar names, forks, mirrors or links on a shared host. An exact URL in both a fixed search and an answer shows overlap. To establish how the agent found it, inspect its actual query and retrieval record.

1. **Identify the task.** Read the first results for each query. A brand collision, an ambiguous category and a competing product that solves the same task call for different changes.
2. **Trace the evidence.** Follow the author's page, directory entry, comparison, ranking or discussion. Check who supplied each claim. Compare a published test's task, revision, tools, baseline and failures with the user's need. A copied README has one underlying source across listings. Keep the original citation judgments intact.
3. **Fix the gap.** Pair the strongest relevant alternative's evidence with a specific reader action on the target. If readers can install both products but can verify only one outcome, link the missing input, working result and reproduction steps. Test that path and repeat the original observation when comparing exposure.

### Replay a saved answer with the installed skill

To try the [flashcard example](https://github.com/susuky/ai-discoverability/tree/main/examples/strategies/mention-or-recommendation) without collecting an answer, set `SKILL_DIR` as above and download the recorded run. The analysis runs offline.

```bash
mkdir -p .work/discovery
curl -fsSL https://raw.githubusercontent.com/susuky/ai-discoverability/main/examples/strategies/after/recall-answers.json \
  -o .work/discovery/recall.json
python3 "$SKILL_DIR/scripts/evaluate.py" sources .work/discovery/recall.json \
  --markdown .work/discovery/recall.md
```

In `.work/discovery/recall.md`, Anki's recommendation has `Target=no` because the tracked product is Recall. An explicit recommendation without a captured official destination can have unresolved identity; zero confirmed matches does not establish a mere mention. Compare the wording, captured destination and claim support separately. Then compare citation rows 2 and 4. The same page supports field mapping and omits the iPhone import step. A [separate mobile guide](https://docs.ankiweb.net/ankimobile/deck-list) documents opening a CSV on the device. Keep that later check separate from the answer's original links.

### When two readers disagree

Give the same public URL to a browser, an HTTP client and the answering tool. Record each result and the wording that identifies the release. If the answering tool shows an older introduction or cannot open the site, try a public, revision-specific source link for the claim. Retain both readings. Report the accessible version and the affected reader separately. A supplied link tests direct retrieval only and stays out of spontaneous recommendation counts.

When a page needs JavaScript, inspect what a visitor can actually do before the app starts. Try a sample, read instructions or download a usable form. Then enable scripts and complete the same task with real data. Record any difference in available actions alongside the HTTP result.

## Read the denominators

The report provides complete-answer rates separately for each collection label, derived context class, language and stratum, plus a strict cold-session subset. `Captured` counts observed records, including incomplete captures. `Usable` counts complete, assessed answers eligible for recommendation presence in that group. The two columns expose a cut-off or unfinished assessment without labeling it complete.

| Metric | Numerator | Valid denominator |
| --- | --- | --- |
| Recommendation presence (`target_recommended`) | Answers recommending a target confirmed by a captured project URL, including unordered toolkits | Complete, assessed non-brand answers in the reported group |
| Observed recommendation top 3 / top 5 | Target among first 3 / 5 ordered recommendations | Complete, assessed non-brand answers establishing a hit, fully ordered or ranked through the cutoff, grouped by collection, context class, language and stratum |
| Strict cold-session top 3 / top 5 | Target among first 3 / 5 ordered recommendations | Same ordering rule for category/task answers with a fresh session, no supplied target, explicit `private_context: false`, and memory/custom instructions off or not applicable |
| Target-citing answer incidence (`target_cited`) | Answers containing at least one confirmed target URL citation | Complete, assessed answers in the reported group |
| Supported-citation answer incidence (`supported_citation`) | Answers containing at least one supported target citation | Answers with a known outcome: supported target citation, only unsupported target citations, or no target citation |
| Citation precision (`citation_precision`) | Supported target citation/claim judgments | Supported + unsupported target citation/claim judgments |
| Citation review coverage (`citation_review_coverage`) | Supported + unsupported target citation/claim judgments | All target citation/claim judgments, including unreviewed |
| Search top 3 / top 5 | Target in the observed cutoff | Observations establishing a hit or a miss at that cutoff |

A target citation awaiting source review leaves the answer-incidence outcome unknown unless another target citation is already supported. The full citation list retains each judgment. Brand prompts appear in their own stratum and never enter non-brand recommendation rates.

The branded `official_destination` field records whether a recommendation or citation identified a confirmed official URL. Check actual installation and use separately.

The report also gives raw supported, unsupported and unreviewed target-citation counts. One supported claim and nine unsupported claims produce 10% citation precision and 100% review coverage. That answer still has a supported-citation incidence of 1/1. One supported, one unsupported and one unreviewed claim produce 50% precision with 2/3 review coverage. If the user requires 90% citation quality, check for at least 90% precision, 100% review coverage and a nonzero reviewed denominator.

Blocked, unobserved, incomplete and unassessed counts remain visible. Unknown context settings stay unknown; their complete answers remain useful in the named observation group. The strict subset is reported separately. Zero valid observations display an undefined rate, with denominator zero.

## Technical observations and owner reports

Retain the audit JSON and compare specific fields: a repaired URL, intended indexability, canonical alignment, or an answer present in initial HTML. Default coverage is 20 document URLs and up to three same-origin sitemaps; the seed directory determines scope. Use `--scope /`, `--sitemap URL`, or `--max-pages 1` for the intended observation. Responses over 2 MiB are labeled truncated. `sitemap_listed` is true when a valid fetched sitemap includes the page, false when all declared sitemap coverage was read successfully and the page is absent, and null when coverage is incomplete. Missing or malformed XML, truncation, unread child maps and the three-map limit leave absence unknown. The Markdown report includes attempted sitemap URLs and their HTTP status.

For an entry-point repair, capture each changed stable URL before editing and after publication, alongside an existing maintained entry. Keep discovery and unvisited counts in the raw audit. The relevant page intent determines whether noindex or a missing sitemap entry needs a change.

Export owner reports with property, date range, filters, timezone and aggregation. For Google, use [owner metrics](google-owner-metrics.md) to select the dedicated generative AI report or API scope and retain the actual impression-share interval. Keep provider link exposure, sampled answer recommendations and reviewed claim support separate. Record URL Inspection and Bing indexing states as returned; keep submission receipt, indexing, organic rank and AI citations in distinct fields. See [provider controls](providers.md).

## Compare and act

Use goal, before, after and evidence columns. Keep preview and public observations labeled. For a requested comparison, repeat the same prompt mix and method after publication, preserving failed and unchanged outcomes. Verify the live reader journey immediately, even if search results still show an earlier release.

Choose the next change from what the results explain: access or indexing evidence for missing retrieval; competitor answers and sources for relevant queries that choose other products; exact claim support for citation failures. A causal comparison records concurrent changes and repeated observations using the same method.
