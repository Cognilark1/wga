"""Pure completeness and expected-cost repair for the frozen fixture contract."""

from typing import Any


def known(costs: Any) -> bool:
    required = ("settle_micro_usd", "rework_micro_usd", "admit_expected_micro_usd", "deny_expected_micro_usd")
    return isinstance(costs, dict) and all(type(costs.get(k)) is int and costs[k] >= 0 for k in required)


def decide(value: dict[str, Any]) -> dict[str, Any]:
    missing = value["missing"]
    if not missing:
        return {"decision": "ADMIT", "reason_code": None, "missing_witness": [], "break_even_holds": False}
    costs = value["costs"]
    extra: dict[str, Any] = {}
    if "repair_options" in value:
        options = value["repair_options"]
        if not isinstance(options, list) or not options or not all(known(o) and isinstance(o.get("choice"), str) for o in options):
            costs = None
        elif len({o["choice"] for o in options}) != len(options):
            costs = None
        else:
            costs = min(options, key=lambda o: (o["settle_micro_usd"] + o["rework_micro_usd"], o["choice"]))
        extra = {"repair_choice": None if costs is None else costs["choice"],
            "repair_total_micro_usd": None if costs is None else costs["settle_micro_usd"] + costs["rework_micro_usd"]}
    favorable = known(costs) and costs["settle_micro_usd"] + costs["rework_micro_usd"] < min(
        costs["admit_expected_micro_usd"], costs["deny_expected_micro_usd"])
    return {"decision": "DEFER" if favorable else "DENY", "reason_code": value["reason_code"],
        "missing_witness": list(missing), "break_even_holds": bool(favorable), **extra}
