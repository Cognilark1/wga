import unittest

from harness.xseries import run
from tests.tag import level


class XSeriesTests(unittest.TestCase):
    @level("L1")
    def test_bounded_xseries_and_unrun_load_stay_distinct(self) -> None:
        result = run()
        self.assertEqual(result["X1"]["sets"], 10000)
        self.assertEqual(result["X1"]["demotions"], 0)
        self.assertEqual(result["X9"]["status"], "NOT_RUN")
        self.assertEqual(len(result["X8"]["profiles"]), 6)
