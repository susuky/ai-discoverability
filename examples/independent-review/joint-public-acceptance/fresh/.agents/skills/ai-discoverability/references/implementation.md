# Implement the highest-value changes

## Read the system that serves the page

Inspect build and route definitions before editing metadata. Identify the deployed directory, host, base path, trailing-slash policy, redirects, and shared template. Check that the build places each changed file at its intended public URL.

For a GitHub Pages project at https://owner.github.io/project/, asset, canonical, sitemap, and navigation URLs must preserve /project/. Crawlers use https://owner.github.io/robots.txt. Report that origin response; a project-directory robots file does not govern the origin.

Start with the landing page and two important user-task pages. Expand when a concrete finding points to a shared template or routing defect.

For a local preview, mount the output directory under the intended deployment path and request that path over HTTP. Preserve future public canonicals and sitemap URLs. The audit compares against its observed origin: a preview can therefore report canonical_points_elsewhere and exclude future-origin sitemap entries from local discovery. Verify the intended URL mapping and local navigation explicitly, then repeat the public audit after release.

## Public response and rendering

Use the audit's status, redirects, headers, and server text alongside browser inspection. Little initial text is a signal to inspect rendered content and crawler accessibility. Choose server rendering, static generation, or prerendering when the key answer is otherwise absent for intended consumers. Preserve interaction.

For a client-rendered evidence table or catalogue, generate the meaningful default content into the existing initial HTML. Keep the same data and visible claims for people and crawlers. Preserve the page metadata, make ordinary links useful before scripts run, and replay selection, filtering and downloads after the interactive code starts. Compare the actual main content with JavaScript disabled before and after; a character count supports inspection of the answer that became accessible.

When the underlying catalogue or cited result changes, regenerate its initial HTML in the same release. Compare the current claim, validation text and report destination in the raw response or JavaScript-disabled page with the interactive version. Previously generated HTML can remain readable while describing an older result; inspect the actual answer and links when checking freshness.

When serializing a local browser render, preserve deployment-relative links or use the actual public origin. A DOM property such as image.src can expand a relative asset into http://127.0.0.1:5840/... and leave an unusable public download link. Inspect the serialized HTML and operate the link after deployment. The audit reports local_preview_link for localhost or loopback targets on a public page; local preview audits keep their local links.

