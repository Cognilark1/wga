import json
import unittest
from pathlib import Path

from harness.control_sites import inventory
from tests.tag import level


class ControlSiteTests(unittest.TestCase):
    @level("L0")
    def test_denominators_come_from_pinned_code_and_preserve_granularity(self) -> None:
        report = json.loads(Path("data/control_sites.json").read_bytes())
        self.assertEqual(inventory(Path("data/control_site_sources")), report)
        self.assertEqual(len({r["site"] for r in report["sites"]}), len(report["sites"]))
        bindings = {r["field"] for r in report["sites"] if r["function"] == "shared_binding"}
        self.assertTrue({"request", "profile_digest", "policy_digest", "resolver_refs", "witness_hashes"} <= bindings)
        self.assertIn("five separate comparisons, not one composite digest", report["binding_granularity"])
        for name, stages in report["denominators"].items():
            for stage, denominator in stages.items():
                self.assertEqual(denominator, sum(r["stage"] == stage and name in r["applicable_to"] for r in report["sites"]))
