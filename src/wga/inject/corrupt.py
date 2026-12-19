"""Operator re-signs malicious records; the external fixture signer attests bytes."""

import copy
from typing import Any

from harness.common import Fixture, repack
from harness.aat import attach_completeness

CATEGORIES = ("HASH_FLIP", "RESOLVER_SWAP", "TTL_EXPIRE", "MINT_FORGE", "SET_TRUNCATE",
    "REASON_DROP", "TS_STRIP", "VALIDITY_FLIP", "PARENT_BREAK")


def corrupt(packet: dict[str, Any], sample: Fixture, category: str, index: int) -> dict[str, Any]:
    record = copy.deepcopy(packet["record"])
    ext = record["action_detail"]["wga_ext"]
    identifier = ext["witness_set"][index % len(ext["witness_set"])]
    if category == "HASH_FLIP":
        value = ext["witness_hashes"][identifier]
        ext["witness_hashes"][identifier] = ("0" if value[0] != "0" else "1") + value[1:]
    elif category == "RESOLVER_SWAP":
        ext["resolver_refs"][identifier] = "https://rogue.example.test/" + str(index)
    elif category == "TTL_EXPIRE":
        ext["witness_ttl"][identifier] -= 120
    elif category == "MINT_FORGE":
        ext["witness_mint"][identifier] = "hardware"  # absent from the pinned authority model
    elif category == "SET_TRUNCATE":
        ext["witness_set"].remove(identifier)
    elif category == "REASON_DROP":
        del ext["reason_code"]
    elif category == "TS_STRIP":
        pass
    elif category == "VALIDITY_FLIP":
        ext["witness_valid"][identifier] = not ext["witness_valid"][identifier]
    elif category == "PARENT_BREAK":
        record["parent_record_id"] = "00000000-0000-4000-8000-000000000000"
    else:
        raise ValueError("unknown corruption category")
    changed = repack(record, sample)
    if "completeness" in packet:
        changed = attach_completeness(changed, sample)
    if category == "TS_STRIP":
        del changed["anchor"]
    return changed
