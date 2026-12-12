# Four discovery tests before and after publication

On December 12, 2026, each round returned **zero official destinations across 20 public searches and nine signed-out Gemini answers**. The search sample changed from 194 to 187 results. The choice for offline proposals changed from ProposalForge to LibreOffice Writer. Productive UI, Scope, Recall and Loomlet remained absent.

| Product | Searches before → after, results inspected | Brand and other search hits per round | Gemini before → after, confirmed / assessed | Top 3 and top 5 per round |
| --- | --- | --- | --- | --- |
| Productive UI | [141](productive-ui/search-before.json) → [134](productive-ui/search-after.json) | 0/2 and 0/12 | [0/6](productive-ui/answers-before.json) → [0/6](productive-ui/answers-after.json) | No ranked answers |
| Scope | [19](scope/search-before.json) → [17](scope/search-after.json) | 0/1 and 0/1 | [0/1](scope/answers-before.json) → [0/1](scope/answers-after.json) | 0/1 at each cutoff |
| Recall | [18](recall/search-before.json) → [18](recall/search-after.json) | 0/1 and 0/1 | [0/1](recall/answers-before.json) → [0/1](recall/answers-after.json) | 0/1 at each cutoff |
| Loomlet | [16](loomlet/search-before.json) → [18](loomlet/search-after.json) | 0/1 and 0/1 | [0/1](loomlet/answers-before.json) → [0/1](loomlet/answers-after.json) | 0/1 at each cutoff → no eligible ranks |

