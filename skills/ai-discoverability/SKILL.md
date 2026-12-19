---
name: ai-discoverability
description: Help people find, choose and use the right product through search results and AI answers. Use for SEO, AEO, GEO, LLMO, product or repository launches, confusing names, missing search results or recommendations, citation quality, and indexing or visibility comparisons. Start from a URL, repository or ordinary description. Research actual alternatives, improve the working product and its public entry, and verify the result.
---

# AI Discoverability

Help a newcomer reach the right product, decide when to choose it, test its strongest claim and finish the job. Make routine choices for the user. If they request a specific audit, measurement or change, stay within that scope.

## Find where the visitor loses the trail

Read the request, project instructions, current edits and publication path. Infer the owner, official destinations, audience, language and existing release authority from the site and repository. Preserve unrelated work and working features. Ask only for a decision or access that actually blocks progress.

What would someone ask before they know the product exists? What would make them choose it, and how would they know they succeeded with their own input? Keep the user's full goal in view when choosing a sample. Identify any choices that change what a visitor should do. Check your interpretation against real queries, product behavior and the site's content.

**Capture the starting point before editing.**

- For discovery work, observe the actual search or answer surface. Preserve supplied queries and thresholds. For a launch or broad discovery request, search the name and the unbranded task separately. Inspect the category when it affects which products surface. Use the audience's language. Record the exact query, time, provider, locale, device, ordered titles and destinations through the inspected depth, even on a miss. Preserve the full answer, links, source panel and actual context for AI. Keep challenges, partial captures and unobserved attempts explicit. Use available public evidence to continue.
- For a site, inspect the response and rendered page. Enter through ordinary navigation or a relevant result. Try the promised job before changing anything. Capture the actual stumbling point, current output and something worth preserving. Check which pages the build really publishes. For a repository, start from its public listing and README, follow the documented setup into a clean environment and try the first real use.
- For an unreleased site, record what is public now, including missing destinations. Mount the build at the intended deployment path and do a separate local comparison. Keep the future public canonical. Give a new launch its own baseline.

Use [measurement](references/measurement.md) to fix the target URLs, queries, language, provider, surface and conditions before collecting a comparison. For a rank target use the exact unquoted query unless the user specifies otherwise. Prepare runs with [evaluate.py](scripts/evaluate.py). Reuse the prior suite for a historical comparison, including the [fixed study](evals/productive-ui-study.json) where applicable. For a common-word product name, read each overlapping question before collection: record ordinary use as `ambiguous_name_usage: "common"`, or put a product question in the branded group. Preserve the literal question. Keep targets and these classifications with the evaluator. Submit just the prompt in a fresh session outside the project for each unassisted question. Check what the responder actually saw, including workspace names, installed skills, personal context and earlier turns. Preserve exposed answers in their own group.

For a bounded site audit, set `SKILL_DIR` to the directory containing this file and `ENTRY` to the actual page URL. Keep temporary captures in the project's working area.

```bash
python3 "$SKILL_DIR/scripts/audit.py" "$ENTRY" --max-pages 20 \
  --output .work/discovery/before.json --markdown .work/discovery/before.md
```

This reads initial HTML, origin robots rules, sitemaps, social/canonical metadata, duplicate titles/descriptions, and in-scope document links. Pass `--check-llms-txt` only when you want to observe `/llms.txt` (absent 404 is never flagged; relative link counts are reported and HTTP 200 HTML soft-404s raise a review finding). Inspect important pages and downloads explicitly when the crawl misses them. A preview and the production site have different origins.

## Decide what would change the choice

Read [strategy](references/strategy.md) for an open-ended launch, discovery gap or competitive decision. Use evidence from the search itself **and** from trying the job.

