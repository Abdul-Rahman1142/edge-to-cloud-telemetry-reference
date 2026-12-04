"""Run from the repository folder:  python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

from rules import TIERS, all_answers, coupling_violations, evaluate, load_ruleset  # noqa: E402

RS = load_ruleset()
ROWS = [(a, evaluate(RS, a)) for a in all_answers(RS)]

EXAMPLE = {
    "sites": "one", "endpoints": "very_large", "data_rate": "high", "latency": "moderate",
    "connectivity": "reliable", "result_use": "local_advisory", "cost_ops": "mature",
    "security": "segmented",
}


class WholeTable(unittest.TestCase):
    def test_row_and_design_counts(self):
        self.assertEqual(len(ROWS), 8748)
        designs = {tuple(d["patterns"][t] for t in TIERS) for _, d in ROWS}
        self.assertEqual(len(designs), 90)

    def test_every_pattern_is_reachable(self):
        for tier in RS["tiers"]:
            used = {d["patterns"][tier["tier"]] for _, d in ROWS}
            self.assertEqual(used, {p["key"] for p in tier["patterns"]})

    def test_no_coupling_violations(self):
        for answers, design in ROWS:
            self.assertEqual(coupling_violations(RS, answers, design["patterns"]), [], answers)

    def test_security_and_cost_never_change_a_pattern(self):
        for key in ("security", "cost_ops"):
            seen = {}
            for answers, design in ROWS:
                rest = tuple(sorted((k, v) for k, v in answers.items() if k != key))
                seen.setdefault(rest, set()).add(tuple(design["patterns"].values()))
            self.assertTrue(all(len(v) == 1 for v in seen.values()), key)

    def test_write_path_only_on_request(self):
        for answers, design in ROWS:
            wants_action = answers["result_use"] == "local_action"
            self.assertEqual(design["patterns"]["edge"] == "supervisory-edge", wants_action)
            self.assertEqual("XT-13" in design["cross_tier"], wants_action)

    def test_ring_only_when_availability_is_needed(self):
        for answers, design in ROWS:
            if design["patterns"]["site_network"] == "resilient-ring":
                self.assertTrue(answers["result_use"] != "remote_insight"
                                or answers["latency"] != "relaxed", answers)


class Parameters(unittest.TestCase):
    def test_example_design(self):
        design = evaluate(RS, EXAMPLE)
        self.assertEqual(design["patterns"], {
            "edge": "local-advisory-edge", "site_network": "spine-leaf",
            "uplink": "diverse-uplink", "cloud": "streaming-platform"})
        self.assertEqual(design["status"], "ok")

    def test_long_deadline_only_flags_when_outage_is_longer(self):
        answers = dict(EXAMPLE, latency="relaxed", connectivity="intermittent")
        self.assertNotIn("CF-11", evaluate(RS, answers)["conflicts"])
        short = evaluate(RS, answers, {"deadline_value_s": 3600})
        self.assertIn("CF-11", short["conflicts"])
        long = evaluate(RS, answers, {"deadline_value_s": 2 * 86400})
        self.assertNotIn("CF-11", long["conflicts"])

    def test_windowed_onward_link_behind_a_diode(self):
        answers = dict(EXAMPLE, latency="relaxed", connectivity="one_way")
        found = evaluate(RS, answers, {"deadline_value_s": 7200, "onward_link": "windowed"})
        self.assertIn("CF-11", found["conflicts"])
        answers["latency"] = "fast"
        self.assertIn("CF-10", evaluate(RS, answers, {"onward_link": "windowed"})["conflicts"])
        self.assertNotIn("CF-10", evaluate(RS, answers)["conflicts"])


if __name__ == "__main__":
    unittest.main()