Google processes JavaScript through crawling, rendering, and indexing; server rendering also helps consumers that do not execute scripts. [Google JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

Verify live statuses of removed pages and broken links. Avoid routing missing URLs to an unrelated 200 page. For login-required applications, improve public product/help pages and preserve private account content.

## Turn a product comparison into a readable study

When a comparison viewer contains substantive original work for different products, give each distinct story a maintained URL that answers its own reader's question. Generate the story from the viewer's existing current-publication data: the actual task, matched viewport and content, measured changes, complete-work evidence and the review's exact source version. Keep the interactive viewer and historical comparisons available.

Put the meaningful text, image and source links in the initial HTML. Use the same visible source links in structured citations. Connect the story through existing product links and the sitemap so the deployment's index policy includes it. Preserve full screenshots; select the appropriate real phone or desktop image and comparison destination for the reader's viewport.

Verify the built deployment at its real base path, then fetch the public pages after release. For a project hosted under a subpath, pass its actual sitemap URL to the auditor when the origin-root discovery does not include that map; retain the first coverage result and the explicit-sitemap replay. Check the story, sources and comparison action with JavaScript disabled and enabled where needed. A new route's earlier 404 records that it did not exist; assess its reader value through the content and working journey. Keep Google position and AI citations in their actual observation fields.

The [Productive UI product-study case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/product-studies-436/README.md) records the original viewer, newly readable Atlas/Kanso stories and actual publication observations. Google's [generative AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) emphasizes original useful material, accurate current information, readable organization and relevant images.

## Canonical identity

Choose the preferred public URL from deployment and product intent. Align canonical, redirects, internal links, and sitemap. Use absolute canonical URLs, including on the preferred page. Inspect cross-origin or cross-page targets before changing them.

Google treats redirects and canonical annotations as strong canonicalization signals and sitemap inclusion as a weaker one. Align the signals for the intended version. [Canonical documentation](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)

| Reader question | Implementation |
| --- | --- |
| What is this? | Product name and accurate category in title, heading, and opening text |
| Who is it for? | Specific task and user situation |
| Can I use it? | Working install/start action and prerequisites |
| Why believe the claim? | Visible method, actual example, linked evidence |
| Who maintains it? | Consistent owner and source/contact link |
| What comes next? | One clear main action and useful adjacent navigation |

Keep copy short. A paragraph answering the real question carries more information than repeating keywords across labels.

## Give maintained pages clear search ownership

An evidence-heavy site can publish many frozen experiments, raw application outputs and exported documents beside a small set of maintained answers. Identify current search entry points from the user's intended destination, product ownership and visible navigation first. Compare that set with the existing route inventory, generated index policy and sitemap. A new maintained app can be missing from all three. Keep informative benchmark, comparison and case pages indexable, with direct links to their original evidence.

When a finished product still opens at a revision-specific experiment URL, promote the intended version to its stable public route using the existing deployment structure. Keep the app's behavior and required assets together. Align the visible catalogue link, structured-data URL, canonical and sitemap with that route; retain historical versions and their original evidence.

For an update to an existing public app, compare the current maintained head with the isolated candidate before replacing files. Carry forward the route's still-accurate canonical, description, index directives, social metadata and entity data while keeping the candidate's styles, scripts and application body together. Build under the intended base path and operate the native workflow with complete original data. The [complete-app promotion case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/promotion-362/README.md) retains both full inputs, the published HTML, native import/export observations and 17 exact public-response comparisons.

If source HTML looks correct but the live response contains noindex, inspect the generated deployment policy before editing the page again. Update the existing maintained-entry rule for the product's intended route. Check the resulting HTML at that exact path, including any response-header directives.

Apply noindex,follow to historical or incidental HTML that should remain directly accessible without becoming a competing search entry. For reproducibility sites, insert that directive into the generated publication so frozen source evidence remains intact. Use the existing HTML/build facilities; preserve doctypes, page behavior and downloadable outputs. A canonical annotation is appropriate for equivalent preferred URLs; use noindex for a document that should not appear as its own search result.

Leave these pages crawlable: a robots.txt block can prevent Google from seeing the noindex directive. [Google noindex guidance](https://developers.google.com/search/docs/crawling-indexing/block-indexing).

Build the actual deployment, mount its real base path and request every intended search entry. Verify successful responses, the expected canonical and absence of noindex. Open representative historical and exported pages in a browser to verify their received directive and working content. Repeat these checks on the published site. Keep observed search positions in the separate external-outcome record.

## Structured data

Choose the type describing the actual entity. A source-code repository can use SoftwareSourceCode; a product offering may warrant another type. Add properties corresponding to facts exposed on the page. Keep entity URL/name/owner consistent with the source repository.

The CLI checks JSON syntax and reports types. Inspect meaning yourself; use the provider's feature-specific validator for a supported rich result. Google's policies require markup to reflect visible, relevant, accurate content. [Structured data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)


Use the site's actual ownership scope when choosing identity markup. Google site names are supported at a domain or subdomain home page. For a project published under a path such as /product/, describe the project with its appropriate entity type and canonical URL. Use the real repository or package spelling as alternateName when it is an established alias. Productive UI's published SoftwareSourceCode node already uses Productive UI, productive-ui and its source repository consistently.

For a domain-level site-name request, keep name, url and any genuine alternateName in the existing WebSite node and align visible site naming. Validate that feature against [Google's site-name guidance](https://developers.google.com/search/docs/appearance/site-names); use the fixed organic-result observation to assess the ranking target.

## Original evidence

Build evidence from a working example, measured benchmark, documented migration, observed user task, or annotated comparison:

- Exact task or claim.
- Measurement method, time, and environment.
- Actual inputs/result, with reproducible command or source artifact.
- Conditions materially affecting the result.
- Link back to the product action.

Comparisons need the same task and measurement method for every entry. Missing measurements remain unobserved. Label synthetic fixtures and live observations accurately.

## Keep current claims tied to their tested version

A reachable page can still describe an older product. When a new release changes the package, candidate or independent evaluation, inspect the actual answer in the README, visible evidence page, initial HTML and any maintained agent directory. Compare the source version, package contents, review target, score, adoption decision and destination links.

Use the existing content source or generator to update those surfaces together. If the site has no shared content model, edit the small set of existing files directly.

Keep each result attached to the input it actually tested. A historical review can remain valuable and directly linked. A newer candidate gets its own observed status until its review is complete. Describe an adoption decision using the reviewer's actual scope, such as primary Skill, sole Skill or retained specialist tools.

Put the current answer and its replay materials before a long release chronology. Group historical entries under clear historical navigation while retaining their original criteria, scores and failures. Keep each cited source, complete native input and required media available through direct links; an original evidence download can hold large raw captures while compact cited observations remain easy to read. Check the human page and optional agent directory against the same source-version decisions. The [current-evidence navigation case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/evidence-navigation-391/README.md) retains full before/after responses and the published materials.

After deployment, request the changed public answers and their cited artifacts. Read the received version and claim, compare the full response with the intended build when available, and operate important links. Record the exact release and unchanged external search observations. Send only genuinely changed canonical URLs through the established notification workflow.

The [Productive UI source-alignment case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/publication-348/README.md) preserves the stale sources, the revised human and agent-facing sources, six complete-response comparisons and the one-URL IndexNow receipt.

## Keep publication and notification timely

When an observed release spends minutes preparing a short publication or notification task, read the actual workflow job and step timestamps. Identify the files consumed by that job before changing its checkout. With GitHub Actions, the existing actions/checkout supports file patterns through sparse-checkout and sparse-checkout-cone-mode: false. Keep the build and tests at the scope their work requires. [Official checkout documentation](https://github.com/actions/checkout#fetch-only-a-single-file).

Execute the changed workflow once and retain its actual before/after job responses. Compare the delivered package or public answer with its intended source, and read the provider's returned receipt. A faster workflow is reported with its measured duration and completed output.

The [Productive UI workflow case](https://github.com/susuky/ai-discoverability/blob/main/examples/productive-ui/workflow-378/README.md) records notification checkout 335→1 seconds and install-source checkout 259→2 seconds. It retains all original workflow sources, job timestamps, 18 complete public-response comparisons, all 60 installed Skill files and the one-URL HTTP 200 IndexNow receipt.

## Sitemap and submission

Use the existing generator. Include canonical public URLs, exclude intentionally private/noindex pages, and set lastmod from real content changes. Inspect generated loc values after building a subpath deployment.

After release, request indexing or notify participating engines for actual changes through available owner tools. Save the acknowledgement, then inspect provider indexing evidence.

## Focused verification

Rerun the public audit with the same auditor, seed, scope, and page budget. When promoting an entry, compare that exact URL before and after alongside an existing maintained entry whose indexability should remain unchanged. Check desktop/mobile primary actions. Run the normal build and checks connected to the edits. Keep before/after reports, change list, release reference, and external observations together.

The audit's fix, error, and review levels are triage labels. Review requires a site-specific decision; a missing description or intentionally different canonical can be appropriate.
