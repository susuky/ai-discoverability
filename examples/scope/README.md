# Can a freelancer find Scope?

[Scope](https://susuky.github.io/productive-ui/apps/scope/) is a browser-based proposal editor. The experiment targets the app and its source folder. Finding the parent repository alone does not identify the product.

## What surfaced

On December 12, 2026, we ran two [web searches](search.json). Neither returned an official Scope URL. The task query returned 20 entries and the brand plus job query returned 19. ScopeCraft appeared at positions 1 and 4 respectively. It is a different product. The positions refer to the aggregation tool's returned order. Google rank was unobserved.

We also asked two fresh Codex CLI sessions to recommend one offline proposal builder that could produce PDFs and transfer editable files without an account. The [complete answers](recommendation.json) both picked [Phien's Freelance Proposal Builder](https://chenphiengmailcom.itch.io/freelance-proposal-builder), third in the task search. They used different labels for the same URL. Neither recommended Scope. The sessions had instructions enabled and chose their own live searches. A shared URL does not establish which result led to the recommendation.

The publisher describes offline use, price, PDF printing, a 20-proposal browser limit and JSON transfer on one page. The [store instructions](https://itch.io/docs/buying/already-bought) explain guest checkout. The checks cover these published claims. We did not purchase or run the competing product.

## What a visitor can check

Scope's [original entry](https://github.com/susuky/productive-ui/blob/a5efbd2695d4f373f7ee6fd114e175ec9165c1de/docs/apps/scope/index.html) called it “Clear proposals for independent work”. Without JavaScript it only asked the visitor to enable scripts. The [product page](https://susuky.github.io/productive-ui/apps/scope/) now names the job and explains how to keep an editable copy. The [instructions](https://github.com/susuky/productive-ui/tree/main/docs/apps/scope) give the transfer steps and the limits of browser storage.

Open a proposal, change a quantity and reload. Save the client PDF through Print. Export JSON and open it in a second browser, then edit the price. These steps test the job behind the question. The observations above precede the page changes.

## Reproduce the [report](RESULTS.md)

From the repository root run

```bash
python3 skills/ai-discoverability/scripts/evaluate.py report \
  examples/scope/search.json examples/scope/recommendation.json \
  --markdown examples/scope/RESULTS.md
```
