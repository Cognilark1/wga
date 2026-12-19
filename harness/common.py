"""Shared packet, trust, closure and barrier for every comparison adapter."""

import json
import uuid
import hashlib
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from collections.abc import Callable

from cryptography.hazmat.primitives.asymmetric import ec

from harness.schema import shape_errors
from wga.witness.hash import canonical, digest, public, sign, valid_signature
from wga.witness.resolver import PREDICATE, appraise

MINIMA = {
    "voice": ("w_mic_consent", "w_ttft_budget", "w_bargein_policy", "w_asr_version"),
    "rag": ("w_retrieval_freshness", "w_index_version", "w_freshness_bound", "w_chunk_provenance"),
    "code": ("w_repo_commit", "w_diff_scope", "w_build_hash", "w_test_run"),
    "browser": ("w_origin", "w_dom_snapshot", "w_credential_scope"),
    "fleet": ("w_concurrency_lease", "w_cost_envelope", "w_quota_ref"),
    "regulated": ("w_human_signoff", "w_modelcard_version", "w_jurisdiction", "w_retention_class"),
}


@dataclass(frozen=True)
class Fixture:
    snapshot_bytes: bytes
    operator_key: ec.EllipticCurvePrivateKey
    anchor_key: ec.EllipticCurvePrivateKey

    def snapshot(self) -> dict[str, Any]:
        return dict(json.loads(self.snapshot_bytes))


def fixture(domain: str, condition: str = "valid", variant: int = 0) -> Fixture:
    operator = ec.generate_private_key(ec.SECP256R1())
    anchor = ec.generate_private_key(ec.SECP256R1())
    profile = {"domain": domain, "minimum": list(MINIMA[domain])}
    policy = {"cedar": PREDICATE, "limit": 100, "independence_minimum": 3,
        "opa_sha256": hashlib.sha256((Path(__file__).parent / "policy.rego").read_bytes()).hexdigest(),
        "economic_source": "synthetic fixed USD scenario; not customer prices"}
    request = {"request_id": domain + ":" + condition, "nonce": str(uuid.uuid4()),
        "resolution_id": str(uuid.uuid4())}
    evidence = {}
    roots = {}
    now = 1800000000
    for position, identifier in enumerate(profile["minimum"]):
        if condition in ("missing_priced", "missing_unpriced") and position == 0:
            continue
        key = ec.generate_private_key(ec.SECP256R1())
        origin = "origin-0" if condition == "correlated" else "origin-" + str(position)
        mint = "operator" if position == 0 else "third_party"
        key_id = "resolver-" + str(position)
        uri = "https://resolver.example.test/" + key_id
        roots[key_id] = {"pem": public(key), "origin": origin, "mint_by": mint, "resolver_uri": uri}
        payload = {**request, "witness_id": identifier, "origin": origin, "key_id": key_id,
            "resolver_uri": uri, "mint_by": mint, "value": 999999 if condition == "invalid" and position == 0 else (variant + position) % 100 + 1,
            "issued_at_s": now - 1, "expires_at_s": now - 1 if condition == "stale" else now + 60,
            "policy_digest": digest(policy), "profile_digest": digest(profile)}
        evidence[identifier] = sign(payload, key)
    costs = None if condition == "missing_unpriced" else {"settle_micro_usd": 1000,
        "rework_micro_usd": 100, "admit_expected_micro_usd": 50000, "deny_expected_micro_usd": 25000,
        "execution_micro_usd": 100, "settle_ms": 20, "human": 0,
        "source": "synthetic fixed USD scenario; not measured financial cost"}
    snapshot = {"request": request, "profile": profile, "policy": policy, "evidence": evidence,
        "resolver_keys": roots, "operator_pem": public(operator), "anchor_pem": public(anchor),
        "anchor_authority": "fixture-external-origin", "origin_edges": [], "appraisal_at_s": now, "action_at_s": now,
        "costs": costs, "fixture_condition": condition,
        "trust_scope": "Synthetic signed authority model, not live SPIFFE/TSA/SCITT"}
    return Fixture(canonical(snapshot), operator, anchor)


def decision_input(snapshot: dict[str, Any], appraisal: dict[str, Any]) -> dict[str, Any]:
    reason = "E_WITNESS_INVALID" if appraisal["invalid"] else "E_INDEPENDENCE_LOW" if appraisal["missing"] == ["w_independence"] else "E_WITNESS_UNRESOLVABLE"
    result = {"missing": appraisal["missing"], "reason_code": reason, "costs": snapshot["costs"]}
    if "repair_options" in snapshot:
        result["repair_options"] = snapshot["repair_options"]
    return result


