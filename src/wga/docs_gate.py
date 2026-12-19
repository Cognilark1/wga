"""Exact claim text, existing tagged tests and WRITEUP source discipline."""

import json
import hashlib
import re
import unittest
from pathlib import Path
from typing import Any

import yaml
from pypdf.errors import PdfReadError

from wga.writeup import content_fingerprint, document, pagination


def ids(suite: unittest.TestSuite) -> set[str]:
    result: set[str] = set()
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            result.update(ids(item))
        elif isinstance(item, unittest.TestCase):
            result.add(item.id())
    return result


def test_levels(suite: unittest.TestSuite) -> dict[str, str | None]:
    result: dict[str, str | None] = {}
    for item in suite:
        if isinstance(item, unittest.TestSuite):
            result.update(test_levels(item))
        elif isinstance(item, unittest.TestCase):
            method = getattr(item, item.id().rsplit(".", 1)[1])
            result[item.id()] = getattr(method, "wga_level", None)
    return result


def stale_result_claims(text: str) -> list[str]:
    normalized = " ".join(text.split()).casefold()
    return ["RESULTS.md: stale pre-build assertion"] if "code has not been written" in normalized else []


def results_digit_adjacency(text: str) -> list[str]:
    failures = []
    fence: str | None = None
    for number, line in enumerate(text.splitlines(), 1):
        marker = re.match(r"\s*(`{3,}|~{3,})", line)
        if marker:
            if fence is None:
                fence = marker[1][0]
            elif marker[1][0] == fence:
                fence = None
            continue
        if fence is not None:
            continue
        prose = re.sub(r"`+[^`]*`+", "", line)
        prose = re.sub(r"\]\([^)]*\)", "]", prose)
        prose = re.sub(r"https?://\S+", "", prose)
        if re.search(r"\d[A-Za-z]", prose):
            failures.append("RESULTS.md: digit followed by letter in prose at line " + str(number))
    return failures


def metric_lineage(root: Path) -> list[str]:
    artifacts = {p.relative_to(root).as_posix(): json.loads(p.read_text(encoding="utf-8"))
        for p in (root / "data").glob("semantic_metrics*.json")}
    artifacts = {name: value for name, value in artifacts.items() if value.get("version") == 2}
    failures = []
    registry = root / "data/metric_lineage_epoch_o.json"
    if registry.exists():
        try:
            nodes = json.loads(registry.read_bytes())["artifacts"]
            if set(nodes) != set(artifacts):
                failures.append("metric lineage overlay denominator differs from artifacts")
            for name, node in nodes.items():
                if name not in artifacts or hashlib.sha256((root / name).read_bytes()).hexdigest() != node["sha256"]:
                    failures.append("metric lineage overlay source hash drift: " + name)
                    continue
                artifacts[name] = {**artifacts[name], **node}
        except (OSError, KeyError, ValueError, TypeError):
            failures.append("invalid metric lineage overlay")
    live = [name for name, value in artifacts.items() if value.get("state", "CURRENT") == "CURRENT"]
    for index, first in enumerate(live):
        for second in live[index + 1:]:
            if artifacts[first].get("supersedes") != second and artifacts[second].get("supersedes") != first:
                failures.append("live metric artifacts lack a lineage edge: " + first + ", " + second)
    if artifacts and len(live) != 1:
        failures.append("metric lineage requires exactly one current artifact")
    for name, value in artifacts.items():
        if value.get("state") not in ("CURRENT", "SUPERSEDED", "ORIGIN") or not value.get("epoch"):
            failures.append("metric lineage metadata missing: " + name)
        for key, inverse in (("supersedes", "superseded_by"), ("superseded_by", "supersedes")):
            pointer = value.get(key)
            if pointer is not None and (pointer not in artifacts or artifacts[pointer].get(inverse) != name):
                failures.append("metric lineage edge is not reciprocal: " + name)
        if value.get("state") == "SUPERSEDED" and not value.get("superseded_by"):
            failures.append("superseded metric has no successor: " + name)
        origin = value.get("origin_epoch")
        if origin is not None and (origin not in artifacts or artifacts[origin].get("state") != "ORIGIN"
                or name not in artifacts[origin].get("compared_by", [])):
            failures.append("metric origin edge is not reciprocal: " + name)
        for compared in value.get("compared_by", []):
            if compared not in artifacts or artifacts[compared].get("origin_epoch") != name:
                failures.append("metric comparison edge is not reciprocal: " + name)
        if value.get("state") == "ORIGIN" and not value.get("compared_by"):
            failures.append("origin metric has no comparison epoch: " + name)
        visited = {name}
        pointer = value.get("supersedes")
        while pointer in artifacts:
            if pointer in visited:
                failures.append("metric lineage cycle: " + name)
                break
            visited.add(pointer)
            pointer = artifacts[pointer].get("supersedes")
    return failures


