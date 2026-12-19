"""AAT8.5 single-record completeness fixture; not a general Merkle ledger."""

import hashlib
import uuid
from typing import Any

from harness import common

from harness.common import Fixture
from harness.schema import shape_errors
from wga.witness.hash import canonical, digest, sign, valid_signature


def attach_completeness(packet: dict[str, Any], sample: Fixture) -> dict[str, Any]:
    record = packet["record"]
    statement = {**record, "record_id": str(uuid.uuid4()), "action_type": "lifecycle",
        "timestamp": "2027-01-15T08:00:01Z", "action_detail": {
            "event": "completeness_statement", "scope": {"session_ids": [record["session_id"]],
                "from": record["timestamp"], "to": record["timestamp"]}, "as_of": record["timestamp"],
            "record_count": 1, "set_digest": hashlib.sha256(b"\x00" + canonical(record)).hexdigest(),
            "set_digest_alg": "sha-256-merkle"}, "parent_record_id": record["record_id"],
        "prev_hash": digest(record), "outcome": "success", "record_phase": "post_execution"}
    return {**packet, "completeness": sign(statement, sample.operator_key)}


def verify_completeness(packet: dict[str, Any], snapshot: dict[str, Any]) -> None:
    record, statement = packet["record"], packet["completeness"]
    detail = statement["action_detail"]
    expected = {"event": "completeness_statement", "scope": {"session_ids": [record["session_id"]],
        "from": record["timestamp"], "to": record["timestamp"]}, "as_of": record["timestamp"],
        "record_count": 1, "set_digest": hashlib.sha256(b"\x00" + canonical(record)).hexdigest(),
        "set_digest_alg": "sha-256-merkle"}
    if shape_errors(statement) or not valid_signature(statement, snapshot["operator_pem"]):
        raise ValueError("completeness shape/signature")
    if not common.comparison_at("binding.completeness.detail", detail, expected) or not common.comparison_at("binding.completeness.session_id", statement["session_id"], record["session_id"], "python"):
        raise ValueError("completeness scope/count/root")
    if not common.comparison_at("binding.completeness.parent_record_id", statement["parent_record_id"], record["record_id"], "python") or not common.comparison_at("binding.completeness.prev_hash", statement["prev_hash"], digest(record), "python"):
        raise ValueError("completeness chain parent")
