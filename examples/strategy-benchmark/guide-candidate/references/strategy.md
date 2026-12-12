# Compare what a reader can verify

Write down the question in the reader's words. Use the same task and input on the target and the closest alternative. Pick the first material difference that can explain a failed decision or action.

| Observation | What to inspect | Useful change and replay |
| --- | --- | --- |
| Another project owns the name in results | Follow the result to its owner, repository, package and demo. Check where the reader lands if they start from the repository. | Put the maintainer, category and official action together. Follow the link in both directions and use the exact install command in a clean project. |
| A broad query finds unrelated tools | Read the opening results. A component library, a coding skill and a finished app can solve different jobs. | Keep the broad query in its group. Expose a route by task or format in the existing collection. Find the right product from that route without knowing its name. |
| Another answer keeps appearing | Follow a cited review to the original claim, sample and measured result. Check whether the review ran the task, read documentation or copied another listing. | Expose the missing comparison point, such as file compatibility, limits or a reversible edit. Have a new reader reproduce it. Count syndicated copies as one underlying observation. |
| The page promises a result that a reader cannot check | Compare the linked file with the claim. Try a real import, edit and export. Check the destination application. | Fix the operation or narrow the claim to what works. Make the exact sample and output available at the decision point. |
| Readers switch language or device and lose the task | Start with a natural local-language question. Follow the localized entry, language switch, mobile action and help link. | Carry the same product, sample and evidence through the switch. For separate translated URLs check self-canonicals and reciprocal language links. Preserve accurate untranslated product and file names. |
| A new release has no search history | Record first public status, depth, query, provider and date. Check initial HTML and rendered navigation against the same source. | Put one independently usable example in the maintained entry. Test its first useful output now. Keep this target separate from older release comparisons. |

For a decision that depends on competing sources, retain the exact query or answer quote, provider, dated URL, actual source owner, relevant passage, action tried and result. Keep later verification URLs separate. Repeated mentions tell you which sources to investigate. Attribution requires the original retrieval trail.

## Check a linked example

This two-request check looks for literal text on a page, the specified link, and a passage in the linked document. Run it with a project installation or set `SKILL_DIR=skills/ai-discoverability` in a source checkout. Use your own text and source path to test another page.

```bash
SKILL_DIR=.agents/skills/ai-discoverability
python3 "$SKILL_DIR/scripts/evidence.py" \
  https://susuky.github.io/productive-ui/apps/recall/ \
  --claim "two French flashcards" --source french.csv \
  --evidence "le sentier,小徑"
```

Read `entry.found`, `linked` and `document.found` in order. The tool follows the requested link when present, resolves relative paths against the document base, and preserves the exact query and fragment during link comparison. Text matching covers the whole destination document. It uses case-sensitive phrases with whitespace collapsed in initial HTML, text, CSV or JSON. CSS and script-driven behavior need a browser replay.

Exit 0 means all three checks matched. Exit 1 identifies a missing phrase or link. Exit 2 covers invalid input or an unresolved reading, including HTTP errors, truncated responses and unsupported files. Inspect the reported final URLs, then judge support in context. For the example, download the CSV and import both cards in the app. Check both translations. A claim about preserving study progress calls for reviewing a card, moving the data and checking the schedule on reopening.

For results from search and AI, use the [source index](measurement.md#trace-competitors-and-sources). For publication and canonical checks, see [implementation](implementation.md).
