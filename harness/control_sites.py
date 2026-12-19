"""Enumerate field comparison obligations from pinned Python ASTs, not prose."""

import ast
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

FILES = ("harness/common.py", "harness/aat.py", "src/wga/machine/decide.py", "harness/b2.py")
NAMES = ("B0 wga", "B1 opa_bound_log", "B2 aat_shape")


def function(root: Path, name: str, symbol: str) -> ast.FunctionDef:
    tree = ast.parse((root / name).read_text(encoding="utf-8"))
    return next(n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == symbol)


def dict_keys(node: ast.Dict) -> list[str]:
    return [str(k.value) for k in node.keys if isinstance(k, ast.Constant) and isinstance(k.value, str)]


def decision_keys(node: ast.FunctionDef) -> set[str]:
    return {k for d in ast.walk(node) if isinstance(d, ast.Dict)
        and ({"decision", "repair_choice"} & set(dict_keys(d))) for k in dict_keys(d)}


def inventory(root: Path) -> dict[str, Any]:
    rows = []
    def add(stage: str, field: str, file: str, symbol: str, node: ast.Compare, names: tuple[str, ...] = NAMES) -> None:
        prefix = {"shared_closure_binding": "binding", "control_origin_appraisal": "origin", "semantic_rederivation": "semantic"}[stage]
        path = root / file
        rows.append({"stage": stage, "field": field, "site": prefix + "." + field,
            "function": symbol, "source_file": file,
            "loc": {"path": path.as_posix(), "line": node.lineno,
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}, "applicable_to": list(names)})
    for file, symbol in (("harness/common.py", "authenticate"), ("harness/common.py", "shared_binding"),
            ("harness/common.py", "control_origin_appraisal"), ("harness/aat.py", "verify_completeness")):
        body = function(root, file, symbol)
        comparisons = sorted((n for n in ast.walk(body) if isinstance(n, ast.Compare)), key=lambda n: (n.lineno, n.col_offset))
        for comparison in comparisons:
            if symbol == "control_origin_appraisal" and isinstance(comparison.left, ast.Constant):
                continue  # Optional-input presence guard, not a value comparison.
            if symbol == "shared_binding" and isinstance(comparison.left, ast.Call):
                checks = next(n.value for n in ast.walk(body) if isinstance(n, ast.Assign)
                    and any(isinstance(t, ast.Name) and t.id == "checks" for t in n.targets))
                assert isinstance(checks, ast.Dict)
                for key in dict_keys(checks):
                    add("shared_closure_binding", key, file, symbol, comparison)
                continue
            if isinstance(comparison.left, ast.Subscript) and isinstance(comparison.left.slice, ast.Constant):
                field = str(comparison.left.slice.value)
            elif symbol == "verify_completeness" and isinstance(comparison.left, ast.Call):
                field = "detail"  # One composite scope/count/root object comparison.
            else:
                raise ValueError("unclassified comparison: " + ast.unparse(comparison))
            stage = "control_origin_appraisal" if symbol == "control_origin_appraisal" else "shared_closure_binding"
            if symbol == "verify_completeness":
                field = "completeness." + field
            elif symbol == "authenticate":
                field = "anchor." + field
            add(stage, field, file, symbol, comparison, ("B2 aat_shape",) if symbol == "verify_completeness" else NAMES)
    body = function(root, "harness/common.py", "audit_record")
    loop_compare = next(n for n in ast.walk(body) if isinstance(n, ast.Compare) and isinstance(n.left, ast.Call))
    candidate = decision_keys(function(root, "src/wga/machine/decide.py", "decide"))
    binary = decision_keys(function(root, "harness/b2.py", "decision"))
    for field in sorted(candidate | binary):
        add("semantic_rederivation", field, "harness/common.py", "audit_record", loop_compare,
            NAMES if field in binary else NAMES[:2])
    sites = [r["site"] for r in rows]
    if len(set(sites)) != len(sites):
        raise ValueError("duplicate comparison identity")
    return {"sites": rows, "denominators": {name: dict(Counter(r["stage"] for r in rows if name in r["applicable_to"])) for name in NAMES},
        "binding_granularity": "The five named bindings are five separate comparisons, not one composite digest; profile and policy are individually digested objects.",
        "scope": "Field equality/identity obligations, including dynamic-loop field expansions. Shape and signature verification predicates are validation guards, excluded from this comparison-site denominator. Decision presence and equality form one obligation per output field."}


def instrumentation(root: Path) -> list[dict[str, Any]]:
    binding_body = function(root, "harness/common.py", "shared_binding")
    checks = next(n.value for n in ast.walk(binding_body) if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "checks" for t in n.targets))
    assert isinstance(checks, ast.Dict)
    decision_fields = decision_keys(function(root, "src/wga/machine/decide.py", "decide")) \
        | decision_keys(function(root, "harness/b2.py", "decision"))
    rows: list[dict[str, Any]] = []
    for file in ("harness/common.py", "harness/aat.py"):
        path = root / file
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if not isinstance(node, ast.Call) or not node.args:
                continue
            if not ((isinstance(node.func, ast.Name) and node.func.id == "comparison_at")
                    or (isinstance(node.func, ast.Attribute) and node.func.attr == "comparison_at")):
                continue
            first = node.args[0]
            if isinstance(first, ast.Constant):
                names = [str(first.value)]
            elif isinstance(first, ast.BinOp) and isinstance(first.left, ast.Constant):
                prefix = str(first.left.value)
                names = [prefix + key for key in (dict_keys(checks) if prefix == "binding." else sorted(decision_fields))]
            else:
                raise ValueError("unclassified instrumentation")
            rows.extend({"site": name, "loc": {"path": file, "line": node.lineno,
                "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest()}} for name in names)
    return rows


if __name__ == "__main__":
    archive = Path("data/control_site_sources")
    if Path("data/control_sites.json").exists():
        raise ValueError("comparison denominator already recorded")
    archive.mkdir(exist_ok=True)
    for name in FILES:
        target = archive / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(name, target)
    report = inventory(archive)
    Path("data/control_sites.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(report, indent=2))
