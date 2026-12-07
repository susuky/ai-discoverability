# Canonical diagnostics — integrated revision 0.2

**The shipping auditor now reads HTTP Link canonical targets and valid HTML head targets together. The complete test suite passes.**

The independent [cold review](REVIEW.md) identified three concrete errors in revision 0.1: a correct HTTP-only canonical was missed, contradictory HTTP and HTML targets were not reported, and a body canonical was accepted.

Revision 0.2 preserves the response URL as the context for HTTP links and the document base for HTML links. Matching targets collapse into one target; conflicting targets remain visible to the existing finding. The parser retains valid documents with omitted head tags, ignores template and body declarations, and handles quoted header parameters, including empty quoted values.

## Executed checks

| Check | Observed result |
| --- | --- |
| Original three deterministic responses | All three original errors reproduced |
| Original 0.1 versus 0.2-cold219 | 13 of 13 canonical/value-and-finding cases pass |
| Frozen 0.1 versus shipping 0.2 | 13 of 13 cases pass |
| Existing unittest suite plus focused canonical test | 20 test methods pass, including the 13 canonical subcases |

[Original observations](../../../evidence/discoverability-cold-219/canonical-before.json) · [Cold candidate comparison](../../../evidence/discoverability-cold-219/canonical-reproduction.json) · [Shipping comparison](../../../evidence/discoverability-cold-219/canonical-v0.2-reproduction.json) · [Complete test output](../../../evidence/discoverability-cold-219/unittest-root.log)

Run from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

The [reproducer](../../../evidence/discoverability-cold-219/reproduce-canonical.py) compares a fixed copy of the reviewed 0.1 auditor against the recorded 0.2 candidate. Its default before file remains fixed as the shipping CLI advances.

The original Productive UI publication213 before/after reports retain their 0.1 auditor and measurements. The parser comparison uses deterministic response objects and makes no external search query.

## Source basis

Google documents [HTML and HTTP canonical annotations, their potential disagreement, and the HTML head requirement](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls). The independent review records the additional primary references and the exact reviewed commit.
