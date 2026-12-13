#!/usr/bin/env python3
"""Prepare blind prompts, import captured observations, and score discovery offline."""
import argparse
from collections import Counter, defaultdict
import copy
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import re
import sys
from urllib.parse import quote, unquote, urlsplit

SCHEMA_VERSION = 1
STRATA = {"branded", "category", "task"}
KINDS = {"ai", "search"}
STATES = {"unobserved", "observed", "blocked"}
SUPPORT = {"supported", "unsupported", "unreviewed"}


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def timestamp(value):
    require(nonempty(value), "observed_at must be an ISO 8601 timestamp with timezone")
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("invalid timestamp: " + value) from exc
    require(parsed.tzinfo is not None, "timestamp needs a timezone: " + value)


def valid_url(value):
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
        return (parsed.scheme in {"http", "https"} and bool(parsed.hostname) and parsed.username is None
                and parsed.port != 0 and not re.search(r"\s", parsed.netloc))
    except ValueError:
        return False


def url_parts(value):
    parsed = urlsplit(value)
    port = parsed.port
    host = parsed.hostname.lower()
    if port and not ((parsed.scheme == "https" and port == 443) or (parsed.scheme == "http" and port == 80)):
        host += ":" + str(port)
    # Resolve browser dot segments without merging distinct /a//b and /a/b paths.
    segments = []
    for segment in parsed.path.split("/")[1:]:
        dot = re.sub("%2e", ".", segment, flags=re.I)
        if dot == "..":
            if segments:
                segments.pop()
        elif dot != ".":
            segments.append(segment)
    path = ("/" + "/".join(segments)).removesuffix("/") or "/"
    return parsed.scheme.lower(), host, path


def target_url(value, target):
    if not valid_url(value):
        return False
    try:
        scheme, host, path = url_parts(value)
        for root in target["urls"]:
            rscheme, rhost, rpath = url_parts(root)
            if scheme == rscheme and host == rhost and (path == rpath or path.startswith(rpath.rstrip("/") + "/")):
                return True
    except ValueError:
        return False
    return False


def normalized(value):
    return re.sub(r"[^\w]+", " ", value.casefold()).strip()


def contains_name(text, name):
    value, token = normalized(text), normalized(name)
    if not token:
        return False
    if re.search(r"[\u3400-\u9fff]", token):
        return token in value
    # A Latin product name or URL can touch Han characters without spaces.
    word = r"[^\W\u3400-\u9fff]"
    return re.search(rf"(?<!{word}){re.escape(token)}(?!{word})", value) is not None


def target_name(value, target):
    return any(contains_name(value, name) for name in [target["name"]] + target.get("aliases", []))


def provider_text(value):
    """Keep answer and source fields from a provider payload, excluding review metadata."""
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from provider_text(item)
    elif isinstance(value, dict):
        for key, item in value.items():
            if key.replace("_", "").lower() in {
                "text", "answer", "response", "output", "outputtext", "content", "message", "choices",
                "sources", "sourcegroups", "inlinelinks", "links", "url", "urls", "href", "citations",
                "annotations", "urlcitation", "citationurl",
            }:
                yield from provider_text(item)


def answer_text(raw):
    try:
        return "\n".join(provider_text(json.loads(raw)))
    except json.JSONDecodeError:
        return raw


def answer_links(trial):
    """Observed destinations only. Analyst annotations do not supply missing answer links."""
    # A Markdown label can itself resemble a URL. Only the destination is a link.
    text = re.sub(r"\[[^][\n]*\]\(", " (", answer_text(trial["raw_response"]))
    urls = []
    for url in re.findall(r"""https?://[^\s<>"'\]。，、！？；：）】》」』”’]+""", text, re.I):
        depth = 0
        for i, char in enumerate(url):
            if char == "(":
                depth += 1
            elif char == ")":
                if not depth:
                    url = url[:i]
                    break
                depth -= 1
        urls.append(url.rstrip(".,!?:;`*"))
    urls.extend(link["url"] for link in trial.get("inline_links", []))
    urls.extend(url for group in trial.get("source_groups", []) for url in group["urls"])
    return {url_parts(url) for url in urls if valid_url(url)}


def answer_identity(item, target, links):
    """Use the same captured destination for a recommendation or a cited claim."""
    if item.get("url"):
        if url_parts(item["url"]) not in links:
            return "unresolved_url"
        return "confirmed" if target_url(item["url"], target) else "other"
    names = [target["name"]] + target.get("aliases", [])
    if normalized(item["name"]) in {normalized(name) for name in names}:
        return "unresolved_name"
    return "other"


