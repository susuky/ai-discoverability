# Publication 24: an image link that still pointed to the preview

Productive UI's full-size case image action still pointed to 127.0.0.1 after browser prerendering. The repair keeps its relative image destination before serializing the page. AI Discoverability now reports local_preview_link when public HTML contains a localhost or loopback anchor. Local preview audits keep their legitimate local links.

| Observation | Result |
|---|---|
| Original committed case HTML | 1 local-preview image link |
| Actual public case response | 0 local-preview links |
| Current public audit | 18 maintained pages; 0 findings in the audited fields |
| Test suite | 16 tests passed |
| Changed-URL provider receipt | 7 URLs; IndexNow HTTP 200 received |
| Actual Google productive-ui query |Traffic verification; rank unobserved |

## Matched case and working implementation

The [comparison](local-preview-comparison.json) applies the same parser to the exact publication HTML at 30618517 and the actual public HTTP 200 response after 9ac80506. The original [before HTML](cases-before.html) and [after HTML](cases-after.html) are retained. The full-size destination now resolves under https://susuky.github.io/productive-ui/assets/. Productive UI separately records its operated static page and interactive case controls.

The detector reports loopback and unspecified-address targets without requesting those external URLs. It preserves relative deployment links and accepts local links in a local preview. The [16-test run](tests.txt) includes the original real-HTTP failure tests and the new public-origin/local-preview cases.

- [Actual 18-page audit](live-audit.json) and [readable findings](live-audit.md)
- [Public release and per-page metadata](release-9ac805.json)
- [Seven changed URLs and actual provider response](indexnow-response-9ac805.json)
- [Implementation record](audit-change.json)

The release receipt also preserves its original product Check failure: note-search contrast 4.17. The separate Home 27 candidate repairs that UI finding and retains the failed run. This case's HTTP observations and link comparison remain attached to 9ac80506.

## Actual search observation

The [latest direct Google observation](google-ui-followup-20261205-25.json) used the unquoted query productive-ui, hl=en, gl=tw and pws=0 in a fresh Chromium context. Google displayed traffic verification. No organic ranking or AI citation was observed. The [earlier observation](google-ui-followup-20261205-24.json) remains alongside it.

## Reproduce

    python3 skills/ai-discoverability/scripts/audit.py https://susuky.github.io/productive-ui/ --max-pages 18 --output current.json --markdown current.md
    python3 -m unittest discover -s tests -v

The public site can advance. The captures retain the exact sources, response, coverage, conditions and time.