The search columns use ChatGPT public search aggregation, one literal query per request and a 365-day window. Each record preserves all returned titles and URLs in order. The two brand spellings are `productive ui` and `productive-ui`. The other twelve queries include the broad `llm ui` and `design skill`. The ten narrower queries had 0/10 hits each round. [Google's direct brand query](https://www.google.com/search?q=productive-ui&hl=en&gl=tw&pws=0) returned a traffic challenge [before](productive-ui/google-before.json) and [after](productive-ui/google-after.json) in signed-out Chromium. Google organic rank is unobserved.

All six Productive UI answers in each round group tools by use. The ranking denominators are zero. The app questions ask for one tool. The second Loomlet answer adds a conditional Android alternative after the primary pick. That one-position prefix leaves both cutoffs unknown. Zero official citations in each round leaves zero eligible claims for target precision and coverage. The research goals remain Google rank 1 for `productive-ui`, 100% brand visibility, 80% top five, 60% top three and 90% supported citations with full review.

## What changed on the public pages

The [baseline](https://github.com/susuky/productive-ui/tree/b72170322e2d91566b4ceccf32852288139f1fb7/docs) and [release](https://github.com/susuky/productive-ui/tree/2b7998a3cf489ccecf94e2f1c4926685d402f78e/docs) can be inspected alongside the [first public response fields](public-before.json) and [repeat capture](public-after.json). All five entry pages returned HTTP 200 with matching canonicals in both rounds. The repeat began at 05:59 UTC, about seven minutes after deployment. It measures immediate public visibility. Recrawl timing is unknown.

### Productive UI · let a prospective installer verify the output

The first brand results were [a project management pricing page](https://productive.io/pricing/) and [a Dribbble shot](https://dribbble.com/shots/19382567-Productive-App-UI). [llm-ui](https://llm-ui.com/) serves a React rendering task. The more relevant `ui agent skill` search returned [UI Archives](https://www.uiarchives.com/blog/best-agent-skills-for-ui-design) second. The first Gemini answer cites its comparison under the non-www host. Its advice assigns skills to specific stages, including using Impeccable to critique a design. [Impeccable's gallery](https://impeccable.style/gallery/) lets visitors compare results.

The revised [install page](https://susuky.github.io/productive-ui/install/) and both READMEs give a visitor a repeatable check. Open the queue, assign REL-107 to Mina, reload, archive the record and undo. Follow the original brief and compare the same task. The visible owner and restored record let the reader evaluate the interaction beyond a screenshot. After publication, the hyphenated brand still led to Dribbble. [UI Archives](https://uiarchives.com/blog/best-agent-skills-for-ui-design) recurred in the first answer. Impeccable appeared in five of six answers in each round.

### Scope · keep the example, export and source together

The [first task result](https://chenphiengmailcom.itch.io/freelance-proposal-builder) offers a single-file offline proposal tool, JSON and PDF. [FWD Tools](https://fwdtools.com/proposal-builder/) pairs an example with export. Gemini joined the [VisionQuantech editor](https://proposals.visionquantech.com/) to [another ProposalForge repository](https://github.com/ICodingStack/ProposalForge). The editor prints through the browser. The repository identifies a different demo and uses jsPDF and html2canvas. The claimed ownership link lacks support.

[Scope](https://susuky.github.io/productive-ui/apps/scope/) gives readers a specific price to verify. Select Seasonal landing page in the Morrow example and watch $4,500 become $4,950. Open the example with the choice retained. The page exposes its source and license alongside the example. The second task search put FWD Tools first. Gemini switched to LibreOffice Writer, whose [published guide](https://books.libreoffice.org/en/WG262/WG26207-PrintingPublishing.html) explains how a hybrid PDF retains an editable copy.

### Recall · make the mobile import claim testable

[Free Flashcards](https://github.com/djpeach/free-flashcards) surfaced for CSV and offline study. A different [Recall](https://lumenlabs.works/recall/?ct=partners) led the brand search. Gemini suggested importing text files directly on Android. The cited [AnkiDroid manual](https://docs.ankidroid.org/) directs text imports to the desktop application. The [Anki manual](https://docs.ankiweb.net/manual/exporting) also makes the consequences of replacing a collection worth checking.

[Recall by Productive UI](https://susuky.github.io/productive-ui/apps/recall/) offers a two-row [French–Traditional Chinese CSV](https://susuky.github.io/productive-ui/apps/recall/french.csv) before JavaScript loads. Open Import CSV from the home screen and check both pairs, `le sentier,小徑` and `la clairière,林間空地`. A reader can test import with the supplied file before trusting personal study material to it. [Cniflash](https://www.cniflash.com/) led the repeat task search with CSV and a JSON backup. The second Anki answer repeated the Android import claim and omitted the [version limit on skipped learning steps](https://docs.ankiweb.net/faqs/learning-steps-skipped-or-repeated).

### Loomlet · make a completed row produce a predictable next state

[Pixvael](https://pixvael.com/bead-loom-pattern-maker) gives a row sequence and material counts. [Threadologie](https://threadologie-app.com/) and its [store listing](https://play.google.com/store/apps/details?id=com.lululab.threadologie) describe row tracking and bead counts. The closer spelling [LoomET](https://loomet.app/showcases) led Loomlet's brand query.

[Loomlet](https://susuky.github.io/productive-ui/apps/fieldwork/) retains its existing URL. Open Patterns → Weave a two-color check → Open pattern → Weave. Finish row 1 (A B A). The next row reads B A B and the remaining counts read 4 A and 5 B. Readers can inspect the [starter file](https://susuky.github.io/productive-ui/apps/fieldwork/starter.loomlet.json) without running JavaScript. The repeat task search led to [Bead Pattern](https://beadpattern.net/bead-loom-pattern-maker). Both answers chose Threadologie. The second also suggested Biser Studio for Android tiling or mirroring.

## How the sample was collected

Each completed answer began in a new Chromium process with a fresh profile, at [Gemini](https://gemini.google.com/app) in English, 1440 × 960. The browser showed “Sign in to save activity” and Auto. Google did not expose the underlying model or the serving country. The only text entered was the original question. No account, prior conversation, custom instructions, connected files, project path or installed skill list entered the answering session. See [Google's signed-out behavior](https://support.google.com/gemini/answer/13275745). Account-specific memory and custom instructions are recorded as inapplicable in this group.

- [Setup attempts](setup-gemini.json) retain five incomplete source captures and an interrupted search. Source panels were then expanded through “Show all”. In the repeat, [two initial views](setup-gemini-after.json) stopped before the prompt was entered. Each then started in a fresh profile. The table uses the first complete captures. [Other access attempts](access.json) remain separate.
- A [fresh agent pilot](productive-ui/agent-pilot.json) exposed user preferences and the installed skill list. Memory was unknown. One of its planned nine prompts was answered, with Impeccable first. Eight remained unobserved across the four `agent-pilot.json` files. Its strict denominator is zero.
- Each trial retains the full visible answer, inline links and citation groups. A page linked multiple times in one answer was checked once after removing browser text highlights. The raw groups keep those links intact. The review pairs one specific answer quote with a short source excerpt or a description of the supporting or conflicting passage. Before publication, 29 of 34 page checks supported the selected claim, four did not, and one Reddit page remained inaccessible. After publication, 26 of 31 supported the selected claim and five did not. One Wingzero judgment used the indexed article text when the live page rejected access. Two Productive UI answers supplied no links. These checks describe competing sources. Official target claims have their own denominator.
- The [earlier case](../productive-ui/discovery/RESULTS.md) retains its published calculations under the earlier rules. The current evaluator checks the recommended URL against the raw answer, inline links and source panels. A matching name or analyst-entered URL alone remains unresolved in the assessed denominator. Loomlet is configured as a distinctive name. Its initial answer mentioned Threadologie alone. Beadloo appeared in an incomplete setup capture. Strict cold sessions explicitly exclude private context. An explicit first place establishes both cutoffs even with only two ranked entries.

## Reproduce the observations

From the repository root, use Python 3 and a writable output directory.

```bash
E=skills/ai-discoverability/scripts/evaluate.py
D=examples/discovery-study
mkdir -p .work/study-report
python3 "$E" report "$D"/*/search-*.json "$D"/*/answers-*.json "$D"/*/agent-pilot.json \
  --output .work/study-report/metrics.json --markdown .work/study-report/results.md
python3 "$E" sources "$D"/*/search-*.json "$D"/*/answers-*.json \
  --output .work/study-report/sources.json --markdown .work/study-report/sources.md
```

For a new sample, use the [fourteen original queries and six questions](../../skills/ai-discoverability/evals/productive-ui-study.json) with `prepare --kind search` and `prepare --kind ai`. Each app's run file is itself a reusable suite. [The CLI guide](../../skills/ai-discoverability/references/measurement.md) covers importing captures. [Three directory submissions, a worked article and app listings](submissions/) are ready for review. No submission was sent.

[Independent first review and final recheck](../independent-review/) preserve the original failures, unchanged probes, repaired results and complete paired-data replay.
