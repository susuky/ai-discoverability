# Independent recheck, final

All reproduced findings were resolved in the frozen evaluator and paired data. The separate [first recheck](report-before-link-repair.md) and its outputs preserve the three initially failed formatting examples. The unchanged links.py probe now confirms all seven genuine destinations, including full-width punctuation, backticks and bold. Four URL annotations without matching captured evidence stay unresolved. Confirmed presence is 7/11 and each ranked cutoff is 7/7 in this synthetic test.

All original prompt, partial rank, context and citation probes retained their corrected results. The independent paired replay from a temporary installation yielded the same values before and after the link formatting repair. Both phases use 5 brand searches, 12 category searches, 3 app task searches and nine signed-out Gemini Auto answers. All 381 search entries and the 65 selected competing-source claim checks matched the raw capture records and source lists. No target appeared. No target precision or review denominator exists. The linked first recheck includes phase timings and exact product denominators. The case uses the observed timestamps, with separate later creation times for assembled run files.

```bash
D=.work/independent-review/recheck
python3 "$D"/links.py > "$D"/links-fixed.txt
python3 .work/independent-review/probes.py > "$D"/probes-fixed.txt
diff -u "$D"/probes{,-fixed}.txt
python3 "$D"/replay.py > "$D"/replay-fixed.txt
diff -u "$D"/replay{,-fixed}.txt
```

All commands exited 0. Both diffs were empty. No mismatches in the fixed outputs. No production files, captures, existing tests or plans modified by the reviewer.
