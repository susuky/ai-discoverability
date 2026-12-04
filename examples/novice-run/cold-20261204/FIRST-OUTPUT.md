# First novice output — frozen before shipping-code review

## Result

Implemented a focused local improvement to Lumen from the supplied task, input skill, and two HTML files. The site now has distinct titles and descriptions, canonical URLs under the supplied future /fieldnotes/ path, valid visible-identity WebSite data, a two-page sitemap, a repaired Documentation link, and a mobile-readable layout. Existing product text and Get started remain present.

The installation task remains incomplete: guide.html still has only “Install the skill.” The supplied input has no package/download URL, command, prerequisites, owner, or real feature description. The next useful content change is a verified installation example with its actual source and expected result.

## Observed changes

| Goal | Before | After | Evidence |
| --- | --- | --- | --- |
| Identify the landing page | Empty title; 45 server-text characters | Lumen — Skill installation; 79 characters | evidence/before.json, evidence/after.json |
| Identify the guide | Title Lumen; 35 server-text characters | Get started with Lumen — Installation guide; 46 characters | Same reports |
| Resolve public identity | No canonical on either page | Absolute future-origin canonicals retaining /fieldnotes/ | Same reports, site/*.html |
| Reach documentation | Linked missing.html returned HTTP 404 | Documentation points to guide.html, which returns 200 | before/after browser HTTP records and DOM |
| Preserve the main action | Get started opened guide.html | Desktop and mobile Get started still open guide.html | evidence/*-browser/observations.json |
| Read the mobile page | 980 CSS px layout on a 390 px viewport; tiny links | 390 CSS px layout; 44 px high primary action; no horizontal overflow | before/after mobile screenshots and observations |
| Parse structured data | Invalid JSON trailing comma | Valid WebSite JSON matching visible name and supplied URL | Audit JSON and source |
| Discover intended page set | sitemap.xml 404 | HTTP 200 XML with the two intended public URLs | Browser HTTP records |
| Install Lumen from guide | Reader task incomplete | Reader task incomplete; no install source supplied | Original and changed guide |

## Interpretation of the audit

The baseline fetched three URLs, including the broken link; after fetched the two linked pages. Nine findings became four review findings. This count is an output of the crawl, not an acceptance target.

The remaining canonical_points_elsewhere observations are expected for this local preview: actual requests use http://127.0.0.1:8876 while the intended public identity is https://fieldnotes.example. The sitemap's two loc entries share the intended future public origin, so the local-origin crawler excludes them from local discovery. Both intended pages are reached by local navigation. The two little_server_html_text reviews remain meaningful because the content is sparse.

Origin /robots.txt returned 404 before and after. No crawler/training policy was changed. The old missing.html URL still returns 404; the defect corrected was its navigation link.

## Real observation protocol

- Local server mapped site/ to /fieldnotes/ with ordinary missing-file 404 responses.
- Bundled snapshot audit used identical URL, scope default, and 20-page budget before and after.
- Raw response status, headers, and body were saved for five URLs.
- Isolated headless Google Chrome captured 1440×900 desktop and 390×844 mobile screenshots, rendered DOM/text, and actual Get started clicks.
- No build command exists in the two-file static input. The deliverable is the changed static source directory.
- Google organic rank, provider indexing, and AI answer citations are unobserved. This is a fictional local evaluation; no public release or search-engine submission was attempted.

## Preserved failures

1. Harness invocation initially used an unsupported max_bytes argument and then incorrectly prefixed task-relative paths. Corrected invocation and paths before reading inputs.
2. A baseline command start was rejected by the shared process-capacity limit. Released the idle server and combined server, audit, and browser capture in one bounded process.
3. The first after capture had current HTTP but cached baseline browser HTML. Its full audit, HTTP, screenshots, DOM, execution record, and original observer are preserved in evidence/after-attempt-1/. Disabling browser HTTP cache through CDP produced the matching after observation. No site change was used to hide this measurement failure.

## Initial adoption view

Useful for disciplined technical triage and evidence-driven implementation: the skill directs an inexperienced operator to inspect real HTTP, rendering, routing, and primary actions; make a small supported change set; and retain absent or failed observations. Its instructions helped preserve the future subpath and avoid fabricating rankings or product claims.

The novice still needs to design a serving/capture workflow and infer how to handle a preview origin versus the future canonical origin. The content instructions identify missing answers, but this input cannot support an actual installation guide. The package should make these operating situations easier before broad novice adoption. This judgment was written before reviewing the shipping package or its tests.
