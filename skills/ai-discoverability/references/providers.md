# Provider controls and discovery

Research date: 2026-12-05 (Asia/Taipei). Open primary documentation before changing a provider control; this area changes frequently.

## Google

Check crawl/index/snippet eligibility, then the property's Search generative AI setting and inherited parent setting. Current Search Console choices are inclusion, exclusion, or inheritance. Inclusion is the default without a parent override. Its scope covers listed Search AI features; training preferences have separate controls. [Search generative AI control](https://support.google.com/webmasters/answer/16908024)

Google's AI guide emphasizes useful original content and ordinary SEO. It explicitly says Google Search ignores llms.txt for visibility/ranking and requires no special AI schema or prescribed chunk size. [AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)

Use origin-root robots.txt. Specific product-token groups override the wildcard group; repeated matching groups combine, and longest matching paths win with allow on ties. The auditor implements these common rules for its reported tokens. Provider inspection or crawl logs resolve cache history and provider-specific edge cases. [Robots specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)

## OpenAI

| Agent | Purpose | Action |
| --- | --- | --- |
| OAI-SearchBot | ChatGPT search | Inspect access for search-answer visibility |
| GPTBot | Model training | Preserve owner preference |
| ChatGPT-User | User-triggered access | Record access; robots rules may not apply |

Settings are independent. OAI-SearchBot controls automatic search crawling. The official page publishes IP ranges for infrastructure troubleshooting. [OpenAI crawlers](https://developers.openai.com/api/docs/bots)

## Anthropic

| Agent | Purpose |
| --- | --- |
| Claude-SearchBot | Search discovery |
| Claude-User | User-requested retrieval |
| ClaudeBot | Potential training collection |

Anthropic documents robots controls for each. Its October 2026 update adds an evolving general training preference and precedence for explicit ClaudeBot rules. Preserve existing preferences; consult current implementation details. [Anthropic crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler)

## Perplexity

| Agent | Purpose | Action |
| --- | --- | --- |
| PerplexityBot | Search indexing and answer citations | Inspect access for search-answer visibility |
| Perplexity-User | User-triggered retrieval | Record access; robots rules may not apply |

PerplexityBot retrieves initial server HTML without executing JavaScript; keep key product summaries, canonicals, and structured metadata in raw HTML. [Perplexity crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers)

## Bing and IndexNow

Inspect generic robots rules and Bing-specific meta/X-Robots-Tag directives. The audit exposes bingbot_directives, bingbot_noindex and bingbot_nosnippet separately from Google's fields. Bing noindex excludes a page from search and Copilot; nosnippet or max-snippet:0 restricts preview text. Inspect noarchive and nocache when diagnosing content use in Copilot, preserving the owner's training choices. Use Bing Webmaster Tools for actual indexing and available AI performance observations. [Webmaster guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) · [Snippet controls](https://blogs.bing.com/webmaster/2020/4/Announcing-new-options-for-webmasters-to-control-their-snippets-at-Bing/)

Bing control dates rechecked 2026-12-06 UTC: Microsoft starts honoring the new AI Training and AI Grounding preferences on 2027-02-01 as it crawls. Record their literal values now; use the provider's effective date and crawl observations when assessing their effect. For a site using noarchive/nocache, follow the published transition dates and current owner settings. Preserve a training opt-out when changing grounding access. [AI preferences and transition](https://www.bing.com/webmasters/help/new-ai-preferences-2t1cc16d)

IndexNow announces genuinely added, updated, or removed URLs to participating engines. Verify the live ownership key and URL scope first. A subdirectory key authorizes URLs under its path when supplied through keyLocation. Record HTTP 200 as received; HTTP 202 indicates pending ownership validation. [IndexNow protocol](https://www.indexnow.org/documentation)

Submit actual changes, using the site's established workflow. The bundled sender reads a deployed ownership key and the explicit changed URL list:

    python3 "$SKILL_DIR/scripts/submit_indexnow.py" --key-location https://example.com/product/KEY.txt --urls-file changed-urls.txt --output discoverability-evidence/indexnow-response.json

Use --dry-run to inspect the selected URL scope without sending a notification. Use --sitemap for a URL sitemap only when every listed page was added or changed. The sender saves the exact HTTP status and response, and does not automatically retry. Keep receipt, indexing, search position and AI citations as individually observed fields.

## Optional agent navigation

llms.txt is an evolving proposal for an agent-readable content index. Add it when an actual workflow benefits from a short maintained directory of canonical docs, examples, and evidence. Keep links current and describe experimental uses as experiments. The proposal permits root or scoped nested locations. [llms.txt proposal](https://llmstxt.org/)

Its presence is not an audit failure or ranking criterion. Test whether the intended consumer uses it and measure that consumer's task outcome.
## Late-2026 Official Crawler & Citation Updates

Rechecked 2026-12-18 against primary provider documentation:

- **OpenAI (`OAI-AdsBot` & IP allowlists)**: In addition to `OAI-SearchBot`, `GPTBot`, and `ChatGPT-User`, OpenAI documents `OAI-AdsBot` for ChatGPT ad landing-page validation (not used for training) and publishes JSON IP ranges (`searchbot.json`, `gptbot.json`) for WAF verification. [OpenAI crawlers](https://developers.openai.com/api/docs/bots)
- **Anthropic (`Claude-Agent` & IETF `aipref`)**: Since 2026-10-30, Anthropic honors an IETF `aipref`-based machine-readable "no AI training" signal while keeping explicit `ClaudeBot` `robots.txt` rules higher precedence. Manage Anthropic-hosted agentic browser traffic separately via the `Claude-Agent` token and verify IPs against `https://claude.com/.well-known/sail` (`draft-kelley-webbotauth-sail-00`). [Anthropic crawlers](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) · [Anthropic agentic browsers](https://support.claude.com/en/articles/18234133-how-do-anthropic-hosted-browsers-identify-themselves-when-they-browse-the-web-on-a-user-s-behalf)
- **Google Search GenAI controls & `llms.txt`**: Google Search ignores `llms.txt` and requires no special AI-only schema markup for AI Overviews or AI Mode; maintain standard structured data and avoid scaled query-fan-out pages. Use Search Console's Search generative AI control separately from `Google-Extended`, and track Google's planned early-2027 support for `user-agent: __usage_ai-training`. [Google GenAI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) · [Google AI optimization guide](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)