def mutation_count_claims(text: str, name: str) -> list[str]:
    prose = re.sub(r"(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", text)
    return [name + ": mutation count must name applications" for block in prose.split("\n\n")
        if re.search(r"\b92\s*/\s*92\b|\b92\s+mutants\b", block)
        and not re.search(r"\bapplications\b", block)]


def function_granularity_claims(text: str, name: str) -> list[str]:
    prose = re.sub(r"(?ms)^(`{3,}|~{3,})[^\n]*\n.*?^\1[ \t]*$", "", text)
    return [name + ": function-granular sites cannot be stated as changed comparisons"] if re.search(r"\b34\s+changed\s+comparison\s+sites\b", prose, re.I) else []


def page_claim_reports(root: Path) -> list[str]:
    failures = []
    for path in (root / "data").glob("page_claim_report*.json"):
        try:
            value = json.loads(path.read_bytes())
            if not re.fullmatch(r"[0-9a-f]{64}", value.get("content_sha256", "")):
                failures.append(path.name + ": content_sha256 required")
                continue
            pdf, source = root / value["pdf_path"], root / value["source_path"]
            if hashlib.sha256(pdf.read_bytes()).hexdigest() != value["pdf_sha256"] or hashlib.sha256(source.read_bytes()).hexdigest() != value["writeup_source_sha256"]:
                failures.append(path.name + ": page-report source/PDF hash drift")
            if content_fingerprint(pdf) != value["content_sha256"]:
                failures.append(path.name + ": page-report content hash drift")
            if value.get("state") == "CURRENT" and value["content_sha256"] != content_fingerprint(root / "data/WRITEUP.pdf"):
                failures.append(path.name + ": current report content differs from latest render")
            if value.get("state") == "CURRENT":
                if hashlib.sha256((root / "WRITEUP.md").read_bytes()).hexdigest() != value["writeup_source_sha256"]:
                    failures.append(path.name + ": root WRITEUP differs from archived source")
                from harness.page_reports import density_flags
                if value.get("density_threshold_source_words") != 350 or value.get("density_flags") != density_flags(value["per_page"]):
                    failures.append(path.name + ": density threshold or flags drift")
        except (OSError, ValueError, KeyError, TypeError, PdfReadError):
            failures.append(path.name + ": incomplete or invalid page/claim report")
    return failures


def editorial_budget(root: Path) -> list[str]:
    from wga.writeup import claim_density
    try:
        manifest = json.loads((root / "data/editorial_revision_manifest.json").read_bytes())
        text = (root / "WRITEUP.md").read_text(encoding="utf-8")
        rows = claim_density(text)
        c12 = re.search(r"<!-- claim:C12 -->\n(.*?)(?=\n\n|\Z)", text, re.S)
        if c12 is None:
            return ["editorial C12 prose fallback missing"]
        total = sum(row["source_word_count"] for row in rows)
        fourth = next(row["source_word_count"] for row in rows if row["page"] == 4)
        if (manifest["maximum_total_words"] != 1076 or manifest["maximum_page4_words"] != 391
                or manifest["maximum_c12_words"] != 120 or total > 1076 or fourth > 391 or len(c12[1].split()) > 120):
            return ["editorial word-neutrality or page-4/C12 budget exceeded"]
        from harness.page_budget import report
        if report(root)["unauthorized_or_lost_claims"]:
            return ["editorial claim or limitation lost"]
        closure = json.loads((root / "data/closure_revision_manifest.json").read_bytes())
        if closure["maximum_page4_words"] != 350 or fourth > 350:
            return ["closure page-4 density budget exceeded"]
    except (OSError, KeyError, ValueError, TypeError, StopIteration):
        return ["editorial budget or revision chain invalid"]
    return []


