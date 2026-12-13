#!/usr/bin/env python3
"""Check a claim, its exact link and a passage in the linked HTML, CSV, text or JSON."""
import argparse
import json
from urllib.parse import urljoin

from audit import Page, clean_url, compact, fetch


class Entry(Page):
    """Read initial body text and anchors, skipping hidden/template content."""

    blocks = {"p", "div", "br", "li", "section", "article", "tr", "th", "td", "h1", "h2", "h3", "h4", "h5", "h6"}

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        if tag in self.blocks and self.stack and not self.stack[-1][1]:
            self.text.append(" ")
        if tag == "a" and dict(attrs).get("href") and self.stack[-1][1]:
            self.links.pop()

    def handle_endtag(self, tag):
        if tag in self.blocks and self.stack and not self.stack[-1][1]:
            self.text.append(" ")
        super().handle_endtag(tag)

    def handle_data(self, data):
        if not any(tag in {"title", "head"} for tag, _ in self.stack):
            super().handle_data(data)


def inspect(url, phrase):
    response = fetch(clean_url(url))
    result = {key: response[key] for key in ("final_url", "status", "error", "truncated")}
    result.update(phrase=phrase, found=None)
    page = None
    if response["status"] != 200 or response["truncated"]:
        return result, page
    media = response["headers"].get("content-type", [""])[0].split(";")[0].lower()
    if media in {"text/html", "application/xhtml+xml"}:
        page = Entry()
        page.feed(response["body"])
        page.close()
        text = compact(["".join(page.text)])
    elif media.startswith("text/") or media == "application/json":
        text = compact([response["body"]])
    else:
        result["error"] = "Inspect this file type manually: " + media
        return result, page
    result["found"] = compact([phrase]) in text
    return result, page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="entry page URL")
    parser.add_argument("--claim", required=True, help="literal phrase on the entry page")
    parser.add_argument("--source", required=True, help="expected anchor href or absolute URL")
    parser.add_argument("--evidence", required=True, help="literal passage in the linked document")
    args = parser.parse_args()
    if not clean_url(args.url) or not all(v.strip() for v in (args.claim, args.source, args.evidence)):
        parser.error("supply an HTTP(S) page and nonempty phrases and link")
    entry, page = inspect(args.url, args.claim)
    base = urljoin(entry["final_url"], page.base or "") if page else entry["final_url"]
    source = urljoin(base, args.source)
    if not clean_url(source):
        parser.error("source must resolve to an HTTP(S) URL")
    linked = None if not page else any(urljoin(base, a["href"]) == source for a in page.links)
    document = inspect(source, args.evidence)[0] if linked else None
    print(json.dumps({"entry": entry, "source": source, "linked": linked, "document": document},
                     ensure_ascii=False, indent=2))
    if linked is None or (linked and document["found"] is None):
        return 2
    return 0 if entry["found"] and linked and document["found"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
