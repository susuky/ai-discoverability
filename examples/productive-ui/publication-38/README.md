# Productive UI: public release 38

Observed release: [b09e9c5](https://github.com/susuky/productive-ui/commit/b09e9c5eec43c5a8ee036be31da517128529eed3).

The published site has 18 maintained entry pages and 363 paired product views. All maintained pages returned HTTP 200 with matching canonical and Open Graph URLs, a description and parseable JSON-LD. The actual public catalogue matches the release source. Check, Publish site and Publish install branch completed successfully.

| Actual observation | Result | Evidence |
| --- | --- | --- |
| Maintained public routes | 18/18 HTTP 200 with matching identity metadata | [Publication](release-b09e9c5.json) |
| Same 12-page crawl budget | 12 fetched; 0 findings; 137 discovered; 125 unvisited | [JSON](bounded-crawl.json) · [Readable report](bounded-crawl.md) |
| Working deliveries | Seven served JavaScript files match their released source; sequence preview returns 200 | [Observed URLs](working-deliveries.json) |
| Changed-URL notification | HTTP 200 received for five changed canonical URLs | [R38 receipt](indexnow-response-b09e9c5.json) |
| Preceding notification | HTTP 200 received for four changed URLs | [R37 receipt](indexnow-response-33c7503.json) |
| Direct Google query, ll1 browser | Traffic-verification page; no organic results observed | [ll1 observation](google-ui-followup-20261206-38.json) |
| Direct Google query, Windows browser | HTTP 429 traffic-verification page; no organic results observed | [Windows observation](google-windows-ui-20261206-38.json) |
| Google first-organic acceptance | Not met | Both browser observations above |
| AI answer citation | Unobserved in this release | [Audit outcome fields](bounded-crawl.json) |

The crawl keeps the original 12-page budget. Its complete fetched and unvisited URL lists remain in the JSON. Navigation evolved with the product, so the separate 18-route record supplies the maintained-entry comparison. The diagram preview's HTML receives the site's publication metadata; its source-byte observation explicitly records that transform.

The two direct Google attempts used productive-ui without quotes, hl=zh-TW, gl=TW and pws=0. Their timestamps, HTTP/visible outcomes and query URLs are retained. The public records omit the challenge's executing-network address. The original eight-result observations, made with hl=en, remain in the [baseline record](../README.md).

The R38 IndexNow response was received at 2026-12-06T03:20:22.654498Z, after the changed pages were publicly observed. The five URLs are compare, cases, coffee notes, Stillwork and the current-input study. [Executed workflow](https://github.com/susuky/productive-ui/actions/runs/47602648912). Historical artifacts were omitted from this notification.

[Release 34](../publication-34/README.md), [release 31](../publication-31/README.md), the original baseline, previous receipts and controlled fixture benchmark remain unchanged.
