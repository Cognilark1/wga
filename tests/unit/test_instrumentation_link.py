import json
import tempfile
import unittest
from pathlib import Path

from harness.instrumentation_link import classify_hunks, enclosing, git, sha, validate
from tests.tag import level


class InstrumentationLinkTests(unittest.TestCase):
    @level("L0")
    def test_pins_cover_real_sites_and_frozen_run_is_not_runtime_attested(self) -> None:
        root = Path.cwd()
        link = json.loads(Path("data/instrumentation_link.json").read_bytes())
        self.assertEqual(validate(root), [])
        self.assertFalse(link["comparison_logic_unchanged"])
        self.assertIsNone(link["runtime_commit"])
        self.assertFalse(link["tournament_rerun"])
        self.assertFalse(link["frozen_result_reproduced_with_validated_logic"])
        self.assertEqual(sha(git(root, "show", link["tournament_commit"] + ":data/semantic_tournament.json")), link["tournament_source_sha256"])
        old = git(root, "show", link["tournament_commit"] + ":harness/common.py").decode()
        closure, _, _ = enclosing(old, "closure")
        self.assertLess(closure.index('if "anchor_control"'), closure.index('ext ='))
        b2 = git(root, "show", link["tournament_commit"] + ":harness/b2.py").decode()
        b0 = git(root, "show", link["tournament_commit"] + ":src/wga/audit/derive.py").decode()
        b1 = git(root, "show", link["tournament_commit"] + ":harness/b1.py").decode()
        for text in (b0, b1, b2):
            self.assertIn("not in ext", enclosing(text, "derive")[0])

    @level("L0")
    def test_every_diff_hunk_is_classified_and_unknown_hunks_fail_closed(self) -> None:
        report = json.loads(Path("data/instrumentation_hunks.json").read_bytes())
        for name in ("common", "aat"):
            diff = Path("data/instrumentation_diffs/" + name + ".diff.txt").read_text(encoding="utf-8")
            expected = classify_hunks("harness/" + name + ".py", diff)
            self.assertEqual(expected, [r for r in report["hunks"] if r["file"] == "harness/" + name + ".py"])
            self.assertEqual(len(expected), sum(line.startswith("@@ ") for line in diff.splitlines()))
        with self.assertRaisesRegex(ValueError, "unclassified"):
            classify_hunks("harness/common.py", "@@ -1 +1 @@\n-old\n+new\n")
        with tempfile.TemporaryDirectory() as directory:
            self.assertTrue(validate(Path(directory)))

    @level("L0")
    def test_source_extraction_preserves_decorators_and_function_boundary(self) -> None:
        source = "@decorator\ndef check():\n    return True\n\ndef other():\n    pass\n"
        snippet, start, end = enclosing(source, "check")
        self.assertEqual((start, end), (1, 3))
        self.assertEqual(snippet, "@decorator\ndef check():\n    return True\n")
