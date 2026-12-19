import hashlib
import json
import re
import unittest
from pathlib import Path
from typing import Any

from harness.b0 import WgaCandidate
from harness.common import fixture
from tests.tag import level


class RegulatorTests(unittest.TestCase):
    @level("L0")
    def test_map_matches_normative_paragraphs_and_biometric_scope(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| Article")]
        references = [re.match(r"\| (Article \d+\([^|]+) \|", row).group(1) for row in rows]  # type: ignore[union-attr]
        expected = ["Article 12(1)", *("Article 12(2)(" + c + ")" for c in "abc"),
            *("Article 12(3)(" + c + ")" for c in "abcd"), "Article 19(1)", "Article 19(2)"]
        self.assertEqual(references, expected)
        for row in rows:
            if "Article 12(3)" in row:
                self.assertIn("only Annex III point 1(a)", row)
                self.assertIn("NOT_IMPLEMENTED", row)
        self.assertIn("Article 6(1)", text)
        self.assertIn("Annex I product/safety-component route", text)
        self.assertIn("both", text)
        self.assertNotIn("Article 12(1)(", text)
        self.assertIn("at least six months", text)
        self.assertIn("unless applicable Union/national law provides otherwise", text)
        self.assertIn("Provider-controlled", text)
        primary = Path("data/sources/ai_act_service.readable.txt").read_text(encoding="utf-8")
        for phrase in ("over the lifetime of the system", "identifying situations", "post-market monitoring",
                "monitoring the operation", "point 1 (a), of Annex III", "start date and time and end date",
                "reference database", "input data", "natural persons"):
            self.assertIn(phrase, primary)
        retention = Path("data/sources/ai_act_service19.readable.txt").read_text(encoding="utf-8")
        self.assertIn("at least six months, unless provided otherwise", retention)
        self.assertIn("to the extent such logs are under their control", retention)

    @level("L0")
    def test_present_paths_exist_and_proposed_biometric_fields_are_absent(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        packet = WgaCandidate().create(fixture("regulated"))
        record = packet["record"]
        rows = [line for line in text.splitlines() if line.startswith("| Article")]
        for row in rows[:4]:
            field_column = row.split("|")[3]
            for path in re.findall(r"`([^`]+)`", field_column):
                value: Any = record
                for component in path.split("."):
                    # Short extension-field references inherit the preceding namespace.
                    if component not in value and "." not in path:
                        value = record["action_detail"]["wga_ext"]
                    self.assertIn(component, value)
                    value = value[component]
        self.assertNotIn("biometric", record["action_detail"])
        self.assertIn("not fields emitted by this repository", text)
        self.assertIn("not legal compliance", text)

    @level("L0")
    def test_all_cited_source_bodies_match_pinned_hashes(self) -> None:
        ids = ("ai_act_service", "ai_act_independent", "ai_act_service19", "ai_act_independent19",
            "ai_act_service6", "ai_act_independent6", "ai_act_service_annex3", "ai_act_independent_annex3")
        index = json.loads(Path("data/sources/index.json").read_text(encoding="utf-8"))
        for key in ids:
            source = next(s for s in index if s["source_id"] == key)
            self.assertEqual(source["http_status"], 200)
            self.assertEqual(hashlib.sha256(Path(source["path"]).read_bytes()).hexdigest(), source["sha256"])
        register = Path("VERIFY.md").read_text(encoding="utf-8")
        for key in ("F15", "F16", "F27"):
            row = next(s for s in register.splitlines() if s.startswith("| " + key + " |"))
            self.assertIn("CONFIRMED_2PLUS", row)
            self.assertIn("AUDIT_PACK/regulator/art12_map.md", row)
