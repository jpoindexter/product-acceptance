import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CalculatorTests(unittest.TestCase):
    def run_case(self, mode, payload, error=False):
        result = subprocess.run([sys.executable, str(ROOT / "scripts/measure.py"), mode],
                                input=payload if isinstance(payload, str) else json.dumps(payload),
                                text=True, capture_output=True)
        if error:
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertNotIn("Traceback", result.stderr)
            return
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_published_examples(self):
        doc = (ROOT / "references/calculators.md").read_text()
        fixtures = re.findall(r"measure.py (\w+) <<'JSON'\n(.*?)\nJSON", doc)
        self.assertEqual(len(fixtures), 5)
        results = {m: self.run_case(m, data) for m, data in fixtures}
        self.assertAlmostEqual(results["agreement"]["score"], 0.8)
        self.assertEqual(results["agreement"]["excluded"], 1)
        self.assertEqual(results["ranking"]["summary"]["mrr"]["mean"], 0.25)
        self.assertEqual(results["readiness"]["ready"], ["preview"])
        self.assertEqual(results["transitions"]["missing_exit_witnesses"], ["save"])
        self.assertEqual(results["steps"]["violation_positions"], [5])
        self.assertEqual(results["steps"]["violations"], {"5": ["after_terminal", "over_cap"]})
        examples = re.findall(r'`(\{"method":.*?\})`', doc)
        self.assertEqual(len(examples), 3)
        for payload, expected in zip(examples, [0.5, 0.25, 0]):
            self.assertAlmostEqual(self.run_case("agreement", payload)["score"], expected)

    def test_agreement_edge_cases(self):
        panel = [["x", "y"], ["x", "x", "x"]]
        self.run_case("agreement", dict(method="fleiss", ratings=panel), True)
        alpha = self.run_case("agreement", dict(method="alpha", ratings=panel))
        self.assertAlmostEqual(alpha["score"], 0)
        self.assertIsNone(self.run_case("agreement", dict(method="cohen", ratings=[["a","a"]]))["score"])
        self.run_case("agreement", dict(method="quadratic", scale=["a","b"], ratings=[["a","c"]]), True)
        self.run_case("agreement", dict(method="alpha", ratings=[["a", None]]), True)

    def test_ranking(self):
        a = dict(grades={"a": 3, "b": 1}, ranked=["b", "a"])
        b = dict(grades={"x": 0}, ranked=["x"])
        result = self.run_case("ranking", dict(k=2, queries=[a, b]))
        self.assertAlmostEqual(result["per_query"][0]["ndcg"], 0.79670758)
        self.assertEqual(result["summary"]["ndcg"]["used"], 1)
        self.assertIsNone(result["per_query"][1]["recall"])
        self.assertEqual(result["per_query"][1]["short_by"], 1)
        self.run_case("ranking", dict(k=1, queries=[dict(grades={}, ranked=["unknown"])]), True)

    def test_independent_paths_and_exits(self):
        edges = {"a":["x","x"], "b":["x","x"], "exit":["x","y"], "other":["x","z"]}
        result = self.run_case("transitions", dict(edges=edges, paths=[["b","a","exit"],["a","other"]]))
        self.assertEqual(result["missing_edges"], [])
        self.assertEqual(result["missing_exit_witnesses"], ["other"])
        self.run_case("transitions", dict(edges=edges, paths=[["exit","a"]]), True)

    def test_incomplete_scope(self):
        data = dict(features={"one":["a","b"]}, results={"a":"pass"})
        self.assertEqual(self.run_case("readiness", data)["missing"], ["b"])
        self.run_case("readiness", '{"features":{},"features":{"x":["a"]},"results":{}}', True)

    def test_steps(self):
        for cap, events in [(0, ["dispatch"]), (5, ["cancel","restart","dispatch"]),
                            (1, ["dispatch","restart","dispatch"]), (3, ["verified","dispatch"])]:
            out = self.run_case("steps", dict(cap=cap, events=events))
            self.assertEqual(out["violation_positions"], [len(events)])
