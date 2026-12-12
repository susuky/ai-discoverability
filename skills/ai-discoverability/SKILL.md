---
name: ai-discoverability
description: Improve a website's traditional SEO, generative engine optimization (GEO), LLM optimization (LLMO), and AI answer citations through actual repository changes and live evidence. Use when a user asks to make a product discoverable in Google, Bing, ChatGPT, Claude, or AI search; diagnose indexing or citation gaps; improve entity identity and original evidence; or build a measurable discovery baseline and iterate. Accept a URL, repository, or both and carry the work through implementation and verification.
---

# AI Discoverability

Make the product easy to find, understand, and cite. Work from the actual site and repository; ship focused changes and report observed outcomes.

## Start from the user's goal

Infer the brand, audience, public origin, deployment path, repository, and authorized actions from the conversation and project. Inspect project instructions, current edits, framework, routing, and deploy command. Preserve unrelated work.

For “rank first,” fix the exact unquoted query, engine, locale, device, and target URL set before changing anything. Keep branded discovery, category discovery, and AI citations as separate observations. For a novice, make routine implementation choices yourself; ask only for information that blocks the next concrete action.

Read [measurement.md](references/measurement.md) when setting a search or recommendation target. Preserve the user's keywords and natural tasks. For unsolicited recommendations, freeze non-brand category/task prompts and keep the target configuration with the evaluator; submit only the prompt to the answering session.

## 1. Capture the starting point

1. Run the bundled audit against the current public URL, or serve the repository at its intended base path and audit that local preview when a release is unavailable. Record the observed origin separately from the intended public origin. Use the existing project output directory or `.work/discoverability/` for temporary audits. Retain concise original observations in the maintained case; remove disposable captures and browser state after delivery.
2. Inspect the raw HTTP response and the rendered main page. Compare public text, navigation, title, canonical, index directives, and product identity.
3. Identify maintained public entry points from the user's intended destination and current product navigation, then compare them with the route inventory and sitemap. Check metadata, public assets, robots configuration, content sources, and the files the build really publishes. Audit newly promoted entries explicitly; an existing allowlist can omit them.
4. Observe the agreed search query in the actual engine and save its URL, time, locale, ordered organic results, and screenshot or textual evidence. If the engine presents a challenge, record that state and continue implementation; use an authorized browser session or manual observation when available.
5. For AI visibility, prepare a fixed run with [evaluate.py](scripts/evaluate.py), then run each agreed prompt in a separate session. Save the complete answer, recommendation order, citation URLs, provider/model/surface/time and actual context. Keep branded, category and natural-task results separate; record blocked and unobserved trials explicitly. Use the [14 searches and six ordinary questions](evals/productive-ui-study.json) or the [bilingual task bank](evals/productive-ui.json). To adapt them, configure the target and preserve existing prompts verbatim when needed.

Use a fresh session outside the project for each non-brand prompt. A new agent may inherit the project name in its working directory, skill list or instructions. Keep any such answer with `target_in_context: true`. Record the actual exposure to private files, personalized preferences, prior chats and installed tool suggestions. Set `private_context: false` only when that context was absent. To run the original prompts again, give `prepare --suite` the previous run file and specify a new output path.

Set `SKILL_DIR` to the folder containing this file. For a project installation in Codex, run `SKILL_DIR=.agents/skills/ai-discoverability`. Replace the example URL with the public site.

```bash
python3 "$SKILL_DIR/scripts/audit.py" https://susuky.github.io/productive-ui/ --max-pages 20 --output .work/discoverability/before.json --markdown .work/discoverability/before.md
```

The CLI reads initial server HTML, origin-root robots.txt, up to three same-origin sitemaps, and bounded document links. It reports coverage and leaves external search outcomes unobserved. Use browser rendering and provider reports for the observations they supply.

Resolve index controls against the page's actual role. A sitemap-listed page with noindex needs an explicit choice: make the intended public entry indexable, or remove the intentional archive from the sitemap. Keep historical evidence and other deliberately excluded pages excluded. An absent sitemap entry leaves intent undecided; inspect current navigation and newly promoted products. Confirm query variants' chosen canonical before changing their metadata.

## 2. Choose the changes that explain the gap

Read [implementation.md](references/implementation.md) for technical patterns.

When the answer echoes a brand, verify the owner, official link and install path before calling it a successful lookup. Check for similarly named packages, forks and generic terms. Test a clean installation from the public entry point. Keep the unprompted result separate from a second attempt that supplies the owner or URL.

