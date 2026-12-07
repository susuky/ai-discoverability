#!/usr/bin/env python3
"""Replay canonical diagnostics with deterministic HTTP response objects; no network."""
import argparse
from datetime import datetime, timezone
import importlib.util
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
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


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def observe(module, case):
    def response(url, timeout=10, allowed_origin=None):
        is_entry = url == URL
        return {"url": url, "final_url": url, "status": 200 if is_entry else 404,
                "headers": {"content-type": ["text/html"], **case["headers"]} if is_entry else {},
                "redirects": [], "error": None, "truncated": False,
                "body": case["body"] if is_entry else ""}
    saved = module.fetch
    module.fetch = response
    try:
        report = module.audit(URL, max_pages=1)
    finally:
        module.fetch = saved
    return {"canonical": report["pages"][0]["canonical"],
            "canonical_findings": [f["code"] for f in report["findings"] if "canonical" in f["code"]]}


def run(original, candidate):
    before = load(Path(original), "cold219_original")
    after = load(Path(candidate), "cold219_candidate")
    results = []
    for case in CASES:
        actual_before = observe(before, case)
        actual_after = observe(after, case)
        expected = {"canonical": case["canonical"], "canonical_findings": case["findings"]}
        results.append({"name": case["name"], "request_url": URL,
                        "response_headers": case["headers"], "response_body": case["body"],
                        "before": actual_before, "after": actual_after,
                        "expected_after": expected, "passed": actual_after == expected})
    return {"observed_at_utc": datetime.now(timezone.utc).isoformat(),
            "reviewed_commit": "4551ac7feae60fc876d29ce49a74dffbdcb41aaa",
            "method": "Deterministic HTTP response objects injected into audit.fetch; zero network",
            "original_script": str(original), "original_agent": before.USER_AGENT,
            "candidate_script": str(candidate), "candidate_agent": after.USER_AGENT,
            "cases": results, "passed": sum(row["passed"] for row in results),
            "total": len(results)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    directory = Path(__file__).resolve().parent
    parser.add_argument("--original", type=Path, default=directory / "audit-original-4551ac7.py")
    parser.add_argument("--candidate", type=Path, default=directory / "audit-v0.2.py")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = run(args.original, args.candidate)
    payload = json.dumps(result, indent=2) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    print(payload, end="")
    return 0 if result["passed"] == result["total"] else 1


if __name__ == "__main__":
    sys.exit(main())
