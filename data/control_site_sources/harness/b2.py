"""AAT-shaped comparison adapter with no costed repair policy."""

from typing import Any

from harness.aat import attach_completeness, verify_completeness
from harness.common import Fixture, audit_record, make_packet
from wga.witness.resolver import appraise


def decision(appraisal: dict[str, Any]) -> dict[str, Any]:
    return {"decision": "DENY" if appraisal["missing"] else "ADMIT",
        "reason_code": "E_WITNESS_UNRESOLVABLE" if appraisal["missing"] else None,
        "missing_witness": appraisal["missing"], "break_even_holds": False}


class AatShape:
    name = "B2 aat_shape"

    def create(self, sample: Fixture) -> dict[str, Any]:
        appraisal = appraise(sample.snapshot())
        return attach_completeness(make_packet(sample, decision(appraisal), appraisal), sample)

    def derive(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> str:
        return str(self.audit_report(packet, snapshot)["verdict"])

    def audit_report(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:
        return audit_record(packet, snapshot, lambda snap, appraisal: decision(appraisal), verify_completeness)