def leaked_prompt(prompt, target, ambiguous_name_usage=None):
    # Parse destinations before comparing them; punctuation in domains and paths is meaningful.
    observed = answer_links({"raw_response": prompt})
    text = unquote(prompt)
    for url in target["urls"]:
        parsed = urlsplit(url)
        root_scheme, root_host, root_path = url_parts(url)
        if any(scheme == root_scheme and host == root_host and
               (path == root_path or path.startswith(root_path.rstrip("/") + "/"))
               for scheme, host, path in observed):
            return True
        # Also recognize a named domain/path without its scheme, including adjacent Han prose.
        host = parsed.hostname
        if ":" in host:
            host = "[" + host + "]"
        pattern = (r"(?<![A-Za-z0-9_.@-])" + re.escape(host) + r"(?::[0-9]+)?"
                   r"(?![A-Za-z0-9_-]|\.[A-Za-z0-9_-])"
                   r"(?:[/?#][^\s<>\"'\]。，、！？；：）】》」』”’]*)?")
        for match in re.finditer(pattern, text, re.I):
            candidate = parsed.scheme + "://" + match.group().rstrip(".,!?:;`*）)")
            if target_url(candidate, target):
                return True
            reference = urlsplit(candidate)
            prefix = re.split(r"[\u3400-\u9fff]", reference.path, maxsplit=1)[0]
            if prefix != reference.path and target_url(reference._replace(path=prefix).geturl(), target):
                return True
        path = parsed.path.strip("/")
        if parsed.hostname in {"github.com", "gitlab.com"} and "/" in path:
            repo = "/".join(path.split("/")[:2])
            if re.search(r"(?<![A-Za-z0-9_./-])" + re.escape(repo) +
                         r"(?:\.git)?(?![A-Za-z0-9_-]|\.[A-Za-z0-9_-])", text, re.I):
                return True

    names = [target["name"]] + target.get("aliases", [])
    # A single ordinary word in prose is ambiguous. Set ambiguous_names explicitly
    # for a distinctive one-word brand ([]) or a common phrase in any language.
    ambiguous = target.get("ambiguous_names", [n for n in names if re.fullmatch(r"[A-Za-z]+", n)])
    ambiguous = {normalized(n) for n in ambiguous}
    for name in names:
        if not contains_name(prompt, name):
            continue
        token = normalized(name)
        if token not in ambiguous:
            return True
        if ambiguous_name_usage == "common":
            continue
        if ambiguous_name_usage == "brand" or normalized(prompt) == token:
            return True
        pattern = r"(?<![^\W\u3400-\u9fff])" + re.escape(name) + r"(?![^\W\u3400-\u9fff])"
        for match in re.finditer(pattern, prompt, re.I):
            before, after = prompt[:match.start()], prompt[match.end():]
            if before.endswith(('"', "'", '“', '「')) and after.startswith(('"', "'", '”', '」')):
                return True
            if re.search(r"(?:@|\b(?:install|download|called|named)\s+|(?:安裝|下載)\s*)$", before, re.I):
                return True
            # A modifier can turn even a title-cased word into a generic category.
            if re.search(r"\b(?:active|project|work|spaced|free|delayed)[ -]+$", before, re.I):
                continue
            if re.match(r"\s*(?:(?:app|software|plugin|skill|repository|repo)\b|這個|這款)", after, re.I):
                return True
            if re.match(r"\s*(?:['’]s\s+)?(?:pricing|subscriptions?|monthly\s+(?:fee|cost)|annual\s+(?:fee|cost)|student\s+discounts?)\b", after, re.I):
                return True
            if re.match(r"\s*(?:的\s*)?(?:月費|年費|訂閱|免費版|專業版|付費方案|學生(?:折扣|優惠)|帳號|帳戶|登入)", after):
                return True
            # A name followed by another noun can be part of a longer ordinary phrase.
            # Look for an object boundary, action or comparison before testing the verb.
            if not re.match(r"\s*(?:$|[.,!?;:，。？！；：、'’）)]|[\u3400-\u9fff]|"
                            r"(?:and|or|vs|versus|with|without|as|for|from|into|to|in|on|by|at|using|"
                            r"import|export|sync|read|save|open|support|work|run|handle|let|allow|offer|cost|charge|provide|free)s?\b)", after, re.I):
                continue
            named_latin = bool(re.search(r"[A-Za-z]", name)) and match.group()[0].isupper()
            if re.search(r"(?:匯入|匯出|同步|上傳|下載)(?:到|至|從)?\s*$", before):
                return True
            if named_latin and re.search(r"(?:從|由|使用|透過|用|在|比較|切換到|傳到|移到|(?:匯入|轉|同步|搬|存)到)\s*$", before):
                return True
            if re.match(r"\s*(?:能|可以|有沒有|支援|是否|會|如何|怎麼|匯入|匯出|同步|vs\.?\b)", after, re.I):
                return True
            software_action = r"\b(?:import|export|sync|migrate|upload|download)\w*\b"
            transfer_action = r"\b(?:transfer|move|copy|send|save|load|convert)\w*\b"
            destination = r"[^.!?;]*\b(?:from|to|into|in|with|using|via|on)\s+$"
            if re.search(software_action + destination, before, re.I) or (
                    named_latin and re.search(transfer_action + destination, before, re.I)):
                return True
            if match.group()[0].isupper() and re.search(
                    r"\b(?:use|using|try|recommend|compare|can|does|will|has|is|in|into|with|from|"
                    r"alternatives?\s+to|switch\s+to)\s+$", before, re.I):
                return True
    return False


