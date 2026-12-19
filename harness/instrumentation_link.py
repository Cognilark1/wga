"""Pin post-hoc controls to source history without claiming runtime provenance."""

import ast
import hashlib
import json
import re
import subprocess
from pathlib import Path
from typing import Any


def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", *args], cwd=root)


def enclosing(text: str, symbol: str) -> tuple[str, int, int]:
    node = next(n for n in ast.walk(ast.parse(text))
        if isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef)) and n.name == symbol)
    start = min([node.lineno, *[d.lineno for d in node.decorator_list]])
    assert node.end_lineno is not None
    return "".join(text.splitlines(keepends=True)[start - 1:node.end_lineno]), start, node.end_lineno


def classify_hunks(file: str, diff: str) -> list[dict[str, Any]]:
    """Classify every Git hunk; unknown hunks require inspection, never disappear."""
    rows = []
    for part in re.split(r"(?=^@@ )", diff, flags=re.M)[1:]:
        header = part.splitlines()[0]
        added = [s[1:] for s in part.splitlines()[1:] if s.startswith("+")]
        removed = [s[1:] for s in part.splitlines()[1:] if s.startswith("-")]
        if not removed and all(not s.strip() or s.startswith("from ") for s in added):
            category, effect = "additive control code", "Import only; no predicate changed."
        elif file == "harness/aat.py" and any("comparison_at" in s for s in added):
            category, effect = "comparison-logic change", "Inline predicates replaced by mutation seams; canonical/Python equality preserved on well-shaped values."
        elif file == "harness/common.py" and any('if "anchor_control"' in s for s in removed):
            category, effect = "comparison-logic change", "Origin check moved after shared binding; first rejection order changes for multi-fault packets. Wrapper predicates preserve well-shaped equality."
        elif file == "harness/common.py" and any("def audit_record" in s for s in added):
            category, effect = "comparison-logic change", "Per-field binding instrumentation and shared replay added. Decision comparisons now use sorted field order; B0/B1/B2 already had presence guards. Origin and B2 completeness ordering changed."
        else:
            raise ValueError("unclassified instrumentation hunk: " + file + " " + header)
        rows.append({"file": file, "header": header, "classification": category,
            "effect": effect, "hunk_sha256": sha(part.encode()), "hunk": part})
    return rows


