"""Real OPA bound-log baseline, built before the WGA candidate."""

from typing import Any

from harness.common import Fixture, closure, decision_input, make_packet
from harness.opa import Opa
from wga.witness.hash import canonical
from wga.witness.resolver import appraise


class OpaBoundLog:
    name = "B1 opa_bound_log"

    def __init__(self, opa: Opa) -> None:
        self.opa = opa

    def create(self, sample: Fixture) -> dict[str, Any]:
        snapshot = sample.snapshot()
        appraisal = appraise(snapshot)
        return make_packet(sample, self.opa.evaluate(decision_input(snapshot, appraisal), snapshot["policy"]["opa_sha256"]), appraisal)

    def derive(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> str:
        try:
            appraisal = closure(packet, snapshot)
            expected = self.opa.evaluate(decision_input(snapshot, appraisal), snapshot["policy"]["opa_sha256"])
            ext = packet["record"]["action_detail"]["wga_ext"]
            if any(k not in ext or canonical(ext[k]) != canonical(v) for k, v in expected.items()):
                return "MISMATCH"
            return "STALE" if appraisal["stale"] else "VERIFIED"
        except (ValueError, KeyError, TypeError, OverflowError):
            return "MISMATCH"