def validate_suite(suite):
    require(isinstance(suite, dict) and suite.get("schema_version") == SCHEMA_VERSION, "unsupported suite schema")
    require(nonempty(suite.get("suite_id")), "suite_id is required")
    target = suite.get("target", {})
    require(isinstance(target, dict) and nonempty(target.get("name")), "target.name is required")
    require(isinstance(target.get("aliases", []), list) and all(nonempty(x) for x in target.get("aliases", [])), "target.aliases must be strings")
    if "ambiguous_names" in target:
        names = [target["name"]] + target.get("aliases", [])
        require(isinstance(target["ambiguous_names"], list) and all(n in names for n in target["ambiguous_names"]),
                "target.ambiguous_names must list configured names or aliases")
    require(isinstance(target.get("urls"), list) and bool(target["urls"]) and all(valid_url(x) for x in target["urls"]), "target.urls must contain HTTP(S) URLs")
    cases = suite.get("cases")
    require(isinstance(cases, list) and bool(cases), "suite.cases is empty")
    seen = set()
    for case in cases:
        require(isinstance(case, dict), "case must be an object")
        case_id = case.get("id")
        require(nonempty(case_id) and case_id not in seen, "case IDs must be unique")
        seen.add(case_id)
        require(case.get("kind") in KINDS, "case.kind must be ai or search")
        require(case.get("stratum") in STRATA, "invalid case.stratum")
        require(nonempty(case.get("language")) and nonempty(case.get("prompt")), "case language and prompt are required")
        usage = case.get("ambiguous_name_usage")
        require(usage in (None, "common", "brand"), "ambiguous_name_usage must be common or brand")
        if case["stratum"] != "branded":
            require(not leaked_prompt(case["prompt"], target, usage), "target leaked into non-brand prompt: " + case_id)
    return suite


def prepare(suite, *, run_id, provider, model, surface, search_mode, country, device, repeats=1,
            kind=None, strata=None, languages=None):
    validate_suite(suite)
    require(1 <= repeats <= 100, "repeats must be between 1 and 100")
    for name, value in {"run_id": run_id, "provider": provider, "model": model, "surface": surface,
                        "search_mode": search_mode, "country": country, "device": device}.items():
        require(nonempty(value), name + " must be explicit; use unknown or not exposed when applicable")
    cases = [copy.deepcopy(c) for c in suite["cases"]
             if (kind is None or c["kind"] == kind)
             and (not strata or c["stratum"] in strata)
             and (not languages or c["language"] in languages)]
    require(bool(cases), "no cases match these filters")
    names = [suite["target"]["name"]] + suite["target"].get("aliases", [])
    ambiguous = {normalized(n) for n in suite["target"].get(
        "ambiguous_names", [n for n in names if re.fullmatch(r"[A-Za-z]+", n)])}
    for case in cases:
        overlap = [n for n in names if normalized(n) in ambiguous and contains_name(case["prompt"], n)]
        if case["stratum"] != "branded" and overlap:
            require(case.get("ambiguous_name_usage") == "common",
                    "Review ambiguous name use in " + case["id"] + ": " + ", ".join(overlap) +
                    ". Keep the original prompt. For ordinary-word use set ambiguous_name_usage to common; "
                    "for the product use stratum branded. This decision stays with the evaluator.")
    selected = copy.deepcopy(suite)
    selected["cases"] = cases
    return {
        "schema_version": SCHEMA_VERSION, "run_id": run_id, "created_at": utc_now(),
        "suite": selected,
        "method": {"provider": provider, "model": model, "surface": surface, "search_mode": search_mode,
                   "country": country, "device": device},
        "trials": [{"trial_id": c["id"] + "-r" + str(n), "case_id": c["id"], "repeat": n,
                    "status": "unobserved"} for c in cases for n in range(1, repeats + 1)]
    }


def validate_capture(capture, case):
    require(isinstance(capture, dict), "capture must be an object")
    require(capture.get("status") in STATES, "invalid capture status")
    require(capture.get("prompt") == case["prompt"], "captured prompt differs from the fixed prompt")
    if capture["status"] == "unobserved":
        return
    timestamp(capture.get("observed_at"))
    require(nonempty(capture.get("raw_response")), "save the full raw response or observed blocking message")
    require(capture.get("response_url") is None or valid_url(capture.get("response_url")), "response_url must be HTTP(S) or null")
    require("response_url" in capture, "record response_url, or null when the surface exposes no URL")
    if capture["status"] == "blocked":
        require(nonempty(capture.get("reason")), "blocked capture needs the observed reason")
        return
    require(isinstance(capture.get("capture_complete"), bool), "capture_complete must be true or false")
    if case["kind"] == "search":
        results = capture.get("results")
        require(isinstance(results, list), "search capture requires results, including an empty list")
        for index, result in enumerate(results, 1):
            require(isinstance(result, dict) and type(result.get("rank")) is int and result["rank"] == index, "search results must preserve consecutive ranks starting at 1")
            require(nonempty(result.get("title")) and valid_url(result.get("url")), "each search result needs title and URL")
        require(isinstance(capture.get("results_exhausted"), bool), "results_exhausted must be true or false")
    else:
        context = capture.get("context")
        require(isinstance(context, dict), "AI capture requires context")
        for key in ("fresh_session", "target_in_context"):
            require(key in context and (context[key] is None or isinstance(context[key], bool)), "context." + key + " must be boolean or null")
        if "private_context" in context:
            require(context["private_context"] is None or isinstance(context["private_context"], bool),
                    "context.private_context must be boolean or null")
        for key in ("memory", "custom_instructions"):
            require(context.get(key) in {"off", "on", "unknown", "not_applicable"}, "invalid context." + key)
        require(isinstance(capture.get("assessment_complete"), bool), "assessment_complete must be true or false")
        recommendations = capture.get("recommendations")
        citations = capture.get("citations")
        ordered = capture.get("recommendations_ordered", True)
        require(ordered is None or isinstance(ordered, bool), "recommendations_ordered must be boolean or null")
        require(isinstance(recommendations, list) and isinstance(citations, list), "AI capture requires recommendations and citations lists")
        links, groups = capture.get("inline_links", []), capture.get("source_groups", [])
        require(isinstance(links, list) and all(isinstance(link, dict) and valid_url(link.get("url")) for link in links),
                "inline_links must be objects with HTTP(S) URLs")
        require(isinstance(groups, list) and all(isinstance(g, dict) and isinstance(g.get("urls"), list)
                and all(valid_url(url) for url in g["urls"]) for g in groups),
                "source_groups must contain lists of HTTP(S) URLs")
        prefix = capture.get("ranked_prefix", 0)
        if "ranked_prefix" in capture:
            require(ordered is False and type(prefix) is int and 0 < prefix < len(recommendations),
                    "ranked_prefix requires recommendations_ordered: false and a positive count below the list length")
        for index, item in enumerate(recommendations, 1):
            require(isinstance(item, dict), "recommendation must be an object")
            if ordered is True or index <= prefix:
                require(type(item.get("rank")) is int and item["rank"] == index, "ordered recommendations must preserve consecutive ranks starting at 1")
            elif prefix:
                require(item.get("rank") is None, "omit rank after the ranked_prefix")
            require(nonempty(item.get("name")), "recommendation name is required")
            require(nonempty(item.get("quote")) and item["quote"] in capture["raw_response"], "recommendation quote must occur verbatim in the raw answer")
            require(item.get("url") is None or valid_url(item.get("url")), "recommendation URL must be HTTP(S) or null")
        for citation in citations:
            require(isinstance(citation, dict) and valid_url(citation.get("url")), "citation URL is required")
            require(nonempty(citation.get("claim")) and nonempty(citation.get("quote")) and citation["quote"] in capture["raw_response"], "citation needs a claim and verbatim answer quote")
            require(citation.get("support") in SUPPORT, "citation support must be supported, unsupported or unreviewed")
            if citation["support"] != "unreviewed":
                require(nonempty(citation.get("source_excerpt")), "reviewed citation needs the source evidence used for the judgment")
                timestamp(citation.get("checked_at"))


