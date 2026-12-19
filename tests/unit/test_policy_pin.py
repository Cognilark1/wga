import unittest
from pathlib import Path

from harness.opa import Opa
from tests.tag import level


class PolicyPinTests(unittest.TestCase):
    @level("L1")
    def test_live_opa_cannot_reinterpret_a_different_pinned_policy(self) -> None:
        with Opa(Path.cwd()) as engine:
            with self.assertRaises(ValueError):
                engine.evaluate({"missing": [], "costs": None}, "0" * 64)
