import json
import unittest
from pathlib import Path

import yaml

from tests.tag import level


class SpecMismatchTests(unittest.TestCase):
    @level("L0")
    def test_mismatch_uses_real_denominators_and_preserves_frozen_attribution(self) -> None:
        report = json.loads(Path("data/phase_g_spec.json").read_bytes())
        sites = json.loads(Path("data/control_sites.json").read_bytes())
        self.assertTrue(report["G_spec_mismatch"])
        self.assertTrue(report["spec_mismatch"])
        self.assertEqual(report["assumed"], "six semantic fields")
        self.assertEqual(report["corrected_denominators"], sites["denominators"])
        self.assertFalse(report["re_run_required"])
        self.assertEqual(report["resolution"], "architecture kept; controls built on real sites")
        attribution = json.loads(Path("data/attribution_phase_b.json").read_bytes())
        for score in attribution["scores"].values():
            self.assertEqual(score["effective_n_semantic"], 360)
            self.assertEqual(score["submitted_injections"] - score["effective_n_semantic"], 180)
        ledger = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        self.assertIn("premise was wrong", ledger["C19"]["text"])
