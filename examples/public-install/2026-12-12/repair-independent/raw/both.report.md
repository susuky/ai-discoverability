# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## independent-answers · Loomlet

Google · Auto (underlying model not exposed) · Gemini web, signed out · Default web interface, no search override · not exposed · Chromium desktop, fresh profile for each prompt, 1440x960, en-US

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

### Complete non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Observed | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| signed_out_gemini_web / cold_session | en | task | 1 | 1 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |

Citation outcomes for these complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| signed_out_gemini_web / cold_session / en / task | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 0/1 (0.0%); top 3 — (0 valid); top 5 — (0 valid).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/task/en | 1 | 1 | 0 | 0 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / task / en | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

Eligibility: ai/task/en {"eligible": 1}.

## independent-synthetic · Oriole Deck

Synthetic · Authored fixture · Offline citation exercise · off · TW · Text

An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.

Unresolved recommendations (name only or URL absent from answer links) in mention-en-r1. These remain in the assessed sample and contribute no confirmed hit.

Unresolved citations (trial and entry numbers) in mention-en-r1 [2]. Missing answer links exclude these entries from official hits, precision and coverage.

Branded answers with an official destination 1/2 (50.0%).

### Complete non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Observed | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| synthetic / cold_session | en | task | 2 | 2 | 1/2 (50.0%) | 0/1 (0.0%) | — (0 valid) |
| synthetic / cold_session | zh-Hant | task | 1 | 1 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |

Citation outcomes for these complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| synthetic / cold_session / en / task | 1/2 (50.0%) | 0/1 (0.0%) | — (0 valid) | 0/1 (0.0%) | 0 / 0 / 1 |
| synthetic / cold_session / zh-Hant / task | 1/1 (100.0%) | 1/1 (100.0%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence 2/3 (66.7%); top 3 1/2 (50.0%); top 5 1/1 (100.0%).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/branded/en | 1 | 1 | 0 | 0 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |
| ai/branded/zh-Hant | 1 | 1 | 0 | 0 | 0/1 (0.0%) | — (0 valid) | — (0 valid) |
| ai/task/en | 2 | 2 | 0 | 0 | 1/2 (50.0%) | 0/1 (0.0%) | — (0 valid) |
| ai/task/zh-Hant | 1 | 1 | 0 | 0 | 1/1 (100.0%) | 1/1 (100.0%) | 1/1 (100.0%) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / branded / en | 0/1 (0.0%) | 0/1 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |
| ai / branded / zh-Hant | 1/1 (100.0%) | — (0 valid) | — (0 valid) | 0/1 (0.0%) | 0 / 0 / 1 |
| ai / task / en | 1/2 (50.0%) | 0/1 (0.0%) | — (0 valid) | 0/1 (0.0%) | 0 / 0 / 1 |
| ai / task / zh-Hant | 1/1 (100.0%) | 1/1 (100.0%) | 1/2 (50.0%) | 2/3 (66.7%) | 1 / 1 / 1 |

Eligibility: ai/branded/en {"eligible": 1}; ai/branded/zh-Hant {"eligible": 1}; ai/task/en {"eligible": 2}; ai/task/zh-Hant {"eligible": 1}.
