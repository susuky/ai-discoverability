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
        "context": {"fresh_session": True, "target_in_context": False, "memory": "off", "custom_instructions": "off"},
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
        observation["raw_response"] = "Use A. Use B. Use C. Use Harbor Kit for this task."
        observation["recommendations"] = [
            {"rank": i, "name": name, "url": None, "quote": "Use " + name + "."}
            for i, name in enumerate(["A", "B", "C"], 1)
        ] + [{"rank": 4, "name": "Harbor Kit", "url": None, "quote": "Use Harbor Kit for this task."}]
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
        observation["raw_response"] += " " + " ".join(quotes)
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
        self.assertIn("| fresh_agent_public_search / context_unknown | en | category | 1 | 1 | 0/1", rendered)
        self.assertIn("| fresh_agent_public_search / context_unknown | zh-TW | category | 1 | 1 | 0/1", rendered)

    def test_unordered_complementary_tools_preserve_presence_without_rank(self):
        raw = "Use Harbor Kit for layout and Icon Tool for icons. These tools are complementary, not ranked."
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


if __name__ == "__main__":
    unittest.main()
