import unittest

from tests.tag import level


def untagged(suite: unittest.TestSuite) -> list[str]:
    failures = []
    for test in suite:
        if isinstance(test, unittest.TestSuite):
            failures.extend(untagged(test))
        elif isinstance(test, unittest.TestCase):
            method = getattr(test, test.id().rsplit(".", 1)[1])
            if getattr(method, "wga_level", None) not in ("L0", "L1", "L2", "L3"):
                failures.append(test.id())
    return failures


class TagTests(unittest.TestCase):
    @level("L0")
    def test_every_real_test_is_tagged(self) -> None:
        suite = unittest.defaultTestLoader.discover("tests", top_level_dir=".")
        self.assertEqual(untagged(suite), [])

    @level("L0")
    def test_missing_and_duplicate_tags_fail(self) -> None:
        class Untagged(unittest.TestCase):
            def test_example(self) -> None:
                pass
        self.assertEqual(len(untagged(unittest.defaultTestLoader.loadTestsFromTestCase(Untagged))), 1)
        with self.assertRaises(ValueError):
            level("L0")(level("L1")(lambda: None))
