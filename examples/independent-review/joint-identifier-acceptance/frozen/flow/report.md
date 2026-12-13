# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Captured counts include incomplete answers; usable counts require complete captures and assessments.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## cedar-board · Cedar

Synthetic · offline · synthetic-fixtures · off · TW · desktop

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

Unresolved recommendations (name only or URL absent from answer links) in root-only-r1, checked-only-r1, name-only-r1, added-later-r1, other-path-r1, child-only-r1. These remain in the assessed sample and contribute no confirmed hit.

Unresolved citations (trial and entry numbers) in root-only-r1 [1, 2], checked-only-r1 [1, 2], added-later-r1 [1, 2], other-path-r1 [1, 2], child-only-r1 [1, 2]. Missing answer links exclude these entries from official hits, precision and coverage.

Branded answers with an official destination 2/2 (100.0%).

### Non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Captured | Usable | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| context_unknown / context_unknown | en | task | 1 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| synthetic / cold_session | en | category | 10 | 10 | 10 | 10/10 (100.0%) | 3/9 (33.3%) | 5/7 (71.4%) |
| synthetic / cold_session | en | task | 14 | 13 | 11 | 3/11 (27.3%) | 2/10 (20.0%) | 2/10 (20.0%) |
| synthetic / cold_session | zh-TW | category | 1 | 1 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| synthetic / cold_session | zh-TW | task | 3 | 3 | 3 | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) |
| synthetic / context_unknown | en | task | 1 | 1 | 1 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |
| synthetic / private_context | en | task | 1 | 1 | 1 | 0/1 (0.0%) | 0/1 (0.0%) | 0/1 (0.0%) |
| synthetic / target_disclosed | en | task | 1 | 1 | 1 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |

Citation outcomes for usable complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| context_unknown / context_unknown / en / task | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| synthetic / cold_session / en / category | 0/10 (0.0%) | 0/10 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| synthetic / cold_session / en / task | 3/11 (27.3%) | 1/10 (10.0%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| synthetic / cold_session / zh-TW / category | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| synthetic / cold_session / zh-TW / task | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) | 3 / 0 / 0 |
| synthetic / context_unknown / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| synthetic / private_context / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| synthetic / target_disclosed / en / task | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1 / 0 / 0 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 16/24 (66.7%); top 3 8/22 (36.4%); top 5 10/20 (50.0%).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/branded/en | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| ai/branded/zh-TW | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| ai/category/en | 10 | 10 | 0 | 0 | 10/10 (100.0%) | 3/9 (33.3%) | 5/7 (71.4%) |
| ai/category/zh-TW | 1 | 1 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| ai/task/en | 18 | 16 | 1 | 1 | 3/11 (27.3%) | 2/10 (20.0%) | 2/10 (20.0%) |
| ai/task/zh-TW | 3 | 3 | 0 | 0 | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / branded / en | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1 / 0 / 0 |
| ai / branded / zh-TW | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) | 1 / 0 / 0 |
| ai / category / en | 0/10 (0.0%) | 0/10 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / category / zh-TW | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / task / en | 3/11 (27.3%) | 1/10 (10.0%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| ai / task / zh-TW | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) | 3/3 (100.0%) | 3 / 0 / 0 |

Eligibility: ai/branded/en {"eligible": 1}; ai/branded/zh-TW {"eligible": 1}; ai/category/en {"eligible": 10}; ai/category/zh-TW {"incomplete_capture": 1}; ai/task/en {"blocked": 1, "context_not_cold": 3, "eligible": 11, "incomplete_capture": 1, "unassessed": 1, "unobserved": 1}; ai/task/zh-TW {"eligible": 3}.