def declared_costs(snapshot: dict[str, Any], decision: dict[str, Any]) -> Any:
    """Bind the declared route to an offered price; optimality belongs to replay."""
    choice = decision.get("repair_choice")
    if choice is None:
        return snapshot["costs"]
    options = [option for option in snapshot["repair_options"] if option["choice"] == choice]
    if len(options) != 1:
        raise ValueError("repair choice is not a unique offered path")
    return options[0]


def economic_digest(snapshot: dict[str, Any]) -> str:
    return digest({"costs": snapshot["costs"], "repair_options": snapshot["repair_options"]}) if "repair_options" in snapshot else digest(snapshot["costs"])


def make_packet(sample: Fixture, decision: dict[str, Any], appraisal: dict[str, Any]) -> dict[str, Any]:
    snapshot = sample.snapshot()
    record = {"record_id": str(uuid.uuid4()), "timestamp": "2027-01-15T08:00:00Z",
        "agent_id": "urn:agent:wga-fixture", "agent_version": "0.1.0", "session_id": str(uuid.uuid4()),
        "principal": {"principal_type": "service", "principal_id": "urn:principal:fixture",
            "authority_ref": "urn:grant:fixture"}, "action_type": "decision",
        "action_detail": {"decision_type": decision["decision"].lower(), "wga_ext": {
            **decision, "request": snapshot["request"], "domain": snapshot["profile"]["domain"],
            "witness_set": sorted(appraisal["hashes"]), "witness_hashes": appraisal["hashes"],
            "witness_valid": appraisal["flags"], "resolver_refs": appraisal["refs"],
            "witness_mint": {k: v["mint_by"] for k, v in snapshot["evidence"].items()},
            "witness_ttl": {k: v["expires_at_s"] for k, v in snapshot["evidence"].items()},
            "policy_digest": digest(snapshot["policy"]), "profile_digest": digest(snapshot["profile"]),
            "independence_k": appraisal["independence_k"], "settle_cost": settlement(declared_costs(snapshot, decision)),
            "costs_digest": economic_digest(snapshot),
            "barrier_token": digest(snapshot["request"]), "falsifier": "MISMATCH_ON_REDERIVATION"}},
        "outcome": {"ADMIT": "success", "DEFER": "escalated", "DENY": "denied"}[decision["decision"]],
        "trust_level": "L1", "parent_record_id": None, "prev_hash": None, "record_phase": "pre_execution"}
    return repack(record, sample)


def settlement(costs: Any) -> dict[str, Any]:
    if costs is None:
        return {"ms": None, "usd": None, "human": None}
    return {"ms": costs["settle_ms"], "usd": costs["settle_micro_usd"] / 1e6, "human": costs["human"]}


def repack(record: dict[str, Any], sample: Fixture) -> dict[str, Any]:
    """Operator may re-sign; test authority honestly attests to any committed bytes."""
    signed = sign(record, sample.operator_key)
    anchor = sign({"authority": sample.snapshot()["anchor_authority"], "record_digest": digest(signed),
        "timestamp_s": sample.snapshot()["action_at_s"], "kind": "synthetic-signature-anchor"}, sample.anchor_key)
    return {"record": signed, "anchor": anchor}


def comparison_at(site: str, observed: Any, expected: Any, relation: str = "canonical") -> bool:
    """Preserve comparison semantics; expose a per-site mutation seam."""
    if relation == "canonical":
        return canonical(observed) == canonical(expected)
    if relation == "python":
        return bool(observed == expected)
    if relation == "identity":
        return observed is expected
    if relation == "distinct":
        return bool(observed != expected)
    raise ValueError("unknown comparison relation: " + site)


def authenticate(packet: dict[str, Any], snapshot: dict[str, Any]) -> None:
    record, anchor = packet["record"], packet["anchor"]
    if shape_errors(record) or not valid_signature(record, snapshot["operator_pem"]):
        raise ValueError("record shape/signature")
    if not valid_signature(anchor, snapshot["anchor_pem"]) or not comparison_at("binding.anchor.authority", anchor["authority"], snapshot["anchor_authority"], "python"):
        raise ValueError("external anchor signature/authority")
    if not comparison_at("binding.anchor.record_digest", anchor["record_digest"], digest(record), "python") or not comparison_at("binding.anchor.timestamp_s", anchor["timestamp_s"], snapshot["action_at_s"], "python"):
        raise ValueError("external anchor binding/time")


