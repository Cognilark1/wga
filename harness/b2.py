"""AAT-shaped comparison adapter with no costed repair policy."""

from typing import Any

from harness.aat import attach_completeness, verify_completeness
from harness.common import Fixture, closure, make_packet
from wga.witness.hash import canonical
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
        try:
            appraisal = closure(packet, snapshot)
            verify_completeness(packet, snapshot)
            ext = packet["record"]["action_detail"]["wga_ext"]
            if any(k not in ext or canonical(ext[k]) != canonical(v) for k, v in decision(appraisal).items()):
                return "MISMATCH"
            return "STALE" if appraisal["stale"] else "VERIFIED"
        except (ValueError, KeyError, TypeError, OverflowError):
            return "MISMATCH"
