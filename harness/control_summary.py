"""Project the recorded controls; count sites and applications separately."""

import hashlib
import json
from pathlib import Path
from typing import Any


def summary(root: Path) -> dict[str, Any]:
    source = "data/site_controls_phase_g2.json"
    evidence = json.loads((root / source).read_bytes())
    catalog = json.loads((root / "data/control_sites.json").read_bytes())
    sites = {s["site"] for s in catalog["sites"]}
    expected = {(s["site"], name) for s in catalog["sites"] for name in s["applicable_to"]}
    applicable = [r for r in evidence["positive_controls"] if r["status"] != "NOT_APPLICABLE"]
    pairs = [(r["site"], r["contestant"]) for r in applicable]
    if len(pairs) != len(set(pairs)) or set(pairs) != expected:
        raise ValueError("recorded applications differ from comparison catalog")
    killed = sum(r["catchable"] is True and r["mutated_control_status"] == "FAIL" for r in applicable)
    mix = {}
    for name, stages in catalog["denominators"].items():
        binding = stages["shared_closure_binding"]
        semantic = stages["semantic_rederivation"]
        origin = stages["control_origin_appraisal"]
        mix[name] = {"binding_obligations": binding, "semantic_obligations": semantic,
            "origin_obligations": origin, "total_including_origin": binding + semantic + origin,
            "total_excluding_origin": binding + semantic,
            "extra_completeness_obligations": sum(s["field"].startswith("completeness.") and name in s["applicable_to"] for s in catalog["sites"]),
            "not_applicable_semantic": [s["field"] for s in catalog["sites"] if s["stage"] == "semantic_rederivation" and name not in s["applicable_to"]],
            "not_applicable_reason": "no_cost_model" if name == "B2 aat_shape" else None}
    return {"source": source, "source_sha256": hashlib.sha256((root / source).read_bytes()).hexdigest(),
        "catalog_sha256": hashlib.sha256((root / "data/control_sites.json").read_bytes()).hexdigest(),
        "distinct_sites": len(sites), "applications": len(pairs), "applications_killed": killed,
        "all_applications_killed": killed == len(pairs), "coverage": evidence["coverage"],
        "obligation_mix": mix, "score_adjustment": False,
        "count_unit": "site-contestant application, not independent comparison-site mutation",
        "validation": "post-hoc; instrumentation_link.json records the provenance gap",
        "tournament_rerun": False, "discrimination": "FAIL/TIE"}


if __name__ == "__main__":
    result = summary(Path.cwd())
    Path("data/controls_phase_g.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(result, indent=2))
