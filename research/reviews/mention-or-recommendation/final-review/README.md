# Independent replay of the recommendation example

**Release decision — pass.** The English and Traditional Chinese entry points lead to a reproducible distinction between a recommendation, the identity of the tracked product and evidence for a specific claim.

I opened both README entry points. Their quick starts already disclose the expected recommendation. I inspected the captured answer and generated local outputs before reading the detailed case, without consulting prior reviewer reports. The real answer explicitly picks Anki. AnkiDroid and AnkiMobile are clients in that one recommendation. The tracked app, Recall, appears in neither the recommendation nor the citations. The result is 0/1 confirmed recommendations and 0/1 citing answers for Recall. Citation precision for Recall has no denominator.

## Reproduction and observations

- On Node 24.15.0, a new project folder installed the public package with `npx --yes skills add susuky/ai-discoverability --skill ai-discoverability -a codex -y`. I ran the installed `.agents/skills/ai-discoverability/scripts/evaluate.py` and the checkout CLI against the [saved answer](../../../../examples/strategies/after/recall-answers.json). Both `sources` and `report` worked on the first run. The source index shows Anki at rank 1, an empty recommendation URL and `Target=no` for Recall.
- As an independent contrast, I kept the captured response, recommendation row, citations and question unchanged in a temporary input and set the tracked target to Anki with the official entry `https://apps.ankiweb.net/`. The installed CLI returned `Target=unresolved` and 0/1 confirmed matches. That row lacks its own captured official destination. The explicit recommendation survives.
- The index has seven citation judgments across five URLs, six recorded as supported. I independently checked the disputed pair against [Text Files](https://docs.ankiweb.net/manual/importing/text-files). It documents UTF-8 and field mapping, supporting row 2. It gives no iPhone file-opening procedure, leaving row 4 unsupported by that page. [The Deck List](https://docs.ankiweb.net/ankimobile/deck-list) supplies that procedure. It is a follow-up source outside the captured answer.
- I also ran the installed report on both the saved answer and the [bilingual question bank](../../../../examples/productive-ui/discovery/recommendation-bank.json). The two branded answers repeat Productive UI from their prompts. They discuss npm dependency listings and, in Chinese, a design concept. Neither links to the official project. The reported 0/2 official destinations matches both originals.

These observations use recorded sessions. No new model answer was collected. The original inputs and evaluator were left unchanged.
