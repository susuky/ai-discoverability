# Independent novice-request run

**Adoption decision: adopt this as a coding-agent workflow for discoverability changes, using HTTP/browser evidence and completed reader tasks as acceptance criteria.** The run produced useful technical changes from a minimal input and retained the unfinished installation task. Review after the first output found and fixed parser crashes; the full test suite now passes 12 cases.

## What the operator received

A fresh-context coding agent received [TASK.md](TASK.md), the [input skill snapshot](input-skill/SKILL.md), and [two source HTML files](original-site/). It was asked to make the site easier to discover and understand, choose useful changes, and preserve the primary action. The intended deployment was `/fieldnotes/` at the fictional future origin `https://fieldnotes.example`.

Before freezing its first output, the operator read only the task, snapshot skill/references/script, and its site copy. It did not read the shipping tests, prepared after fixture, existing benchmark results, or another agent's diagnosis. No score target or prescribed fixes were supplied. All site observations used actual local HTTP and an isolated headless Chrome session. No real public site was deployed and no real search rank was assigned.

## Actual timing

| Event | UTC |
| --- | --- |
| First successful snapshot skill read | 2026-12-04 18:32:56.579732 |
| First output frozen | 2026-12-04 18:38:49.741617 |
| Elapsed | 353.161885 seconds |

The measured interval begins with the first successful snapshot skill read, after the initial harness schema/path corrections. It includes reading, a shared process-capacity rejection, implementation, HTTP/browser collection, stale-cache investigation, and writing the first output. The [freeze record](evidence/phase1-frozen.json) was written before shipping-code review. The later review and replay checks have their own execution records.

## Result of the ordinary task

| Goal | Before | After |
| --- | --- | --- |
| Landing-page title | Empty | Lumen — Skill installation |
| Guide title | Lumen | Get started with Lumen — Installation guide |
| Canonical identity | No canonical on either page | Both use the supplied future origin and `/fieldnotes/` |
| Documentation link | Points to a real HTTP 404 | Points to the existing guide, HTTP 200 |
| Get started | Opens the guide | Still opens the guide on desktop and mobile |
| Structured data | Invalid JSON | Valid WebSite data matching the visible name |
| Sitemap | HTTP 404 | Two intended canonical page URLs |
| Mobile layout | 980 CSS px on a 390 px device | 390 CSS px; no horizontal overflow |
| Primary action height | 17 CSS px | 44 CSS px |
| Reader can install Lumen | No package or command | Still unfinished: original input supplies neither |
| Google rank / AI citations | Unobserved | Unobserved |

The initial audit fetched three document URLs and reported nine findings. The after audit fetched the two linked pages and retained four review findings: two canonical references to the intended future origin and two sparse-content observations. The future-origin sitemap entries are outside the local crawler's origin; both local pages are still discovered through navigation. No word-count target was used to pad the content.

The input's “Build better.” and “Install the skill.” text remains. Added copy identifies Lumen as a skill, which is supported by the original guide. The installation task needs an actual package source, prerequisites, verified command, and expected result. Those facts are the next useful content input.

Read the complete [frozen first output](FIRST-OUTPUT.md), [before report](evidence/before.md), [after report](evidence/after.md), and [source diff](evidence/source.diff).

### Actual mobile screenshots

| Before | After |
| --- | --- |
| ![Original mobile page](evidence/before-browser/mobile.png) | ![Revised mobile page](evidence/after-browser/mobile.png) |

Desktop screenshots, rendered DOM, raw HTTP headers/bodies, and actual primary-action observations are in [before-browser](evidence/before-browser/) and [after-browser](evidence/after-browser/).

## Preserved failed observation

The first after attempt returned current HTML over HTTP but displayed cached baseline content in Chrome. The operator retained [that entire attempt](evidence/after-attempt-1/), including screenshots and its original observation script. A repeat with Chrome's HTTP cache disabled displayed the actual changed site. This is a measurement-setup failure and is included in the elapsed time.

Initial harness schema/path errors and the process-capacity rejection are described in the first output. The latter led to a bounded capture process that starts and stops its own server and browser.

## Review after the first output

The original nine tests passed. Three focused HTTP cases then reproduced two parser defects:

| Input | Original shipping behavior | Corrected behavior |
| --- | --- | --- |
| Anchor with `href="http://["` | ValueError aborted the audit | Report retains readable page and valid links; records invalid_document_url |
| HTML attributes with no value | AttributeError aborted the audit | Empty values parse; visible content and navigation remain inspectable |
| Sitemap loc `http://[` alongside a valid loc | ValueError aborted the audit | Report records invalid_sitemap_url and discovers the valid page |

[Parser failure record](review/parser-before.json) · [Corrected record](review/parser-after.json) · [Original test run](review/existing-tests-before.txt) · [12-test result](review/tests-after.txt)

Shipping changes are limited to those reproduced parser defects and instructions learned from the novice operation: local preview versus future public identity, cached-rendering mismatches, and reporting the exact missing input for an unfinished reader task. The original input snapshot and frozen first output remain unchanged.

The skill's strongest behavior is directing the agent through observation, a small supported edit set, and actual verification. The operator still had to assemble a local serving/browser-capture workflow. The example below makes that specific experiment reproducible. For another project, use its own preview and browser capabilities.

## Reproduce the experiment

The saved experiment uses Python 3.10+, Node.js 24, and Google Chrome at `/usr/bin/google-chrome` on Linux. It binds only localhost ports 8876 (HTTP) and 9876 (Chrome debugging). It uses a temporary isolated source copy and a new output directory, preserving recorded evidence.

From the repository root:

```bash
python3 examples/novice-run/cold-20261204/reproduce.py before --output .work/novice-replay-before
python3 examples/novice-run/cold-20261204/reproduce.py after --output .work/novice-replay-after
```

Both commands were run successfully after packaging; [execution records](review/replay-execution.json) and their [before](review/replay-before/) / [after](review/replay-after/) observations are retained. These commands deliberately use the original skill snapshot so the experiment stays reproducible after shipping code evolves.

Reproduce the parser cases against the current shipping script:

```bash
python3 examples/novice-run/cold-20261204/review/reproduce_inputs.py --output .work/parser-observation.json
python3 -m unittest discover -s tests -v
```

The probe saves each case's status, input, actual requests, exception or complete report. Inspect those fields; its process exits successfully after recording both successful and failed case observations.

## Publication inventory

- `TASK.md`, `input-skill/`, and `original-site/`: exact task-local inputs.
- `FIRST-OUTPUT.md` and `evidence/phase1-frozen.json`: independently chosen first result and genuine timing.
- `site/` and `evidence/source.diff`: implemented static source and changes.
- `evidence/`: original before/after audits, raw HTTP, DOM, browser screenshots, execution records, working hypotheses, and failed attempt.
- `instrumentation/` and `reproduce.py`: actual capture code and isolated replay entrypoint.
- `review/`: later parser reproduction, failure/correction records, original and expanded tests, replay observations, and review notes.

This directory is an evaluation example. The two HTML files under `site/` retain the supplied fictional future canonical origin.