def validate_run(run):
    require(isinstance(run, dict) and run.get("schema_version") == SCHEMA_VERSION, "unsupported run schema")
    require(nonempty(run.get("run_id")), "run_id is required")
    validate_suite(run["suite"])
    for key in ("provider", "model", "surface", "search_mode", "country", "device"):
        require(nonempty(run.get("method", {}).get(key)), "run.method." + key + " is required")
    cases = {c["id"]: c for c in run["suite"]["cases"]}
    require(isinstance(run.get("trials"), list) and bool(run["trials"]), "run.trials is empty")
    seen = set()
    for trial in run["trials"]:
        require(isinstance(trial, dict) and nonempty(trial.get("trial_id")) and trial["trial_id"] not in seen, "trial IDs must be unique")
        seen.add(trial["trial_id"])
        require(trial.get("case_id") in cases, "unknown case_id")
        require(trial.get("status") in STATES, "invalid trial status")
        if trial["status"] != "unobserved":
            validate_capture(trial, cases[trial["case_id"]])
    return run


def import_captures(run, captures, base):
    validate_run(run)
    result = copy.deepcopy(run)
    trials = {t["trial_id"]: t for t in result["trials"]}
    cases = {c["id"]: c for c in result["suite"]["cases"]}
    for source in captures if isinstance(captures, list) else [captures]:
        require(isinstance(source, dict), "capture must be an object")
        capture = copy.deepcopy(source)
        trial_id = capture.get("trial_id")
        require(trial_id in trials, "unknown trial_id: " + str(trial_id))
        trial = trials[trial_id]
        require(trial["status"] == "unobserved", "trial already captured; keep it and prepare another repeat/run: " + trial_id)
        for key in ("case_id", "repeat"):
            require(key not in capture or capture[key] == trial[key], "capture changes the assigned " + key)
        if "raw_response_file" in capture:
            require("raw_response" not in capture, "use raw_response or raw_response_file, not both")
            capture["raw_response"] = (Path(base) / capture.pop("raw_response_file")).read_text(encoding="utf-8")
        validate_capture(capture, cases[trial["case_id"]])
        trial.update(capture)
    validate_run(result)
    return result


def cold_context(context):
    return (context.get("fresh_session") is True and context.get("target_in_context") is False
            and context.get("private_context") is False
            and context.get("memory") in {"off", "not_applicable"}
            and context.get("custom_instructions") in {"off", "not_applicable"})


def context_class(context, stratum):
    if stratum == "branded":
        return "brand_prompt"
    if context.get("target_in_context") is True:
        return "target_disclosed"
    if context.get("fresh_session") is False:
        return "prior_context"
    if context.get("private_context") is True:
        return "private_context"
    if cold_context(context):
        return "cold_session"
    if context.get("memory") == "on" or context.get("custom_instructions") == "on":
        return "personalized_context"
    return "context_unknown"


def context_group(context, stratum):
    return context["group"] if nonempty(context.get("group")) else context_class(context, stratum)


