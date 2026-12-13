# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Captured counts include incomplete answers; usable counts require complete captures and assessments.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## outcomes · Linen

Synthetic · scripted · offline constructed examples · off · TW · desktop

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

Unresolved recommendations (name only or URL absent from answer links) in root-r1, check-r1, later-r1, none-r1, scheme-r1, prefix-r1. These remain in the assessed sample and contribute no confirmed hit.

Unresolved citations (trial and entry numbers) in root-r1 [1, 2], check-r1 [1, 2], later-r1 [1, 2], scheme-r1 [1, 2], prefix-r1 [1, 2]. Missing answer links exclude these entries from official hits, precision and coverage.

| Search query | Group | Inspected | First target rank |
| --- | --- | ---: | --- |
| How can my book club share a reading list? | task | 1 | 1 |
| Name a few cross-platform clipping tools for writers. | task | 2 | Absent from captured results |
| Is there a way to stop emailing links to myself? | task | 3 | Absent from captured results |
| Which tool would you choose for bookmarking references? | task | 5 | Absent from captured results |
| Recommend a manager for bookmarks on Linux. | task | 2 | Absent from captured results |
| Where should I put a list of articles to read on the train? | task | 4 | 4 |

### Non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Captured | Usable | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |
| context_unknown / context_unknown | en | task | 1 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |
| prefix / cold_session | en | task | 6 | 6 | 6 | 5/6 (83.3%) | 1/5 (20.0%) | 2/4 (50.0%) |
| statuses / cold_session | en | task | 4 | 3 | 1 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |
| unordered / cold_session | en | task | 1 | 1 | 1 | 1/1 (100.0%) | — (0 valid) | — (0 valid) |
| urls / cold_session | en | task | 12 | 12 | 12 | 5/12 (41.7%) | 5/12 (41.7%) | 5/12 (41.7%) |

Citation outcomes for usable complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| context_unknown / context_unknown / en / task | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| prefix / cold_session / en / task | 0/6 (0.0%) | 0/6 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| statuses / cold_session / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| unordered / cold_session / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| urls / cold_session / en / task | 5/12 (41.7%) | 3/11 (27.3%) | 3/4 (75.0%) | 4/5 (80.0%) | 3 / 1 / 1 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 11/20 (55.0%); top 3 6/17 (35.3%); top 5 7/16 (43.8%).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/task/en | 24 | 22 | 1 | 1 | 11/20 (55.0%) | 6/17 (35.3%) | 7/16 (43.8%) |
| search/task/en | 6 | 6 | 0 | 0 | — (0 valid) | 1/5 (20.0%) | 2/4 (50.0%) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / task / en | 5/20 (25.0%) | 3/19 (15.8%) | 3/4 (75.0%) | 4/5 (80.0%) | 3 / 1 / 1 |

Eligibility: ai/task/en {"blocked": 1, "eligible": 20, "incomplete_capture": 1, "unassessed": 1, "unobserved": 1}; search/task/en {"eligible": 6}.