def shared_binding(packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:
    authenticate(packet, snapshot)
    record = packet["record"]
    ext = record["action_detail"]["wga_ext"]
    appraisal = appraise(snapshot)
    checks = {"request": snapshot["request"], "domain": snapshot["profile"]["domain"],
        "witness_set": sorted(appraisal["hashes"]), "witness_hashes": appraisal["hashes"],
        "resolver_refs": appraisal["refs"], "policy_digest": digest(snapshot["policy"]),
        "profile_digest": digest(snapshot["profile"]), "independence_k": appraisal["independence_k"],
        "witness_valid": appraisal["flags"], "settle_cost": settlement(declared_costs(snapshot, ext)),
        "costs_digest": economic_digest(snapshot),
        "witness_mint": {k: v["mint_by"] for k, v in snapshot["evidence"].items()},
        "witness_ttl": {k: v["expires_at_s"] for k, v in snapshot["evidence"].items()},
        "barrier_token": digest(snapshot["request"]), "falsifier": "MISMATCH_ON_REDERIVATION"}
    for key, value in checks.items():
        if not comparison_at("binding." + key, ext.get(key), value):
            raise ValueError("evidence/snapshot binding: " + key)
    if not comparison_at("binding.parent_record_id", record["parent_record_id"], None, "identity") or not comparison_at("binding.prev_hash", record["prev_hash"], None, "identity"):
        raise ValueError("standalone fixture parent differs")
    if not comparison_at("binding.action_type", record["action_type"], "decision", "python") or not comparison_at("binding.record_phase", record["record_phase"], "pre_execution", "python"):
        raise ValueError("action/phase differs")
    if not comparison_at("binding.outcome", record["outcome"], {"ADMIT": "success", "DEFER": "escalated", "DENY": "denied"}.get(ext["decision"]), "python"):
        raise ValueError("outcome differs from enforcement decision")
    return appraisal


def control_origin_appraisal(snapshot: dict[str, Any]) -> None:
    if "anchor_control" in snapshot:
        control = snapshot["anchor_control"]
        if not comparison_at("origin.actual_origin", control["actual_origin"], control["operator_origin"], "distinct"):
            raise ValueError("anchor authority is under operator control")


def closure(packet: dict[str, Any], snapshot: dict[str, Any]) -> dict[str, Any]:
    appraisal = shared_binding(packet, snapshot)
    control_origin_appraisal(snapshot)
    return appraisal


def audit_record(packet: Any, snapshot: Any,
        replay: Callable[[dict[str, Any], dict[str, Any]], dict[str, Any]],
        extra_binding: Callable[[dict[str, Any], dict[str, Any]], None] | None = None) -> dict[str, Any]:
    """The actual rejecting stage, not a reconstruction from the attack label."""
    check = "shared_closure_binding"
    reached = False
    try:
        appraisal = shared_binding(packet, snapshot)
        if extra_binding is not None:
            extra_binding(packet, snapshot)
        check = "control_origin_appraisal"
        control_origin_appraisal(snapshot)
        check = "semantic_rederivation"
        reached = True
        expected = replay(snapshot, appraisal)
        ext = packet["record"]["action_detail"]["wga_ext"]
        for key in sorted(expected):
            if key not in ext or not comparison_at("semantic." + key, ext[key], expected[key]):
                raise ValueError("stored/derived decision field: " + key)
        return {"verdict": "STALE" if appraisal["stale"] else "VERIFIED",
            "first_failing_check": None, "first_failing_field": None, "semantic_stage_reached": True}
    except (ValueError, KeyError, TypeError, OverflowError, AttributeError, IndexError, RecursionError) as exc:
        return {"verdict": "MISMATCH", "first_failing_check": check,
            "first_failing_field": str(exc), "semantic_stage_reached": reached}


class Barrier:
    def __init__(self) -> None:
        self.used: set[str] = set()
        self.executions = 0

    def execute(self, packet: dict[str, Any], snapshot: dict[str, Any], verified: bool) -> bool:
        appraisal = closure(packet, snapshot)
        ext = packet["record"]["action_detail"]["wga_ext"]
        token = ext["barrier_token"]
        if (not verified or ext["decision"] != "ADMIT" or token in self.used or appraisal["missing"]
                or appraisal["stale"] or ext.get("reason_code") is not None or ext.get("missing_witness") != []
                or ext.get("break_even_holds") is not False):
            return False
        self.used.add(token)
        self.executions += 1
        return True
