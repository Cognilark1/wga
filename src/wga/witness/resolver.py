"""Pure appraisal against an independently supplied, sealed test snapshot."""

import itertools
from typing import Any

import cedarpy

from wga.witness.hash import digest, valid_signature

PREDICATE = 'permit(principal, action, resource) when { context.value >= 0 && context.value <= context.limit };'


def independence(origins: set[str], edges: list[list[str]]) -> int:
    """Exact for the bounded fixtures (six origins maximum); no guessed maximum."""
    if len(origins) > 6:
        raise ValueError("fixture appraisal supports at most six origins")
    conflicts = {frozenset(edge) for edge in edges}
    ordered = sorted(origins)
    for size in range(len(ordered), -1, -1):
        for subset in itertools.combinations(ordered, size):
            if all(frozenset(pair) not in conflicts for pair in itertools.combinations(subset, 2)):
                return size
    return 0


def appraise(snapshot: dict[str, Any]) -> dict[str, Any]:
    valid: list[str] = []
    invalid: list[str] = []
    stale: list[str] = []
    origins: set[str] = set()
    hashes: dict[str, str] = {}
    refs: dict[str, str] = {}
    flags: dict[str, bool] = {}
    request = snapshot["request"]
    if snapshot["appraisal_at_s"] < snapshot["action_at_s"]:
        raise ValueError("audit appraisal predates action")
    for identifier, payload in sorted(snapshot["evidence"].items()):
        hashes[identifier] = digest(payload)
        refs[identifier] = payload["resolver_uri"]
        key = snapshot["resolver_keys"].get(payload["key_id"])
        good = bool(key and valid_signature(payload, key["pem"]))
        good = good and all(payload.get(k) == request[k] for k in ("request_id", "nonce", "resolution_id"))
        good = good and payload.get("policy_digest") == digest(snapshot["policy"])
        good = good and payload.get("profile_digest") == digest(snapshot["profile"])
        good = good and payload.get("witness_id") == identifier
        good = good and key is not None and payload.get("origin") == key["origin"]
        good = good and key is not None and payload.get("mint_by") == key["mint_by"]
        good = good and key is not None and payload.get("resolver_uri") == key["resolver_uri"]
        value, limit = payload.get("value"), snapshot["policy"]["limit"]
        good = good and type(value) is int and type(limit) is int
        if good:
            evaluation = cedarpy.is_authorized({"principal": 'User::"resolver"',
                "action": 'Action::"validate"', "resource": 'Witness::"item"',
                "context": {"value": value, "limit": limit}}, snapshot["policy"]["cedar"], [])
            good = bool(evaluation.allowed)
        expired = payload["expires_at_s"] < snapshot["appraisal_at_s"] or payload["issued_at_s"] > snapshot["appraisal_at_s"]
        expired_at_action = payload["expires_at_s"] < snapshot["action_at_s"] or payload["issued_at_s"] > snapshot["action_at_s"]
        if expired:
            stale.append(identifier)
        if expired_at_action:
            good = False
        flags[identifier] = good
        if good:
            valid.append(identifier)
            origins.add(key["origin"])
        else:
            invalid.append(identifier)
    minimum = set(snapshot["profile"]["minimum"])
    missing = sorted((minimum - set(valid)) | set(invalid))
    k = independence(origins, snapshot["origin_edges"])
    if not missing and k < snapshot["policy"]["independence_minimum"]:
        missing = ["w_independence"]
    return {"valid": valid, "invalid": invalid, "stale": stale, "missing": missing,
        "hashes": hashes, "refs": refs, "flags": flags, "independence_k": k}
