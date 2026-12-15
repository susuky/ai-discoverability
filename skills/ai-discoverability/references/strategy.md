# Choose a discovery opportunity

A useful comparison ends in a decision someone can make or an action they can complete. Follow the branch that fits the observed gap. Skip unrelated checks.

## Trace the route into the result

Start from the visitor's problem, then inspect how the results describe it. Keep a broad request broad enough to reveal alternatives the product's current vocabulary excludes. If a query only returns products with one implementation or format, try the underlying goal in the audience's words. Keep exploratory variations separate from the fixed baseline.

Read the original result set or answer in order. Look for the closest substitute for the job, the page that supplies the decisive fact, and the destination the person actually uses. These may have different owners.

- A result for a name can lead to a fork or another product with the same name. Trace the official owner, repository, package and working destination in both directions. Record any second lookup that needed an owner hint separately.
- When a directory lists the same package more than once, follow each source link to its revision and subfolder. Try the first documented task from that copy. [Two examples](https://github.com/susuky/ai-discoverability/blob/main/examples/strategies/mention-or-recommendation/study.md#which-skill-does-the-directory-link-to) show an earlier revision missing a command and a study copy listed under the product name.
- A tutorial may attract the task query, a comparison may supply the reason to choose, and a repository may supply the working instructions. Follow each material link. Identify the original test or passage, the tested version, and any restrictions that affect the visitor. Count copied descriptions as one underlying source.
- Compare surfaces on their own terms. A package search may show a short description while a web result lands inside documentation. Open the exact entry each surface exposes. Follow a localized result through the action and evidence in that language. Preserve accurate product and format names.
- For saved runs, use the [source index](measurement.md#trace-competitors-and-sources). Keep the query, ordered results or answer, original citation, inspection date, relevant excerpt and action tried together. Record direct fetch failures alongside successful browser or search readings. Record later verification links separately. Attribute retrieval only when an actual retrieval record supports it.

Repeated appearances tell you where to investigate. Use available impressions, referrals, user requests or issue reports to assess demand. When those are absent, label the audience and expected effect as hypotheses. Explain what observed behavior justifies the work.

## Look for a difference that matters

Try to complete the same job on the strongest relevant alternative and the target. Compare the input a person has, the decision they must make, the effort to reach the result, and whether they can verify or use it afterwards. Use public examples or safe sample data. If the alternative is inaccessible, cite what its first-party material actually shows and keep the untested operation explicit.

| What the evidence shows | Where to intervene | What to test |
| --- | --- | --- |
| A useful destination exists but the journey starts in the wrong place | Repair the actual listing, route, ownership signals or access issue. Make the right action reachable from the observed entry. | A newcomer finds the intended product and begins the task without an owner hint or a private URL. |
| Visitors see several plausible options and cannot tell which fits | State the condition that separates them where people choose. Connect each materially different path to the relevant instructions, example and outcome. | Start with a different goal and see whether the visitor chooses the right route and can carry it through. |
| A frequently cited source answers a concrete question better | Inspect what establishes its claim. Supply a stronger first-party answer from an actual test, reproducible result or working procedure. Link it at the decision point. | A reader can inspect the decisive evidence and use it. Track the original query and cited URL on the next comparable observation. |
| Both products pass the easy demonstration | Try the realistic condition that makes the choice difficult. Follow one step beyond the demo or one step earlier into setup. | A meaningful difference survives a fair comparison, or the comparison rules out the proposed selling point. |
| The product cannot deliver the outcome that users seek | Identify the specific missing operation or compatibility boundary. Where authorized, implement it and verify the output with its consumer. Otherwise narrow the promise to a useful supported case. | The previously failing use now succeeds end to end and the original use still works. |
| The product works, but the audience starts on another site | Inspect why that source links to others and what its audience needs. Improve the relevant maintained entry or prepare the evidence and exact destination for an authorized submission. | Verify publication or receipt where authorized. Observe actual referrals, ranking or citations independently. |

Prefer the opportunity with a credible route to the audience and a substantial effect on their outcome. The first visible defect may be incidental. A small change at the point of use can matter more than another page, and a capability gap can justify changing the product itself. Keep complementary fixes together when any one alone would strand the visitor.

## Turn research into a working example

Start from a situation the visitor recognizes. Pick an input where the claimed benefit can be distinguished from a superficially plausible result. For a correction, show the symptom and an independent reference for the right outcome. For a rule or comparison, hold other inputs fixed and change the consequential choice. For a collection, follow the path with a materially different prerequisite or step.

Put the result where a visitor decides. Let them reach the example in the right state, change the relevant choice, and inspect what happened to their own result. A compact explanation or a direct link in the existing flow often suffices. Keep research notes, crawl logs and internal trials out of the public interface.

For a worked publishing example see [turning an interactive comparison into a readable study](implementation.md#turn-a-product-comparison-into-a-readable-study). The underlying comparison already existed. A visitor arriving directly needed the task, original evidence and relevant action on a stable page. The useful test was to read that page without the viewer, then open the exact comparison and inspect the source.

## Check a linked example

Use [evidence.py](../scripts/evidence.py) to locate a literal claim, an exact anchor and a passage in its destination. This helps when a public page and a separate example can drift apart. Set `SKILL_DIR` to the folder containing `SKILL.md` and `ENTRY` to the page URL. Substitute the actual link and phrases.

```bash
python3 "$SKILL_DIR/scripts/evidence.py" "$ENTRY" \
  --claim "two French flashcards" --source french.csv \
  --evidence "le sentier,小徑"
```

Read `entry.found`, `linked` and `document.found` in order. The script resolves the link against the document base and preserves the query and fragment in link comparison. It matches case-sensitive text with whitespace collapsed across the whole destination document in initial HTML, text, CSV or JSON. Exit 0 means all three matched, 1 means a missing phrase or link, and 2 means an invalid input or unresolved read.

Inspect the final URLs and the evidence in context. For this example, download the CSV through the page, import it and inspect both cards and their translations. If the product promises to preserve progress, study one card, move the data, and inspect the reopened schedule. Use the public instructions and actual output for the replay.
