# AI Discoverability

Measure whether people and AI find and recommend your product. Use the observations to improve the existing website and repository.

[繁體中文](README.zh-TW.md) · [Skill](skills/ai-discoverability/SKILL.md) · [Measurement guide](skills/ai-discoverability/references/measurement.md) · [Primary sources](skills/ai-discoverability/references/sources.md)

## Use the skill

Run this in your project with Node.js 22.20 or later. For another agent, omit `-a codex` and choose it in the installer.

```bash
npx skills add susuky/ai-discoverability --skill ai-discoverability -a codex
```

Ask your coding agent:

> Use $ai-discoverability on https://example.com and this repository. Check how people find the product. Fix the gaps you can demonstrate, then use the live site to verify a claim and complete the main task.

The skill checks the live product and reports search results and AI recommendations separately. For a before-and-after comparison, ask it to repeat the original prompts.

## Measure recommendations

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
python3 skills/ai-discoverability/scripts/evaluate.py sources \
  examples/productive-ui/discovery/search-intents.json \
  examples/productive-ui/discovery/recommendation-intents.json \
  --markdown .work/sources.md --output .work/sources.json
```

[See the source analysis](examples/productive-ui/discovery/SOURCES.md). The index preserves ties and partially ranked answers. A confirmed recommendation needs an official URL in the original answer, inline links or source panels. Name-only and unobserved URLs stay unresolved in the assessed sample. A known first place in a partially ranked answer counts at both cutoffs. Keep review articles in the citations list.

## Audit the public site

Use the same `SKILL_DIR` setting and replace the example URL with your site.

```bash
python3 "$SKILL_DIR/scripts/audit.py" https://susuky.github.io/productive-ui/ \
  --max-pages 20 --output before.json --markdown before.md
```

Repeat the same command after publication with `after.json` and `after.md`. The audit records initial HTML, HTTP responses, robots rules, Google/Bing index controls, canonicals, links, sitemap coverage and JSON-LD. Use `--sitemap URL` for a project's explicit sitemap and `--max-pages 1` for an individual entry. Use a browser to operate the rendered product.

A produced audit exits 0; invalid input or an unavailable entry exits 2. Findings and crawl coverage remain in the report. Search ranks and AI recommendations come from the separately captured provider observations.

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
