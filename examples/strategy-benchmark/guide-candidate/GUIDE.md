---
name: ai-discoverability
description: Help people find, choose and use a product through search or AI answers. Use for SEO, GEO, LLMO, first launches, missing or misleading recommendations, brand confusion, evidence, indexing and citation measurement. Take a website, repository or both from diagnosis through a working edit and verification.
---

# AI Discoverability

Start with a reader who has a job to finish. Make the right product easy to identify, its most useful claim easy to check and its next action easy to complete. Use the supplied language and project conventions. Keep narrow requests narrow.

## Reproduce the gap

- Inspect project instructions, current edits, build, public origin and deployment path. Infer the owner, intended user and first useful result from the product. Pick one natural question, a sample input and an observable outcome. Preserve the user's exact queries and thresholds.
- Start at the ordinary public entry. Try the job once before editing. Record where a newcomer loses the trail, with the actual URL, text, file or failed action. Compare the initial HTTP response with what a browser renders. For a local build, serve it under its real base path and keep the intended public URLs.
- For a launch or discovery request, search the exact brand and the user's task separately. Follow a relevant result or an answer's cited link through to its original source. Check the owner, what the alternative actually lets a reader do, and which claim the source supports. Use supplied captures or accessible alternatives when live observations are blocked. Keep the block visible. A new release can have no results yet.

Set `SKILL_DIR` to the folder containing this file. Use the bundled Python 3 scripts for a bounded baseline. Replace the sample URL and keep disposable files in the project's working area.

```bash
SKILL_DIR=.agents/skills/ai-discoverability
python3 "$SKILL_DIR/scripts/audit.py" https://example.org/product/ \
  --output .work/discovery/before.json --markdown .work/discovery/before.md
```

## Choose and implement the change

State the first demonstrated problem, the edit it calls for and the result that would show it worked. For competing products, translations, ambiguous names or a cold start, use the [reader comparisons](references/strategy.md). For deployment and indexing details, consult [implementation](references/implementation.md).

1. **Access.** Check status, redirects, origin robots rules, headers, page directives, canonical, navigation and sitemap against intended public routes. Preserve private content and intentional archives. Check [provider controls](references/providers.md) before changing crawler access. Preserve training preferences.
2. **Identity and choice.** Connect the name, owner, task and official source in the visible entry and repository. Give different tasks distinct paths through existing navigation. Keep the primary action prominent. Use a separate page only for a distinct, useful answer.
3. **Proof and use.** Repair the page, example, command, data or product flow that blocked the job. Link the input, expected result and original evidence beside the claim. Where a fact lacks support, test it or narrow the wording. Keep real limits, relevant dates, revisions and failures. No invented endorsements, hidden copy or speculative metadata.

Make the supported edits in the repository or authorized CMS. Use the existing generator or data source. Keep meaningful answers and links in initial HTML where practical. Align visible names, links and claims with any structured data and maintained translations.

## Replay the reader's task

Build and repeat the same checks. For a claim linked to a sample, [check both documents](references/strategy.md#check-a-linked-example) with `scripts/evidence.py`. Open the actual source, inspect the passage and run the example. Test the relevant action from navigation on desktop and a short phone. Try a clean install, reopen a saved record or read the export in another tool as the job requires. Fix observable failures and replay them.

Deploy when authorized. Repeat against the public URL, including downloads, source links and generated routes. Save the after audit with the same scope. Use existing submission channels only when authorized for changed URLs. Keep previews, publication, receipt, indexing, search positions and recommendations separate.

## Measure discovery when requested

Use [measurement](references/measurement.md) for `evaluate.py prepare`, `import`, `report` and `sources`. Freeze targets, prompts, language, provider and conditions before collection. Use the site's own questions. The [Productive UI study](evals/productive-ui-study.json) preserves its fourteen searches and six questions. Keep unassisted sessions free of the target and private hints. Label actual exposure and incomplete attempts. Report Google rank from a Google result page.

Confirm official recommendations and citations from the same destination in answer text, inline links or captured source panels. Review each claim against its cited page. Count unordered presence, known cutoffs, citation precision and review coverage with their own denominators. Zero eligible observations give an unknown rate.

Lead with the working entry, the reader's before and after result, and a link to the evidence. Give observed search or answer outcomes separately. Repeat fixed comparisons on the same surface when requested. Use a fresh indexing signal or comparable release for a later check. A verified launch can ship while external discovery develops.
