"""Resolve exact paragraph text pins; line numbers are auxiliary locators."""

import hashlib
import json
from pathlib import Path
from typing import Any

MANIFEST = "data/regulator_paragraphs_v3.json"


def normalized(text: str) -> str:
    return " ".join(text.split())


def check_paragraph(text: str, pin: dict[str, Any]) -> None:
    excerpt = pin["normalized_text"]
    if hashlib.sha256(excerpt.encode("utf-8")).hexdigest() != pin["paragraph_sha256"]:
        raise ValueError("paragraph pin digest drift: " + pin["citation"])
    if not excerpt or normalized(text).count(excerpt) != 1:
        raise ValueError("paragraph missing, changed or ambiguous: " + pin["citation"])


def verify(root: Path) -> int:
    value = json.loads((root / MANIFEST).read_bytes())
    for pin in value["paragraphs"]:
        check_paragraph((root / pin["path"]).read_text(encoding="utf-8"), pin)
    return len(value["paragraphs"])


def create(root: Path) -> dict[str, Any]:
    """Initial extraction from reviewed files; subsequent checks use text, not lines."""
    primary = {
        "ai_act_service": [("12(1)", 408, 408), ("12(2)", 409, 409),
            *[("12(2)(" + c + ")", 410 + n, 410 + n) for n, c in enumerate("abc")],
            ("12(3)", 413, 413), *[("12(3)(" + c + ")", 414 + n, 414 + n) for n, c in enumerate("abcd")]],
        "ai_act_service19": [("19(1)", 408, 408), ("19(2)", 409, 409)],
        "ai_act_service6": [("6(1)", 209, 211), ("6(2)", 218, 218), ("6(3)", 219, 225)],
        "ai_act_service_annex3": [("Annex III 1(a)", 204, 206)],
        "regulator_v2/ai_act_service3_v2": [("3(" + str(n) + ")", line, line) for n, line in ((12, 223), (35, 251), (36, 252), (41, 257))],
        "regulator_v2/ai_act_service14_v2": [("14(5)", 223, 223), ("14(5) exception", 224, 224)],
        "regulator_v2/ai_act_service26_v2": [("26(6)", 219, 219), ("26(6) financial institutions", 220, 220)],
    }
    independent = {
        "ai_act_independent": [("12(1)", 500, 501), ("12(2)", 502, 528),
            ("12(2)(a)", 529, 636), ("12(2)(b)", 637, 640), ("12(2)(c)", 641, 644),
            ("12(3)", 645, 648), ("12(3)(a)", 649, 650), ("12(3)(b)", 651, 662),
            ("12(3)(c)", 663, 674), ("12(3)(d)", 675, 678)],
        "ai_act_independent19": [("19(1)", 287, 288), ("19(2)", 289, 290)],
        "ai_act_independent6": [("6(1) opening", 287, 288), ("6(1)(a-b)", 291, 294),
            ("6(2)", 304, 305), ("6(3)", 308, 319)],
        "ai_act_independent_annex3": [("Annex III 1 opening", 287, 288), ("Annex III 1(a)", 290, 292)],
        "regulator_v2/ai_act_independent3_v2": [("3(" + str(n) + ")", line, line + 1) for n, line in ((12, 312), (35, 367), (36, 370), (41, 383))],
        "regulator_v2/ai_act_independent14_v2": [("14(5)", 310, 311), ("14(5) exception", 312, 312)],
        "regulator_v2/ai_act_independent26_v2": [("26(6)", 299, 300), ("26(6) financial institutions", 301, 301)],
    }
    pins = []
    for key, excerpts in {**primary, **independent}.items():
        path = "data/sources/" + key + ".readable.txt"
        text = (root / path).read_text(encoding="utf-8")
        lines = text.splitlines()
        for citation, start, end in excerpts:
            excerpt = normalized("\n".join(lines[start - 1:end]))
            row = {"citation": citation, "path": path, "auxiliary_lines": [start, end],
                "normalized_text": excerpt, "paragraph_sha256": hashlib.sha256(excerpt.encode("utf-8")).hexdigest()}
            check_paragraph(text, row)
            pins.append(row)
    return {"version": 3, "normalization": "Unicode whitespace collapsed to single ASCII spaces; no wording changes",
        "scope": "Selected published reproduction excerpts, including inline definition expansions in the independent rendering; hashes attest identity, not legal correctness or current consolidation.",
        "paragraphs": pins}
