import copy
import hashlib
import json
import unittest
from pathlib import Path

import yaml

from harness.bounded import project, rule_of_three
from tests.tag import level


class BoundedTests(unittest.TestCase):
    @level("L0")
    def test_bound_uses_unique_semantic_n_not_repeated_evaluations(self) -> None:
        bound = rule_of_three(360, 0)
        self.assertEqual(bound["upper_bound_rate"], 3 / 360)
        self.assertEqual(bound["upper_bound_percentage_points"], 100 * (3 / 360))
        self.assertIsNone(rule_of_three(360, 1)["upper_bound_rate"])
        self.assertIn("NOT_APPLICABLE", rule_of_three(360, 1)["status"])
        for n, accepted in ((0, 0), (360, -1), (360, 361), (True, 0)):
            with self.assertRaises(ValueError):
                rule_of_three(n, accepted)
        evidence = json.loads(Path("data/semantic_metrics_v2.json").read_bytes())
        for score in evidence["scores"].values():
            self.assertEqual(score["rule_of_three"], bound)
            self.assertEqual(score["semantic_evaluations"], 1800)
            self.assertEqual(score["submitted_injections"], 540)
            self.assertEqual(score["earlier_rejections"], 180)

    @level("L0")
    def test_new_metrics_keep_attribution_capabilities_and_source_hashes(self) -> None:
        attribution = json.loads(Path("data/attribution_phase_b.json").read_bytes())
        repeated = json.loads(Path("data/latency_phase_c.json").read_bytes())
        evidence = json.loads(Path("data/semantic_metrics_v2.json").read_bytes())
        self.assertEqual(project(attribution, repeated), {k: v for k, v in evidence.items()
            if k not in ("sources", "epoch", "state", "supersedes", "superseded_by")})
        for source in evidence["sources"]:
            self.assertEqual(hashlib.sha256(Path(source["path"]).read_bytes()).hexdigest(), source["sha256"])
        self.assertEqual(len(evidence["per_category_per_seed"]), 54)
        self.assertTrue(all(cell["submitted_injections"] == 30 for cell in evidence["per_category_per_seed"]))
        binary = evidence["scores"]["B2 aat_shape"]
        self.assertIsNone(binary["deferral_rate"])
        self.assertIsNone(binary["known_usd_median"])
        self.assertEqual(binary["usd_reason"], "no_cost_model")
        altered = copy.deepcopy(repeated)
        altered["scores"]["B0 wga"]["effective_n_semantic"] = 1800
        with self.assertRaises(ValueError):
            project(attribution, altered)

    @level("L0")
    def test_portability_claim_is_scoped_to_parity_and_observed_latency(self) -> None:
        report = json.loads(Path("data/semantic_metrics_v2.json").read_bytes())
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertEqual(report["discrimination"], "FAIL/TIE")
        self.assertEqual(report["contribution_status"], "DOCUMENTED_EXTENSION_TO_OPA_BOUND_LOGS")
        self.assertEqual(set(report["comparisons"].values()), {"TIE"})
        for score in report["scores"].values():
            self.assertEqual(score["false_accept_semantic"], 0)
        self.assertGreater(report["ratio_distributions"]["B1/B0"]["min"], 1)
        text = ledger["C17"]["text"]
        for phrase in ("portable", "measured false-accept parity", "observed latency cost",
                "no observed correctness cost", "synthetic endpoint"):
            self.assertIn(phrase, text.casefold())
        self.assertIn("0.83 percentage points", ledger["C10"]["text"])
        self.assertIn("not equivalence", ledger["C10"]["text"])
        self.assertIn("indicates", text)
        self.assertNotIn("establishes", text)
        for path in ("data/semantic_metrics_v2.json", "data/semantic_metrics_phase_f.json"):
            epoch = json.loads(Path(path).read_bytes())
            for field in ("min", "max"):
                self.assertIn(f"{epoch['ratio_distributions']['B1/B0'][field]:.3f}", text)
