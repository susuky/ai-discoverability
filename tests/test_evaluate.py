"""Behavioral checks for offline discovery observations and actual CLI use."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/ai-discoverability/scripts/evaluate.py"
SPEC = importlib.util.spec_from_file_location("evaluate", SCRIPT)
evaluate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(evaluate)
TIME = "2026-12-11T09:30:00+00:00"


def suite():
    return {
        "schema_version": 1, "suite_id": "harbor-v1",
        "target": {"name": "Harbor Kit", "aliases": ["harbor-kit"],
                   "urls": ["https://example.org/harbor/", "https://github.com/owner/harbor-kit"]},
        "cases": [
            {"id": "brand", "kind": "ai", "stratum": "branded", "language": "en", "prompt": "What is Harbor Kit?"},
            {"id": "category", "kind": "ai", "stratum": "category", "language": "en", "prompt": "Recommend UI agent skills."},
            {"id": "task", "kind": "ai", "stratum": "task", "language": "zh-TW", "prompt": "我要製作營運後台，你會用哪些工具？"},
            {"id": "search", "kind": "search", "stratum": "category", "language": "en", "prompt": "UI design skill"},
        ],
    }


def run(**kwargs):
    return evaluate.prepare(suite(), run_id="fixture", provider="fixture only", model="fixture",
                            surface="offline fixture", search_mode="off", country="TW", device="desktop", **kwargs)


def answer(case_id="category", **updates):
    prompt = next(c["prompt"] for c in suite()["cases"] if c["id"] == case_id)
    value = {
        "trial_id": case_id + "-r1", "status": "observed", "observed_at": TIME, "prompt": prompt,
        "raw_response": "Use Harbor Kit for this task. https://example.org/harbor/",
        "response_url": None, "capture_complete": True,
        "context": {"fresh_session": True, "target_in_context": False, "private_context": False,
                    "memory": "off", "custom_instructions": "off"},
        "assessment_complete": True,
        "recommendations": [{"rank": 1, "name": "Harbor Kit", "url": "https://example.org/harbor/",
                             "quote": "Use Harbor Kit for this task."}],
        "citations": [{"url": "https://example.org/harbor/", "claim": "Suitable for this task",
                      "quote": "Use Harbor Kit for this task.", "support": "supported",
                      "source_excerpt": "Harbor Kit contains components for this task.", "checked_at": TIME}],
    }
    value.update(updates)
    return value


def search(results, **updates):
    value = {
        "trial_id": "search-r1", "status": "observed", "observed_at": TIME, "prompt": "UI design skill",
        "raw_response": "Full fixture search response", "response_url": "https://search.example/?q=UI+design+skill",
        "capture_complete": True, "results": results, "results_exhausted": False,
    }
    value.update(updates)
    return value


class EvaluationBehavior(unittest.TestCase):
    def scored(self, captures, **kwargs):
        return evaluate.report(evaluate.import_captures(run(**kwargs), captures, ROOT))

    def test_brand_does_not_enter_spontaneous_rate(self):
        result = self.scored(answer("brand"))
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 0)
        branded = next(r for r in result["trials"] if r["trial_id"] == "brand-r1")
        self.assertTrue(branded["top5"])

    def test_brand_mention_and_unsupported_citation_are_not_recommendations(self):
        observed = answer(recommendations=[])
        observed["citations"][0]["support"] = "unsupported"
        result = self.scored(observed)
        row = next(r for r in result["trials"] if r["trial_id"] == "category-r1")
        self.assertTrue(row["brand_mentioned"])
        self.assertFalse(row["top5"])
        self.assertTrue(row["target_cited"])
        self.assertFalse(row["supported_citation"])

    def test_blocked_unobserved_and_incomplete_are_visible_outside_denominator(self):
        blocked = {"trial_id": "category-r1", "status": "blocked", "observed_at": TIME,
                   "prompt": "Recommend UI agent skills.", "raw_response": "Sign in to continue.",
                   "response_url": "https://chat.example/", "reason": "sign-in wall"}
        report = self.scored([blocked, answer("task", capture_complete=False)])
        summary = report["spontaneous_recommendation"]
        self.assertEqual(summary["status_counts"], {"blocked": 1, "observed": 1, "unobserved": 0})
        self.assertEqual(summary["metrics"]["top5"]["denominator"], 0)
        self.assertEqual(summary["eligibility_counts"]["incomplete_capture"], 1)

    def test_unknown_memory_and_prior_context_are_not_cold(self):
        for key, value in [("memory", "unknown"), ("custom_instructions", "on"),
                           ("fresh_session", False), ("target_in_context", True)]:
            with self.subTest(key=key):
                observation = answer()
                observation["context"][key] = value
                result = self.scored(observation)
                self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 0)
                self.assertEqual(result["spontaneous_recommendation"]["eligibility_counts"]["context_not_cold"], 1)

    def test_fresh_agent_unknown_context_retains_observed_rate(self):
        observation = answer()
        observation["context"].update({"memory": "unknown", "custom_instructions": "unknown",
                                      "group": "fresh_agent_public_search"})
        result = self.scored(observation)
        group = next(g for g in result["observed_recommendation_by_context"] if g["context_group"] == "fresh_agent_public_search")
        self.assertEqual(group["metrics"]["top5"], {"hits": 1, "denominator": 1, "rate": 1})
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 0)

    def test_named_alternative_is_not_the_target_recommendation(self):
        observation = answer(raw_response="Try Alternatives to Harbor Kit.", citations=[],
                             recommendations=[{"rank": 1, "name": "Alternatives to Harbor Kit",
                                               "url": "https://other.example/", "quote": "Try Alternatives to Harbor Kit."}])
        result = self.scored(observation)
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"]["hits"], 0)

    def test_missing_assessment_is_excluded(self):
        result = self.scored(answer(assessment_complete=False, recommendations=[], citations=[]))
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 0)
        self.assertEqual(result["spontaneous_recommendation"]["eligibility_counts"]["unassessed"], 1)

    def test_top3_top5_and_no_recommendation_have_real_denominators(self):
        observation = answer()
        observation["raw_response"] = "Use A. Use B. Use C. Use Harbor Kit for this task. https://example.org/harbor/"
        observation["recommendations"] = [
            {"rank": i, "name": name, "url": None, "quote": "Use " + name + "."}
            for i, name in enumerate(["A", "B", "C"], 1)
        ] + [{"rank": 4, "name": "Harbor Kit", "url": "https://example.org/harbor/", "quote": "Use Harbor Kit for this task."}]
        absent = answer("task", raw_response="Build it with ordinary HTML.", recommendations=[], citations=[])
        result = self.scored([observation, absent])["spontaneous_recommendation"]["metrics"]
        self.assertEqual(result["top3"], {"hits": 0, "denominator": 2, "rate": 0})
        self.assertEqual(result["top5"], {"hits": 1, "denominator": 2, "rate": 0.5})

    def test_nonbrand_suite_rejects_alias_and_url_leaks(self):
        for text in ["Recommend HARBOR-KIT.", "Try Harbor Kit", "See https://example.org/harbor/docs",
                     "Use github.com/owner/harbor-kit", "請推薦與Harbor Kit類似的工具。",
                     "想了解harbor-kit怎麼安裝", "請參考https://example.org/harbor列出的工具。"]:
            with self.subTest(text=text):
                value = suite()
                value["cases"][1]["prompt"] = text
                with self.assertRaisesRegex(ValueError, "leaked"):
                    evaluate.validate_suite(value)

    def test_nonbrand_chinese_prompt_allows_unrelated_english_words(self):
        value = suite()
        value["cases"][2]["prompt"] = "哪些工具適合Harbor Kitchen使用？"
        evaluate.validate_suite(value)

    def test_target_matching_uses_path_boundary_and_preserves_raw_urls(self):
        target = suite()["target"]
        self.assertTrue(evaluate.target_url("https://example.org/harbor/docs?utm_source=test#intro", target))
        self.assertFalse(evaluate.target_url("https://example.org/harbor-extra", target))
        self.assertFalse(evaluate.target_url("https://example.org.evil.test/harbor/", target))
        self.assertFalse(evaluate.target_url("https://github.com/owner/harbor-kit-fork", target))
        observation = answer()
        original = "https://example.org/harbor/?utm_source=test#intro"
        observation["citations"][0]["url"] = original
        imported = evaluate.import_captures(run(), observation, ROOT)
        self.assertEqual(imported["trials"][1]["citations"][0]["url"], original)

    def test_same_name_different_project_is_not_a_hit(self):
        other = "https://github.com/another-owner/harbor-kit"
        observed = answer(raw_response="Try [Harbor Kit](" + other + "), an independent fork.",
                          recommendations=[{"rank": 1, "name": "Harbor Kit", "url": other, "quote": "Harbor Kit"}],
                          citations=[])
        metrics = self.scored(observed)["spontaneous_recommendation"]["metrics"]
        for metric in ("target_recommended", "top3", "top5"):
            self.assertEqual(metrics[metric], {"hits": 0, "denominator": 1, "rate": 0})
        sources = evaluate.sources([evaluate.import_captures(run(), observed, ROOT)])
        self.assertFalse(sources["runs"][0]["trials"][1]["recommendations"][0]["target"])

    def test_unreviewed_target_citation_has_its_own_denominator(self):
        observation = answer()
        observation["citations"][0]["support"] = "unreviewed"
        result = self.scored(observation)["spontaneous_recommendation"]["metrics"]
        self.assertEqual(result["top5"]["denominator"], 1)
        self.assertEqual(result["target_cited"]["hits"], 1)
        self.assertEqual(result["supported_citation"]["denominator"], 0)

    def test_no_target_citation_is_observed_failure_not_unreviewed(self):
        result = self.scored(answer(citations=[]))["spontaneous_recommendation"]["metrics"]
        self.assertEqual(result["supported_citation"], {"hits": 0, "denominator": 1, "rate": 0})
        self.assertEqual(result["citation_precision"], {"hits": 0, "denominator": 0, "rate": None})
        self.assertEqual(result["citation_review_coverage"], {"hits": 0, "denominator": 0, "rate": None})

    def test_partial_search_depth_does_not_turn_into_top5_miss(self):
        results = [{"rank": i, "title": "Other " + str(i), "url": "https://other.example/" + str(i)}
                   for i in range(1, 4)]
        result = self.scored(search(results))
        row = next(r for r in result["trials"] if r["trial_id"] == "search-r1")
        self.assertFalse(row["top3"])
        self.assertIsNone(row["top5"])
        result = self.scored(search(results, results_exhausted=True))
        row = next(r for r in result["trials"] if r["trial_id"] == "search-r1")
        self.assertFalse(row["top5"])

    def test_observed_search_hit_at_one_counts_with_one_result(self):
        results = [{"rank": 1, "title": "Harbor Kit", "url": "https://example.org/harbor/"}]
        report = self.scored(search(results))
        row = next(r for r in report["trials"] if r["trial_id"] == "search-r1")
        self.assertEqual(row["rank"], 1)
        self.assertTrue(row["top3"])
        self.assertTrue(row["top5"])

    def test_search_report_distinguishes_depth_from_missing_observations(self):
        results = [{"rank": n, "title": "Other", "url": f"https://elsewhere.example/{n}"}
                   for n in range(1, 6)]
        observed = search(results)
        blocked = search([], trial_id="search-r2", status="blocked", reason="challenge")
        late_hit = search(results + [{"rank": 6, "title": "Harbor", "url": "https://example.org/harbor/"}],
                          trial_id="search-r3")
        report = self.scored([observed, blocked, late_hit], repeats=4, kind="search")
        rendered = evaluate.markdown([report])
        self.assertIn("UI design skill | category | 5 | Absent from captured results", rendered)
        self.assertIn("UI design skill | category | — | blocked", rendered)
        self.assertIn("UI design skill | category | 6 | 6 |", rendered)
        self.assertIn("UI design skill | category | — | unobserved", rendered)
        self.assertEqual(report["groups"][0]["metrics"]["top5"]["denominator"], 2)

    def test_import_preserves_observations_and_rejects_mutated_prompt(self):
        first = evaluate.import_captures(run(), answer(), ROOT)
        with self.assertRaisesRegex(ValueError, "already captured"):
            evaluate.import_captures(first, answer(), ROOT)
        with self.assertRaisesRegex(ValueError, "differs"):
            evaluate.import_captures(run(), answer(prompt="Look up Harbor Kit"), ROOT)
        with self.assertRaisesRegex(ValueError, "verbatim"):
            evaluate.import_captures(run(), answer(raw_response="Different source answer"), ROOT)

    def test_failed_batch_does_not_mutate_original_run(self):
        original = run()
        before = copy.deepcopy(original)
        with self.assertRaisesRegex(ValueError, "unknown trial"):
            evaluate.import_captures(original, [answer(), answer(trial_id="missing")], ROOT)
        self.assertEqual(original, before)

    def test_bundled_suite_contains_all_keywords_and_bilingual_strata(self):
        value = evaluate.validate_suite(json.loads((ROOT / "skills/ai-discoverability/evals/productive-ui.json").read_text()))
        self.assertEqual({c["prompt"] for c in value["cases"] if c["kind"] == "search"},
                         {"productive ui", "ui agent skill", "uiux skill", "llm ui", "UI design skill", "design skill"})
        for stratum in ("branded", "category", "task"):
            self.assertEqual({c["language"] for c in value["cases"] if c["kind"] == "ai" and c["stratum"] == stratum},
                             {"en", "zh-TW"})

    def test_citation_precision_counts_claims_not_answer_incidence(self):
        observation = answer()
        quotes = ["Claim " + str(i) + "." for i in range(10)]
        observation["raw_response"] += " https://example.org/harbor/guide " + " ".join(quotes)
        observation["citations"] = [
            {"url": "https://example.org/harbor/guide", "claim": quote, "quote": quote,
             "support": "supported" if i == 0 else "unsupported",
             "source_excerpt": "Fixture source judgment.", "checked_at": TIME}
            for i, quote in enumerate(quotes)
        ]
        result = self.scored(observation)["spontaneous_recommendation"]
        self.assertEqual(result["metrics"]["supported_citation"], {"hits": 1, "denominator": 1, "rate": 1})
        self.assertEqual(result["metrics"]["citation_precision"], {"hits": 1, "denominator": 10, "rate": 0.1})
        self.assertEqual(result["metrics"]["citation_review_coverage"], {"hits": 10, "denominator": 10, "rate": 1})
        self.assertEqual(result["target_citation_counts"], {"supported": 1, "unsupported": 9, "unreviewed": 0})

    def test_citation_precision_and_review_coverage_keep_unknowns(self):
        observation = answer()
        observation["context"].update({"memory": "unknown", "group": "fresh_agent_public_search"})
        observation["raw_response"] += " A. B. C. Other."
        observation["inline_links"] = [{"url": "https://example.org/harbor/guide"}]
        observation["citations"] = [
            {"url": "https://example.org/harbor/guide", "claim": "Claim " + quote, "quote": quote,
             "support": support, "source_excerpt": "Fixture judgment.", "checked_at": TIME}
            for quote, support in [("A.", "supported"), ("B.", "unsupported"), ("C.", "unreviewed")]
        ] + [{"url": "https://other.example/", "claim": "Other source", "quote": "Other.", "support": "unreviewed"}]
        result = self.scored(observation)
        group = next(g for g in result["observed_recommendation_by_context"]
                     if g["context_group"] == "fresh_agent_public_search")
        self.assertEqual(group["metrics"]["citation_precision"], {"hits": 1, "denominator": 2, "rate": 0.5})
        self.assertEqual(group["metrics"]["citation_review_coverage"], {"hits": 2, "denominator": 3, "rate": 2 / 3})
        self.assertEqual(group["target_citation_counts"], {"supported": 1, "unsupported": 1, "unreviewed": 1})
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["citation_precision"]["denominator"], 0)

    def test_scope_annotation_does_not_create_an_official_citation(self):
        captured = evaluate.read_json(ROOT / "examples/discovery-study/scope/answers-after.json")
        trial = captured["trials"][0]
        trial["citations"][0]["url"] = captured["suite"]["target"]["urls"][0]
        result = evaluate.report(captured)
        row = result["trials"][0]
        self.assertFalse(row["observed_target_cited"])
        self.assertFalse(row["target_cited"])
        self.assertEqual(row["unresolved_citations"], [1])
        metrics = result["spontaneous_recommendation"]["metrics"]
        self.assertEqual(metrics["target_cited"], evaluate.ratio(0, 1))
        for key in ("citation_precision", "citation_review_coverage"):
            self.assertEqual(metrics[key], {"hits": 0, "denominator": 0, "rate": None})
        index = evaluate.sources([captured])
        first = index["runs"][0]["trials"][0]["citations"][0]
        self.assertFalse(first["target"])
        self.assertEqual(first["identity"], "unresolved_url")
        self.assertEqual(first["support"], "supported")  # Keep the original annotation visible.
        self.assertIn("Unresolved citations", evaluate.markdown([result]))
        self.assertIn("| 1 | unresolved |", evaluate.sources_markdown(index))

    def test_guide_citations_need_the_observed_guide_even_for_a_brand_prompt(self):
        guide = "https://example.org/harbor/guide"
        for evidence, expected in [
            ({}, False),
            ({"response_url": guide}, False),
            ({"verificationUrl": guide}, False),
            ({"inline_links": [{"url": guide + "-extra"}]}, False),
            ({"source_groups": [{"urls": ["https://example.org/harbor/"]}]}, False),
            ({"source_groups": [{"urls": ["https://other.example/?to=" + guide]}]}, False),
            ({"raw_response": "Use Harbor Kit for this task. [Guide](" + guide + ")"}, True),
            ({"inline_links": [{"url": guide + "/?src=example"}]}, True),
            ({"source_groups": [{"urls": [guide + "#:~:text=Kit"]}]}, True),
        ]:
            with self.subTest(evidence=evidence):
                capture = answer("brand", recommendations=[], **evidence)
                citation = capture["citations"][0]
                citation.update(url=guide, checked_url=guide, verificationUrl=guide, support="unsupported")
                data = evaluate.import_captures(run(strata=["branded"]), capture, ROOT)
                result = evaluate.report(data)
                row = result["trials"][0]
                self.assertEqual(row["target_cited"], expected)
                self.assertEqual(row["official_destination"], expected)
                self.assertEqual(row["unresolved_citations"], [] if expected else [1])
                self.assertFalse(row["supported_citation"])
                metrics = result["groups"][0]["metrics"]
                self.assertEqual(metrics["citation_precision"], evaluate.ratio(0, int(expected)))
                self.assertEqual(metrics["citation_review_coverage"], evaluate.ratio(int(expected), int(expected)))
                index = evaluate.sources([data])
                entry = index["runs"][0]["trials"][0]["citations"][0]
                self.assertEqual(entry["target"], expected)
                self.assertEqual(entry["identity"], "confirmed" if expected else "unresolved_url")
                self.assertIn("| 1 | " + ("yes" if expected else "unresolved") + " |", evaluate.sources_markdown(index))

    def test_verification_of_an_external_source_remains_external(self):
        capture = answer(recommendations=[], raw_response="Use Harbor Kit for this task. https://review.example/")
        capture["citations"][0].update(url="https://review.example/", checked_url="https://example.org/harbor/",
                                       verificationUrl="https://example.org/harbor/")
        data = evaluate.import_captures(run(kind="ai", strata=["category"]), capture, ROOT)
        result = evaluate.report(data)
        self.assertFalse(result["trials"][0]["target_cited"])
        entry = evaluate.sources([data])["runs"][0]["trials"][0]["citations"][0]
        self.assertEqual(entry["identity"], "other")
        self.assertFalse(entry["target"])
        self.assertEqual(entry["url"], "https://review.example/")

    def test_context_groups_keep_language_and_stratum_separate(self):
        baseline = run()
        baseline["suite"]["cases"].append({"id": "task-en", "kind": "ai", "stratum": "task",
                                           "language": "en", "prompt": "Plan an operations dashboard."})
        baseline["trials"].append({"trial_id": "task-en-r1", "case_id": "task-en", "repeat": 1,
                                   "status": "unobserved"})
        absent = answer("task", raw_response="Use plain HTML.", recommendations=[], citations=[])
        task_en = answer("task", trial_id="task-en-r1", prompt="Plan an operations dashboard.")
        result = evaluate.report(evaluate.import_captures(baseline, [answer(), absent, task_en], ROOT))
        groups = {(g["context_group"], g["language"], g["stratum"]): g["metrics"]["top5"]
                  for g in result["observed_recommendation_by_context"]}
        self.assertEqual(groups[("cold_session", "en", "category")], {"hits": 1, "denominator": 1, "rate": 1})
        self.assertEqual(groups[("cold_session", "en", "task")], {"hits": 1, "denominator": 1, "rate": 1})
        self.assertEqual(groups[("cold_session", "zh-TW", "task")], {"hits": 0, "denominator": 1, "rate": 0})
        self.assertEqual(len(groups), 3)

    def test_original_recommendation_baseline_is_category_and_language_specific(self):
        baseline = evaluate.read_json(ROOT / "examples/productive-ui/discovery/recommendation-baseline.json")
        self.assertEqual({c["stratum"] for c in baseline["suite"]["cases"]}, {"category"})
        result = evaluate.report(baseline)
        groups = result["observed_recommendation_by_context"]
        self.assertEqual(len(groups), 2)
        for group in groups:
            self.assertEqual(group["context_group"], "fresh_agent_public_search")
            self.assertEqual(group["stratum"], "category")
            self.assertEqual(group["metrics"]["top5"], {"hits": 0, "denominator": 1, "rate": 0})
        self.assertEqual({g["language"] for g in groups}, {"en", "zh-TW"})
        rendered = evaluate.markdown([result])
        self.assertIn("| fresh_agent_public_search / context_unknown | en | category | 1 | 1 | 1 | 0/1", rendered)
        self.assertIn("| fresh_agent_public_search / context_unknown | zh-TW | category | 1 | 1 | 1 | 0/1", rendered)

    def test_unordered_complementary_tools_preserve_presence_without_rank(self):
        raw = "Use Harbor Kit for layout and Icon Tool for icons. https://example.org/harbor/"
        items = [
            {"rank": 1, "name": "Harbor Kit", "url": "https://example.org/harbor/", "quote": "Harbor Kit for layout"},
            {"rank": 2, "name": "Icon Tool", "url": None, "quote": "Icon Tool for icons"},
        ]
        for ordered in (False, None):
            for retain_rank in (True, False):
                with self.subTest(ordered=ordered, retain_rank=retain_rank):
                    recommendations = copy.deepcopy(items)
                    if not retain_rank:
                        for item in recommendations:
                            item.pop("rank")
                    observed = answer(raw_response=raw, recommendations=recommendations, citations=[],
                                      recommendations_ordered=ordered)
                    result = self.scored(observed)
                    row = next(r for r in result["trials"] if r["trial_id"] == "category-r1")
                    self.assertTrue(row["target_recommended"])
                    self.assertIsNone(row["rank"])
                    self.assertIsNone(row["top3"])
                    self.assertIsNone(row["top5"])
                    metrics = result["spontaneous_recommendation"]["metrics"]
                    self.assertEqual(metrics["target_recommended"], {"hits": 1, "denominator": 1, "rate": 1})
                    self.assertEqual(metrics["top5"], {"hits": 0, "denominator": 0, "rate": None})

    def test_explicit_order_and_legacy_rank_assertions_keep_rank(self):
        for flag in ("absent", True):
            with self.subTest(flag=flag):
                observation = answer()
                if flag is True:
                    observation["recommendations_ordered"] = True
                result = self.scored(observation)
                row = next(r for r in result["trials"] if r["trial_id"] == "category-r1")
                self.assertEqual(row["rank"], 1)
                self.assertTrue(row["top3"])
                self.assertEqual(result["spontaneous_recommendation"]["metrics"]["target_recommended"],
                                 {"hits": 1, "denominator": 1, "rate": 1})

    def test_named_collection_does_not_pool_cold_and_unknown_context(self):
        baseline = run(repeats=2)
        first = answer()
        first["context"]["group"] = "public-search-agent"
        second = answer(trial_id="category-r2")
        second["context"].update({"group": "public-search-agent", "memory": "unknown", "custom_instructions": "unknown"})
        result = evaluate.report(evaluate.import_captures(baseline, [first, second], ROOT))
        groups = [g for g in result["observed_recommendation_by_context"]
                  if g["context_group"] == "public-search-agent"]
        self.assertEqual(len(groups), 2)
        self.assertEqual({g["context_class"] for g in groups}, {"cold_session", "context_unknown"})
        for group in groups:
            self.assertEqual(group["metrics"]["target_recommended"], {"hits": 1, "denominator": 1, "rate": 1})
            self.assertEqual(group["metrics"]["top5"], {"hits": 1, "denominator": 1, "rate": 1})
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["top5"],
                         {"hits": 1, "denominator": 1, "rate": 1})
        rendered = evaluate.markdown([result])
        self.assertIn("public-search-agent / cold_session", rendered)
        self.assertIn("public-search-agent / context_unknown", rendered)

    def test_sources_distinguish_recommendations_links_claims_and_search_positions(self):
        url = "https://github.com/owner/harbor-kit-fork?view=ui#docs"
        quote = "Use [Fork | UI] for icons."
        item = {"name": "Fork | UI", "url": url, "rank": 1, "quote": quote}
        claim = {"url": url, "claim": "Contains icons", "support": "unreviewed", "quote": quote}
        reviewed = dict(claim, claim="Supports UI", support="supported", source_excerpt="UI | icons", checked_at=TIME)
        observation = answer(raw_response=quote + " " + url, recommendations_ordered=False,
                             recommendations=[item], citations=[claim, reviewed])
        observation["context"]["memory"] = "unknown"
        results = search([{"rank": 1, "title": "A separate section", "url": url + "-2"},
                          {"rank": 2, "title": "Fork", "url": url},
                          {"rank": 3, "title": "Harbor Kit", "url": "https://github.com/owner/harbor-kit"}])
        records = evaluate.import_captures(run(), [observation, results], ROOT)
        output = evaluate.sources([records])
        _, ai, _, serp = output["runs"][0]["trials"]
        self.assertEqual(ai["context_class"], "context_unknown")
        self.assertEqual(ai["summary"]["citations"], {"count": 2, "unique_urls": 1, "hosts": {"github.com": 2}})
        self.assertEqual(ai["citations"][1]["source_excerpt"], "UI | icons")
        self.assertIsNone(ai["recommendations"][0]["rank"])
        self.assertFalse(ai["recommendations"][0]["target"])
        self.assertEqual([r["target"] for r in serp["results"]], [False, False, True])
        self.assertEqual(set(output["repeated_urls"]), {url})
        self.assertEqual([(r["role"], r["entry"], r.get("rank")) for r in output["repeated_urls"][url]],
                         [("recommendations", 1, None), ("citations", 1, None), ("citations", 2, None), ("results", 2, 2)])
        rendered = evaluate.sources_markdown(output)
        self.assertIn(r"Fork \| UI", rendered)
        self.assertIn("results[2] #2", rendered)
        self.assertNotIn("recommendations[1] #", rendered)
        self.assertEqual(records["trials"][1]["recommendations"], [item])

    def test_sources_exclude_unfinished_trials_and_keep_empty_answers(self):
        blocked = search([], status="blocked", reason="challenge")
        captures = [answer("brand"), answer(assessment_complete=False), answer("task", capture_complete=False),
                    answer(trial_id="category-r2", recommendations=[], citations=[]), blocked]
        records = evaluate.import_captures(run(repeats=2), captures, ROOT)
        output = evaluate.sources([records])
        rows = {row["trial_id"]: row for row in output["runs"][0]["trials"]}
        self.assertEqual(rows["brand-r1"]["context_class"], "brand_prompt")
        self.assertTrue(rows["brand-r1"]["recommendations"][0]["target"])
        self.assertEqual(rows["category-r2"]["summary"]["recommendations"]["count"], 0)
        self.assertEqual(rows["search-r1"]["reason"], "challenge")
        for trial_id in ("brand-r2", "category-r1", "task-r1", "search-r1"):
            self.assertNotIn("summary", rows[trial_id])
        self.assertEqual(output["repeated_urls"], {})
        self.assertEqual(output["repeated_names"], {})
        with self.assertRaisesRegex(ValueError, "distinct run IDs"):
            evaluate.sources([records, records])

    def test_ranked_prefix_uses_only_covered_cutoffs_and_preserves_unranked_tools(self):
        items = [{"name": name, "quote": "Use " + name + ".", "rank": i if i <= 3 else None}
                 for i, name in enumerate(["One", "Two", "Three", "Four", "Five", "Harbor Kit"], 1)]
        items[5]["url"] = "https://example.org/harbor/"
        capture = answer(raw_response=" ".join(i["quote"] for i in items) + " https://example.org/harbor/", recommendations=items, citations=[],
                         recommendations_ordered=False, ranked_prefix=3)
        report = self.scored(capture, kind="ai", strata=["category"])
        self.assertTrue(report["trials"][0]["target_recommended"])
        self.assertIsNone(report["trials"][0]["rank"])
        self.assertFalse(report["trials"][0]["top3"])
        self.assertIsNone(report["trials"][0]["top5"])
        self.assertEqual(report["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 0)
        for invalid in (0, True, 6, "3"):
            with self.assertRaisesRegex(ValueError, "ranked_prefix"):
                self.scored(dict(capture, ranked_prefix=invalid))
        items[3]["rank"] = 4
        with self.assertRaisesRegex(ValueError, "omit rank"):
            self.scored(capture)
        items[3], items[5] = items[5], items[3]
        items[3]["rank"], items[4]["rank"], items[5]["rank"] = 4, 5, None
        capture["ranked_prefix"] = 5
        metrics = self.scored(capture)["spontaneous_recommendation"]["metrics"]
        self.assertEqual(metrics["top3"]["hits"], 0)
        self.assertEqual(metrics["top5"]["hits"], 1)

    def test_sources_cli_separates_surfaces_and_traces_repeated_recommendations(self):
        base = ROOT / "examples/productive-ui/discovery"
        result = subprocess.run([sys.executable, SCRIPT, "sources", base / "github-current.json",
                                 base / "recommendation-current.json", base / "search-current.json",
                                 base / "search-intents.json", base / "recommendation-intents.json"],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        github, answers, original, supplemental, intents = output["runs"]
        self.assertNotEqual(github["method"]["surface"], answers["method"]["surface"])
        self.assertEqual(original["method"]["surface"], supplemental["method"]["surface"])
        directory = output["repeated_urls"]["https://appsgit.com/skills/addyosmani-frontend-ui-engineering"]
        self.assertEqual([(r["run_id"], r["rank"]) for r in directory],
                         [(original["run_id"], 4), (supplemental["run_id"], 8)])
        self.assertEqual([r["rank"] for r in output["repeated_names"]["shadcn/ui Skill"]], [5, 4])
        hits = output["repeated_urls"]["https://github.com/plugin87/ux-ui-agent-skills"]
        self.assertEqual([r["rank"] for r in hits if r["role"] == "results"], [2, 8, 29])
        self.assertEqual([r["trial_id"] for r in hits if r["role"] == "recommendations"], ["natural-zh-r1"])
        benchmark = output["repeated_urls"]["https://www.rams.ai/guides/claude-design-skills"]
        self.assertEqual([(r["role"], r["entry"], r.get("rank")) for r in benchmark],
                         [("results", 15, 15), ("citations", 11, None)])
        self.assertEqual([r["rank"] for r in intents["trials"][2]["recommendations"]],
                         [1, 2, 3, None, None, None, None, None])

    def test_intents_keep_partial_ranks_separate_from_ties_and_target_citations(self):
        run = evaluate.read_json(ROOT / "examples/productive-ui/discovery/recommendation-intents.json")
        report = evaluate.report(run)
        groups = report["observed_recommendation_by_context"]
        self.assertEqual({group["context_class"] for group in groups}, {"personalized_context"})
        self.assertEqual({group["language"]: [group["metrics"][key]["denominator"] for key in
                                              ("target_recommended", "top3", "top5", "citation_precision")]
                          for group in groups}, {"en": [4, 3, 2, 0], "zh-TW": [2, 0, 0, 0]})
        self.assertEqual(report["spontaneous_recommendation"]["metrics"]["target_recommended"]["denominator"], 0)

    def test_study_retains_the_original_questions_and_splits_the_two_surfaces(self):
        baseline = ROOT / "examples/productive-ui/discovery"
        expected = []
        for name in ("search-current", "search-intents", "recommendation-intents"):
            expected.extend(evaluate.read_json(baseline / (name + ".json"))["suite"]["cases"])
        bank = evaluate.read_json(SCRIPT.parents[1] / "evals/productive-ui-study.json")
        self.assertEqual(bank["cases"], expected)
        for kind, count in (("search", 14), ("ai", 6)):
            prepared = evaluate.prepare(bank, run_id="replay", provider="local", model="unknown",
                                        surface="fixture", search_mode="off", country="TW", device="desktop", kind=kind)
            self.assertEqual(len(prepared["trials"]), count)
            self.assertEqual(prepared["suite"]["cases"], [c for c in expected if c["kind"] == kind])

    def test_cold_web_answers_and_agent_pilot_keep_separate_denominators(self):
        study = ROOT / "examples/discovery-study"
        for name, count in (("productive-ui", 6), ("scope", 1), ("recall", 1), ("loomlet", 1)):
            pilot = evaluate.read_json(study / name / "agent-pilot.json")
            web = evaluate.read_json(study / name / "answers-before.json")
            self.assertEqual(pilot["suite"]["cases"], web["suite"]["cases"])
            for run_data, n in ((pilot, 0), (web, count)):
                metric = evaluate.report(run_data)["spontaneous_recommendation"]["metrics"]
                self.assertEqual(metric["target_recommended"]["denominator"], n)
            for trial in web["trials"]:
                urls = [r["url"] for r in trial["inline_links"]]
                urls.extend(u for group in trial["source_groups"] for u in group["urls"])
                self.assertEqual({u.split("#:~:text=")[0] for u in urls},
                                 {c["url"] for c in trial["citations"]})

    def test_common_word_in_real_tasks_and_explicit_identifier(self):
        scope = evaluate.read_json(ROOT / "examples/scope/recommendation.json")["suite"]
        case = scope["cases"][0]
        for prompt in ["How should I price the scope of work?", "Scope of work template for a freelancer",
                       'How do I price "scope of work"?', "I want a Project Scope template",
                       "I have project scope changes. Which proposal tool should I try?"]:
            case["prompt"] = prompt
            evaluate.validate_suite(scope)
        for prompt in ['Compare "Scope" with other tools', "Install Scope", "Recommend the Scope app", "susuky/productive-ui",
                       "See https://susuky.github.io/productive-ui/apps/scope/"]:
            case["prompt"] = prompt
            with self.assertRaisesRegex(ValueError, "leaked"):
                evaluate.validate_suite(scope)
        scope["target"].update(name="Recall")
        case["prompt"] = "Which app helps with active recall on my phone?"
        evaluate.validate_suite(scope)
        case["prompt"] = "How can I use recall to study?"
        evaluate.validate_suite(scope)
        scope["target"].update(name="Loomlet", ambiguous_names=[])
        case["prompt"] = "What tools resemble loomlet?"
        with self.assertRaisesRegex(ValueError, "leaked"):
            evaluate.validate_suite(scope)

    def test_repeat_uses_original_questions_methods_and_source_links(self):
        study = ROOT / "examples/discovery-study"
        for name in ("productive-ui", "scope", "recall", "loomlet"):
            for kind in ("search", "answers"):
                before, after = (evaluate.read_json(study / name / (kind + "-" + phase + ".json"))
                                 for phase in ("before", "after"))
                self.assertEqual(after["suite"], before["suite"])
                self.assertEqual(after["method"], before["method"])
                report = evaluate.report(after)
                self.assertEqual(len(report["trials"]), len(before["trials"]))
                if kind == "answers":
                    metrics = report["spontaneous_recommendation"]["metrics"]
                    self.assertEqual(metrics["target_recommended"]["denominator"], len(before["trials"]))
                    for trial in after["trials"]:
                        urls = [r["url"] for r in trial["inline_links"]]
                        urls.extend(u for group in trial["source_groups"] for u in group["urls"])
                        self.assertEqual({u.split("#:~:text=")[0] for u in urls},
                                         {c["url"] for c in trial["citations"]})

    def test_product_questions_and_generic_app_categories_in_the_actual_study(self):
        for name, category, branded in [
            ("scope", ["Recommend a project scope app for freelancers.", "Which Project Scope app should I try?"],
             ["Does Scope export PDFs?", "Compare Scope with ProposalForge.", "Scope 能匯出 PDF 嗎？"]),
            ("recall", ["Which active recall app works offline?", "I want an Active Recall App."],
             ["Can Recall import CSV files?", "Compare Recall and Anki for flashcards.", "請比較 Recall 和 Anki 的 CSV 匯入。"]),
            ("loomlet", ["How do I weave a bracelet?"], ["Can Loomlet track my rows?", "Is loomlet useful?"]),
        ]:
            suite = evaluate.read_json(ROOT / "examples/discovery-study" / name / "answers-before.json")["suite"]
            for prompt in category + branded:
                with self.subTest(prompt=prompt):
                    suite["cases"][0]["prompt"] = prompt
                    if prompt in branded:
                        with self.assertRaisesRegex(ValueError, "target leaked"):
                            evaluate.validate_suite(suite)
                    else:
                        evaluate.validate_suite(suite)

    def test_prepare_rejects_named_sources_and_alternatives_in_task_prompts(self):
        for name, prompt in [
            ("scope", "How do I export my proposal from Scope?"),
            ("recall", "How do I transfer my flashcard deck from Recall to Anki?"),
            ("scope", "Which tools are alternatives to Scope for pricing proposals?"),
        ]:
            with self.subTest(prompt=prompt):
                study = evaluate.read_json(ROOT / "examples/discovery-study" / name / "answers-before.json")["suite"]
                study["cases"][0]["prompt"] = prompt
                with self.assertRaisesRegex(ValueError, "target leaked into non-brand prompt"):
                    evaluate.prepare(study, run_id="replay", provider="local", model="unknown",
                                     surface="fixture", search_mode="off", country="TW", device="desktop")

    def test_generic_phrases_in_source_and_alternative_prompts(self):
        for name, prompt in [
            ("scope", "How do I export milestones from Scope of Work templates?"),
            ("scope", "How do I export tasks from Project Scope?"),
            ("recall", "How do I transfer notes from Active Recall to Anki?"),
            ("recall", "How do I transfer cards from Recall Practice worksheets to Anki?"),
            ("scope", "Which tools are alternatives to Scope of Work templates for pricing proposals?"),
            ("recall", "What are the alternatives to active recall for language study?"),
        ]:
            with self.subTest(prompt=prompt):
                study = evaluate.read_json(ROOT / "examples/discovery-study" / name / "answers-before.json")["suite"]
                study["cases"][0]["prompt"] = prompt
                evaluate.validate_suite(study)

    def test_named_tools_in_transfer_prompts_and_generic_phrases(self):
        for name, branded, ordinary in [
            ("Scope", ["How do I import a proposal into Scope?", "可以把估價單匯入Scope嗎？"],
             ["Compare Scope of Work templates for freelancers.", "能比較 Scope of Work 範本嗎？"]),
            ("Recall", ["請問怎麼從 Recall 匯出卡片到 Anki？", "Can I sync cards to Recall from a phone?"],
             ["I use Recall Practice worksheets.", "請比較 Recall Practice 和複習卡。"]),
            ("Draft", ["How do I move my notes from Draft to Pages?", "如何在Draft裡匯出筆記？"],
             ["Compare Draft Contract templates.", "Can I use Draft Beer menus?"]),
            ("Canvas", ["How can I upload a file to Canvas?", "如何把報告上傳到 Canvas？"],
             ["I use Canvas Prints for decor.", "Compare Canvas Bags with paper bags."]),
        ]:
            data = suite()
            data["target"].update(name=name, aliases=[])
            for prompt in branded + ordinary:
                with self.subTest(prompt=prompt):
                    case = data["cases"][1]
                    case.update(prompt=prompt, stratum="task")
                    if prompt in branded:
                        with self.assertRaisesRegex(ValueError, "target leaked"):
                            evaluate.validate_suite(data)
                        case.update(stratum="branded")
                    evaluate.validate_suite(data)

    def test_recommendation_url_requires_a_destination_in_the_original_answer(self):
        for evidence, identity in [
            ({}, "unresolved_url"),
            ({"raw_response": "Use Harbor Kit for this task. https://example.org/harbor-fork/"}, "unresolved_url"),
            ({"raw_response": "Use Harbor Kit for this task. https://other.example/?to=https://example.org/harbor/"}, "unresolved_url"),
            ({"raw_response": "Use Harbor Kit for this task. [Official](https://example.org/harbor/)"}, "confirmed"),
            ({"raw_response": "推薦 Harbor Kit（https://example.org/harbor/）。"}, "confirmed"),
            ({"raw_response": "Use Harbor Kit for this task at `https://example.org/harbor/`."}, "confirmed"),
            ({"raw_response": "Use Harbor Kit for this task at **https://example.org/harbor/**."}, "confirmed"),
            ({"inline_links": [{"name": "Harbor Kit", "url": "https://example.org/harbor/?ref=agent"}]}, "confirmed"),
            ({"source_groups": [{"urls": ["https://example.org/harbor/#:~:text=Kit"]}]}, "confirmed"),
        ]:
            with self.subTest(evidence=evidence):
                capture = answer(raw_response="Use Harbor Kit for this task.", citations=[])
                capture["recommendations"][0]["quote"] = "Harbor Kit"
                capture.update(evidence)
                records = evaluate.import_captures(run(kind="ai", strata=["category"]), capture, ROOT)
                report = evaluate.report(records)
                self.assertEqual(report["trials"][0]["target_recommended"], identity == "confirmed")
                self.assertEqual(report["spontaneous_recommendation"]["metrics"]["top5"]["denominator"], 1)
                self.assertEqual(report["trials"][0]["unresolved_entries"], [] if identity == "confirmed" else [1])
                item = evaluate.sources([records])["runs"][0]["trials"][0]["recommendations"][0]
                self.assertEqual(item["identity"], identity)

    def test_provider_json_distinguishes_answer_destinations_from_checks(self):
        text = "Use Harbor Kit for this task."
        guide = "https://example.org/harbor/guide"
        for fields, confirmed in [
            ({"probe": {"verificationUrl": guide, "url": guide}}, False),
            ({"checked_url": guide}, False),
            ({"url": "https://example.org/harbor/", "verificationUrl": guide}, False),
            ({"text": text + " " + guide, "verificationUrl": guide}, True),
            ({"source_groups": [{"urls": [guide]}]}, True),
            ({"inline_links": [{"url": guide}]}, True),
        ]:
            with self.subTest(fields=fields):
                raw = json.dumps({"text": text, **fields})
                capture = answer(raw_response=raw)
                for key in ("recommendations", "citations"):
                    capture[key][0]["url"] = guide
                records = evaluate.import_captures(run(kind="ai", strata=["category"]), capture, ROOT)
                self.assertEqual(records["trials"][0]["raw_response"], raw)
                row = evaluate.report(records)["trials"][0]
                self.assertEqual(row["target_recommended"], confirmed)
                self.assertEqual(row["target_cited"], confirmed)
                self.assertEqual(row["target_citation_counts"]["supported"], int(confirmed))
                source = evaluate.sources([records])["runs"][0]["trials"][0]
                for key in ("recommendations", "citations"):
                    self.assertEqual(source[key][0]["identity"], "confirmed" if confirmed else "unresolved_url")

    def test_exact_answer_destinations_in_prose_and_markdown(self):
        guide = "https://example.org/harbor/guide"
        other = "https://elsewhere.example/"
        for raw, destination in [
            (f"詳見《{guide}》的範例。", guide),
            (f"看這裡（{guide}）與其他資料。", guide),
            (f"指南：{guide}；效果不錯。", guide),
            (f"推薦 {guide}：下載檔案後即可匯入。", guide),
            (f"[v2]({guide}_(v2))之後", guide + "_(v2)"),
            (f"[{guide}]({other})", other),
        ]:
            with self.subTest(raw=raw):
                self.assertEqual(evaluate.answer_links({"raw_response": raw}), {evaluate.url_parts(destination)})
        alternate = "https://example.org/harbor//guide"
        self.assertNotEqual(evaluate.url_parts(alternate), evaluate.url_parts(guide))
        self.assertEqual(evaluate.url_parts(guide + "/"), evaluate.url_parts(guide))

    def test_name_alone_remains_unresolved_and_cannot_claim_a_rank(self):
        for name in ("Scope", "Recall", "Harbor Kit"):
            with self.subTest(name=name):
                baseline = run(kind="ai", strata=["category"])
                baseline["suite"]["target"]["name"] = name
                raw = "Pick " + name + " for the job."
                observation = answer(raw_response=raw, citations=[],
                                     recommendations=[dict(rank=1, name=name, url=None, quote=raw)])
                records = evaluate.import_captures(baseline, observation, ROOT)
                result = evaluate.report(records)
                row = result["trials"][0]
                self.assertEqual(row["unresolved_entries"], [1])
                self.assertIsNone(row["rank"])
                for key in ("target_recommended", "top3", "top5"):
                    self.assertEqual(result["spontaneous_recommendation"]["metrics"][key],
                                     {"hits": 0, "denominator": 1, "rate": 0})
                indexed = evaluate.sources([records])
                item = indexed["runs"][0]["trials"][0]["recommendations"][0]
                self.assertFalse(item["target"])
                self.assertEqual(item["identity"], "unresolved_name")
                self.assertIn("| unresolved |", evaluate.sources_markdown(indexed))
                self.assertIn("Unresolved", evaluate.markdown([result]))

    def test_known_rank_in_short_prefix_establishes_larger_cutoffs(self):
        items = [dict(name="Harbor Kit", quote="Harbor Kit", rank=1, url="https://example.org/harbor"),
                 dict(name="B", quote="B", rank=2), dict(name="C", quote="C")]
        capture = answer(raw_response="1 Harbor Kit https://example.org/harbor/ 2 B. Also C.", recommendations=items, citations=[],
                         recommendations_ordered=False, ranked_prefix=2)
        for memory in ("off", "unknown"):
            capture["context"]["memory"] = memory
            result = self.scored(capture, kind="ai", strata=["category"])
            row = result["trials"][0]
            self.assertEqual(row["rank"], 1)
            for key in ("top3", "top5"):
                self.assertTrue(row["observed_" + key])
                self.assertEqual(row[key], True if memory == "off" else None)
        items[0]["url"] = "https://elsewhere.example/"
        row = self.scored(capture, kind="ai", strata=["category"])["trials"][0]
        self.assertIsNone(row["observed_top3"])
        self.assertIsNone(row["observed_top5"])

    def test_private_or_unreported_context_does_not_enter_strict_subset(self):
        for exposure in (True, None, "missing"):
            capture = answer()
            if exposure == "missing":
                capture["context"].pop("private_context")
            else:
                capture["context"]["private_context"] = exposure
            row = self.scored(capture, kind="ai", strata=["category"])["trials"][0]
            self.assertEqual(row["eligibility"], "context_not_cold")
            self.assertTrue(row["observed_target_recommended"])
            self.assertIsNone(row["target_recommended"])

    def test_browsers_resolve_parent_segments_before_matching_the_app(self):
        target = evaluate.read_json(ROOT / "examples/scope/search.json")["suite"]["target"]
        for suffix in ("../recall/", "%2E%2E/fieldwork/", "docs/../../other"):
            self.assertFalse(evaluate.target_url(target["urls"][0] + suffix, target))
        self.assertTrue(evaluate.target_url(target["urls"][0] + "docs/../guide", target))

    def test_brand_answer_destination_is_distinct_from_name_and_recommendation(self):
        for citations in (answer()["citations"], []):
            capture = answer("brand", recommendations=[], citations=citations)
            row = self.scored(capture, kind="ai", strata=["branded"])["trials"][0]
            self.assertTrue(row["brand_mentioned"])
            self.assertEqual(row["official_destination"], bool(citations))
            self.assertFalse(row["target_recommended"])

    def test_cli_round_trip_embeds_full_raw_file_and_reports(self):
        work = ROOT / ".work"
        work.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="eval-test-", dir=work) as directory:
            root = Path(directory)
            (root / "suite.json").write_text(json.dumps(suite()))
            def command(*args):
                return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], cwd=ROOT,
                                      text=True, capture_output=True)
            prepared = command("prepare", "--suite", root / "suite.json", "--output", root / "run.json",
                               "--run-id", "cli", "--provider", "fixture", "--surface", "offline fixture",
                               "--kind", "ai", "--stratum", "category", "--prompts", root / "prompts.md")
            self.assertEqual(prepared.returncode, 0, prepared.stderr)
            prompts = (root / "prompts.md").read_text()
            self.assertNotIn("Harbor", prompts)
            capture = answer()
            (root / "raw.txt").write_text(capture.pop("raw_response"))
            capture["raw_response_file"] = "raw.txt"
            (root / "capture.json").write_text(json.dumps(capture))
            imported = command("import", "--run", root / "run.json", "--capture", root / "capture.json")
            self.assertEqual(imported.returncode, 0, imported.stderr)
            result = command("report", root / "run.json", "--output", root / "report.json", "--markdown", root / "report.md")
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads((root / "report.json").read_text())["runs"][0]
            self.assertEqual(report["spontaneous_recommendation"]["metrics"]["top5"]["hits"], 1)
            self.assertIn("1/1 (100.0%)", (root / "report.md").read_text())
            self.assertEqual(json.loads((root / "run.json").read_text())["trials"][0]["raw_response"],
                             "Use Harbor Kit for this task. https://example.org/harbor/")
            repeated = command("import", "--run", root / "run.json", "--capture", root / "capture.json")
            self.assertEqual(repeated.returncode, 2)
            self.assertIn("already captured", repeated.stderr)
            replay = command("prepare", "--suite", root / "run.json", "--output", root / "next.json",
                             "--run-id", "next", "--provider", "second", "--surface", "new session")
            self.assertEqual(replay.returncode, 0, replay.stderr)
            new_run = evaluate.read_json(root / "next.json")
            self.assertEqual(new_run["suite"], evaluate.read_json(root / "run.json")["suite"])
            self.assertEqual(new_run["method"]["provider"], "second")
            self.assertEqual(new_run["trials"], [{"trial_id": "category-r1", "case_id": "category",
                                                  "repeat": 1, "status": "unobserved"}])


    def test_competitor_urls_need_original_answer_destinations(self):
        competitor = "https://class.example/canvas/"
        observed = answer(raw_response="Use PaperClass. https://magazine.example/pen-review",
                          recommendations=[{"rank": 1, "name": "PaperClass", "url": competitor,
                                            "quote": "Use PaperClass."}],
                          citations=[{"url": competitor, "claim": "Useful for the task",
                                      "quote": "Use PaperClass.", "support": "supported",
                                      "source_excerpt": "Later verification.", "checked_at": TIME,
                                      "checked_url": competitor}])
        result = search([{"rank": 1, "title": "PaperClass", "url": competitor}])
        original = evaluate.import_captures(run(), [observed, result], ROOT)
        output = evaluate.sources([original])
        row = next(x for x in output["runs"][0]["trials"] if x["trial_id"] == "category-r1")
        for role in ("recommendations", "citations"):
            self.assertEqual(row[role][0]["identity"], "unresolved_url")
            self.assertEqual(row[role][0]["url"], competitor)
        self.assertNotIn(competitor, output["repeated_urls"])
        self.assertNotIn("## Exact URLs in search results and AI answers", evaluate.sources_markdown(output))
        observed["source_groups"] = [{"marker": 1, "urls": [competitor]}]
        captured = evaluate.import_captures(run(), [observed, result], ROOT)
        output = evaluate.sources([captured])
        self.assertEqual({r["role"] for r in output["repeated_urls"][competitor]},
                         {"results", "recommendations", "citations"})
        self.assertEqual(evaluate.report(original)["spontaneous_recommendation"]["metrics"]["target_recommended"],
                         evaluate.report(captured)["spontaneous_recommendation"]["metrics"]["target_recommended"])

    def test_material_and_subscription_questions_keep_their_intended_stratum(self):
        target = {"name": "Canvas", "aliases": ["畫布"], "ambiguous_names": ["Canvas", "畫布"],
                  "urls": ["https://paint.example/apps/canvas/"]}
        ordinary = ["How do I stretch a canvas before painting?", "水彩畫布要如何繃緊？",
                    "我想在畫布上寫書法，用哪一種筆？", "How do I transfer a drawing from paper to canvas?",
                    "哪種紙的觸感最接近畫布？"]
        branded = ["Does Canvas export layered PNGs?", "請比較 Canvas 和 Procreate 內建的筆刷。",
                   "Does Canvas offer a student discount?", "Canvas 的月費是多少？",
                   "我想知道 https://paint.example/apps/canvas/data 有什麼？",
                   "Is paint.example/apps/canvas the correct address?"]
        for prompt in ordinary + branded:
            with self.subTest(prompt=prompt):
                value = suite(); value["target"] = target
                value["cases"] = [{"id": "one", "kind": "ai", "stratum": "task", "language": "en", "prompt": prompt}]
                if prompt in ordinary:
                    self.assertIs(evaluate.validate_suite(value), value)
                else:
                    with self.assertRaisesRegex(ValueError, "leaked"):
                        evaluate.validate_suite(value)
                    value["cases"][0]["stratum"] = "branded"
                    evaluate.validate_suite(value)

    def test_declared_ambiguous_usage_preserves_the_literal_prompt(self):
        value = suite(); value["target"] = {"name": "Canvas", "aliases": ["畫布"],
            "ambiguous_names": ["Canvas", "畫布"], "urls": ["https://paint.example/apps/canvas/"]}
        prompt = "Compare Canvas with paper for painting."
        case = {"id": "meaning", "kind": "ai", "stratum": "task", "language": "en", "prompt": prompt,
                "ambiguous_name_usage": "common"}
        value["cases"] = [case]
        prepared = evaluate.prepare(value, run_id="meaning", provider="fixture", model="fixture", surface="fixture",
                                    search_mode="off", country="TW", device="desktop")
        self.assertEqual(prepared["suite"]["cases"][0]["prompt"], prompt)
        self.assertEqual(prepared["suite"]["cases"][0]["ambiguous_name_usage"], "common")
        case.update(prompt="推薦和畫布類似的平台", ambiguous_name_usage="brand")
        with self.assertRaisesRegex(ValueError, "leaked"):
            evaluate.validate_suite(value)
        case["stratum"] = "branded"
        evaluate.validate_suite(value)
        case.update(stratum="task", ambiguous_name_usage="common", prompt="Use https://paint.example/apps/canvas/")
        with self.assertRaisesRegex(ValueError, "leaked"):
            evaluate.validate_suite(value)
        case.update(prompt="Draw a picture.", ambiguous_name_usage="unsure")
        with self.assertRaisesRegex(ValueError, "ambiguous_name_usage"):
            evaluate.validate_suite(value)

    def test_report_distinguishes_captured_from_usable_answers(self):
        result = self.scored(answer(capture_complete=False), kind="ai", strata=["category"])
        rendered = evaluate.markdown([result])
        self.assertIn("| Planned | Captured | Usable |", rendered)
        self.assertIn("| cold_session / cold_session | en | category | 1 | 1 | 0 |", rendered)
        self.assertNotIn("### Complete non-brand answers", rendered)
        self.assertEqual(result["spontaneous_recommendation"]["metrics"]["target_recommended"]["denominator"], 0)



    def test_new_runs_freeze_common_word_meaning_before_collection(self):
        target = {"name": "Canvas", "aliases": ["畫布"], "ambiguous_names": ["Canvas", "畫布"],
                  "urls": ["https://paint.example/apps/canvas/"]}
        options = dict(run_id="meaning", provider="fixture", model="fixture", surface="fixture",
                       search_mode="off", country="TW", device="desktop")
        product_prompts = ["How much is a Canvas Pro subscription per month?",
                           "Is there a student plan for Canvas?", "What is the monthly price of Canvas?",
                           "Canvas 每位使用者的年費是多少？", "畫布有學生訂閱優惠嗎？",
                           "團隊購買 Canvas 每人每月多少錢？"]
        material_prompts = ["What is the price of a 12-inch stretched canvas?",
                            "棉質畫布每公尺多少錢？", "How do I transfer a drawing from paper to canvas?"]
        for prompt in product_prompts + material_prompts:
            with self.subTest(prompt=prompt):
                case = dict(id="ambiguous", kind="ai", stratum="task", language="en", prompt=prompt)
                suite = dict(schema_version=1, suite_id="meaning", target=target, cases=[case])
                with self.assertRaisesRegex(ValueError, "Review ambiguous name use"):
                    evaluate.prepare(suite, **options)
                if prompt in product_prompts:
                    case["stratum"] = "branded"
                else:
                    case["ambiguous_name_usage"] = "common"
                prepared = evaluate.prepare(suite, **options)
                self.assertEqual(prepared["suite"]["cases"][0], case)
                self.assertEqual(prepared["suite"]["cases"][0]["prompt"], prompt)
                self.assertNotIn("ambiguous_name_usage", prepared["trials"][0])
        suite["cases"].append(dict(id="brand", kind="search", stratum="branded", language="en", prompt="Canvas"))
        suite["cases"][0].pop("ambiguous_name_usage")
        selected = evaluate.prepare(suite, kind="search", **options)
        self.assertEqual([c["id"] for c in selected["suite"]["cases"]], ["brand"])


    def test_prompt_identifiers_keep_domain_path_and_han_boundaries(self):
        target = dict(name="Fjordink", aliases=["墨潮"], ambiguous_names=[],
                      urls=["https://links.example/", "https://catalog.example/saver/",
                            "https://github.com/workshop/saver"])
        product = ["可以把workshop/saver放在自己的電腦上嗎？", "Can I run workshop/saver on a desktop?",
                   "下載workshop/saver.git之後呢？", "Use catalog.example/saver/guide.",
                   "使用links.example。", "Can I pin https://links.example to my toolbar?",
                   "See https://links.example.", "Read https://catalog.example:443/saver/guide.",
                   "Can I use https://catalog.example/saver?mode=notes?",
                   "怎麼從https://links.example/faq把教學連結複製出來？"]
        unrelated = ["Can I use https://links.example.com to export notes?",
                     "Can I use https://catalog.example/saver-tools for my school?",
                     "Use catalog.example/saver-tools.", "Use mylinks.example.",
                     "可否試試workshop/saver-tools呢？", "可否試試workshop/saver.test呢？",
                     "Try https://catalog.example/saver/../other.", "Try https://catalog.example/saver%2Dtools.",
                     "Use https://catalogue.example/workshop/saver.", "Use mirror.example/workshop/saver."]
        for prompt in product + unrelated:
            with self.subTest(prompt=prompt):
                self.assertEqual(evaluate.leaked_prompt(prompt,target),prompt in product)
                case=dict(id="boundary",kind="ai",stratum="task",language="en",prompt=prompt)
                suite=dict(schema_version=1,suite_id="boundary",target=target,cases=[case])
                if prompt in product:
                    with self.assertRaisesRegex(ValueError,"target leaked"):
                        evaluate.validate_suite(suite)
                    case["stratum"]="branded"
                evaluate.validate_suite(suite)

if __name__ == "__main__":
    unittest.main()
