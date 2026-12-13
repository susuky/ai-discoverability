# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Captured counts include incomplete answers; usable counts require complete captures and assessments.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## baseline · Canvas

fixture · not exposed · offline · unknown · unknown · unknown

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

Unresolved recommendations (name only or URL absent from answer links) in only-check-r1, no-url-r1. These remain in the assessed sample and contribute no confirmed hit.

Unresolved citations (trial and entry numbers) in only-check-r1 [1], wrong-path-r1 [1]. Missing answer links exclude these entries from official hits, precision and coverage.

Branded answers with an official destination 1/1 (100.0%).

| Search query | Group | Inspected | First target rank |
| --- | --- | ---: | --- |
| 無網路繪圖軟體 | category | 3 | Absent from captured results |
| drawing with pen tools | category | 1 | 1 |
| watercolour sheets | category | 2 | Absent from captured results |

### Non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Captured | Usable | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| context_unknown / context_unknown | en | category | 2 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| mock / cold_session | en | category | 1 | 1 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| mock / cold_session | en | task | 6 | 6 | 6 | 3/6 (50.0%) | 1/5 (20.0%) | 1/4 (25.0%) |
| mock / cold_session | zh-TW | task | 2 | 2 | 2 | 2/2 (100.0%) | 2/2 (100.0%) | 2/2 (100.0%) |
| mock / context_unknown | en | task | 1 | 1 | 1 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| mock / private_context | en | task | 1 | 1 | 1 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |

Citation outcomes for usable complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| context_unknown / context_unknown / en / category | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| mock / cold_session / en / category | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| mock / cold_session / en / task | 1/6 (16.7%) | 1/6 (16.7%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| mock / cold_session / zh-TW / task | 1/2 (50.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/2 (50.0%) | 0 / 1 / 1 |
| mock / context_unknown / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| mock / private_context / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 5/8 (62.5%); top 3 3/7 (42.9%); top 5 3/6 (50.0%).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/branded/zh-TW | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| ai/category/en | 3 | 1 | 1 | 1 | — (0 valid) | — (0 valid) | — (0 valid) |
| ai/task/en | 8 | 8 | 0 | 0 | 3/6 (50.0%) | 1/5 (20.0%) | 1/4 (25.0%) |
| ai/task/zh-TW | 2 | 2 | 0 | 0 | 2/2 (100.0%) | 2/2 (100.0%) | 2/2 (100.0%) |
| search/category/en | 2 | 2 | 0 | 0 | — (0 valid) | 1/1 (100.0%) | 1/1 (100.0%) |
| search/category/zh-TW | 1 | 1 | 0 | 0 | — (0 valid) | 0/1 (0.0%) | — (0 valid) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / branded / zh-TW | 1/1 (100.0%) | — (0 valid) | — (0 valid) | 0/1 (0.0%) | 0 / 0 / 1 |
| ai / category / en | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / task / en | 1/6 (16.7%) | 1/6 (16.7%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| ai / task / zh-TW | 1/2 (50.0%) | 0/1 (0.0%) | 0/1 (0.0%) | 1/2 (50.0%) | 0 / 1 / 1 |

Eligibility: ai/branded/zh-TW {"eligible": 1}; ai/category/en {"blocked": 1, "incomplete_capture": 1, "unobserved": 1}; ai/task/en {"context_not_cold": 2, "eligible": 6}; ai/task/zh-TW {"eligible": 2}; search/category/en {"eligible": 2}; search/category/zh-TW {"eligible": 1}.
