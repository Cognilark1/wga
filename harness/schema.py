"""AAT-11 inherited shape check, separate from signature/session conformance."""

from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

UUID4 = {"type": "string", "pattern": "^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$"}
FIELDS = {
    "record_id": UUID4, "timestamp": {"type": "string", "format": "date-time"},
    "agent_id": {"type": "string", "format": "uri"}, "agent_version": {"type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"},
    "session_id": UUID4, "action_type": {"enum": ["tool_call", "tool_response", "decision", "delegation", "escalation", "error", "lifecycle"]},
    "principal": {"type": "object", "required": ["principal_type", "principal_id", "authority_ref"],
        "properties": {"principal_type": {"enum": ["human", "organization", "service", "agent"]},
            "principal_id": {"type": "string", "format": "uri"}, "authority_ref": {"type": ["string", "null"]}}},
    "action_detail": {"type": "object"}, "outcome": {"enum": ["success", "failure", "timeout", "denied", "escalated"]},
    "trust_level": {"enum": ["L0", "L1", "L2", "L3", "L4"]},
    "parent_record_id": {"anyOf": [UUID4, {"type": "null"}]},
    "prev_hash": {"anyOf": [{"type": "string", "pattern": "^[a-f0-9]{64}$"}, {"type": "null"}]},
    "record_phase": {"enum": ["pre_execution", "post_execution", "concurrent"]},
    "signature": {"type": "string", "minLength": 1},
}
SCHEMA: dict[str, Any] = {"$schema": "https://json-schema.org/draft/2020-12/schema", "type": "object",
    "required": [k for k in FIELDS if k != "signature"], "properties": FIELDS,
    "allOf": [{"if": {"properties": {"action_type": {"const": "decision"}}},
        "then": {"properties": {"action_detail": {"required": ["decision_type"],
            "properties": {"decision_type": {"type": "string"}}}}}}]}
VALIDATOR = Draft202012Validator(SCHEMA, format_checker=FormatChecker())


def shape_errors(record: Any) -> list[str]:
    return sorted(error.json_path + ": " + error.message for error in VALIDATOR.iter_errors(record))
