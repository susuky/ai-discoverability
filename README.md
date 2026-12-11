# AI Discoverability

Measure whether people and AI find and recommend your product. Use the observations to improve the existing website and repository.

[繁體中文](README.zh-TW.md) · [Skill](skills/ai-discoverability/SKILL.md) · [Measurement guide](skills/ai-discoverability/references/measurement.md) · [Primary sources](skills/ai-discoverability/references/sources.md)

## Use the skill

```bash
npx skills add susuky/ai-discoverability --skill ai-discoverability
```

Ask your coding agent:

> Use $ai-discoverability on https://example.com and this repository. Measure Google discovery and unsolicited AI recommendations, improve the gaps supported by evidence, and repeat the same prompts after publication.

The skill captures the baseline, implements focused changes, checks the live result, and repeats the original search or recommendation task.

## Measure recommendations

The offline CLI uses Python 3.10+ and the standard library. It prepares fixed prompts, imports complete real answers and search results, and reports recommendation presence and ordered top-3/top-5 inclusion with the actual denominators. Collection uses your existing provider session; the CLI makes no API calls.

Start with four English/Traditional Chinese natural tasks:

```bash
python3 skills/ai-discoverability/scripts/evaluate.py prepare \
  --suite skills/ai-discoverability/evals/productive-ui.json \
  --run-id task-baseline --provider OpenAI --model "not exposed" \
  --surface "ChatGPT web" --search-mode on --country TW --device desktop \
  --kind ai --stratum task \
  --output .work/evaluation/run.json --prompts .work/evaluation/prompts.md
```

Run each prompt in a fresh session. Preserve the exact answer and URLs, record the actual model/context, and assess the recommendations and cited claims using the [capture format](skills/ai-discoverability/references/measurement.md#import-real-observations).

```bash
python3 skills/ai-discoverability/scripts/evaluate.py import \
  --run .work/evaluation/run.json --capture captures.json
python3 skills/ai-discoverability/scripts/evaluate.py report \
  .work/evaluation/run.json --output report.json --markdown report.md
```

| Observation | Report |
| --- | --- |
| Brand prompt | Assisted discovery, separately grouped |
| Category or natural task | Recommendation presence and ordered top-3/top-5 rates by collection, actual context, language and stratum |
| Search results | Observed target rank, inspected depth, valid top-3/top-5 denominators |
| Citations | Target-citing answer incidence, citation-level precision, review coverage and support counts |
| Blocked, missing or incomplete | Explicit counts outside the relevant rate denominator |

The [bundled suite](skills/ai-discoverability/evals/productive-ui.json) includes six requested search keywords and bilingual brand/category/task prompts. Copy its JSON to configure another target or preserve an existing prompt verbatim. Select `--kind search`, `--stratum category`, `--language en`, or `--repeats 3` as needed. Keep provider, model, surface and prompt mix fixed when comparing runs.

## Audit the public site

```bash
python3 skills/ai-discoverability/scripts/audit.py https://example.com/product/ \
  --max-pages 20 --output before.json --markdown before.md
```

Repeat the same command after publication with `after.json` and `after.md`. The audit records initial HTML, HTTP responses, robots rules, Google/Bing index controls, canonicals, links, sitemap coverage and JSON-LD. Use `--sitemap URL` for a project's explicit sitemap and `--max-pages 1` for an individual entry. Use a browser to operate the rendered product.

A produced audit exits 0; invalid input or an unavailable entry exits 2. Findings and crawl coverage remain in the report. Search ranks and AI recommendations come from the separately captured provider observations.

## Examples and development

- [Productive UI case records](examples/productive-ui/README.md)
- [Controlled HTTP before/after](examples/fixture-benchmark/README.md)
- [Fresh-context novice operation](examples/novice-run/cold-20261204/README.md)

```bash
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
```

Keep temporary outputs in `.work/`; retain concise original observations and reproducible inputs. GitHub Actions is manual-only. Provider controls and changed-URL notifications are described in the [provider guide](skills/ai-discoverability/references/providers.md).

## License

[MIT](LICENSE) · Copyright 2026 susuky
