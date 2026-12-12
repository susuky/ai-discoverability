# Independent evaluator and discovery study review

The [first findings](findings.md) retain the initial generic-name and case-attribution defects. The [final independent recheck](recheck/report.md) confirms their repair, original denominator behavior and traceable destination matching. Its [earlier recheck](recheck/report-before-link-repair.md) and original outputs preserve the subsequently repaired punctuation failure.

The reviewer independently replayed twenty run files from a temporary skill installation: 381 search rows, 18 signed-out answers and 65 selected source checks. Raw case data lives in [the four-product study](../discovery-study/).

Original command records used the temporary .work/independent-review location. The same scripts are retained here at the equivalent directory depth. The full study replay checks the agreed prompt bank against an adjacent `../productive-ui/WORKING_PLAN.md` checkout. The two standalone evaluator probes need only this repository and Python 3. Run from the repository root:

```bash
python3 examples/independent-review/probes.py
python3 examples/independent-review/recheck/links.py
python3 examples/independent-review/recheck/replay.py
```

The eleven synthetic link trials contain seven supported destinations and four analyst annotations without matching evidence. Expected presence 7/11; ranked cutoffs 7/7. Original failed and corrected outputs remain separate.

The [published installation replay](published-install.json) installs from GitHub, prepares and imports all twenty preserved run files, then generates the metrics and source reports. All 381 search rows, 18 signed-out answers and 65 source checks match the original observations.