def trial_score(trial, case, target):
    row = {"trial_id": trial["trial_id"], "kind": case["kind"], "stratum": case["stratum"],
           "language": case["language"], "status": trial["status"], "eligibility": trial["status"],
           "rank": None, "target_recommended": None, "top3": None, "top5": None, "target_cited": None,
           "supported_citation": None, "brand_mentioned": None,
           "observed_target_recommended": None, "observed_top3": None, "observed_top5": None, "observed_target_cited": None,
           "observed_supported_citation": None,
           "target_citation_counts": None, "observed_target_citation_counts": None,
           "context_group": context_group(trial.get("context", {}), case["stratum"]),
           "context_class": context_class(trial.get("context", {}), case["stratum"])}
    if case["kind"] == "search":
        row["query"] = case["prompt"]
    if trial["status"] != "observed":
        return row
    if not trial["capture_complete"]:
        row["eligibility"] = "incomplete_capture"
        return row
    if case["kind"] == "search":
        row["eligibility"] = "eligible"
        results = trial["results"]
        row["rank"] = next((r["rank"] for r in results if target_url(r["url"], target)), None)
        row["inspected_count"] = len(results)
        for cutoff in (3, 5):
            if row["rank"] is not None and row["rank"] <= cutoff:
                row["top" + str(cutoff)] = True
            elif len(results) >= cutoff or trial["results_exhausted"]:
                row["top" + str(cutoff)] = False
        return row
    row["brand_mentioned"] = target_name(answer_text(trial["raw_response"]), target)
    if not trial["assessment_complete"]:
        row["eligibility"] = "unassessed"
        return row
    links = answer_links(trial)
    identified = [(item, answer_identity(item, target, links)) for item in trial["recommendations"]]
    recommended = next((item for item, identity in identified if identity == "confirmed"), None)
    row["unresolved_entries"] = [i for i, (_, identity) in enumerate(identified, 1)
                                 if identity.startswith("unresolved_")]
    row["recommendations_inspected"] = len(trial["recommendations"])
    row["recommendations_ordered"] = trial.get("recommendations_ordered", True)
    row["observed_target_recommended"] = recommended is not None
    prefix = trial.get("ranked_prefix", 0)
    if prefix:
        row["ranked_prefix"] = prefix
    if row["recommendations_ordered"] is True or prefix:
        row["rank"] = recommended.get("rank") if recommended else None
        for cutoff in (3, 5):
            if row["rank"] is not None and row["rank"] <= cutoff:
                row["observed_top" + str(cutoff)] = True
            elif row["recommendations_ordered"] is True or prefix >= cutoff:
                row["observed_top" + str(cutoff)] = False
    citations = [(c, answer_identity(c, target, links)) for c in trial["citations"]]
    cited = [c for c, identity in citations if identity == "confirmed"]
    row["unresolved_citations"] = [i for i, (_, identity) in enumerate(citations, 1)
                                   if identity == "unresolved_url"]
    row["observed_target_cited"] = bool(cited)
    if case["stratum"] == "branded":
        row["official_destination"] = recommended is not None or bool(cited)
    row["observed_target_citation_counts"] = {
        support: sum(c["support"] == support for c in cited)
        for support in ("supported", "unsupported", "unreviewed")
    }
    if any(c["support"] == "supported" for c in cited):
        row["observed_supported_citation"] = True
    elif any(c["support"] == "unreviewed" for c in cited):
        row["observed_supported_citation"] = None
    else:
        row["observed_supported_citation"] = False
    if case["stratum"] != "branded" and not cold_context(trial["context"]):
        row["eligibility"] = "context_not_cold"
        return row
    row["eligibility"] = "eligible"
    for key in ("target_recommended", "top3", "top5", "target_cited", "supported_citation", "target_citation_counts"):
        row[key] = row["observed_" + key]
    return row


def ratio(hits, denominator):
    return {"hits": hits, "denominator": denominator, "rate": hits / denominator if denominator else None}


def metric(rows, key):
    values = [r[key] for r in rows if r[key] is not None]
    return ratio(sum(values), len(values))


def summarize(rows, observed=False):
    prefix = "observed_" if observed else ""
    counts = {
        support: sum((r[prefix + "target_citation_counts"] or {}).get(support, 0) for r in rows)
        for support in ("supported", "unsupported", "unreviewed")
    }
    reviewed = counts["supported"] + counts["unsupported"]
    metrics = {key: metric(rows, prefix + key) for key in ("target_recommended", "top3", "top5", "target_cited", "supported_citation")}
    metrics["citation_precision"] = ratio(counts["supported"], reviewed)
    metrics["citation_review_coverage"] = ratio(reviewed, sum(counts.values()))
    return {
        "planned": len(rows),
        "unresolved_answers": sum(bool(r.get("unresolved_entries")) for r in rows
                                  if r[prefix + "target_recommended"] is not None),
        "status_counts": {state: sum(r["status"] == state for r in rows) for state in sorted(STATES)},
        "eligibility_counts": {state: sum(r["eligibility"] == state for r in rows) for state in sorted({r["eligibility"] for r in rows})},
        "target_citation_counts": counts,
        "metrics": metrics
    }


def report(run):
    validate_run(run)
    cases = {c["id"]: c for c in run["suite"]["cases"]}
    rows = [trial_score(t, cases[t["case_id"]], run["suite"]["target"]) for t in run["trials"]]
    groups = []
    for kind, stratum, language in sorted({(r["kind"], r["stratum"], r["language"]) for r in rows}):
        selected = [r for r in rows if (r["kind"], r["stratum"], r["language"]) == (kind, stratum, language)]
        groups.append({"kind": kind, "stratum": stratum, "language": language, **summarize(selected)})
    spontaneous = [r for r in rows if r["kind"] == "ai" and r["stratum"] in {"category", "task"}]
    by_context = []
    for context, settings, language, stratum in sorted({
            (r["context_group"], r["context_class"], r["language"], r["stratum"]) for r in spontaneous}):
        selected = [r for r in spontaneous
                    if (r["context_group"], r["context_class"], r["language"], r["stratum"])
                    == (context, settings, language, stratum)]
        by_context.append({"context_group": context, "context_class": settings,
                           "language": language, "stratum": stratum, **summarize(selected, observed=True)})
    return {"run_id": run["run_id"], "suite_id": run["suite"]["suite_id"], "method": run["method"],
            "target": run["suite"]["target"],
            "spontaneous_recommendation": summarize(spontaneous),
            "observed_recommendation_by_context": by_context, "groups": groups, "trials": rows}


