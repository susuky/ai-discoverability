#!/usr/bin/env python3
"""A bounded, standard-library audit of the HTML a public URL actually serves."""
import argparse
from collections import Counter, deque
from datetime import datetime, timezone
from html.parser import HTMLParser
from ipaddress import ip_address
import json
from pathlib import Path
import re
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urldefrag, urljoin, urlsplit, urlunsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
import xml.etree.ElementTree as ET

USER_AGENT = "AI-Discoverability-Audit/0.2"
MAX_BYTES = 2 * 1024 * 1024
ASSET_EXTENSION_RE = re.compile(
    r"\.(?:png|jpe?g|gif|svg|webp|avif|ico|zip|tar|gz|mp[34]|m4[av]|webm|mov|ogg|ogv|wav|flac|woff2?|ttf|otf|css|js|pdf|srt|vtt|csv|json)$",
    re.I,
)
BOTS = ("Googlebot", "bingbot", "OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "GPTBot", "ClaudeBot")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
HEAD_TAGS = {"html", "head", "base", "basefont", "bgsound", "link", "meta", "title",
             "noscript", "noframes", "script", "style", "template"}


def clean_url(value, base=None):
    try:
        url = urldefrag(urljoin(base, value) if base is not None else value)[0]
        p = urlsplit(url)
    except ValueError:
        return None
    if p.scheme not in ("http", "https") or not p.netloc:
        return None
    return urlunsplit((p.scheme.lower(), p.netloc.lower(), quote(p.path or "/", safe="/%:@!$&'()*+,;=-._~"), quote(p.query, safe="/?%:@!$&'()*+,;=-._~"), ""))


def origin(url):
    p = urlsplit(url)
    return f"{p.scheme}://{p.netloc}"


class Redirects(HTTPRedirectHandler):
    max_redirections = 5

    def __init__(self, allowed_origin=None):
        self.allowed_origin = allowed_origin
        self.chain = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append({"url": req.full_url, "status": code, "location": newurl})
        if self.allowed_origin and origin(newurl) != self.allowed_origin:
            raise HTTPError(req.full_url, code, "Redirect leaves crawl origin", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, timeout=10, allowed_origin=None):
    redirect = Redirects(allowed_origin)
    result = {"url": url, "final_url": url, "status": None, "headers": {}, "redirects": [],
              "error": None, "truncated": False, "body": ""}
    try:
        try:
            response = build_opener(redirect).open(Request(url, headers={"User-Agent": USER_AGENT,
                "Accept": "text/html,application/xhtml+xml,application/xml,text/plain;q=0.8"}), timeout=timeout)
        except HTTPError as exc:
            response = exc
        with response:
            data = response.read(MAX_BYTES + 1)
            result.update(status=response.code, final_url=response.geturl(),
                          headers={key.lower(): response.headers.get_all(key) for key in response.headers.keys()},
                          truncated=len(data) > MAX_BYTES)
            encoding = response.headers.get_content_charset() or "utf-8"
            try:
                result["body"] = data[:MAX_BYTES].decode(encoding, errors="replace")
            except LookupError:
                result["body"] = data[:MAX_BYTES].decode("utf-8", errors="replace")
    except (URLError, TimeoutError, OSError, ValueError) as exc:
        result["error"] = str(exc)
    result["redirects"] = redirect.chain
    return result


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.meta = {}
        self.links = []
        self.canonicals = []
        self.title = []
        self.h1 = []
        self.text = []
        self.lang = ""
        self.base = None
        self.jsonld = []
        self._json = None
        self._body_started = False

    def handle_starttag(self, tag, attrs):
        a = {key: value or "" for key, value in attrs}
        in_template = any(t == "template" for t, _ in self.stack)
        if not in_template and tag not in HEAD_TAGS:
            self._body_started = True
        hidden = "hidden" in a or a.get("aria-hidden", "").lower() == "true"
        inherited = self.stack[-1][1] if self.stack else False
        ignored = inherited or hidden or tag in ("script", "style", "template")
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "base" and self.base is None:
            self.base = a.get("href")
        if tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            self.meta.setdefault(key, []).append(a.get("content", ""))
        if (tag == "link" and "canonical" in a.get("rel", "").lower().split()
                and not self._body_started and not in_template):
            self.canonicals.append(a.get("href", ""))
        if tag == "a" and a.get("href"):
            self.links.append({"href": a["href"], "rel": a.get("rel", "")})
        if tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._json = []
        if tag not in VOID:
            self.stack.append((tag, ignored))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag == "script" and self._json is not None:
            self.jsonld.append("".join(self._json))
            self._json = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        tags = [t for t, _ in self.stack]
        if data.strip() and not any(t in HEAD_TAGS - {"html"} for t in tags):
            self._body_started = True
        if self._json is not None:
            self._json.append(data)
        if "title" in tags:
            self.title.append(data)
        if self.stack and not self.stack[-1][1]:
            if "h1" in tags:
                self.h1.append(data)
            if "head" not in tags:
                self.text.append(data)


def compact(parts):
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def robots_groups(text):
    groups, agents, rules, maps = [], [], [], []
    for line in text.lstrip("\ufeff").splitlines():
        line = line.split("#", 1)[0].strip()
        if ":" not in line:
            continue
        key, value = (s.strip() for s in line.split(":", 1))
        key = key.lower()
        if key == "sitemap":
            maps.append(value)
        elif key == "user-agent":
            if rules:
                groups.append((agents, rules))
                agents, rules = [], []
            agents.append(value.lower())
        elif key in ("allow", "disallow") and agents:
            rules.append((key, value))
    if agents:
        groups.append((agents, rules))
    return groups, maps


def encoded_path(value):
    """Normalize unreserved escapes and UTF-8 while preserving reserved escapes."""
    def normalize(match):
        value = int(match[0][1:], 16)
        char = chr(value)
        return char if char.isascii() and (char.isalnum() or char in "-._~") else f"%{value:02X}"
    return re.sub(r"%[0-9a-fA-F]{2}", normalize, quote(value, safe="/?&=;:+,%*$@!()[]-._~"))


def robots_policy(groups, bot, url, status, truncated=False):
    if status in (404, 410):
        return {"allowed": True, "reason": f"robots.txt returned {status}", "matched_rules": []}
    if status is None or not 200 <= status < 300 or truncated:
        return {"allowed": None, "reason": "robots response unavailable or incomplete", "matched_rules": []}
    matches = []
    for agents, rules in groups:
        scores = [len(re.sub(r"[/\*].*$", "", a)) for a in agents
                  if a != "*" and re.sub(r"[/\*].*$", "", a) == bot.lower()]
        score = max(scores, default=0 if "*" in agents else -1)
        if score >= 0:
            matches.append((score, rules))
    if not matches:
        return {"allowed": True, "reason": "no matching user-agent group", "matched_rules": []}
    best = max(score for score, _ in matches)
    path = urlsplit(url).path or "/"
    if urlsplit(url).query:
        path += "?" + urlsplit(url).query
    path = encoded_path(path)
    hits = []
    for score, rules in matches:
        if score != best:
            continue
        for directive, value in rules:
            if not value:
                continue
            pattern = encoded_path(value)
            end = pattern.endswith("$")
            if end:
                pattern = pattern[:-1]
            expression = "^" + ".*".join(re.escape(p) for p in pattern.split("*")) + ("$" if end else "")
            if re.search(expression, path):
                hits.append((len(pattern.rstrip("*")), directive, value))
    if not hits:
        return {"allowed": True, "reason": "no path rule matched", "matched_rules": []}
    specificity = max(h[0] for h in hits)
    selected = [h for h in hits if h[0] == specificity]
    return {"allowed": any(h[1] == "allow" for h in selected), "reason": "longest matching path; allow wins ties",
            "matched_rules": [f"{h[1]}: {h[2]}" for h in selected]}


def directives(meta, headers, bot):
    result = []
    for key in ("robots", bot.lower()):
        for value in meta.get(key, []):
            result.extend(t.strip().lower() for t in value.split(","))
    for header in headers.get("x-robots-tag", []):
        agent = None
        for piece in header.split(","):
            piece = piece.strip().lower()
            # A colon inside a directive (e.g. max-snippet: 0) does not start a bot scope.
            if ":" in piece and piece.split(":", 1)[0].strip() not in (
                    "max-snippet", "max-image-preview", "max-video-preview", "unavailable_after",
                    "ai-training", "ai-grounding"):
                possible, piece = piece.split(":", 1)
                agent = possible.strip()
            if agent in (None, bot.lower()):
                result.append(piece.strip())
    return sorted(set(d for d in result if d))


def types_from_json(value):
    if isinstance(value, list):
        return [t for item in value for t in types_from_json(item)]
    if isinstance(value, dict):
        found = value.get("@type", [])
        found = [found] if isinstance(found, str) else found if isinstance(found, list) else []
        return [t for t in found if isinstance(t, str)] + [t for key, item in value.items() if key != "@type" for t in types_from_json(item)]
    return []


def local_preview_url(value):
    host = (urlsplit(value).hostname or "").lower().rstrip(".")
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        address = ip_address(host)
        return address.is_loopback or address.is_unspecified
    except ValueError:
        return False


def header_canonicals(headers, base):
    """Read canonical link targets for this response, preserving header URL context."""
    targets = []
    for header in headers.get("link", []):
        for link in re.finditer(r'<([^<>]*)>\s*((?:[^<>,"]|"(?:\\.|[^"\\])*")*)', header):
            params = {}
            for param in re.finditer(r';\s*([^\s=;]+)\s*=\s*(?:"((?:\\.|[^"\\])*)"|([^;\s,]+))', link[2]):
                value = re.sub(r'\\(.)', r'\1', param[2]) if param[2] is not None else param[3]
                params.setdefault(param[1].lower(), value)
            if "canonical" not in params.get("rel", "").lower().split():
                continue
            if "anchor" in params and clean_url(params["anchor"], base) != clean_url(base):
                continue
            targets.append(link[1])
    return targets


def html_report(response, groups, robots_response):
    parser = Page()
    parser.feed(response["body"])
    invalid_urls = []
    base = clean_url(parser.base or "", response["final_url"])
    if not base:
        invalid_urls.append({"attribute": "base href", "value": parser.base})
        base = response["final_url"]
    canonical = []
    for attribute, values, context in (
            ("canonical href", parser.canonicals, base),
            ("Link canonical", header_canonicals(response["headers"], response["final_url"]),
             response["final_url"])):
        for value in values:
            target = clean_url(value, context) if value.strip() else None
            if target not in canonical:
                canonical.append(target)
            if value.strip() and not target:
                invalid_urls.append({"attribute": attribute, "value": value})
    structured = []
    for block in parser.jsonld:
        try:
            data = json.loads(block)
            structured.append({"valid_json": True, "types": sorted(set(types_from_json(data)))})
        except (ValueError, TypeError) as exc:
            structured.append({"valid_json": False, "error": str(exc)})
    links = []
    for link in parser.links:
        target = clean_url(link["href"], base)
        if target:
            links.append({**link, "url": target})
        elif re.match(r"(?i)^(?:https?:|//)", link["href"].strip()):
            invalid_urls.append({"attribute": "a href", "value": link["href"]})
    preview_links = [] if local_preview_url(response["final_url"]) else [
        link["url"] for link in links if local_preview_url(link["url"])]
    for meta_key in ("og:url", "og:image", "twitter:image"):
        for raw_val in parser.meta.get(meta_key, []):
            val = raw_val.strip()
            if not val:
                continue
            if not re.match(r"(?i)^https?://", val):
                invalid_urls.append({"attribute": f"meta {meta_key}", "value": raw_val})
                continue
            cleaned = clean_url(val)
            if not cleaned:
                invalid_urls.append({"attribute": f"meta {meta_key}", "value": raw_val})
            elif not local_preview_url(response["final_url"]) and local_preview_url(cleaned):
                preview_links.append(cleaned)
    policies = {bot: robots_policy(groups, bot, response["final_url"], robots_response["status"],
                                  robots_response["truncated"]) for bot in BOTS}
    google = directives(parser.meta, response["headers"], "googlebot")
    bing = directives(parser.meta, response["headers"], "bingbot")
    text = compact(parser.text)
    return {"title": compact(parser.title), "description": parser.meta.get("description", []),
            "canonical": canonical, "lang": parser.lang, "h1_text": compact(parser.h1),
            "server_html_text_characters": len(text), "server_html_text_excerpt": text[:700],
            "social_metadata": {k: v for k, v in parser.meta.items() if k.startswith(("og:", "twitter:"))},
            "robots_meta": {k: v for k, v in parser.meta.items() if k in ("robots", "googlebot", "bingbot")},
            "googlebot_directives": google, "googlebot_noindex": bool({"noindex", "none"} & set(google)),
            "googlebot_nosnippet": "nosnippet" in google or "max-snippet:0" in [d.replace(" ", "") for d in google],
            "bingbot_directives": bing, "bingbot_noindex": "noindex" in bing,
            "bingbot_nosnippet": "nosnippet" in bing or "max-snippet:0" in [d.replace(" ", "") for d in bing],
            "robots_policies": policies, "json_ld": structured, "links": links,
            "local_preview_links": sorted(set(preview_links)), "invalid_urls": invalid_urls}



def _probe_llms_url(url, site_origin, timeout):
    resp = fetch(url, timeout, site_origin)
    ctype = ""
    for k, v in (resp.get("headers") or {}).items():
        if k.lower() == "content-type":
            ctype = (v if isinstance(v, str) else ", ".join(v)).lower()
            break
    body = resp.get("body") or ""
    status = resp.get("status")
    html_fallback = bool(
        status == 200 and (
            "text/html" in ctype or re.match(r"^\s*(?:<!doctype\s+html|<html\b)", body, re.I)
        )
    )
    present = bool(status == 200 and body.strip() and not html_fallback)
    return {
        "url": resp["url"],
        "final_url": resp["final_url"],
        "status": status,
        "present": present,
        "has_h1": bool(present and re.search(r"^#\s+\S", body, re.M)),
        "link_count": len(re.findall(r"\[[^\]]+\]\(https?://[^\)\s]+\)", body)) if present else 0,
        "relative_link_count": len([
            m for m in re.findall(r"\[[^\]]+\]\(([^\)\s]+)\)", body)
            if not re.match(r"(?i)^(?:https?://|#|mailto:|tel:)", m)
        ]) if present else 0,
        "html_fallback": html_fallback,
    }


def inspect_llms_txt(site_origin, timeout, scope_path="/"):
    """Observe optional /llms.txt without requiring it; fall back to scoped subpath when origin root is absent."""
    root_url = urljoin(site_origin + "/", "llms.txt")
    root_obs = _probe_llms_url(root_url, site_origin, timeout)
    if root_obs["present"] or root_obs["html_fallback"] or not scope_path or scope_path == "/":
        return root_obs
    scoped_url = urljoin(site_origin + scope_path, "llms.txt")
    if scoped_url == root_url:
        return root_obs
    scoped_obs = _probe_llms_url(scoped_url, site_origin, timeout)
    if scoped_obs["present"] or scoped_obs["html_fallback"]:
        scoped_obs["scope_fallback"] = True
        return scoped_obs
    return root_obs


def sitemap_locations(xml, entry):
    """Read direct sitemap records, excluding nested extension data such as image:loc."""
    kind = entry["kind"] = xml.tag.split("}")[-1]
    record = {"urlset": "url", "sitemapindex": "sitemap"}.get(kind)
    if not record:
        entry["parse_error"] = "Root element is neither urlset nor sitemapindex."
        return []
    namespace = xml.tag.removesuffix(kind)
    locs = []
    for child in xml:
        nodes = child.findall(namespace + "loc")
        if child.tag != namespace + record or len(nodes) != 1 or len(nodes[0]):
            entry["parse_error"] = f"Expected a {record} record with one loc."
            continue
        locs.append((nodes[0].text or "").strip())
    if not locs:
        entry.setdefault("parse_error", f"No {record} records found.")
    return locs


def audit(url, max_pages=20, timeout=10, scope=None, sitemap=None, check_llms_txt=False):
    start = clean_url(url)
    if not start:
        raise ValueError("Provide an absolute http:// or https:// URL.")
    first = fetch(start, timeout)
    site_origin = origin(first["final_url"])
    seed_path = urlsplit(first["final_url"]).path
    scope_path = scope or (seed_path if seed_path.endswith("/") else seed_path.rsplit("/", 1)[0] + "/")
    if not scope_path.startswith("/") or "?" in scope_path or "#" in scope_path:
        raise ValueError("--scope must be an absolute URL path, for example /product/.")
    if not scope_path.endswith("/"):
        scope_path += "/"
    def inside(candidate):
        p = urlsplit(candidate)
        return origin(candidate) == site_origin and (p.path.startswith(scope_path) or p.path == scope_path.rstrip("/"))
    robots = fetch(site_origin + "/robots.txt", timeout, site_origin)
    groups, declarations = robots_groups(robots["body"] if robots["status"] == 200 else "")
    map_queue = deque([sitemap] if sitemap else [])
    pending_maps = []
    if not sitemap:
        for declared in dict.fromkeys(declarations):
            if clean_url(declared) and origin(declared) == site_origin:
                map_queue.append(declared)
            else:
                pending_maps.append(declared)
        if not map_queue:
            map_queue.append(urljoin(site_origin + scope_path, "sitemap.xml"))
    maps, map_urls, map_seen = [], [], set()
    while map_queue:
        current = clean_url(map_queue.popleft(), site_origin + "/")
        if not current or current in map_seen:
            continue
        map_seen.add(current)
        if origin(current) != site_origin or len(maps) >= 3:
            pending_maps.append(current)
            continue
        response = fetch(current, timeout, site_origin)
        entry = {k: v for k, v in response.items() if k not in ("body", "headers")}
        entry["urls_in_scope"] = []
        if response["status"] == 200 and not response["truncated"]:
            try:
                xml = ET.fromstring(response["body"])
                locs = sitemap_locations(xml, entry)
                entry["loc_count"] = len(locs)
                entry["invalid_urls"] = [loc for loc in locs if not clean_url(loc)]
                if entry["kind"] == "sitemapindex":
                    map_queue.extend(loc for loc in locs if clean_url(loc))
                elif entry["kind"] == "urlset":
                    for loc in locs:
                        item = clean_url(loc)
                        if item and inside(item):
                            map_urls.append(item)
                            entry["urls_in_scope"].append(item)
            except ET.ParseError as exc:
                entry["parse_error"] = str(exc)
        maps.append(entry)
    # One observed listing is conclusive. Absence requires complete coverage.
    maps_complete = (not pending_maps and any(m.get("kind") == "urlset" for m in maps)
                     and all(m["status"] == 200 and not m["truncated"]
                             and not m.get("parse_error") and not m.get("invalid_urls") for m in maps))
    queue = deque([start] + list(dict.fromkeys(map_urls)))
    discovered = set(queue)
    pages, visited = [], set()
    while queue and len(pages) < max_pages:
        current = queue.popleft()
        if current in visited:
            continue
        visited.add(current)
        response = first if current == start else fetch(current, timeout, site_origin)
        page = {k: v for k, v in response.items() if k != "body"}
        content_type = " ".join(response["headers"].get("content-type", [])).lower()
        is_html = "text/html" in content_type or "application/xhtml+xml" in content_type
        page["is_html"] = is_html
        listed = current in map_urls or response["final_url"] in map_urls
        page["sitemap_listed"] = listed if listed or maps_complete else None
        if is_html and response["status"] == 200:
            page.update(html_report(response, groups, robots))
            for link in page["links"]:
                target = link["url"]
                # Assets are reported as links; this crawl follows document-like URLs.
                if inside(target) and not ASSET_EXTENSION_RE.search(urlsplit(target).path):
                    if target not in discovered:
                        queue.append(target)
                        discovered.add(target)
        pages.append(page)
    findings = []
    def finding(level, code, page, detail):
        findings.append({"level": level, "code": code, "url": page, "detail": detail})
    if first["error"] or first["status"] != 200:
        finding("error", "entry_unavailable", start, f"Entry HTTP status {first['status']}; {first['error'] or ''}".strip())
    if robots["status"] not in (200, 404, 410) or robots["truncated"]:
        finding("review", "robots_unresolved", robots["url"], "Inspect live origin robots response and provider crawl logs.")
    for sitemap_report in maps:
        for value in sitemap_report.get("invalid_urls", []):
            finding("fix", "invalid_sitemap_url", sitemap_report["url"], f"Invalid absolute HTTP(S) loc: {value}")
    for page in pages:
        target = page["url"]
        for invalid in page.get("invalid_urls", []):
            finding("fix", "invalid_document_url", target,
                    f"Invalid {invalid['attribute']}: {invalid['value']}")
        if page["error"]:
            finding("error", "fetch_failed", target, page["error"])
        elif page["status"] and page["status"] >= 400:
            finding("error", "broken_internal_url", target, f"HTTP {page['status']} from a discovered in-scope URL.")
        if page["status"] and 300 <= page["status"] < 400:
            finding("review", "redirect_not_followed", target, "Inspect Location: this redirect was not followed within the crawl origin.")
        if page["truncated"]:
            finding("review", "response_truncated", target, f"Analysis limited to {MAX_BYTES} response bytes.")
        if "title" not in page:
            continue
        for preview_url in page["local_preview_links"]:
            finding("fix", "local_preview_link", target,
                    f"Public HTML links to {preview_url}; publish the intended relative or public URL and replay that action.")
        if not page["title"]:
            finding("fix", "missing_title", target, "Add a specific page title that identifies this page and its purpose.")
        if not any(page["description"]):
            finding("review", "missing_description", target, "Write an accurate summary if a useful search snippet can be supplied.")
        if len(page["canonical"]) != 1 or not page["canonical"][0]:
            archived_candidate = page["googlebot_noindex"] and page["bingbot_noindex"] and not page["sitemap_listed"]
            finding("review" if archived_candidate else "fix", "canonical_missing_or_ambiguous", target,
                    "This noindexed document has no single canonical. Confirm its intended archival role before adding search metadata."
                    if archived_candidate else "Choose one absolute preferred URL; resolve duplicate variants.")
        elif page["canonical"][0] != clean_url(page["final_url"]):
            finding("review", "canonical_points_elsewhere", target, f"Canonical points to {page['canonical'][0]}; verify intended consolidation.")
        if page["googlebot_noindex"]:
            finding("error" if page["sitemap_listed"] else "review", "googlebot_noindex", target,
                    "This sitemap-listed URL excludes Google Search. Make the intended entry indexable, or remove an intentional archive from the sitemap."
                    if page["sitemap_listed"] else
                    "Google Search is excluded here. Confirm this URL's intended role: retain intentional archive controls and review newly promoted public entries.")
        if page["googlebot_nosnippet"]:
            finding("review", "googlebot_snippet_restricted", target, "Inspect intended preview policy and Search generative-AI eligibility.")
        if page["bingbot_noindex"]:
            finding("error" if page["sitemap_listed"] else "review", "bingbot_noindex", target,
                    "This sitemap-listed URL excludes Bing Search. Make the intended entry indexable, or remove an intentional archive from the sitemap."
                    if page["sitemap_listed"] else
                    "Bing Search is excluded here. Confirm this URL's intended role: retain intentional archive controls and review newly promoted public entries.")
        if page["bingbot_nosnippet"]:
            finding("review", "bingbot_snippet_restricted", target, "Inspect intended Bing preview policy and the content available for Copilot citations.")
        for bot in BOTS[:5]:
            if page["robots_policies"][bot]["allowed"] is False:
                finding("review", "crawler_disallowed", target, f"{bot}: " + "; ".join(page["robots_policies"][bot]["matched_rules"]))
        if page["server_html_text_characters"] < 100:
            finding("review", "little_server_html_text", target, "Compare rendered content with this initial HTML; assess prerendering for the actual content.")
        if any(not item["valid_json"] for item in page["json_ld"]):
            finding("fix", "invalid_json_ld", target, "Repair JSON syntax and validate visible-content agreement with the relevant provider tool.")
    titles = Counter(p["title"] for p in pages if p.get("title"))
    for title, count in titles.items():
        if count > 1:
            finding("review", "duplicate_title", start, f"{count} fetched pages share the title: {title}")
    descriptions = Counter(
        compact(p["description"][:1])
        for p in pages
        if p.get("description") and compact(p["description"][:1])
    )
    for desc, count in descriptions.items():
        if count > 1:
            finding("review", "duplicate_description", start, f"{count} fetched pages share the meta description: {desc[:160]}")
    public_robots = {k: v for k, v in robots.items() if k not in ("body", "headers")}
    public_robots["sitemap_declarations"] = declarations
    public_robots["body_excerpt"] = robots["body"][:12000] if robots["status"] == 200 else ""
    llms_obs = inspect_llms_txt(site_origin, timeout, scope_path) if check_llms_txt else {"status": "unobserved", "present": None}
    if check_llms_txt and llms_obs["html_fallback"]:
        finding("review", "llms_txt_html_fallback", llms_obs["final_url"],
                "Optional /llms.txt returned HTTP 200 with HTML content; serve plain Markdown or return HTTP 404 if unused.")
    return {"schema_version": 1, "observed_at_utc": datetime.now(timezone.utc).isoformat(),
            "request": {"url": start, "scope": scope_path, "max_pages": max_pages, "timeout_seconds": timeout},
            "method": {"agent": USER_AGENT, "rendering": "initial server HTML; JavaScript is not executed",
                       "robots": "current response; explicit product-token groups, wildcard paths, longest-rule selection",
                       "link_coverage": "document-like URLs found through in-scope anchors and up to three sitemaps",
                       "json_ld": "JSON syntax and reported types; no rich-result or factual eligibility judgment"},
            "robots": public_robots, "llms_txt": llms_obs, "sitemaps": maps, "pages": pages, "findings": findings,
            "coverage": {"fetched_pages": len(pages), "discovered_document_urls": len(discovered),
                         "unvisited_urls": sorted(discovered - visited), "pending_sitemaps": pending_maps,
                         "external_links_fetched": False},
            "search_outcomes": {"google_organic_rank": {"status": "unobserved"},
                                "provider_indexing": {"status": "unobserved"},
                                "ai_answer_citations": {"status": "unobserved"}}}


def markdown(report):
    rows = ["# AI Discoverability audit", "", f"Observed: {report['observed_at_utc']}", "",
            f"URL: {report['request']['url']}", "",
            f"Coverage: {report['coverage']['fetched_pages']} pages fetched; "
            f"{len(report['coverage']['unvisited_urls'])} discovered document URLs unvisited.", "",
            "Method: initial server HTML. Search ranking, provider indexing, and AI citations are unobserved.", "",
            "## Findings", ""]
    if not report["findings"]:
        rows.append("No findings in the inspected fields and crawl coverage.")
    for item in report["findings"]:
        rows.append(f"- **{item['level']} · {item['code']}** — {item['url']}: {item['detail']}")

    def cell(value):
        return str(value).replace("|", r"\|").replace("\n", " ")

    rows.extend(["", "## Sitemaps", ""])
    if report["sitemaps"]:
        rows.extend(["| URL | HTTP | Result |", "| --- | --- | --- |"])
        for item in report["sitemaps"]:
            result = item.get("error") or item.get("parse_error") or item.get("kind", "unavailable")
            if item["truncated"]:
                result = "truncated"
            elif item.get("invalid_urls"):
                result = "invalid loc"
            rows.append(f"| {cell(item['url'])} | {item['status'] or 'unknown'} | {cell(result)} |")
    else:
        rows.append("No same-origin sitemap fetched.")
    pending = report["coverage"]["pending_sitemaps"]
    if pending:
        rows.extend(["", f"See `coverage.pending_sitemaps` for unchecked sitemap URLs ({len(pending)})."])
    llms = report.get("llms_txt") or {}
    if llms and llms.get("status") != "unobserved":
        rows.extend(["", "## Optional llms.txt", "", "| URL | HTTP | Result |", "| --- | --- | --- |"])
        if llms.get("html_fallback"):
            llms_result = "html_fallback"
        elif llms.get("present"):
            h1_label = "H1" if llms.get("has_h1") else "no H1"
            rel_links = llms.get("relative_link_count", 0)
            rel_suffix = f", {rel_links} relative" if rel_links else ""
            llms_result = f"present ({h1_label}, {llms.get('link_count', 0)} links{rel_suffix})"
        else:
            llms_result = "absent"
        if llms.get("scope_fallback"):
            llms_result += " [scope fallback]"
        rows.append(f"| {cell(llms.get('final_url') or llms.get('url', ''))} | {llms.get('status') or 'unknown'} | {cell(llms_result)} |")
    rows.extend(["", "## Page observations", "", "| URL | HTTP | In sitemap | Title | Canonical | Server text characters |",
                 "| --- | --- | --- | --- | --- | --- |"])
    labels = {True: "yes", False: "no", None: "unknown"}
    for page in report["pages"]:
        rows.append("| " + " | ".join(cell(value) for value in (
            page["url"], page["status"], labels[page.get("sitemap_listed")], page.get("title", ""),
            ", ".join(c or "" for c in page.get("canonical", [])), page.get("server_html_text_characters", ""))) + " |")
    return "\n".join(rows) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--max-pages", type=int, default=20)
    parser.add_argument("--scope", help="URL path prefix; defaults to the seed's directory")
    parser.add_argument("--sitemap", help="Explicit same-origin sitemap URL")
    parser.add_argument("--timeout", type=float, default=10)
    parser.add_argument("--output", type=Path, help="JSON file; defaults to stdout")
    parser.add_argument("--markdown", type=Path, help="Optional human-readable report")
    parser.add_argument("--check-llms-txt", action="store_true", help="Optionally inspect /llms.txt for Markdown index vs HTML soft-404")
    args = parser.parse_args()
    if not 1 <= args.max_pages <= 200 or not 0 < args.timeout <= 60:
        parser.error("--max-pages must be 1..200 and --timeout must be greater than 0 and at most 60.")
    try:
        report = audit(args.url, args.max_pages, args.timeout, args.scope, args.sitemap, check_llms_txt=args.check_llms_txt)
    except ValueError as exc:
        parser.error(str(exc))
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    if args.markdown:
        args.markdown.parent.mkdir(parents=True, exist_ok=True)
        args.markdown.write_text(markdown(report), encoding="utf-8")
    return 2 if any(f["code"] == "entry_unavailable" for f in report["findings"]) else 0


if __name__ == "__main__":
    sys.exit(main())
