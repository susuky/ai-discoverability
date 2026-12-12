# Discovery evaluator and paired captures, 12 December 2026

## One reproducible defect

`answer_links` at `skills/ai-discoverability/scripts/evaluate.py:111–112` includes a trailing full-width closing parenthesis, backtick or bold marker in the parsed URL path. In a one-place ordered prefix with Scope first and a second unranked alternative, `推薦 Scope（https://susuky.github.io/productive-ui/apps/scope/）。` returns `unresolved_url`, presence false, both cutoffs unknown. Enclosing the same URL in backticks or double asterisks has the same effect. The three expected hits would give 7/11 presence and 7/7 at each cutoff in links.py. The measured values were 4/11, 4/4, 4/4. The 18 signed-out answers contain no target URL, so their observed results are unaffected.

## Verified

All 14 original prompt probes passed. The four everyday phrases are accepted and direct English and Traditional Chinese product questions are rejected. All five Loomlet files classify the name as distinctive. The Beadloo note refers to the earlier partial source capture.

A manual target URL, conversation URL, judgment URL or other application's source link did not confirm a recommendation. Plain official URLs, standard Markdown links, inline links and source group URLs with text highlights all confirmed presence and the first position at both cutoffs. Unresolved name, other destination, unknown order, unknown/private/prior/disclosed sessions, incomplete, unassessed, blocked and unobserved samples retained their original treatment. Mixed claim precision was 1/2 and coverage 2/3.

A fresh project install prepared and reimported 20 runs and generated JSON and Markdown reports and source indexes. All imported trial fields matched their inputs. The 14 literal search strings and six questions matched joint plan section 5. Methods, prompts and targets matched for all eight before/after pairs, including Scope, Recall and Loomlet.

| Observation | Before | After |
| --- | --- | --- |
| UTC time range, including direct Google | 04:51:23–05:14:58.791 | 05:59:13.975–06:02:53.907 |
| Public aggregation, Productive UI / Scope / Recall / Loomlet | 141 / 19 / 18 / 16 | 134 / 17 / 18 / 18 |
| Result rows parsed directly from raw lists | 194 | 187 |
| Signed-out Gemini recommendations across nine answers | 51 | 56 |
| Confirmed target presence, Productive UI / Scope / Recall / Loomlet | 0/6, 0/1, 0/1, 0/1 | 0/6, 0/1, 0/1, 0/1 |
| Eligible answers at both ranked cutoffs, same order | 0, 1, 1, 1 | 0, 1, 1, 0 |
| Other sources, supported / unsupported / unreviewed | 29 / 4 / 1 | 26 / 5 / 0 |

Five live entry records had matching HTTP 200 and canonical URLs in both phases. Their second Last-Modified fields range from 05:52:03 to 05:52:04 UTC. All second captures followed the 05:59:11 public reread. Timestamps use observed_at, as run files were assembled later. Neither public aggregation round returned the target. Direct Google remained blocked in both observations. The private pilot stayed outside the strict denominator with one observed and eight unused slots. Five incomplete source captures, one interrupted search and two unsubmitted starts stayed separate.

Read all complete answers from both rounds. Verified all search titles, order and URLs against raw text, all recommendation and claim quotes against each answer, and every Gemini inline or source-panel destination against the set of recorded citations after stripping text highlights. Two repeat Productive UI answers had no links. No target citation judgments existed in either round. The competing-source totals above are counts of recorded judgments. The second Loomlet answer gives a primary pick and a conditional alternative. With one explicit position and no confirmed target, both cutoffs are unknown.

## Reproduce from the checkout

```bash
python3 .work/independent-review/probes.py > .work/independent-review/recheck/probes.txt
python3 .work/independent-review/recheck/replay.py > .work/independent-review/recheck/replay.txt
python3 .work/independent-review/recheck/links.py > .work/independent-review/recheck/links.txt
```

The first command runs the original, unmodified probe file. The scripts remove their own temporary installs. All commands exited 0. The URL comparison prints MISMATCH for each discrepancy. No production edits or new collection.
