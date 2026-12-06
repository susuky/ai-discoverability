# Productive UI: public release 40

Observed release: [4171186](https://github.com/susuky/productive-ui/commit/4171186ed14343952a57002d3203391c2c7a2a2f).

The public release contains 18 maintained entry pages and 376 matched product views. Every maintained page returns HTTP 200 with matching canonical and Open Graph URLs, a description and parseable structured data. The served catalogue is byte-equal to the released source. All three release workflows succeeded.

| Actual observation | Result | Evidence |
| --- | --- | --- |
| Maintained public routes | 18/18 HTTP 200 with matching identity metadata | [Publication](release-4171186.json) |
| Same 12-page crawl budget | 12 fetched; 0 findings; 141 discovered; 129 unvisited | [JSON](bounded-crawl.json) · [Readable report](bounded-crawl.md) |
| Served working deliveries | Seven JavaScript files match the released source; diagram preview returns 200 | [Observed URLs](working-deliveries.json) |
| Changed-URL notification | HTTP 200 received for six changed canonical URLs | [Provider receipt](indexnow-response-4171186.json) |
| Direct Google query | Traffic-verification page; zero organic results observed | [Browser observation](google-ui-followup-20261206-40.json) |
| Google first-organic acceptance | Not met | Exact query observation above |
| AI answer citations | Unobserved | [Outcome fields](bounded-crawl.json) |

## Repeated coverage

The crawl uses the same original 12-page budget. All fetched and unvisited document URLs remain in its JSON. The separate 18-route observation checks every maintained entry. Historical evidence and review files remain linked without adding them to the notification.

The six notified routes are compare, cases, coffee notes, Workspace, the current-input study and the editable-diagram study. The latter changed in the intervening release. The provider received the request at 2026-12-06T04:53:08.006409Z, after the public pages were observed. [Executed workflow](https://github.com/susuky/productive-ui/actions/runs/47610284920).

## Exact Google observation

At 2026-12-06T04:52:04.407959Z, a fresh signed-out Chrome context opened the unquoted query productive-ui with hl=en, gl=tw and pws=0. This matches the locale and query of the original eight-result baseline. Google returned its traffic-verification page. The record retains the requested URL, browser version, HTTP status, classification and null organic rank. The executing-network address is omitted.

The [original eight-result inspections](../README.md#observed-google-baseline) remain unchanged. The [preceding release](../publication-38/README.md) retains its separate zh-TW Google observations from ll1 and Windows.

## Subsequent first-use finding

An independent UI reviewer subsequently found that a fresh empty Workspace could not create its first document. The repair is recorded separately in [Workspace refinement 35](https://github.com/susuky/productive-ui/blob/9296a52414906c0b6c340d1bb88408beb33722aa/docs/reviews/v08/workspace-refinement-43/REPORT.md): four original first-use paths fail in the retained version and pass after repair; the complete original workspace remains equal, and the expanded integrated gate passes 24/24. The original review score is preserved.

This case retains the public HTTP/content observations at their actual release and time. The product's operated first-use finding and repair have their own original evidence.

## Public first-document follow-up

The repaired release was subsequently operated on the public site in a fresh browser context. Direct entry, first document creation, complete text entry, save, reload and the native download pass with no browser errors. The served JavaScript and service worker equal the released source. [Public observation](workspace-followup.json) · [Complete native record](first-document-native.json).
