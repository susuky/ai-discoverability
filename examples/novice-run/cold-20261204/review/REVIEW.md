# Adoption review after the frozen novice operation

## Decision

Adopt for coding-agent use after the confirmed parser fixes. The workflow produced concrete source changes, inspected actual HTTP and browser output, caught a misleading cached observation, and kept the remaining reader task visible. Its value is strongest when acceptance is tied to the user's task and the actual delivered page.

The original minimal page became clearer and usable on mobile, with correct navigation and intended public identity. A successful installation guide still needs real product inputs. Before publishing that guide, obtain the package/source URL, supported installation target, verified command, prerequisites, and expected result. The evidence supports these technical changes and the unfinished content task; Google rank and AI citations remain unobserved.

## Confirmed defects and corrections

1. Malformed HTTP(S) URLs in page links or sitemap locs raised ValueError and stopped the report. The same issue affected canonical/base resolution. Normalize URL resolution through the existing helper, retain invalid document/sitemap URL findings, and continue inspecting valid content and discovery URLs.
2. HTML attributes with no explicit value become None in HTMLParser. Calling lower() or split() on those values stopped the report. Normalize such attribute values to empty strings at the parser boundary.

The original three actual HTTP reproductions and stack traces are in [parser-before.json](parser-before.json). The same inputs after correction produce reports in [parser-after.json](parser-after.json). The final tests exercise real local responses, visible text, canonical handling, valid navigation, and sitemap discovery instead of merely asserting implementation internals.

[Shipping diff against the untouched input snapshot](shipping-changes.diff)

## Validation

| Check | Actual result | Record |
| --- | --- | --- |
| Original unittest suite | 9 passed | existing-tests-before.txt / .json |
| Focused malformed-input probe before fix | 3 exceptions | parser-before.json |
| Identical probe after fix | 3 complete reports | parser-after.json |
| Expanded unittest suite | 12 passed in 6.367 seconds | tests-after.txt / .json |
| Packaged before replay | Exit 0, actual HTTP/browser results saved | replay-execution.json, replay-before/ |
| Packaged after replay | Exit 0, actual HTTP/browser results saved | replay-execution.json, replay-after/ |

The independent first operation used the original snapshot. The later code fixes were validated with regressions; the revised prose was reviewed against the observed operating gaps. The frozen operation was not rewritten to imply that it used the revised instructions.

## Missing behavior identified by the novice operation

- **Preview identity:** The agent had to infer the relationship between a localhost audit and future canonical/sitemap URLs. Shipping instructions now explicitly preserve the intended public URLs, record the observed origin, and inspect local navigation.
- **Browser evidence mismatch:** The initial after screenshot was stale despite new HTTP. Shipping instructions now require checking the actual document response and repeating without browser cache while keeping the failed observation.
- **Incomplete reader input:** The input said only “Install the skill.” Shipping instructions now require locating an actual package and working procedure, then naming the exact missing input and unfinished reader task when those facts are absent.
- **Capture setup:** The package supplies an HTTP audit; the operator assembled local serving and browser capture for this environment. The published experiment now has a working replay command. Other sites should use their existing build, preview, browser, and owner-report capabilities.

The 100-character sparse-text review remained on both pages. It correctly prompted a reader/content decision here. A real install example is the next useful improvement; padding text to make a review count disappear would not complete the reader task.

## Method details

The browser observation used isolated headless Chrome through CDP. It captured rendered DOM/text and desktop/mobile screenshots, invoked HTMLElement.click() on the visible Get started link, and recorded the navigation destination and guide content. The actual environment is recorded in [environment.json](environment.json): Python 3.12.12, Node v24.15.0, Google Chrome 152.0.7977.82.

The original run retained the same local URL and 20-page crawl budget before and after. Origin robots.txt returned 404 in both. The old missing.html still returns 404; its invalid navigation reference was corrected. No robots/training settings, real external search outcomes, or live deployments were fabricated.

## Source spot-checks

The current [Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) supports the package's emphasis on useful original content, ordinary crawling/indexing/snippet eligibility, current Search Console inclusion, and reader experience. It also explicitly treats llms.txt as outside Google's visibility/ranking mechanism. No change to these provider instructions was justified by this review.

Python's [urllib.parse documentation](https://docs.python.org/3/library/urllib.parse.html) documents ValueError for unmatched authority brackets, which matches the reproduced http://[ failure. Runtime failure and correction records are the primary evidence for the code changes.

## Ready for parent review

Shipping files changed: SKILL.md, references/implementation.md, scripts/audit.py, README.md, README.zh-TW.md. Added tests/test_malformed_inputs.py and this complete independent example directory. The unchanged original snapshot is retained with the evidence. No commit, push, remote creation, or public deployment was performed by this operator.
