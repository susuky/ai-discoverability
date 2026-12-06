# Bing response controls: three reproduced gaps repaired

Observed **2026-12-06 UTC**. Baseline implementation: [14ce264](https://github.com/susuky/ai-discoverability/commit/14ce264aab39c96696b44cc20f2c6c12de809a26).

The auditor already read provider-scoped HTTP headers, but emitted indexing and snippet findings only for Google. An existing HTTP fixture contained `bingbot: noindex`; Bing's exclusion was absent from the report.

Three new regressions were run against that implementation before editing it. All three failed because the Bing observation fields were missing. The focused repair adds `bingbot_directives`, `bingbot_noindex`, `bingbot_nosnippet`, and corresponding findings. Parameterized AI directives keep their bot scope.

## Actual HTTP cases

| Response | Observed Google result after repair | Observed Bing result after repair |
| --- | --- | --- |
| Bing-only noindex plus a generic zero-length snippet header | No indexing exclusion; snippet restricted | Indexing excluded; snippet restricted |
| Generic noindex plus Bing-only nosnippet and noarchive metadata | Indexing excluded; snippet unrestricted | Indexing excluded; snippet restricted; literal noarchive retained |
| Bing AI Training/Grounding header plus Google-only nosnippet | Google-only snippet restriction | Both literal AI preferences retained; no indexing/snippet exclusion inferred |

The fixtures run through the repository's local HTTP server and exercise the same audit entry point used on public URLs.

## Retained verification

| Verification | Actual result | Evidence |
| --- | --- | --- |
| Original implementation | 3 regression errors | [Original output](before-tests.txt) |
| Revised implementation | 19 tests passed, including the 3 regressions | [Full output](after-tests.txt) |
| Existing controlled before/after fixture | 2 error, 4 fix and 4 review findings → 0 | [Before JSON](fixture-before.json) · [After JSON](fixture-after.json) · [Comparison](fixture-comparison.json) |
| Installable skill metadata | Valid | [Validator result](skill-validation.txt) |

The original fixture-benchmark and Productive UI observations retain their previous capture times. This directory holds the new run.

Reproduce the focused cases:

```bash
python3 -m unittest discover -s tests -p test_bing_controls.py -v
```

## Provider interpretation

Bing's [webmaster guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) and [snippet-control documentation](https://blogs.bing.com/webmaster/2020/4/Announcing-new-options-for-webmasters-to-control-their-snippets-at-Bing/) establish the index and preview behavior.

Microsoft's [AI preference transition](https://www.bing.com/webmasters/help/new-ai-preferences-2t1cc16d) starts honoring the new preferences on **2027-02-01**, as pages are crawled. The auditor preserves the received values for inspection. Training choices remain unchanged.

Google organic rank, provider indexing and AI citations remain unobserved in these local fixtures.
