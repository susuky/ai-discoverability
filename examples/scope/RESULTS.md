# Discovery observations

Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.
Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.
Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.

## 2026-12-12-scope-search

OpenAI · not applicable · Codex web search aggregation · web.run search_query, no date filter, medium response, tool order · not exposed · cloud tool

| Search query | Group | Inspected | First target rank |
| --- | --- | ---: | --- |
| offline freelance proposal builder PDF JSON export no account | task | 20 | Absent from captured results |
| Scope offline proposal builder freelancer productive ui | branded | 19 | Absent from captured results |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence — (0 valid); top 3 — (0 valid); top 5 — (0 valid).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| search/branded/en | 1 | 1 | 0 | 0 | — (0 valid) | 0/1 (0.0%) | 0/1 (0.0%) |
| search/task/en | 1 | 1 | 0 | 0 | — (0 valid) | 0/1 (0.0%) | 0/1 (0.0%) |

Eligibility: search/branded/en {"eligible": 1}; search/task/en {"eligible": 1}.

## 2026-12-12-scope-recommendation

OpenAI · gpt-6.3-astra · Codex CLI, ephemeral session in an empty directory · live web search, agent-selected queries · not exposed · CLI on Linux

### Complete non-brand answers by collection, context, language and stratum

| Collection / context | Language | Stratum | Planned | Observed | Recommended answers | Top 3 | Top 5 |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| public_web_only / personalized_context | en | task | 2 | 2 | 0/2 (0.0%) | 0/2 (0.0%) | 0/2 (0.0%) |

Citation outcomes for these complete answers:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| public_web_only / personalized_context / en / task | 0/2 (0.0%) | 0/2 (0.0%) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

### Search, branded and strict cold-session observations

Strict cold-session recommendations: presence — (0 valid); top 3 — (0 valid); top 5 — (0 valid).

| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |
| --- | ---: | ---: | ---: | ---: | --- | --- | --- |
| ai/task/en | 2 | 2 | 0 | 0 | — (0 valid) | — (0 valid) | — (0 valid) |

Citation outcomes for the branded and strict cold-session groups:

| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |
| --- | --- | --- | --- | --- | --- |
| ai / task / en | — (0 valid) | — (0 valid) | — (0 valid) | — (0 valid) | 0 / 0 / 0 |

Eligibility: ai/task/en {"context_not_cold": 2}.
