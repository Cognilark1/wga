import unittest
from pathlib import Path

from harness.page_budget import report
from harness.final_link_check import verify
from tests.tag import level
from wga.writeup import claim_density, document


class PageBudgetTests(unittest.TestCase):
    @level("L0")
    def test_external_budget_preserves_all_claims_and_contextual_limitations(self) -> None:
        result = report(Path.cwd())
        self.assertEqual(result["actual_page_count"], 4)
        self.assertTrue(result["page_budget"]["external"])
        self.assertEqual([r["claim_count"] for r in result["per_page"]], [4, 4, 6, 5])
        self.assertEqual(result["writeup_claims"], 19)
        self.assertEqual(result["claim_bodies_preserved"], 14)
        self.assertEqual(result["claim_bodies_exactly_preserved"], 13)
        self.assertEqual(result["presentation_only_revisions"], ["C21"])
        self.assertEqual(result["authorized_revisions"], ["C03", "C04", "C09", "C12", "C17", "C21"])
        self.assertEqual(result["claim_bodies_accounted_for"], 19)
        self.assertEqual(len(result["claims_changed_or_lost"]), 6)
        self.assertTrue(all(r["reason"] for r in result["claims_changed_or_lost"]))
        self.assertEqual(result["unauthorized_or_lost_claims"], [])
        self.assertEqual(result["claims_sacrificed_in_phase_m"], [])

    @level("L0")
    def test_frozen_research_fail_and_unrun_load_are_preserved_without_rerun(self) -> None:
        result = verify(Path.cwd())
        self.assertEqual(result["frozen_files_checked"], 86)
        self.assertEqual(result["frozen_changes"], [])
        self.assertEqual(result["git_diff_stat_frozen_files"], "")
        self.assertEqual(result["recorded_tournament_exit"], 1)
        self.assertFalse(result["tournament_rerun"])
        self.assertEqual((result["effective_n_semantic"], result["earlier_rejections"]), (360, 180))
        self.assertEqual((result["X9"], result["L3"]), ("NOT_RUN", "NOT_RUN"))

    @level("L0")
    def test_missing_budget_relaxed_limit_and_table_inventory_fail_closed(self) -> None:
        text = Path("WRITEUP.md").read_text(encoding="utf-8")
        for altered in (text.replace("limit: 4", "limit: 5"), text.replace("external: true", "external: false"), "# 1. No metadata"):
            with self.assertRaises(ValueError):
                document(altered)
        with self.assertRaisesRegex(ValueError, "table-only"):
            claim_density(text.replace("[C11, C21]", "[C11]"))
