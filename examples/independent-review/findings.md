# Independent before-capture replay

Run from ai-discoverability with `python3 .work/independent-review/replay.py` and `python3 .work/independent-review/probes.py`. Both create temporary project installs and remove them on completion. Observed outputs are in replay.txt and probes.txt. Probes are synthetic.

## Correctable findings

1. `scripts/evaluate.py` lines 137–154 reject ordinary task phrases “Which active recall app works offline?” and “Recommend a project scope app for freelancers.” because the next word is “app”. The same filter accepts explicitly assisted “Can Recall import CSV files?”, “Does Scope export PDFs?”, “Compare Scope with ProposalForge.” and “請比較 Recall 和 Anki 的 CSV 匯入。” for nonbrand trials. Preserve the ordinary phrases, and reject explicit product questions in both languages.
2. Frozen Loomlet targets omit `ambiguous_names: []`, so a distinctive name in “Can Loomlet track my rows?” passes. Use the documented explicit classification for this project's target configuration, preserving the old observations.
3. The Loomlet before trial mentions only Threadologie. Its note attributes Beadloo to the follow-up. That follow-up belongs to the partial sources attempt in setup-gemini.json at 2026-12-12T05:11:11.959Z. Fix attribution in the note.

The evaluator trusts a manually supplied recommendation URL even if no other captured material contains it. A null URL stays unresolved and a different project's URL stays other. If independently observed provenance is required, separate the link actually observed in the response or source panel from any researcher-supplied URL. All official target URLs were absent in the before evidence.

## Raw checks

Compared the exact 14 search and 6 question strings against joint plan section 5. Prepared 12 runs, imported every observed trial and regenerated JSON and Markdown reports and source indexes. All serialized trial data survived. Independently parsed every title, URL and rank from 20 raw lists, 194 results, with no target. Google was blocked. Read all nine signed-out Gemini answers and one private pilot answer. The sets of inline and source-panel destinations after removing text fragments matched every Gemini answer's recorded citation destinations. None of those answers recommended or cited its target. Productive UI 0/6 strict, zero ordered denominators. Each of the three apps 0/1 strict and 0/1 for each cutoff. The private pilot has one observed answer and eight unobserved pilot slots across the four runs. No target citation judgments. Six setup attempts excluded.

From an isolated install, confirmed name-only and unrelated-URL classification, explicit first rank in a one-item prefix, unordered and unknown-order presence, private and unknown contexts, unassessed, incomplete, blocked and unobserved exclusions. Synthetic mixed cited claims yielded 1/2 precision and 2/3 coverage.

Primary sources checked independently on 2026-12-12

- https://support.google.com/gemini/answer/13275745 describes signed-out limits on past chats, personalization and connected services.
- https://docs.ankidroid.org/ contradicts the direct text import claim in the captured answer.
- https://github.com/ICodingStack/ProposalForge lists its own GitHub Pages address and jsPDF/html2canvas. Its README does not identify the VisionQuantech editor.
- https://threadologie-app.com/ describes row and bead tracking.
- https://github.com/pbakaus/impeccable documents critique and audit commands.

No public changes, captures, plans, existing tests or production code were edited. After-publication evidence is outside this review.
