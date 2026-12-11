# Controlled HTTP before/after benchmark

This is a fictional website fixture, measured through a real local HTTP server on December 5, 2026 (Asia/Taipei). The server assigns an ephemeral localhost port recorded in each report.

| Finding level | Before | After |
| --- | ---: | ---: |
| Error | 2 | 0 |
| Fix | 4 | 0 |
| Review | 4 | 0 |

The changes removed an unintended Google-specific noindex header, repaired a broken documentation link and invalid JSON-LD, supplied titles/canonicals/descriptions, and exposed meaningful page text.

- [Before JSON](before.json) · [Before report](before.md)
- [After JSON](after.json) · [After report](after.md)
- [Machine-readable comparison](comparison.json)
- [Fixture source](../../tests/fixtures)

Google organic rank and AI citations remain unobserved. The measured outcome is the HTTP/content condition of this fixture.

## Reproduce

```bash
python3 -m unittest discover -s tests -v
python3 tests/run_fixture_benchmark.py
```

Fresh reports are written to `.work/fixture-benchmark/`; the original published observations remain here.

The second command starts the local server, runs both audits, and writes fresh reports here. Timestamp and port change between runs.
