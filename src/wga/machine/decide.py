"""Pure completeness and expected-cost repair for the frozen fixture contract."""

from typing import Any


def decide(value: dict[str, Any]) -> dict[str, Any]:
    missing = value["missing"]
    if not missing:
        return {"decision": "ADMIT", "reason_code": None, "missing_witness": [], "break_even_holds": False}
    costs = value["costs"]
    required = ("settle_micro_usd", "rework_micro_usd", "admit_expected_micro_usd", "deny_expected_micro_usd")
    known = isinstance(costs, dict) and all(type(costs.get(k)) is int and costs[k] >= 0 for k in required)
    favorable = known and costs["settle_micro_usd"] + costs["rework_micro_usd"] < min(
        costs["admit_expected_micro_usd"], costs["deny_expected_micro_usd"])
    return {"decision": "DEFER" if favorable else "DENY", "reason_code": value["reason_code"],
        "missing_witness": list(missing), "break_even_holds": bool(favorable)}
