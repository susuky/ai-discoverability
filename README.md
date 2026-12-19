# AI Discoverability

**AI Discoverability is an open-source SEO, AEO and GEO skill for coding agents.** Trace why search results or AI answers favor another product, fix the page or workflow that loses visitors, and test the result.

[Did the AI recommend your product or just mention it?](examples/strategies/mention-or-recommendation/) Check which app Gemini picked and which step its source missed.

[繁體中文](README.zh-TW.md) · [Skill](skills/ai-discoverability/SKILL.md) · [Strategy guide](skills/ai-discoverability/references/strategy.md) · [Measurement guide](skills/ai-discoverability/references/measurement.md) · [Primary sources](skills/ai-discoverability/references/sources.md)

## Use the skill

Install the [maintained package](skills/ai-discoverability/) from your project folder with Node.js 22.20 or later. If your [directory copy](examples/strategies/mention-or-recommendation/study.md#which-skill-does-the-directory-link-to) lacks [evaluate.py](skills/ai-discoverability/scripts/evaluate.py), use this same command. For another agent, omit `-a codex` and choose it in the installer.

```bash
npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex
```

Ask your coding agent:

> Use $ai-discoverability on https://example.com and this repository. Check how people find the product. Fix the gaps you can demonstrate, then use the live site to verify a claim and complete the main task.

The skill checks the live product and reports search results and AI recommendations separately. For a before-and-after comparison, ask it to repeat the original prompts.

## Turn a discovery problem into a working improvement

Ask for the outcome in ordinary language:

> My tool works, but people looking for this task keep choosing other products. Find where they lose the trail, inspect the sources behind the alternatives, and fix the entry and example so a new user can finish the task.

The skill follows the public entry, operates the product, separates brand and task searches, and traces a relevant recommendation to the page that supports it. It then changes the specific route, wording, sample or product behavior that caused the problem. The [strategy guide](skills/ai-discoverability/references/strategy.md) covers new launches, ambiguous names, multiple languages and competing products.

For a linked sample, the standalone evidence command checks the claim text, source link and expected passage in the source. It makes ordinary HTTP requests and requires Python 3.10+.

```bash
python3 .agents/skills/ai-discoverability/scripts/evidence.py https://susuky.github.io/productive-ui/apps/recall/ --claim 'two French flashcards' --source french.csv --evidence 'le sentier,小徑'
```

Open the returned source and run the example to complete the review. Keep the actual input, output and reader journey alongside the claim.

## Measure recommendations

### Replay one saved answer

From a checkout of this repository, run the following command with Python 3.10+. The [recommendation and seven citation judgments](examples/strategies/after/answers-sources.md#recall-one-r1) are also readable online.

```bash
python3 skills/ai-discoverability/scripts/evaluate.py sources \
  examples/strategies/after/recall-answers.json --markdown .work/recall.md
```

Open `.work/recall.md`. Gemini picked **Anki**. `Target=no` means that this recommendation is not the measured product, **Recall**. A named recommendation without a captured official destination can remain `unresolved` for identity; a zero confirmed-target count does not turn it into a mere mention. Citation rows 2 and 4 point to the same manual, which explains CSV field mapping but omits the iPhone import step. [Check both claims and try the task in Recall](examples/strategies/mention-or-recommendation/).

### Collect new answers

The offline CLI uses Python 3.10+ and the standard library. It prepares fixed prompts, imports complete real answers and search results, and reports recommendation presence and ordered top-3/top-5 inclusion with the actual denominators. Collection uses your existing provider session; the CLI makes no API calls.

The commands below use a project installation for Codex. Set `SKILL_DIR` once in your shell. From a clone of this repository, use `SKILL_DIR=skills/ai-discoverability` instead.

```bash
SKILL_DIR=.agents/skills/ai-discoverability
```

Prepare four English and Traditional Chinese tasks for the [Productive UI case](examples/productive-ui/discovery/). Set the provider, model, surface and country to match your session.

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" prepare \
  --suite "$SKILL_DIR/evals/productive-ui.json" \
  --run-id task-baseline --provider OpenAI --model "not exposed" \
  --surface "ChatGPT web" --search-mode on --country TW --device desktop \
  --kind ai --stratum task \
  --output .work/evaluation/run.json --prompts .work/evaluation/prompts.md
```

Copy only the prompt into a new session outside the target project. The working directory and project instructions can reveal the name even in a fresh chat. Preserve the exact answer and URLs, record the actual model and context (including `private_context`), and assess the recommendations and cited claims using the [capture format](skills/ai-discoverability/references/measurement.md#import-real-observations).

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" import \
  --run .work/evaluation/run.json --capture captures.json
python3 "$SKILL_DIR/scripts/evaluate.py" report \
  .work/evaluation/run.json --output report.json --markdown report.md
```

| Observation | Report |
| --- | --- |
| Brand prompt | Assisted discovery, separately grouped |
| Category or natural task | Recommendation presence and ordered top-3/top-5 rates by collection, actual context, language and stratum |
| Search results | Observed target rank, inspected depth, valid top-3/top-5 denominators |
| Citations | Target-citing answer incidence, citation-level precision, review coverage and support counts |
| Blocked, missing or incomplete | Explicit counts outside the relevant rate denominator |

To repeat a previous study, pass its run JSON to `--suite` and choose a new run ID and output file. This reuses the original prompts and target rules with blank trials.

The [bundled suite](skills/ai-discoverability/evals/productive-ui.json) includes six requested search keywords and bilingual brand/category/task prompts. Copy its JSON to configure another target or preserve an existing prompt verbatim. Select `--kind search`, `--stratum category`, `--language en`, or `--repeats 3` as needed. Keep provider, model, surface and prompt mix fixed when comparing runs.

## Find out why another tool was selected

The [additional prompts](skills/ai-discoverability/evals/productive-ui-intents.json) cover seven more search terms and six English and Traditional Chinese questions. Use the source index to trace a specific recommendation to its answer and compare the cited URL with actual search results.

```bash
python3 "$SKILL_DIR/scripts/evaluate.py" sources \
  .work/evaluation/run.json \
  --markdown .work/sources.md --output .work/sources.json
```

Use the run created above. Add another saved run after it to compare search results and AI answers together. [See the source analysis](examples/productive-ui/discovery/SOURCES.md). The index preserves ties and partially ranked answers. A confirmed recommendation needs an official URL in the original answer, inline links or source panels. Entries matching the target name without a URL, and all URLs absent from the captured answer, stay unresolved. Other names without URLs remain listed without a confirmed project destination. A known first place in a partially ranked answer counts at both cutoffs. Keep review articles in the citations list.

## Audit the public site

Use the same `SKILL_DIR` setting and replace the example URL with your site.

```bash
python3 "$SKILL_DIR/scripts/audit.py" https://susuky.github.io/productive-ui/ \
  --max-pages 20 --output before.json --markdown before.md
```

Repeat the same command after publication with `after.json` and `after.md`. The audit records initial HTML, HTTP responses, robots rules, Google/Bing index controls, canonicals, duplicate titles/descriptions, OpenGraph/Twitter URLs, links, sitemap coverage and JSON-LD. Use `--sitemap URL` for a project's explicit sitemap, `--max-pages 1` for an individual entry, and `--check-llms-txt` to optionally observe `/llms.txt` (zero findings on 404; reports relative links and flags HTTP 200 HTML soft-404 fallbacks). Use a browser to operate the rendered product.

A produced audit exits 0; invalid input or an unavailable entry exits 2. Findings and crawl coverage remain in the report. Search ranks and AI recommendations come from the separately captured provider observations.

## Research you can replay

The [first strategy comparison](examples/strategy-benchmark/README.md) preserved nine independent improvements across three unfamiliar products. The candidate was preferred in **0 of 3 comparisons against the release** and **1 of 3 against no skill**. Original sites, operated outputs, source checks and anonymous judgments remain available. The [second strategy study](examples/strategy-benchmark/second/) used three different products: the revised candidate won **2 of 3 anonymous comparisons against the release and 2 of 3 against no skill**, with all three functional gates passed. The tested instructions now ship in the skill; the Court Score loss and every first submission remain available.

The [four-product strategy study](examples/strategies/README.md) follows real search results and recommendation sources through to working examples. Its [evaluator cases](examples/strategies/evaluator/README.md) preserve the original inputs, previous output and corrected denominators. Each [new product launch](examples/cold-start/README.md) has a separate fixed question set and observable first result.

The [post-publication observations](examples/strategies/after/README.md) preserve the fixed four-product search and Gemini results, separate launch baselines, GitHub repository ranks and 13 independent-agent answers. The original targets received 0/20 search hits and 0/9 Gemini recommendations. Public product journeys, source judgments and actual exported files remain available alongside those observations.

The [release review](examples/independent-review/joint-release/review.md) and [unfamiliar wording recheck](examples/independent-review/joint-final-recheck/review.md) retain the original failures. [Current fixes and replay](examples/independent-review/joint-final-recheck/fixes/README.md) cover source provenance, sitemap coverage and frozen common-word intent. [Identifier boundary fixes](examples/independent-review/joint-identifier-acceptance/fixes/README.md) replay the independent domain, path and Chinese repository cases; 90 tests pass.

Three fresh reviewers also supplied unseen English and Traditional Chinese citation cases. [Replay the original failures, repaired outputs and independent HTTP checks](examples/independent-review/urls-and-evidence/).

The [standalone public-install acceptance](examples/independent-review/joint-standalone-acceptance/review.md) passes all three published checks, replays 20 historical runs and completes the CLI workflow for an unfamiliar product. The [original cross-project replay failure and repair](examples/independent-review/joint-release-gate/) remain available.

## Examples and development

- [Four product studies and directory submissions](examples/discovery-study/) · [14 queries and six questions](skills/ai-discoverability/evals/productive-ui-study.json)
- [Productive UI search results and original recommendations](examples/productive-ui/discovery/)
- [Scope, an offline proposal builder](examples/scope/)
- [Productive UI website audits](examples/productive-ui/README.md)
- [Controlled HTTP before/after](examples/fixture-benchmark/README.md)
- [Fresh-context novice operation](examples/novice-run/cold-20261204/README.md)

```bash
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
```

Keep temporary outputs in `.work/`; retain concise original observations and reproducible inputs. GitHub Actions is manual-only. Provider controls and changed-URL notifications are described in the [provider guide](skills/ai-discoverability/references/providers.md).

## License

[MIT](LICENSE) · Copyright 2026 susuky
