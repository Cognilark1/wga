"""Offline checks for proposed evidence, not a deployed biometric/legal classifier."""

import re
from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum
from typing import Any

from wga.witness.hash import valid_signature


class Applicability(StrEnum):
    ANNEX_III_1_A = "ANNEX_III_1_A"
    OUTSIDE_1_A = "OUTSIDE_1_A"
    UNASSESSED = "UNASSESSED"


class Distance(StrEnum):
    NEAR = "NEAR"
    DISTANT = "DISTANT"


@dataclass(frozen=True)
class ScopeEvidence:
    identification: bool | None
    sole_purpose_verification: bool | None
    active_involvement: bool | None
    distance: Distance | None
    assessment_ref: str


def uri(value: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z][A-Za-z0-9+.-]*:\S+", value))


def screen_scope(evidence: ScopeEvidence) -> Applicability:
    """Screen an evidenced event; legality and Article 6 assessment remain external."""
    if any(type(value) is not bool for value in (evidence.identification,
            evidence.sole_purpose_verification, evidence.active_involvement)):
        raise ValueError("missing identification/verification/active-involvement evidence")
    if not isinstance(evidence.distance, Distance) or not uri(evidence.assessment_ref):
        raise ValueError("missing distance context or assessment reference")
    if evidence.identification and evidence.sole_purpose_verification:
        raise ValueError("inconsistent identification and sole-purpose verification")
    if evidence.sole_purpose_verification or not evidence.identification or evidence.active_involvement:
        return Applicability.OUTSIDE_1_A
    # 'Typically at a distance' does not make known NEAR an exclusion.
    return Applicability.ANNEX_III_1_A


def active_biometric_rows(applicability: Applicability) -> tuple[str, ...]:
    if not isinstance(applicability, Applicability):
        raise ValueError("non-null assessed applicability required")
    return tuple("12(3)(" + letter + ")" for letter in "abcd") if applicability == Applicability.ANNEX_III_1_A else ()


class UseUnit(StrEnum):
    DETECTION = "DETECTION"
    SESSION = "SESSION"
    OPERATING_WINDOW = "OPERATING_WINDOW"


class Lifecycle(StrEnum):
    INDIVIDUAL_SEARCH = "INDIVIDUAL_SEARCH"
    BOUNDED_SESSION = "BOUNDED_SESSION"
    CONTINUOUS_OPERATION = "CONTINUOUS_OPERATION"


def timestamp(value: str) -> datetime:
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:\d{2})", value):
        raise ValueError("RFC 3339 timestamp with explicit offset required")
    return datetime.fromisoformat(value)


@dataclass(frozen=True)
class UseEvidence:
    use_ref: str
    unit: UseUnit
    lifecycle: Lifecycle
    use_start: str
    use_end: str
    boundary_assessment_ref: str


def validate_use(use: UseEvidence) -> None:
    units = {Lifecycle.INDIVIDUAL_SEARCH: UseUnit.DETECTION,
        Lifecycle.BOUNDED_SESSION: UseUnit.SESSION,
        Lifecycle.CONTINUOUS_OPERATION: UseUnit.OPERATING_WINDOW}
    if not isinstance(use.lifecycle, Lifecycle) or not isinstance(use.unit, UseUnit) or units[use.lifecycle] != use.unit:
        raise ValueError("use unit inconsistent with documented lifecycle")
    if not uri(use.use_ref) or not uri(use.boundary_assessment_ref):
        raise ValueError("use and boundary assessment references required")
    if timestamp(use.use_end) < timestamp(use.use_start):
        raise ValueError("use_end precedes use_start")


@dataclass(frozen=True)
class Verifier:
    person_ref: str
    verification_receipt_ref: str


def validate_distinctness(verifiers: tuple[Verifier, ...], assertion: dict[str, Any],
        use_ref: str, trusted_resolvers: Mapping[str, str], now: datetime) -> int:
    """Check a signed resolver attestation; resolver identity truth stays a risk."""
    issuer = assertion.get("issuer_ref")
    if not isinstance(issuer, str) or issuer not in trusted_resolvers or not valid_signature(assertion, trusted_resolvers[issuer]):
        raise ValueError("distinctness assertion issuer/signature not trusted")
    if now.tzinfo is None or now.utcoffset() is None:
        raise ValueError("aware verification time required")
    if not uri(use_ref) or assertion.get("use_ref") != use_ref:
        raise ValueError("distinctness assertion bound to another use")
    method = assertion.get("identity_resolution_method_ref")
    if not isinstance(method, str) or not uri(method):
        raise ValueError("identity-resolution method reference required")
    issued, expires = assertion.get("issued_at"), assertion.get("expires_at")
    if not isinstance(issued, str) or not isinstance(expires, str) or not timestamp(issued) <= now < timestamp(expires):
        raise ValueError("distinctness assertion outside validity interval")
    refs = [verifier.person_ref for verifier in verifiers]
    if len(refs) < 2 or len(set(refs)) != len(refs) or any(not uri(verifier.person_ref)
            or not uri(verifier.verification_receipt_ref) for verifier in verifiers):
        raise ValueError("at least two resolvable verifier references required")
    persons = assertion.get("persons")
    if not isinstance(persons, list) or len(persons) != len(refs):
        raise ValueError("assertion person set incomplete")
    resolved: dict[str, str] = {}
    for person in persons:
        if not isinstance(person, dict) or not isinstance(person.get("person_ref"), str) or not isinstance(person.get("subject_token"), str):
            raise ValueError("invalid person resolution")
        ref, token = person["person_ref"], person["subject_token"]
        if ref in resolved or not token:
            raise ValueError("duplicate reference or empty subject token")
        resolved[ref] = token
    if set(resolved) != set(refs) or len(set(resolved.values())) != len(refs):
        raise ValueError("aliases or mismatched verifier set")
    return len(refs)
