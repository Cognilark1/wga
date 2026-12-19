import copy
import json
import unittest
from dataclasses import replace
from datetime import datetime
from pathlib import Path
from typing import Any

from cryptography.hazmat.primitives.asymmetric import ec

from harness.biometric_contract import (Applicability, Distance, Lifecycle, ScopeEvidence,
    UseEvidence, UseUnit, Verifier, active_biometric_rows, screen_scope,
    validate_distinctness, validate_use)
from harness.legal_paragraphs import MANIFEST, check_paragraph, verify
from tests.tag import level
from wga.witness.hash import public, sign


class BiometricContractTests(unittest.TestCase):
    @level("L0")
    def test_unassessed_does_not_activate_biometric_minima_or_prove_exemption(self) -> None:
        self.assertEqual(active_biometric_rows(Applicability.UNASSESSED), ())
        self.assertEqual(active_biometric_rows(Applicability.OUTSIDE_1_A), ())
        self.assertEqual(active_biometric_rows(Applicability.ANNEX_III_1_A), tuple("12(3)(" + c + ")" for c in "abcd"))
        with self.assertRaises(ValueError):
            active_biometric_rows(None)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            active_biometric_rows("ANNEX_III_1_A")  # type: ignore[arg-type]

    @level("L0")
    def test_unknown_active_involvement_or_distance_blocks_assessed_screening(self) -> None:
        evidence = ScopeEvidence(True, False, False, Distance.DISTANT, "urn:assessment:camera")
        cases = (("identification", replace(evidence, identification=None)),
            ("sole_purpose_verification", replace(evidence, sole_purpose_verification=None)),
            ("active_involvement", replace(evidence, active_involvement=None)),
            ("distance", replace(evidence, distance=None)))
        for field, incomplete in cases:
            with self.subTest(field=field), self.assertRaises(ValueError):
                screen_scope(incomplete)
        with self.assertRaises(ValueError):
            screen_scope(replace(evidence, assessment_ref=""))

    @level("L0")
    def test_passive_camera_active_upload_and_phone_unlock_have_different_screening(self) -> None:
        camera = ScopeEvidence(True, False, False, Distance.DISTANT, "urn:assessment:camera")
        self.assertEqual(screen_scope(camera), Applicability.ANNEX_III_1_A)
        # A known near distance is not a legal exclusion in 'typically at a distance'.
        self.assertEqual(screen_scope(replace(camera, distance=Distance.NEAR)), Applicability.ANNEX_III_1_A)
        upload = replace(camera, active_involvement=True)
        self.assertEqual(screen_scope(upload), Applicability.OUTSIDE_1_A)
        phone = ScopeEvidence(False, True, True, Distance.NEAR, "urn:assessment:phone")
        self.assertEqual(screen_scope(phone), Applicability.OUTSIDE_1_A)
        with self.assertRaises(ValueError):
            screen_scope(replace(phone, identification=True))

    @level("L0")
    def test_use_end_before_start_rejected_across_offsets(self) -> None:
        use = UseEvidence("urn:use:1", UseUnit.DETECTION, Lifecycle.INDIVIDUAL_SEARCH,
            "2026-12-19T12:00:00+04:00", "2026-12-19T08:01:00Z", "urn:assessment:boundary")
        validate_use(use)
        with self.assertRaisesRegex(ValueError, "precedes"):
            validate_use(replace(use, use_end="2026-12-19T07:59:59Z"))
        for invalid in ("2026-12-19T08:01:00", "2026-12-19", ""):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                validate_use(replace(use, use_end=invalid))

    @level("L0")
    def test_use_units_require_their_documented_lifecycle_boundaries(self) -> None:
        use = UseEvidence("urn:use:1", UseUnit.DETECTION, Lifecycle.INDIVIDUAL_SEARCH,
            "2026-12-19T08:00:00Z", "2026-12-19T08:01:00Z", "urn:assessment:boundary")
        pairs = ((UseUnit.DETECTION, Lifecycle.INDIVIDUAL_SEARCH),
            (UseUnit.SESSION, Lifecycle.BOUNDED_SESSION),
            (UseUnit.OPERATING_WINDOW, Lifecycle.CONTINUOUS_OPERATION))
        for unit, lifecycle in pairs:
            validate_use(replace(use, unit=unit, lifecycle=lifecycle))
        with self.assertRaises(ValueError):
            validate_use(replace(use, lifecycle=Lifecycle.CONTINUOUS_OPERATION))
        with self.assertRaises(ValueError):
            validate_use(replace(use, boundary_assessment_ref=""))

    def assertion_fixture(self) -> tuple[tuple[Verifier, ...], dict[str, Any], ec.EllipticCurvePrivateKey]:
        key = ec.generate_private_key(ec.SECP256R1())
        verifiers = (Verifier("urn:person:a", "urn:verification:a"), Verifier("urn:person:b", "urn:verification:b"))
        body = {"issuer_ref": "urn:resolver:identity", "use_ref": "urn:use:1",
            "persons": [{"person_ref": "urn:person:a", "subject_token": "scoped-person-a"},
                {"person_ref": "urn:person:b", "subject_token": "scoped-person-b"}],
            "identity_resolution_method_ref": "urn:method:identity",
            "issued_at": "2026-12-19T08:00:00Z", "expires_at": "2026-12-19T09:00:00Z"}
        return verifiers, body, key

    @level("L0")
    def test_distinctness_requires_signed_resolution_not_two_opaque_refs(self) -> None:
        refs, body, key = self.assertion_fixture()
        roots = {"urn:resolver:identity": public(key)}
        now = datetime.fromisoformat("2026-12-19T08:30:00Z")
        self.assertEqual(validate_distinctness(refs, sign(body, key), "urn:use:1", roots, now), 2)
        body["persons"][1]["subject_token"] = body["persons"][0]["subject_token"]
        with self.assertRaisesRegex(ValueError, "aliases"):
            validate_distinctness(refs, sign(body, key), "urn:use:1", roots, now)
        with self.assertRaises(ValueError):
            validate_distinctness(refs, {}, "urn:use:1", roots, now)

    @level("L0")
    def test_distinctness_rejects_forgery_stale_assertion_and_different_context(self) -> None:
        refs, body, key = self.assertion_fixture()
        roots = {"urn:resolver:identity": public(key)}
        now = datetime.fromisoformat("2026-12-19T08:30:00Z")
        impostor = ec.generate_private_key(ec.SECP256R1())
        with self.assertRaisesRegex(ValueError, "signature"):
            validate_distinctness(refs, sign(body, impostor), "urn:use:1", roots, now)
        with self.assertRaisesRegex(ValueError, "another use"):
            validate_distinctness(refs, sign(body, key), "urn:use:2", roots, now)
        with self.assertRaisesRegex(ValueError, "validity"):
            validate_distinctness(refs, sign(body, key), "urn:use:1", roots, datetime.fromisoformat(body["expires_at"]))
        tampered = sign(body, key)
        tampered["persons"][1]["subject_token"] = "tampered"
        with self.assertRaisesRegex(ValueError, "signature"):
            validate_distinctness(refs, tampered, "urn:use:1", roots, now)

    @level("L0")
    def test_distinctness_rejects_incomplete_or_duplicated_verifier_sets(self) -> None:
        refs, body, key = self.assertion_fixture()
        roots = {"urn:resolver:identity": public(key)}
        now = datetime.fromisoformat("2026-12-19T08:30:00Z")
        for wrong in (refs[:1], (refs[0], refs[0]), (refs[0], replace(refs[1], person_ref="urn:person:c"))):
            with self.subTest(refs=wrong), self.assertRaises(ValueError):
                validate_distinctness(wrong, sign(body, key), "urn:use:1", roots, now)
        duplicate = copy.deepcopy(body)
        duplicate["persons"][1]["person_ref"] = duplicate["persons"][0]["person_ref"]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_distinctness(refs, sign(duplicate, key), "urn:use:1", roots, now)

    @level("L0")
    def test_paragraph_pins_resolve_without_relying_on_line_numbers(self) -> None:
        pins = json.loads(Path(MANIFEST).read_bytes())["paragraphs"]
        self.assertEqual(verify(Path.cwd()), len(pins))
        row = next(pin for pin in pins if pin["citation"] == "3(41)" and "service" in pin["path"])
        text = Path(row["path"]).read_text(encoding="utf-8")
        check_paragraph("new boilerplate\n\n" + text, row)
        check_paragraph(text.replace("typically at a distance", "typically\n at a distance"), row)
        with self.assertRaisesRegex(ValueError, "changed"):
            check_paragraph(text.replace("without their active involvement", "with their active involvement"), row)
        changed_pin = {**row, "paragraph_sha256": "0" * 64}
        with self.assertRaisesRegex(ValueError, "digest"):
            check_paragraph(text, changed_pin)
