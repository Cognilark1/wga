import json
import unittest
from pathlib import Path

import yaml

from harness.control_sites import instrumentation
from tests.tag import level


class SiteControlTests(unittest.TestCase):
    @level("L0")
    def test_claim_coverage_fractions_are_derived_from_real_sites(self) -> None:
        report = json.loads(Path("data/site_controls_phase_g2.json").read_bytes())
        claims = yaml.safe_load(Path("claims/claims.yaml").read_text(encoding="utf-8"))
        for name, stages in report["coverage"].items():
            for stage in ("shared_closure_binding", "semantic_rederivation"):
                value = stages[stage]
                self.assertIn(f"{name.split()[0]} {value['covered']}/{value['total']}", claims["C12"]["text"])
        self.assertIn("historical", claims["C12"]["text"])

    @level("L0")
    def test_each_real_site_has_a_control_and_mutation_sensitivity(self) -> None:
        catalog = json.loads(Path("data/control_sites.json").read_bytes())
        report = json.loads(Path("data/site_controls_phase_g2.json").read_bytes())
        self.assertEqual(report["gate"], "PASS")
        self.assertFalse(report["tournament_rerun"])
        self.assertEqual(report["uncatchable_sites"], [])
        for site in catalog["sites"]:
            rows = [r for r in report["positive_controls"] if r["site"] == site["site"]]
            self.assertEqual(len(rows), len(catalog["denominators"]))
            for row in rows:
                if row["contestant"] not in site["applicable_to"]:
                    self.assertEqual(row["status"], "NOT_APPLICABLE")
                    continue
                self.assertEqual(row["status"], "PASS")
                self.assertTrue(row["original_verified"])
                self.assertEqual(row["observed_first_site"], site["site"])
                self.assertTrue(row["catchable"])
                self.assertEqual(row["mutated_control_status"], "FAIL")
                self.assertEqual(row["mutant_audit"]["verdict"], "VERIFIED")
                self.assertTrue(all(r["accepted"] for r in row["mutant_trace"]))
                self.assertEqual(row["audit"]["semantic_stage_reached"], site["stage"] == "semantic_rederivation")
        for name, stages in catalog["denominators"].items():
            for stage, n in stages.items():
                self.assertEqual(report["coverage"][name][stage], {"covered": n, "total": n, "mutants_killed": n})

    @level("L0")
    def test_instrumentation_covers_pinned_denominator_without_moving_stages(self) -> None:
        catalog = json.loads(Path("data/control_sites.json").read_bytes())
        current = json.loads(Path("data/control_site_runtime.json").read_bytes())
        self.assertEqual(instrumentation(Path.cwd()), current)
        self.assertEqual({r["site"] for r in current}, {r["site"] for r in catalog["sites"]})
        report = json.loads(Path("data/site_controls_phase_g2.json").read_bytes())
        historical = json.loads(Path("data/attribution_phase_b.json").read_bytes())
        self.assertEqual(report["historical_single_control"], historical["positive_controls"])
