# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Captured counts include incomplete answers; usable counts require complete captures and assessments.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## ai · Fold

synthetic · manually-authored · local fixture · off · TW · desktop

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

Unresolved recommendations (name only or URL absent from answer links) in guide-missing-r1, late-r1, names-r1, brand-zh-r1. These remain in the assessed sample and contribute no confirmed hit.

Unresolved citations (trial and entry numbers) in guide-missing-r1 [1, 2], late-r1 [1, 2]. Missing answer links exclude these entries from official hits, precision and coverage.

Branded answers with an official destination 3/4 (75.0%).

### Non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Captured | Usable | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| context_unknown / context_unknown | en | task | 2 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| fold-fixture / cold_session | en | task | 11 | 11 | 9 | 4/9 (44.4%) | 1/7 (14.3%) | 2/6 (33.3%) |
| fold-fixture / cold_session | zh-TW | category | 1 | 1 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| fold-fixture / cold_session | zh-TW | task | 3 | 3 | 1 | 1/1 (100.0%) | — (0 valid) | — (0 valid) |

Citation outcomes for usable complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| context_unknown / context_unknown / en / task | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| fold-fixture / cold_session / en / task | 3/9 (33.3%) | 1/8 (12.5%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| fold-fixture / cold_session / zh-TW / category | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| fold-fixture / cold_session / zh-TW / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 5/10 (50.0%); top 3 1/7 (14.3%); top 5 2/6 (33.3%).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/branded/en | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |
| ai/branded/zh-TW | 3 | 3 | 0 | 0 | 2/3 (66.7%) | 2/3 (66.7%) | 2/3 (66.7%) |
| ai/category/zh-TW | 1 | 1 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| ai/task/en | 13 | 11 | 1 | 1 | 4/9 (44.4%) | 1/7 (14.3%) | 2/6 (33.3%) |
| ai/task/zh-TW | 3 | 3 | 0 | 0 | 1/1 (100.0%) | — (0 valid) | — (0 valid) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / branded / en | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / branded / zh-TW | 0/3 (0.0%) | 0/3 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / category / zh-TW | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / task / en | 3/9 (33.3%) | 1/8 (12.5%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |
| ai / task / zh-TW | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

Eligibility: ai/branded/en {"eligible": 1}; ai/branded/zh-TW {"eligible": 3}; ai/category/zh-TW {"incomplete_capture": 1}; ai/task/en {"blocked": 1, "eligible": 9, "incomplete_capture": 1, "unassessed": 1, "unobserved": 1}; ai/task/zh-TW {"eligible": 1, "incomplete_capture": 1, "unassessed": 1}.

## search · Fold

synthetic · manually-authored · local fixture · off · TW · desktop

| Search query | Group | Inspected | First target rank |
| --- | --- | ---: | --- |
| zine imposition guide | category | 1 | 1 |
| free offline booklet composer | category | 3 | Absent from captured results |
| duplex leaflet visualizer | category | 4 | 4 |
| check the spine before printing | category | 5 | Absent from captured results |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence — (0 valid); top 3 — (0 valid); top 5 — (0 valid).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| search/category/en | 4 | 4 | 0 | 0 | — (0 valid) | 1/4 (25.0%) | 2/3 (66.7%) |

Eligibility: search/category/en {"eligible": 4}.
