import json
import unittest
from pathlib import Path

import yaml

from harness.latency_states import project
from tests.tag import level


class LatencyStateTests(unittest.TestCase):
    @level("L0")
    def test_step_requires_strict_simultaneous_change_and_reports_each_state(self) -> None:
        source = json.loads(Path("data/semantic_repeat_phase_f.json").read_bytes())
        report = json.loads(Path("data/latency_states_phase_h.json").read_bytes())
        self.assertEqual(project(source), {k: v for k, v in report.items() if k != "source"})
        self.assertEqual([(s["from"], s["to"]) for s in report["steps"]], [(3, 4)])
        self.assertEqual(report["primary_by_state"]["fast"]["repetitions"], [1, 2, 3])
        self.assertEqual(report["primary_by_state"]["slow"]["repetitions"], [4, 5])
        for factor in (1.5, 1.50001):
            altered = json.loads(json.dumps(source))
            altered["repetitions"] = altered["repetitions"][:2]
            for name, score in altered["repetitions"][1]["scores"].items():
                score["median_ms"] = factor * altered["repetitions"][0]["scores"][name]["median_ms"]
            self.assertEqual(bool(project(altered)["steps"]), factor > 1.5)
        claims = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertIn("not an estimator of a stable quantity", claims["C20"]["text"])
        for row in report["per_repetition"]:
            self.assertIn(f"{row['B1/B0']:.3f}", claims["C21"]["text"])
