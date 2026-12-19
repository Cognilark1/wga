"""Bounded X1-X8 checks; costs/hazards are explicit synthetic fixtures."""

import argparse
import copy
import json
import random
from pathlib import Path
from typing import Any

from harness.b0 import WgaCandidate
from harness.common import MINIMA, fixture
from wga.machine.decide import decide
from wga.witness.resolver import appraise


def run() -> dict[str, Any]:
    rng = random.Random(20261219)
    violations = 0
    for _ in range(10000):
        minimum = frozenset(rng.sample(range(32), rng.randrange(1, 12)))
        before = minimum | frozenset(rng.sample(range(32), rng.randrange(32)))
        after = before | frozenset(rng.sample(range(32), rng.randrange(32)))
        a = decide({"missing": sorted(minimum - before), "costs": None})
        b = decide({"missing": sorted(minimum - after), "costs": None})
        violations += a["decision"] == "ADMIT" and b["decision"] != "ADMIT"
    candidate = WgaCandidate()
    valid = fixture("voice")
    junk = fixture("voice", "invalid")
    valid_decision = candidate.create(valid)["record"]["action_detail"]["wga_ext"]["decision"]
    invalid_decision = candidate.create(junk)["record"]["action_detail"]["wga_ext"]["decision"]
    sensitivity = []
    for loss in (500, 1100, 50000):
        value = {"missing": ["w_x"], "reason_code": "E_WITNESS_UNRESOLVABLE", "costs": {
            "settle_micro_usd": 1000, "rework_micro_usd": 100,
            "admit_expected_micro_usd": loss, "deny_expected_micro_usd": 25000}}
        sensitivity.append({"admit_expected_micro_usd": loss, **decide(value)})
    forged_resolver = valid.snapshot()
    key_id = next(iter(forged_resolver["resolver_keys"]))
    forged_resolver["resolver_keys"][key_id]["pem"] = fixture("voice").snapshot()["operator_pem"]
    forged_mint = valid.snapshot()
    forged_mint["resolver_keys"][key_id]["mint_by"] = "hardware"
    packet = candidate.create(valid)
    original_packet = copy.deepcopy(packet)
    later = valid.snapshot()
    later["appraisal_at_s"] += 120
    transfers = {}
    for domain in MINIMA:
        sample = fixture(domain)
        transfers[domain] = candidate.derive(candidate.create(sample), sample.snapshot())
    report = {
        "X1": {"sets": 10000, "demotions": violations, "scope": "Valid non-denying subset algebra under fixed minima; not evidence/policy novelty."},
        "X2": {"valid": valid_decision, "junk_ttft_999999": invalid_decision},
        "X3": {"unit": "synthetic micro-USD expected costs", "sensitivity": sensitivity},
        "X4": {"one_origin_k": appraise(fixture("voice", "correlated").snapshot())["independence_k"],
            "distinct_origins_k": appraise(valid.snapshot())["independence_k"]},
        "X5": {"wrong_pinned_key_invalid": bool(appraise(forged_resolver)["invalid"])},
        "X6": {"wrong_mint_authority_invalid": bool(appraise(forged_mint)["invalid"])},
        "X7": {"before": candidate.derive(packet, valid.snapshot()), "after": candidate.derive(packet, later),
            "record_unchanged": packet == original_packet},
        "X8": {"profiles": transfers, "scope": "Six named synthetic fixtures sharing one numeric Cedar predicate, not domain calibration."},
        "X9": {"status": "NOT_RUN", "required_requests": 30000, "required_rps": 50, "required_seconds": 600,
            "reason": "Separate load/conformance phase; the tournament is not this load experiment."},
    }
    if violations or valid_decision != "ADMIT" or invalid_decision == "ADMIT":
        raise ValueError("X1/X2 failed")
    if [x["decision"] for x in sensitivity] != ["DENY", "DENY", "DEFER"]:
        raise ValueError("X3 failed")
    if report["X4"]["one_origin_k"] != 1 or not report["X5"]["wrong_pinned_key_invalid"] or not report["X6"]["wrong_mint_authority_invalid"]:
        raise ValueError("X4-X6 failed")
    if report["X7"]["after"] != "STALE" or set(transfers.values()) != {"VERIFIED"}:
        raise ValueError("X7/X8 failed")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if args.out.exists():
        raise ValueError("refusing to overwrite recorded X-series evidence")
    report = run()
    args.out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