1. Read the leading results or actual answer for each relevant intent. Follow the closest alternative from the result or citation to the real source and action. Check the owner, passage or example, what a visitor can verify, and what happens when they try it. Where practical, use the same representative input on both products. For saved runs, use [evaluate.py sources](references/measurement.md#trace-competitors-and-sources) to trace recurring pages and claims. Check who supplied each fact and whether a third party actually tested it.
2. Explain the gap. What does this source help a visitor decide or accomplish that our public route leaves uncertain? If both products already deliver the same result, look for an unresolved choice, an underserved audience or a limit that matters. A namesake may explain mistaken identity while a different product wins the task.
3. Compare plausible changes against the user's outcome. Favor evidence of a real audience, a consequential loss and a difference this product can demonstrate. A missing route, a missing explanation and a missing capability call for different work. Test the assumption that would change your choice. Choose the highest-value improvement and the related changes needed to make it useful end to end.

Keep a short decision in working notes before editing. Connect the observed result and source to the proposed change, why it beats the strongest alternative, and which result would make you reconsider. Keep source URLs, dates and the material observation with the decision. Use the remaining effort to ship it.

## Build the answer into the product

Edit the maintained source, repository or authorized CMS. Use the project's generator and release path. If only a public URL is available and you have no write access, prepare usable edits against the observed page and verify a local preview. Follow [implementation](references/implementation.md) for the relevant technical details.

- **Give the visitor a reliable way in.** Connect the task to the right destination through the places people already arrive. Use a specific title, description, visible name, owner and official source. Align the repository, package, product, relevant translations and truthful structured data. Give distinct choices a clear way to reach the right working state. Create a page when a separate question merits its own useful answer, example and path back into the product.
- **Make the result worth choosing.** If the product already does the job, surface that capability where people need it. If a missing step prevents success and the request permits implementation, complete the smallest substantive product change that closes the gap. Preserve original inputs, native behavior, data and licenses. Keep public copy short and useful. Put guidance at the decision or operation it explains, with the primary action easy to reach.
- **Let a visitor check the claim.** Choose an example where the problem is observable and the solution makes a meaningful difference. Show the starting conditions, what to do, the expected result and how to check it. Give the result a stable destination a reviewer can cite. Link the relevant input, working example, source and actual output beside the claim. For measured claims give the method, date, tested revision and limits. Where the answer depends on a choice or personal input, let the visitor understand what happened in their current case. Keep the example, interface and instructions consistent.
- **Publish the same answer people use.** Keep essential text, links and evidence readable in the delivered HTML or public repository. Fix relevant status, redirects, canonical, index controls and sitemap against intended public routes, including newly promoted entries. Preserve intentional archives, private content and training preferences. Read [provider controls](references/providers.md) and reopen the relevant [primary documentation](references/sources.md) before changing access. Avoid hidden copy, fabricated endorsements and unsupported claims.

## Replay as a newcomer

Build at the real base path and run relevant checks. Start fresh at the public-facing entry, using only the instructions and controls a visitor can find. Follow links, use the actual install or example, and complete the job. On a site, check desktop and a short phone. Inspect both the initial answer and the interactive result.

**Check what the person actually gets.** Open the downloaded output in its intended consumer, use the installed package, or revisit the saved result. Compare the full visible result against an independent expectation. Check what should change and what should stay unchanged. A linked phrase check with [evidence.py](references/strategy.md#check-a-linked-example) can locate evidence. Read the passage and test the claim in context.

Change a meaningful input or take the other important route a user could choose. Look for a point where the author's knowledge supplied a missing step, a default obscures the change, or a different choice silently produces the wrong result. If the improvement adds a viewer, guide or transfer step, test it directly from a clean start as well as from the normal flow. Fix reproducible problems and replay the failing path. Leave concise steps, prerequisites, real inputs and expected results. Make the core replay usable with the delivered materials, independent of the author's working directory or installed skill.

## Release and measure

Deploy when authorized. Otherwise finish the preview, repeat the local audit with the same scope and identify the exact remaining publication step. After release, request the public entry, relevant sources, downloads and generated routes again. Repeat the same audit into a separate after file, inspect the delivered version and operate the changed path. Use established owner tools and authorized submission channels for genuinely changed URLs. For IndexNow see [submission guidance](references/providers.md) and [submit_indexnow.py](scripts/submit_indexnow.py). Record the actual response.

For comparisons, repeat the fixed method on the same surface for the comparable release. Use [measurement](references/measurement.md) for `prepare`, `import`, `report` and `sources`. Report Google rank from actual Google organic results. Confirm an official recommendation or citation against its specific destination in the answer, inline links or captured source panel. Review the cited claim against the source. Preserve entries that only name the target, and untraceable URLs, as unresolved. Count unordered recommendations for presence. Report known outcomes for each cutoff, including explicitly ranked prefixes. Give valid denominators for presence, top 3, top 5, citation precision and review coverage. Keep strict cold sessions separate from other contexts. Zero eligible observations mean an unknown rate.

Lead with the working entry, what a newcomer can now do, the evidence behind the choice and a reproducible before/after result. State publication, indexing, rank, recommendations and citations separately. Preserve negative, blocked and unchanged outcomes. Apply the user's explicit targets. When discovery has yet to change, finish the verified work and identify the next useful observation or change based on the actual gap.
