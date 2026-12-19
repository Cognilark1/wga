"""Bounded WGA candidate sharing every trust and barrier mechanism with baselines."""

from typing import Any

from harness.common import Fixture, decision_input, make_packet
from wga.audit.derive import audit_report, derive
from wga.machine.decide import decide
from wga.witness.resolver import appraise


class WgaCandidate:
    name = "B0 wga"

    def create(self, sample: Fixture) -> dict[str, Any]:
        snapshot = sample.snapshot()
        appraisal = appraise(snapshot)
        return make_packet(sample, decide(decision_input(snapshot, appraisal)), appraisal)

    def derive(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> str:
        return derive(packet, snapshot)

    def audit_report(self, packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:
        return audit_report(packet, snapshot)