def build(root: Path) -> dict[str, Any]:
    catalog_path = root / "data/control_sites.json"
    catalog = json.loads(catalog_path.read_bytes())
    commit = git(root, "log", "--diff-filter=A", "--format=%H", "--", "data/semantic_tournament.json").decode().splitlines()[-1]
    source = git(root, "show", commit + ":data/semantic_tournament.json")
    if source != (root / "data/semantic_tournament.json").read_bytes():
        raise ValueError("published tournament source differs from frozen input")
    epoch = git(root, "rev-parse", "HEAD").decode().strip()
    pins = []
    snippets = root / "data/site_logic_sources"
    snippets.mkdir(exist_ok=True)

    def pin(file: str, symbol: str, revision: str | None) -> dict[str, Any]:
        text = (root / file).read_text(encoding="utf-8") if revision is None else git(root, "show", revision + ":" + file).decode()
        snippet, start, end = enclosing(text, symbol)
        digest = sha(snippet.encode())
        path = "data/site_logic_sources/" + digest + ".txt"
        (root / path).write_text(snippet, encoding="utf-8", newline="\n")
        return {"file": file, "function": symbol, "start_line": start, "end_line": end,
            "function_sha256": digest, "snippet": path, "revision": revision or "working tree at " + epoch}

    for site in catalog["sites"]:
        file, symbol = site["source_file"], site["function"]
        current = pin(file, symbol, None)
        if symbol == "audit_record":
            original = {name: pin(old, "derive", commit) for name, old in (
                ("B0 wga", "src/wga/audit/derive.py"), ("B1 opa_bound_log", "harness/b1.py"),
                ("B2 aat_shape", "harness/b2.py")) if name in site["applicable_to"]}
        else:
            original = {name: pin(file, "closure" if symbol in ("shared_binding", "control_origin_appraisal") else symbol, commit)
                for name in site["applicable_to"]}
        pins.append({"site": site["site"], "stage": site["stage"], "current": current,
            "published_epoch": original, "enclosing_source_unchanged": all(p["function_sha256"] == current["function_sha256"] for p in original.values())})
    helpers = [pin("harness/common.py", "comparison_at", None)]
    hunks = []
    diffs = root / "data/instrumentation_diffs"
    diffs.mkdir(exist_ok=True)
    for file in ("harness/common.py", "harness/aat.py"):
        diff = git(root, "diff", "--unified=3", commit, "--", file).decode()
        (diffs / (Path(file).stem + ".diff.txt")).write_text(diff, encoding="utf-8", newline="\n")
        hunks.extend(classify_hunks(file, diff))
    link: dict[str, Any] = {"tournament_commit": commit, "tournament_commit_role": "first publication commit inferred from Git, not recorded runtime commit",
        "tournament_source_sha256": sha(source), "runtime_commit": None, "runtime_provenance": "unrecorded",
        "validation_base_commit": epoch, "comparison_logic_unchanged": False,
        "sites_in_changed_functions": [s["site"] for s in pins if not s["enclosing_source_unchanged"]],
        "demonstrated_behavior_change_details": [
            {"sites": ["origin.actual_origin", "binding.*"], "effect": "Origin versus binding first-rejection ordering for multi-fault packets changed."},
            {"sites": ["binding.completeness.*", "origin.actual_origin"], "contestants": ["B2 aat_shape"], "effect": "Completeness binding now precedes origin; originally closure checked origin first."}],
        "presence_guard_unchanged": "B0, B1 and B2 already rejected absent decision fields at the publication epoch, including expected None.",
        "method": "function-source hash plus hunk classification", "post_hoc": True,
        "frozen_result_reproduced_with_validated_logic": False, "tournament_rerun": False,
        "limitation": "Validation is post-hoc; frozen results were not reproduced with validated logic. Function pins are source evidence, not runtime attestation or a transitive dependency proof.",
        "catalog_sha256": sha(catalog_path.read_bytes()), "hunks": len(hunks)}
    link["demonstrated_behavior_changes"] = len(link["demonstrated_behavior_change_details"])
    link["hunks_logic"] = sum(h["classification"] == "comparison-logic change" for h in hunks)
    link["hunks_additive"] = sum(h["classification"] == "additive control code" for h in hunks)
    link["site_list_granularity"] = "enclosing-function source changes, not field-level behavioral changes"
    for name, value in (("site_logic_pins.json", {"catalog_sha256": link["catalog_sha256"], "sites": pins, "helper_functions": helpers}),
            ("instrumentation_hunks.json", {"tournament_commit": commit, "hunks": hunks}), ("instrumentation_link.json", link)):
        (root / "data" / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8", newline="\n")
    return link


def validate(root: Path) -> list[str]:
    try:
        link = json.loads((root / "data/instrumentation_link.json").read_bytes())
        pins = json.loads((root / "data/site_logic_pins.json").read_bytes())
        catalog = json.loads((root / "data/control_sites.json").read_bytes())
        digest = sha((root / "data/control_sites.json").read_bytes())
        if link["catalog_sha256"] != digest or pins["catalog_sha256"] != digest:
            return ["coverage instrumentation catalog hash drift"]
        if {s["site"] for s in pins["sites"]} != {s["site"] for s in catalog["sites"]}:
            return ["coverage instrumentation pin denominator drift"]
        if "changed_comparison_sites" in link or set(link["sites_in_changed_functions"]) != {s["site"] for s in pins["sites"] if not s["enclosing_source_unchanged"]}:
            return ["instrumentation function-granular site list drift"]
        hunks = json.loads((root / "data/instrumentation_hunks.json").read_bytes())["hunks"]
        if link["demonstrated_behavior_changes"] != len(link["demonstrated_behavior_change_details"]) or link["hunks_logic"] != sum(h["classification"] == "comparison-logic change" for h in hunks) or link["hunks_additive"] != sum(h["classification"] == "additive control code" for h in hunks):
            return ["instrumentation behavioral-change or hunk count drift"]
        for pin in [s["current"] for s in pins["sites"]] + pins["helper_functions"]:
            snippet, _, _ = enclosing((root / pin["file"]).read_text(encoding="utf-8"), pin["function"])
            if sha(snippet.encode()) != pin["function_sha256"] or sha((root / pin["snippet"]).read_bytes()) != pin["function_sha256"]:
                return ["coverage instrumentation function pin drift"]
        text = (root / "WRITEUP.md").read_text(encoding="utf-8")
        if link.get("epoch_o_runtime_commit"):
            from harness.epoch_o import validate_provenance
            errors = validate_provenance(root)
            if errors:
                return errors
            archive = (root / "INSTRUMENTATION_LINK.md").read_text(encoding="utf-8")
            if "post_hoc_original: true" not in text or "do not reproduce the frozen tournament with validated logic" not in archive:
                return ["coverage claim loses the original post-hoc limitation"]
            if "Epoch O re-derived the endpoint under a revised instrument" not in text or "0/360" not in text:
                return ["coverage claim omits recorded epoch-O outcome"]
            from harness.epoch_context import repetition_pins
            measured = repetition_pins(root)
            recorded = json.loads((root / "data/repetition_pins_epoch_o.json").read_bytes())
            if measured != recorded or not measured["terminal_matches_frozen_and_f"] or not measured["semantic_attribution_outcomes_agree"]:
                return ["revised-instrument outcome or per-repetition pins drift"]
        elif link["comparison_logic_unchanged"] is False and ("post-hoc" not in text or "not reproduced with validated logic" not in text):
            return ["coverage claim omits post-hoc instrumentation limitation"]
        if link["runtime_commit"] is None and "unrecorded runtime" not in text:
            return ["coverage claim omits runtime provenance gap"]
    except (OSError, KeyError, ValueError, StopIteration):
        return ["coverage claim requires complete instrumentation_link.json and function pins"]
    return []


if __name__ == "__main__":
    print(json.dumps(build(Path.cwd()), indent=2))
