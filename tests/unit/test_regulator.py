import hashlib
import json
import re
import subprocess
import unittest
from pathlib import Path
from typing import Any

from harness.b0 import WgaCandidate
from harness.common import fixture
from tests.tag import level
from harness.regulator_review import MANIFEST, describe, verify


class RegulatorTests(unittest.TestCase):
    @level("L0")
    def test_map_matches_normative_paragraphs_and_biometric_scope(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if line.startswith("| Article")]
        references = [re.match(r"\| (Article \d+\([^|]+) \|", row).group(1) for row in rows]  # type: ignore[union-attr]
        expected = ["Article 12(1)", *("Article 12(2)(" + c + ")" for c in "abc"),
            *("Article 12(3)(" + c + ")" for c in "abcd"), "Article 19(1)", "Article 26(6)", "Article 19(2)"]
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
            "ai_act_service6", "ai_act_independent6", "ai_act_service_annex3", "ai_act_independent_annex3",
            "ai_act_service3_v2", "ai_act_independent3_v2", "ai_act_service14_v2", "ai_act_independent14_v2",
            "ai_act_service26_v2", "ai_act_independent26_v2")
        index = json.loads(Path("data/sources/index.json").read_text(encoding="utf-8"))
        for key in ids:
            source = next(s for s in index if s["source_id"] == key)
            self.assertEqual(source["http_status"], 200)
            self.assertEqual(hashlib.sha256(Path(source["path"]).read_bytes()).hexdigest(), source["sha256"])
        register = Path("VERIFY.md").read_text(encoding="utf-8")
        for key in ("F15", "F16", "F27", "F28", "F29", "F30", "F31", "F32"):
            row = next(s for s in register.splitlines() if s.startswith("| " + key + " |"))
            self.assertIn("CONFIRMED_2PLUS", row)
            self.assertIn("AUDIT_PACK/regulator/art12_map.md", row)

    @level("L0")
    def test_remote_scope_and_two_person_exception_follow_both_sources(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        for origin in ("service", "independent"):
            definitions = Path(f"data/sources/regulator_v2/ai_act_{origin}3_v2.readable.txt").read_text(encoding="utf-8")
            for phrase in ("without their active involvement", "typically at a distance", "biometric identification", "biometric verification"):
                self.assertIn(phrase, definitions)
            oversight = Path(f"data/sources/regulator_v2/ai_act_{origin}14_v2.readable.txt").read_text(encoding="utf-8")
            for phrase in ("at least two natural persons", "competence, training and authority", "migration, border control or asylum", "disproportionate"):
                self.assertIn(phrase, oversight)
        for phrase in ("Article 3(35)", "Article 3(41)", "distance alone is not a mandatory", "at least two distinct natural persons", "not an automatic exception"):
            self.assertIn(phrase, " ".join(text.split()))
        row = next(line for line in text.splitlines() if line.startswith("| Article 12(3)(d)"))
        self.assertIn("unless the documented Article 14(5) exception applies", row)
        self.assertIn("NOT_IMPLEMENTED", row)

    @level("L0")
    def test_deployer_retention_and_production_key_evidence_remain_missing(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        row = next(line for line in text.splitlines() if line.startswith("| Article 26(6)"))
        for phrase in ("Deployer-controlled", "at least six months", "unless applicable Union/national law", "financial-institution deployers", "NOT_IMPLEMENTED"):
            self.assertIn(phrase, row)
        for origin in ("service", "independent"):
            source = Path(f"data/sources/regulator_v2/ai_act_{origin}26_v2.readable.txt").read_text(encoding="utf-8")
            for phrase in ("at least six months, unless provided otherwise", "to the extent such logs are under their control", "documentation kept pursuant"):
                self.assertIn(phrase, source)
        for prefix in ("| Article 12(1)", "| Article 12(2)(b)"):
            row = next(line for line in text.splitlines() if line.startswith(prefix))
            self.assertIn("signing-key", row)
            self.assertIn("custody", row)
            self.assertIn("rotation", row)
            self.assertIn("PARTIAL", row)
        self.assertIn("Reference intended-purpose assumption", text)
        self.assertIn("not WGA independently", text)

    @level("L0")
    def test_versioned_map_pins_sources_without_changing_the_frozen_artifact(self) -> None:
        manifest = json.loads(Path(MANIFEST).read_bytes())
        self.assertEqual(describe(Path.cwd()), manifest)
        result = verify(Path.cwd())
        self.assertEqual(result["status_counts"], {"PARTIAL": 4, "NOT_IMPLEMENTED": 7})
        self.assertEqual(result["requirement_rows"], 11)
        self.assertFalse(result["legal_compliance_verified"])
        self.assertFalse(result["tournament_rerun"])
        self.assertFalse(result["pdf_rendered"])
        metadata = manifest["metadata"]
        self.assertEqual(metadata["map_version"], "3.3")
        self.assertEqual(result["artifact_state"], "FROZEN")
        self.assertEqual(metadata["official_journal"], "OJ L, 2024/1689, 12.7.2024")
        self.assertIn("13 June 2024", metadata["legal_baseline"])
        self.assertIn("not reflected", metadata["consolidation_status"])
        self.assertIn("unverified", metadata["consolidation_status"])
        self.assertEqual(metadata["publication_commit"], "c1c1575")
        self.assertIn("c1c1575 published map v2", metadata["commit_scope"])
        self.assertEqual(metadata["revision_commit"], "25d5f34")
        self.assertIn("25d5f34 published map v3", metadata["commit_scope"])
        self.assertEqual(metadata["frozen_tournament_publication_commit"], "209d537")
        self.assertEqual(manifest["supersedes"]["path"], "data/regulator_map_v3_2.json")
        self.assertEqual(hashlib.sha256(Path(manifest["supersedes"]["path"]).read_bytes()).hexdigest(), manifest["supersedes"]["sha256"])
        self.assertNotIn("this_commit", metadata)
        published = subprocess.check_output(["git", "show", metadata["source_commit"] + ":AUDIT_PACK/regulator/art12_map.md"])
        previous = json.loads(Path(manifest["supersedes"]["path"]).read_bytes())
        self.assertEqual(hashlib.sha256(published).hexdigest(), previous["map"]["sha256"])
        self.assertNotEqual(hashlib.sha256(published).hexdigest(), manifest["map"]["sha256"])
        self.assertIn("209d537 published the frozen tournament", metadata["commit_scope"])
        self.assertIn("1658c25 is the v3.2 source on archive/pre-hardening", metadata["commit_scope"])
        self.assertIn("v3.3 addition is not contained", metadata["commit_scope"])
        actual_blob = subprocess.check_output(["git", "hash-object", "--stdin", "--no-filters"],
            input=Path("AUDIT_PACK/regulator/art12_map.md").read_bytes()).decode("ascii").strip()
        self.assertEqual(actual_blob, manifest["map_git_blob_oid"])

    @level("L0")
    def test_proposed_biometric_fields_define_retrieval_and_distinct_persons(self) -> None:
        text = Path("AUDIT_PACK/regulator/art12_map.md").read_text(encoding="utf-8")
        contract = text.split("## Proposed downstream field contract", 1)[1].split("## Failure mode", 1)[0]
        for phrase in ("RFC 3339", "explicit UTC offset", "database_identity", "version_id", "snapshot_digest", "matched_input_ref",
                "retrieval_policy_ref", "authenticated role/purpose authorization", "verifier_person_refs",
                "count distinct resolved natural persons", "not aliases or workload identities", "oversight_exception_ref"):
            self.assertIn(phrase, contract)
        self.assertIn("null only for an explicitly evidenced no-match", contract)
        self.assertIn("not an extension emitted", contract)
        self.assertIn("OUTSIDE_1_A deactivates only the four Article 12(3) rows; the general Article 12, 19 and 26(6) rows are unaffected", contract)
        database = next(line for line in contract.splitlines() if line.startswith("| `reference_database_ref`"))
        self.assertIn("identity and version_id are required together", database)
        scope_opening = text.split("## Scope and source status\n\n", 1)[1].split("\n\n", 1)[0]
        self.assertIn("Commission service rendering", scope_opening)
        self.assertIn("no authentic OJ copy was fetched", " ".join(scope_opening.split()))
