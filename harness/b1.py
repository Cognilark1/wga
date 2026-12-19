"""Real OPA bound-log baseline, built before the WGA candidate."""

from typing import Any

from harness.common import Fixture, audit_record, decision_input, make_packet
from harness.opa import Opa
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
        return str(self.audit_report(packet, snapshot)["verdict"])

    def audit_report(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:
        return audit_record(packet, snapshot, lambda snap, appraisal:
            self.opa.evaluate(decision_input(snap, appraisal), snap["policy"]["opa_sha256"]))