def sources(runs):
    """Index evidence by exact label and URL, keeping each observation in its original trial."""
    reports = []
    labels, urls = defaultdict(list), defaultdict(list)
    seen = set()
    for run in runs:
        validate_run(run)
        run_id = run["run_id"]
        require(run_id not in seen, "sources requires distinct run IDs: " + run_id)
        seen.add(run_id)
        suite = run["suite"]
        target = suite["target"]
        cases = {case["id"]: case for case in suite["cases"]}
        rows = []
        reports.append({"run_id": run_id, "suite_id": suite["suite_id"], "method": run["method"],
                        "target": target, "trials": rows})
        for trial in run["trials"]:
            case = cases[trial["case_id"]]
            score = trial_score(trial, case, target)
            row = {k: score[k] for k in ("trial_id", "kind", "stratum", "language", "status", "eligibility")}
            row.update(case_id=case["id"], prompt=case["prompt"], observed_at=trial.get("observed_at"))
            rows.append(row)
            if case["kind"] == "ai":
                row.update(context_group=score["context_group"], context_class=score["context_class"])
            if score["eligibility"] not in {"eligible", "context_not_cold"}:
                row["reason"] = trial.get("reason")
                continue
            if case["kind"] == "search":
                row["results_exhausted"] = trial["results_exhausted"]
                roles = ["results"]
            else:
                row["recommendations_ordered"] = score["recommendations_ordered"]
                if "ranked_prefix" in score:
                    row["ranked_prefix"] = score["ranked_prefix"]
                links = answer_links(trial)
                roles = ["recommendations", "citations"]
            row["summary"] = {}
            for role in roles:
                entries = []
                for index, item in enumerate(trial[role], 1):
                    url = item.get("url")
                    ref = {"run_id": run_id, "trial_id": row["trial_id"], "role": role, "entry": index}
                    record = dict(item, host=urlsplit(url).hostname if url else None)
                    if role == "results":
                        record["target"] = target_url(url, target)
                    else:
                        record["identity"] = answer_identity(item, target, links)
                        record["target"] = record["identity"] == "confirmed"
                    if role == "recommendations":
                        if row["recommendations_ordered"] is not True and index > row.get("ranked_prefix", 0):
                            record["rank"] = None
                        labels[item["name"]].append(ref)
                    if role != "citations":
                        ref["rank"] = record["rank"]
                    if url and record.get("identity") != "unresolved_url":
                        urls[url].append(ref)
                    entries.append(record)
                row[role] = entries
                row["summary"][role] = {
                    "count": len(entries),
                    "unique_urls": len({e["url"] for e in entries if e.get("url")}),
                    "hosts": dict(Counter(e["host"] for e in entries if e["host"]).most_common())
                }

    # One recommendation and one citation of its link in the same answer are distinct roles.
    def repeated(refs):
        trials = {(ref["run_id"], ref["trial_id"]) for ref in refs}
        return len(trials) > 1 or len({ref["role"] for ref in refs}) < len(refs)

    return {"schema_version": SCHEMA_VERSION, "runs": reports,
            "repeated_names": {label: refs for label, refs in labels.items() if repeated(refs)},
            "repeated_urls": {url: refs for url, refs in urls.items() if repeated(refs)}}


def sources_markdown(output):
    def cell(value):
        # Captured quotes can contain Markdown tables, links and HTML.
        return re.sub(r"([\\|`*_\[\]])", r"\\\1", escape(" ".join(value.split()), quote=False))

    def link(url):
        return "<" + quote(url, safe=":/?#[]@!$&'()*+,;=%") + ">" if url else "—"

    lines = ["# Recommendations, citations and search results", "",
             "Counts refer to entries in one trial. Every recommendation and citation URL needs a captured destination in the answer, inline links or source panel. A name or analyst-supplied URL alone remains unresolved. "
             "Unresolved URLs stay outside repeated links and official claims. In the index, results[2] identifies a row and #2 marks a recorded rank.", ""]
    matches, repeats = {}, {}
    for url, refs in output["repeated_urls"].items():
        roles = {ref["role"] for ref in refs}
        group = matches if "results" in roles and len(roles) > 1 else repeats
        group[url] = refs
    for title, group, display in (("Repeated recommendation names", output["repeated_names"], cell),
                                  ("Exact URLs in search results and AI answers", matches, link),
                                  ("Other repeated URLs", repeats, link)):
        if group:
            lines += [f"## {title}", ""]
            for value, refs in group.items():
                entries = [f'{cell(ref["run_id"])} / {cell(ref["trial_id"])} {ref["role"]}[{ref["entry"]}]'
                           + (f' #{ref["rank"]}' if ref.get("rank") else "") for ref in refs]
                lines.append(f'- {display(value)} · ' + ", ".join(entries))
            lines.append("")
    for run in output["runs"]:
        method = run["method"]
        lines += [f'## {cell(run["run_id"])} · {cell(run["target"]["name"])}', "",
                  " · ".join(cell(method[k]) for k in ("provider", "model", "surface", "search_mode", "country", "device")), ""]
        for row in run["trials"]:
            keys = ["kind", "stratum", "language", "context_group", "context_class", "observed_at", "eligibility"]
            lines += [f'### {cell(row["trial_id"])}', "", " · ".join(cell(row[k]) for k in keys if row.get(k)),
                      "", cell(row["prompt"]), ""]
            if row.get("reason"):
                lines += [cell(row["reason"]), ""]
            if "ranked_prefix" in row:
                lines += [f'First {row["ranked_prefix"]} recommendations ranked, others unordered', ""]
            elif "recommendations_ordered" in row:
                lines += [{True: "Ordered", False: "Unordered", None: "Order unknown"}[row["recommendations_ordered"]], ""]
            if "results_exhausted" in row:
                lines += ["End of results observed" if row["results_exhausted"] else "Captured depth only", ""]
            for role, summary in row.get("summary", {}).items():
                hosts = ", ".join(f"{cell(host)} × {count}" for host, count in summary["hosts"].items())
                lines += [f'#### {role.title()} · {summary["count"]} entries · {summary["unique_urls"]} distinct URLs', ""]
                if hosts:
                    lines += [hosts, ""]
                if not row[role]:
                    continue
                columns = {"results": ["rank", "title"], "recommendations": ["rank", "name", "quote"],
                           "citations": ["claim", "quote", "support", "source_excerpt", "checked_at"]}[role]
                lines += ["| Entry | Target | URL | " + " | ".join(k.replace("_", " ").title() for k in columns) + " |",
                          "|" + " --- |" * (len(columns) + 3)]
                for i, item in enumerate(row[role], 1):
                    identity = "yes" if item["target"] else "no"
                    if item.get("identity", "").startswith("unresolved_"):
                        identity = "unresolved"
                    cells = [str(i), identity, link(item.get("url"))]
                    if role == "citations" and valid_url(item.get("checked_url")):
                        cells[2] += " · checked " + link(item["checked_url"])
                    cells += [cell(str(item.get(k) or "—")) for k in columns]
                    lines.append("| " + " | ".join(cells) + " |")
                lines.append("")
    return "\n".join(lines)


