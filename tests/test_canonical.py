"""Canonical HTML/header behavior, using deterministic HTTP response objects."""
import unittest
from unittest.mock import patch
from test_audit import audit

URL = "https://example.com/guide"
OTHER = "https://example.com/other"
PREFIX = '<html><head><title>Guide</title><meta name="description" content="A useful guide.">'
SUFFIX = '</head><body><p>' + ('An actionable guide with complete reader instructions. ' * 3) + '</p></body></html>'

CASES = [
    {"name": "header_only", "headers": {"link": [f'<{URL}>; rel="canonical"']},
     "body": PREFIX + SUFFIX, "canonical": [URL], "findings": []},
    {"name": "header_html_conflict", "headers": {"link": [f'<{OTHER}>; rel="canonical"']},
     "body": PREFIX + f'<link rel="canonical" href="{URL}">' + SUFFIX,
     "canonical": [URL, OTHER], "findings": ["canonical_missing_or_ambiguous"]},
    {"name": "body_only", "headers": {},
     "body": PREFIX + '</head><body>' + f'<link rel="canonical" href="{URL}"><p>Guide</p></body></html>',
     "canonical": [], "findings": ["canonical_missing_or_ambiguous"]},
    {"name": "head_only", "headers": {},
     "body": PREFIX + f'<link rel="canonical" href="{URL}">' + SUFFIX,
     "canonical": [URL], "findings": []},
    {"name": "matching_html_header", "headers": {"link": [f'<{URL}>; rel="canonical"']},
     "body": PREFIX + f'<link rel="canonical" href="{URL}">' + SUFFIX,
     "canonical": [URL], "findings": []},
    {"name": "repeated_header_values", "headers": {"link": [
        '<https://cdn.example/font.woff2>; rel=preload; as=font', f'<{URL}>; rel=canonical']},
     "body": PREFIX + SUFFIX, "canonical": [URL], "findings": []},
    {"name": "combined_header_with_quoted_delimiters", "headers": {"link": [
        '<https://cdn.example/image>; rel=preload; title="x, y; rel=canonical", '
        f'<{URL}>; rel="canonical"']},
     "body": PREFIX + SUFFIX, "canonical": [URL], "findings": []},
    {"name": "header_relative_url_ignores_html_base", "headers": {"link": [
        '<guide>; rel=canonical']},
     "body": PREFIX + '<base href="/assets/">' + SUFFIX,
     "canonical": [URL], "findings": []},
    {"name": "omitted_head_tags", "headers": {},
     "body": f'<title>Guide</title><link rel="canonical" href="{URL}"><p>Guide</p>',
     "canonical": [URL], "findings": []},
    {"name": "implied_body", "headers": {},
     "body": f'<title>Guide</title><p>Guide</p><link rel="canonical" href="{URL}">',
     "canonical": [], "findings": ["canonical_missing_or_ambiguous"]},
    {"name": "template_is_not_document_canonical", "headers": {},
     "body": PREFIX + f'<template><link rel="canonical" href="{OTHER}"></template>' + SUFFIX,
     "canonical": [], "findings": ["canonical_missing_or_ambiguous"]},
    {"name": "foreign_link_context", "headers": {"link": [
        f'<{OTHER}>; rel=canonical; anchor="https://example.com/different-resource"']},
     "body": PREFIX + SUFFIX, "canonical": [], "findings": ["canonical_missing_or_ambiguous"]},
    {"name": "uri_comma_is_preserved", "headers": {"link": [
        f'<{URL}?tag=a,b>; rel=canonical']},
     "body": PREFIX + SUFFIX, "canonical": [URL + "?tag=a,b"],
     "findings": ["canonical_points_elsewhere"]},
]



class CanonicalControls(unittest.TestCase):
    def test_header_and_html_canonical_cases(self):
        for case in CASES:
            with self.subTest(case=case["name"]):
                def response(url, timeout=10, allowed_origin=None):
                    is_entry = url == URL
                    return {"url": url, "final_url": url, "status": 200 if is_entry else 404,
                            "headers": {"content-type": ["text/html"], **case["headers"]} if is_entry else {},
                            "redirects": [], "error": None, "truncated": False,
                            "body": case["body"] if is_entry else ""}
                with patch.object(audit, "fetch", side_effect=response):
                    report = audit.audit(URL, max_pages=1)
                self.assertEqual(report["pages"][0]["canonical"], case["canonical"])
                self.assertEqual([f["code"] for f in report["findings"] if "canonical" in f["code"]],
                                 case["findings"])


if __name__ == "__main__":
    unittest.main()