When the product is missing from search or recommendations, run [`evaluate.py sources`](references/measurement.md#trace-competitors-and-sources) on the saved runs. Read the leading titles and actual answers for each intent. Follow recurring links to see what readers can verify about the owner, product category, task and outcome. Compare the most relevant alternative with the target on that task. Distinguish original tests from copied claims and trace a concrete gap to a product, evidence or installation change.

Prioritize the first three changes supported by evidence:

- **Access:** broken public response, unintended noindex, blocked search crawler, absent public content after rendering, broken entry links, wrong deployment base path.
- **Identity:** ambiguous brand/category, inconsistent origin, conflicting canonical, unclear owner or source repository, generic titles across distinct pages.
- **Useful answers:** users' actual installation, use, comparison, and troubleshooting questions lack an accessible answer.
- **Original evidence:** a claim lacks a reproducible example, dated measurement, source, or inspectable artifact.

Write a short working hypothesis for each change: observed defect → edit → expected observable result. Technical defects get HTTP or content assertions. Content hypotheses get a fixed search/citation observation and a reader task.

Prefer improving the existing page and navigation. Create a new page when it serves a distinct user task with substantive original material. Keep important information public and readable in the delivered page. Use layout and concise copy; avoid repetitive SEO blocks in product flows.

## 3. Implement and verify the site

Edit the repository or authorized CMS. Run the relevant build and focused checks. Follow existing metadata and routing mechanisms.

Use stable absolute URLs, useful unique titles and descriptions, meaningful internal links, and truthful structured data describing visible content. Fix redirects and canonical disagreement together. Include intended canonical pages in the sitemap and use genuine modification dates.

When promoting an isolated product candidate, merge its application changes with the live route's still-accurate canonical, description, index directives, social metadata and structured data. Build the actual deployment path and operate the relevant native workflow with complete existing data before checking the public response.

Preserve established training preferences. Search access, user-triggered visits, and model training have provider-specific controls. Read [providers.md](references/providers.md) before changing them; refresh linked official documentation for the current task.

For original claims, expose the method, scope, date, actual result, and source artifact near the claim. Link evidence where a reader needs it. Replace unsupported superlatives with measured facts.

For an evolving product, name the source version that each review actually tested. Update the visible evidence page, initial HTML, README and any maintained agent directory together when that source changes. Keep historical results linked to their original inputs; give an unreviewed candidate its actual review status.

For a missing installation or usage answer, inspect the actual package, repository instructions, and working command first. Publish the verified procedure and expected result. If the source lacks the required package, command, or product facts, complete supported changes and record the exact missing input and unfinished reader task.

Treat llms.txt as optional agent navigation when it serves a real consumer. Its presence is not a Google ranking check. Do not invent AI schema properties, hidden crawler-only copy, reviews, endorsements, or external mentions.

## 4. Deploy and inspect the delivered result

Continue through deployment when already authorized. Otherwise finish the build, preview, and concrete diff before requesting the remaining release decision.

If publication or search notification is observably slow, inspect the workflow's actual step timings. Narrow an expensive checkout to the files that job consumes, then repeat the original job and inspect its delivered package or provider response. See the workflow case in [implementation.md](references/implementation.md).

After deployment, fetch the public URLs again and run the same audit into after.json and after.md. For a local-only task, repeat against the same preview and label the evidence accordingly. Inspect desktop and mobile in a browser for broken navigation, displaced primary actions, and unexpected content differences. Replay generated image/download links on the public origin and replace any local-preview destination with the intended deployment URL. If rendered and raw responses disagree, inspect the actual document response and reload with browser cache disabled; retain the failed observation. Record the release or preview and observed time. Where a page cites an artifact, follow that link on the public origin and confirm the cited content was included in the release.

Compare the fields that motivated the change. Report remaining issues within the crawl coverage. Check provider ownership/indexing tools if available, including current account-level AI inclusion settings. Submit genuinely changed canonical URLs through the site's established indexing workflow when authorized; record the provider response. For IndexNow, use [submit_indexnow.py](scripts/submit_indexnow.py) with the deployed key location and an explicit file of changed URLs. Read the provider's response before reporting receipt; retain a pending validation or rejection exactly as returned.

## 5. Verify the user journey and report discovery separately

By default, finish when a new visitor can retrieve the public entry, understand the product, verify a claim from its source and complete the intended action. Fix reproducible gaps now. Search positions, indexing and unsolicited recommendations can change independently. Report the current evidence without waiting for a crawl, scheduling another observation or treating an absent result as success. Apply a ranking or citation threshold only when the user explicitly sets one as a delivery requirement.

For a requested comparison, repeat the original search/recommendation protocol. Import the actual captures with evaluate.py and report recommendation presence, ordered top-3/top-5 inclusion, citation precision, review coverage and valid denominators. Keep unordered recommendations for presence. Use `ranked_prefix` when only the first part of a list has explicit ranks. Preserve every result, including unchanged, absent, blocked and unobserved outcomes. Group complete answers by collection label, actual context class, language and stratum. The strict cold-session subset requires a fresh session outside private context, no supplied target, and memory and custom instructions off or inapplicable. Use the project's URL as it appears in the answer text, inline links or source panels. Record name-only recommendations and untraceable URLs as unresolved. An explicit rank of 1 within a short prefix establishes both top-3 and top-5 inclusion. Keep unknown settings as unknown.

- An HTTP fix passes when the live response proves the intended change.
- A content improvement passes when the intended reader can find and verify the answer.
- A ranking target passes when the actual engine observation meets the agreed rank and query.
- A recommendation target passes when the relevant non-brand provider answer recommends the target within the agreed cutoff; a brand prompt remains an assisted observation.
- A citation target passes when the provider response links the target source and the inspected source supports the quoted claim.

Use the result to select the next focused change. If the new page has not been crawled, inspect indexing and discovery evidence. If it is indexed but loses a relevant query, compare the first results' reader value and sources. If an AI answer names the product but cites another site, inspect the exact claim and the evidence on the canonical page.

End with implemented changes, before/after evidence, exact search/citation outcomes, and the next highest-value action justified by those outcomes. Keep technical findings and provider outcomes in separate columns.

## References

- [Implementation](references/implementation.md): crawl, canonical, content, deployment.
- [Providers](references/providers.md): crawler roles, AI controls, submissions, optional agent navigation.
- [Measurement](references/measurement.md): fixed prompt suites, real captures, recommendation/rank denominators and citation judgments.
- [Sources](references/sources.md): primary documentation and research date.