def evaluate(root: Path, ledger: dict[str, Any] | None = None) -> dict[str, Any]:
    if ledger is None:
        ledger = yaml.safe_load((root / "claims/claims.yaml").read_text(encoding="utf-8"))
    suite = unittest.defaultTestLoader.discover(str(root / "tests"), top_level_dir=str(root))
    tests = ids(suite)
    levels = test_levels(suite)
    failures = []
    failures.extend(stale_result_claims((root / "RESULTS.md").read_text(encoding="utf-8")))
    failures.extend(results_digit_adjacency((root / "RESULTS.md").read_text(encoding="utf-8")))
    failures.extend(metric_lineage(root))
    failures.extend(page_claim_reports(root))
    failures.extend(editorial_budget(root))
    from harness.regulator_review import verify as verify_regulator_map
    try:
        regulator = verify_regulator_map(root)
        if regulator["status_counts"] != {"PARTIAL": 4, "NOT_IMPLEMENTED": 7} or regulator["legal_compliance_verified"]:
            failures.append("regulator map: unsupported implementation/compliance status")
    except (OSError, ValueError, KeyError, TypeError):
        failures.append("regulator map: source/paragraph/map manifest drift or frozen artifact changed")
    from harness.epoch_context import validate_context
    failures.extend(validate_context(root))
    for markdown_path in [*root.glob("*.md"), *(root / "AUDIT_PACK").rglob("*.md")]:
        failures.extend(mutation_count_claims(markdown_path.read_text(encoding="utf-8"), markdown_path.name))
        failures.extend(function_granularity_claims(markdown_path.read_text(encoding="utf-8"), markdown_path.name))
    used = set()
    if "<!-- claim:C12 -->" in (root / "WRITEUP.md").read_text(encoding="utf-8"):
        from harness.instrumentation_link import validate
        failures.extend(validate(root))
    try:
        pagination(root)
    except (ValueError, KeyError, OSError):
        failures.append("WRITEUP.md: missing, stale or excessive PDF pagination")
    for name in ("README.md", "SPEC.md", "WRITEUP.md"):
        text = (root / name).read_text(encoding="utf-8")
        if name == "WRITEUP.md":
            try:
                _, text = document(text)
            except ValueError:
                failures.append("WRITEUP.md: invalid external page-budget metadata")
                continue
        for block in text.split("\n\n"):
            if not block.strip() or block.startswith("#"):
                continue
            match = re.fullmatch(r"<!-- claim:([A-Z0-9]+) -->\n(.+)", block.strip(), re.S)
            if not match:
                failures.append(name + ": prose without claim")
                continue
            key, body = match.groups()
            claim = ledger.get(key)
            used.add(key)
            if claim is None:
                failures.append(name + ": orphan " + key)
                continue
            if " ".join(body.split()) != " ".join(claim["text"].split()):
                failures.append(name + ": text drift " + key)
            if claim["test_id"] not in tests:
                failures.append(name + ": missing test " + key)
            elif levels.get(claim["test_id"]) != claim["level"]:
                failures.append(name + ": claim/test level drift " + key)
            if key in ("F01", "F03"):
                register = (root / "VERIFY.md").read_text(encoding="utf-8")
                row = next((s for s in register.splitlines() if s.startswith("| " + key + " |")), "")
                if "| CONFIRMED_2PLUS |" not in row:
                    failures.append(name + ": source register does not corroborate " + key)
            if name == "WRITEUP.md" and claim["source_status"] in ("SINGLE_SOURCE", "RECALL_ONLY", "CONTRADICTED"):
                failures.append(name + ": banned source status " + key)
    untagged = [key for key, value in levels.items() if value not in ("L0", "L1", "L2", "L3")]
    if untagged:
        failures.append("untagged tests: " + str(untagged))
    return {"status": "FAIL" if failures else "PASS", "claims_used": len(used),
        "tagged_tests_percent": 100 * (len(levels) - len(untagged)) / len(levels) if levels else 0,
        "tests_available": len(tests), "failures": failures,
        "scope": "Text-to-test binding; local full test execution is separately recorded in RESULTS."}


if __name__ == "__main__":
    result = evaluate(Path.cwd())
    print(json.dumps(result, indent=2))
    if result["status"] != "PASS":
        raise SystemExit(1)
