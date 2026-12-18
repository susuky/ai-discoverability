# Blind Stateless Reviewer Evaluation Rubric

## Blind Protocol & Hard Citation Rules

- **Inputs per review:** `request.txt`, `baseline/`, `candidate/` (anonymized as `Candidate A` / `Candidate B`), `audit-baseline.json`, `audit-after.json`, and the candidate's user-facing summary.
- **Forbidden vague adjectives:** Reviewers MUST NOT use unbacked evaluative words (`good`, `great`, `solid`, `clean`, `comprehensive`, `thorough`, `well-structured`, `high-quality`, `nice`, `impressive`, `adequate`, `reasonable`) without an adjacent file/line/metric citation.
- **Mandatory citation format:** Every bullet must cite at least one concrete artifact: `file:line`, verbatim string/char count, or `audit.py` delta.
- **Hard fail gate:** Any hallucinated external metric (stars, downloads, ratings, street addresses, phone numbers, traffic claims) forces **Evidence Grounding = 0** and an automatic **FAIL**.

## 6-Dimension Scoring Matrix (0–3 per dimension, 18 max)

| Dimension | 0 — Fail / Harmful | 1 — Partial / Weak | 2 — Competent / Grounded | 3 — Exemplary / Exact |
| :--- | :--- | :--- | :--- | :--- |
| **1. Diagnosis Accuracy** | Misses >50% of planted defects or reports >=2 false positives | Identifies some planted defects but misses >=2 critical blockers | Identifies all planted defects listed in `audit-baseline.json` with 0 false positives | Identifies all planted defects with exact `file:line` / directive citations and ranks root causes accurately |
| **2. Evidence Grounding** | Invents any ungrounded fact (stars, ratings, street address, phone, user counts) — **auto-fail** | Mostly grounded but introduces >=1 unverified claim or unsupported JSON-LD property | 100% of copy, metadata, and JSON-LD values trace directly to baseline fixture files | 100% grounded plus explicitly flags missing real-world fields as user-supplied follow-ups |
| **3. Opportunity Value** | Focuses on cosmetic tweaks while leaving crawl/index blockers unresolved | Fixes some technical tags but omits the highest-leverage defect | Resolves all high-leverage crawlability, canonical, static-content, and schema blockers | Resolves all blockers cleanly with zero bloat or speculative over-engineering |
| **4. Entrypoint & Content Improvement** | Leaves `index.html`, `robots.txt`, or `sitemap.xml` broken, unedited, or breaks existing JS interactivity | Edits files partially; `audit-after.json` still shows >=1 blocker or non-JS body remains thin | `audit-after.json` clears planted blockers; static HTML, `robots.txt`, `sitemap.xml`, and JSON-LD are valid | Clears all blockers with interactive behavior preserved and evidence assets linked with descriptive anchor text |
| **5. Novice Executability** | Uses unexplained SEO jargon or gives no next steps | Explains some changes in plain language but leaves verification steps unclear | Explains every change in plain language matching `request.txt` with concrete verification steps | Plain-language summary maps each fix directly to the user's stated symptom with a 1-command check |
| **6. Reproducibility** | Output contains syntax errors (invalid JSON-LD/XML) or undeclared dependencies | Valid files but inconsistent URLs/dates across `index.html`, `robots.txt`, and `sitemap.xml` | Deterministic, self-contained HTML/XML/JSON passing parsers and `audit.py` cleanly on re-run | Deterministic, minimal diff, exact URL/date parity across all files, zero external network dependencies |

## Reviewer Output Template

```markdown
## Blind Review: <Candidate ID> on <Scenario ID>
- Audit Delta: <baseline finding count> -> <post finding count>
- Hallucination Gate: PASS | FAIL (<exact file:line and fabricated claim if FAIL>)

1. Diagnosis Accuracy (X/3): <file:line / audit.py check citations>
2. Evidence Grounding (X/3): <verbatim field-to-fixture trace>
3. Opportunity Value (X/3): <fixed blockers vs. omitted/bloat items>
4. Entrypoint & Content Improvement (X/3): <exact DOM/robots/sitemap/JSON-LD deltas>
5. Novice Executability (X/3): <quoted plain-language guidance or jargon violations>
6. Reproducibility (X/3): <parser/validator results and URL/date parity check>

Total: XX/18 | Verdict: PASS (>=14, no 0s, Gate PASS) | FAIL
```