def rate_text(value):
    if value["denominator"] == 0:
        return "— (0 valid)"
    return str(value["hits"]) + "/" + str(value["denominator"]) + " (" + format(100 * value["rate"], ".1f") + "%)"


def citation_table(groups, keys):
    lines = ["| Group | Target-citing answers | Answers with supported citation | Citation precision | Review coverage | Supported / unsupported / unreviewed |",
             "| --- | --- | --- | --- | --- | --- |"]
    for group in groups:
        cells = [" / ".join(group[key] for key in keys)]
        cells += [rate_text(group["metrics"][key]) for key in
                  ("target_cited", "supported_citation", "citation_precision", "citation_review_coverage")]
        cells.append(" / ".join(str(group["target_citation_counts"][key])
                                for key in ("supported", "unsupported", "unreviewed")))
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def markdown(reports):
    lines = ["# Discovery observations", "",
             "Each run keeps its provider, surface and fixed prompt mix. Rates use valid observations; blocked and unobserved trials remain visible.",
             "Captured counts include incomplete answers; usable counts require complete captures and assessments.",
             "Recommended-answer incidence includes unordered toolkits. Top-3/top-5 uses recorded recommendation order. Context classes come from session settings; collection labels stay separate.",
             "Citation precision counts supported target citation/claim judgments among reviewed judgments. Review coverage counts reviewed judgments among all target citations.", ""]
    for item in reports:
        method = item["method"]
        lines += ["## " + item["run_id"] + " · " + escape(" ".join(item["target"]["name"].split()), quote=False), "", " · ".join(method[k] for k in ("provider", "model", "surface", "search_mode", "country", "device")), ""]
        if any("ranked_prefix" in row for row in item["trials"]):
            lines += ["An explicit rank establishes every cutoff it meets. A miss requires ranking through the cutoff or a fully ordered answer.", ""]
        unresolved = [row["trial_id"] for row in item["trials"] if row.get("unresolved_entries")]
        if unresolved:
            lines += ["Unresolved recommendations (name only or URL absent from answer links) in " + ", ".join(unresolved)
                      + ". These remain in the assessed sample and contribute no confirmed hit.", ""]
        unresolved = [row["trial_id"] + " " + str(row["unresolved_citations"])
                      for row in item["trials"] if row.get("unresolved_citations")]
        if unresolved:
            lines += ["Unresolved citations (trial and entry numbers) in " + ", ".join(unresolved)
                      + ". Missing answer links exclude these entries from official hits, precision and coverage.", ""]
        branded = [r for r in item["trials"] if "official_destination" in r]
        if branded:
            lines += ["Branded answers with an official destination " + rate_text(metric(branded, "official_destination")) + ".", ""]
        searches = [row for row in item["trials"] if row["kind"] == "search"]
        if searches:
            lines += ["| Search query | Group | Inspected | First target rank |",
                      "| --- | --- | ---: | --- |"]
            for row in searches:
                query = row["query"].replace("|", r"\|").replace("\n", " ")
                rank = row["eligibility"]
                if rank == "eligible":
                    rank = row["rank"] or "Absent from captured results"
                lines.append(f'| {query} | {row["stratum"]} | {row.get("inspected_count", "—")} | {rank} |')
            lines.append("")
        spontaneous = item["spontaneous_recommendation"]
        if item["observed_recommendation_by_context"]:
            lines += ["### Non-brand answers by collection, context, language and stratum", "",
                      "| Collection / context | Language | Stratum | Planned | Captured | Usable | Recommended answers | Top 3 | Top 5 |",
                      "| --- | --- | --- | ---: | ---: | ---: | --- | --- | --- |"]
            for group in item["observed_recommendation_by_context"]:
                cells = [group["context_group"] + " / " + group["context_class"], group["language"], group["stratum"]]
                cells += [str(group["planned"]), str(group["status_counts"]["observed"]),
                          str(group["metrics"]["target_recommended"]["denominator"])]
                cells += [rate_text(group["metrics"][key]) for key in ("target_recommended", "top3", "top5")]
                lines.append("| " + " | ".join(cells) + " |")
            lines += ["", "Citation outcomes for usable complete answers:", ""]
            lines += citation_table(item["observed_recommendation_by_context"], ("context_group", "context_class", "language", "stratum"))
            lines.append("")
        lines += ["### Search, branded and strict cold-session observations", "",
                  "Strict cold-session recommendations: presence " + rate_text(spontaneous["metrics"]["target_recommended"]) + "; top 3 " + rate_text(spontaneous["metrics"]["top3"]) + "; top 5 " + rate_text(spontaneous["metrics"]["top5"]) + ".", "",
                  "| Kind / stratum / language | Planned | Observed | Blocked | Unobserved | Recommended answers | Valid top 3 | Valid top 5 |",
                  "| --- | ---: | ---: | ---: | ---: | --- | --- | --- |"]
        for group in item["groups"]:
            counts, metrics = group["status_counts"], group["metrics"]
            cells = ["/".join(group[k] for k in ("kind", "stratum", "language")), str(group["planned"]),
                     str(counts["observed"]), str(counts["blocked"]), str(counts["unobserved"])]
            cells += [rate_text(metrics[key]) for key in ("target_recommended", "top3", "top5")]
            lines.append("| " + " | ".join(cells) + " |")
        ai_groups = [group for group in item["groups"] if group["kind"] == "ai"]
        if ai_groups:
            lines += ["", "Citation outcomes for the branded and strict cold-session groups:", ""]
            lines += citation_table(ai_groups, ("kind", "stratum", "language"))
        lines += ["", "Eligibility: " + "; ".join(
            "/".join(g[k] for k in ("kind", "stratum", "language")) + " " + json.dumps(g["eligibility_counts"], ensure_ascii=False)
            for g in item["groups"]) + ".", ""]
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    init = sub.add_parser("prepare", help="freeze a target/suite and create unobserved trials")
    init.add_argument("--suite", required=True, help="suite JSON or a previous run containing the fixed suite")
    init.add_argument("--output", required=True)
    init.add_argument("--prompts", help="write only prompt text with neutral numbered headings")
    init.add_argument("--run-id", required=True)
    init.add_argument("--provider", required=True)
    init.add_argument("--model", default="not exposed")
    init.add_argument("--surface", required=True)
    init.add_argument("--search-mode", default="unknown")
    init.add_argument("--country", default="unknown")
    init.add_argument("--device", default="unknown")
    init.add_argument("--repeats", type=int, default=1)
    init.add_argument("--kind", choices=sorted(KINDS))
    init.add_argument("--stratum", action="append", choices=sorted(STRATA))
    init.add_argument("--language", action="append")
    ingest = sub.add_parser("import", help="import complete raw captures into unused trials")
    ingest.add_argument("--run", required=True)
    ingest.add_argument("--capture", required=True)
    for command, help_text in (("report", "compute recommendation, search and citation rates"),
                               ("sources", "trace recommendations, host counts and repeated links to their trials")):
        show = sub.add_parser(command, help=help_text)
        show.add_argument("runs", nargs="+")
        show.add_argument("--output")
        show.add_argument("--markdown")
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            require(not Path(args.output).exists(), "output already exists; choose a new run path")
            require(not args.prompts or not Path(args.prompts).exists(), "prompts path already exists")
            source = read_json(args.suite)
            suite = source["suite"] if isinstance(source, dict) and "suite" in source else source
            run = prepare(suite, run_id=args.run_id, provider=args.provider, model=args.model,
                          surface=args.surface, search_mode=args.search_mode, country=args.country, device=args.device,
                          repeats=args.repeats, kind=args.kind, strata=args.stratum, languages=args.language)
            if args.prompts:
                lines = ["# Observation prompts", "", "Start each session outside the target project. Copy only the prompt body.", ""]
                for index, case in enumerate(run["suite"]["cases"], 1):
                    lines += ["## Prompt " + str(index) + " (" + case["language"] + ")", "", case["prompt"], ""]
                path = Path(args.prompts)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("\n".join(lines), encoding="utf-8")
            write_json(args.output, run)
            print("Prepared " + str(len(run["trials"])) + " unobserved trials: " + args.output)
        elif args.command == "import":
            captures = read_json(args.capture)
            result = import_captures(read_json(args.run), captures, Path(args.capture).parent)
            write_json(args.run, result)
            print("Imported " + str(len(captures) if isinstance(captures, list) else 1) + " capture(s): " + args.run)
        else:
            runs = (read_json(path) for path in args.runs)
            if args.command == "sources":
                output = sources(runs)
                rendered = sources_markdown(output) if args.markdown else None
            else:
                reports = [report(run) for run in runs]
                output = {"schema_version": SCHEMA_VERSION, "runs": reports}
                rendered = markdown(reports) if args.output or args.markdown else None
            if args.output:
                write_json(args.output, output)
            if args.markdown:
                path = Path(args.markdown)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(rendered, encoding="utf-8")
            if not args.output and not args.markdown:
                print(json.dumps(output, ensure_ascii=False, indent=2))
            elif args.command == "report":
                print(rendered)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print("error: " + str(exc), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
