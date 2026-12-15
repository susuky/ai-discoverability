# Did AI recommend my product or just mention it?

Look for **what the answer tells the reader to choose**, then check where its links lead. A name can come straight from the question. A recommended product can have a poorly sourced claim.

## One recommendation, two different judgments on the same page

A learner wanted an offline phone app for Traditional Chinese flashcards, with CSV import, another try at missed cards and a way to move progress. [Read the original answer](../after/recall-answers.json#L34-L78) or [jump to the recommendation and citations](../after/answers-sources.md#recall-one-r1).

**Gemini chose Anki.** The product being measured was [Recall by Productive UI](https://susuky.github.io/productive-ui/apps/recall/). In this signed-out Gemini web session on December 13, 2026 UTC, Recall received a recommendation in **0/1 answers** and a citation in **0/1 answers**. The source table records seven judgments across five URLs for the alternative. With no Recall citation to review, Recall's citation precision is undefined.

The Recommendations table's **`Target=no` refers to Recall**; Anki is explicitly recommended. A captured official destination is a separate identity check. If Anki itself becomes the tracked target while its recommendation URL stays empty, the same words can yield `Target=unresolved` and 0/1 confirmed matches. That does not make the recommendation a mere mention. [Replay both target configurations](../../../research/reviews/mention-or-recommendation/). Citation support is the third question, assessed for each claim below.

| What the learner needs to check | Evidence |
| --- | --- |
| Can I map CSV columns to card fields? | **Supported, row 2.** The cited [Anki text import manual](https://docs.ankiweb.net/manual/importing/text-files) explains UTF-8 input and mapping fields. |
| How do I open the file on an iPhone? | **Unsupported by that page, row 4.** The same manual omits the iPhone step. |
| Where is the missing step documented? | **Follow-up, December 15.** The [AnkiMobile Deck List](https://docs.ankiweb.net/ankimobile/deck-list) tells users to open a correctly formatted CSV in AnkiMobile from the file manager. Gemini did not cite this page. |

The later source helps the learner finish. It leaves the [original judgments](../after/recall-answers.json#L179-L236) intact.

## What a name alone can hide

Two [brand questions in English and Traditional Chinese](../../productive-ui/discovery/recommendation-bank.json#L118-L201) supplied the name *Productive UI*. Both answers repeated it. Both discussed npm dependency listings. The Chinese answer also discussed a design term. Neither led to the [official installation](https://susuky.github.io/productive-ui/install/).

That is **0/2 branded answers with an official destination**. These Codex sessions ran on December 12, 2026 UTC with custom instructions enabled. They measure whether an answer identifies a named product. The flashcard question supplied no brand.

## Replay the evidence

From the [repository](https://github.com/susuky/ai-discoverability) root with Python 3.10+, run the following offline. An [installed skill](../../../skills/ai-discoverability/references/measurement.md#replay-a-saved-answer-with-the-installed-skill) needs just the recorded answer for the first check.

```bash
E=skills/ai-discoverability/scripts/evaluate.py
python3 "$E" sources examples/strategies/after/recall-answers.json \
  --markdown .work/recall.md
python3 "$E" report examples/strategies/after/recall-answers.json \
  examples/productive-ui/discovery/recommendation-bank.json \
  --markdown .work/answers.md
```

In `.work/recall.md`, compare citation rows **2** and **4**. In `.work/answers.md`, find **Recall** and **Branded answers with an official destination**. The second file also summarizes the ten nonbrand answers in the bilingual run. These commands replay stored judgments. [Collect new answers for your own product](../../../skills/ai-discoverability/references/measurement.md#prepare-a-fixed-run) to measure it.

## Give the reader a way to test the overlooked product

Try the learner's task in [Recall](https://susuky.github.io/productive-ui/apps/recall/) in a fresh browser.

1. Choose **Import CSV → Example CSV** to download [two French cards with Traditional Chinese answers](https://susuky.github.io/productive-ui/apps/recall/french.csv). Load that file with **Choose CSV**, name the deck and leave **First row is a header** checked.
2. Choose **Preview → Import**. Reveal *le sentier* (小徑) and choose **Again**. Reveal *la clairière* (林間空地) and choose **Got it**. The first card returns in the same round.
3. Reveal it again. Choose **Backup → Export all decks as JSON**. In another fresh browser, open Recall and choose **Import backup**, select your file and choose **Import**. Reload the same day. The revealed *le sentier* should still be on screen with **1 of 2 reviewed today**.

[Inspect the actual export](recall-backup.json) from the December 15 UTC check. Its review dates use the browser's local day. Use a fresh export to reproduce the same-day count.

[How this example was chosen and checked](study.md) · [Use AI Discoverability](../../../README.md#use-the-skill)
