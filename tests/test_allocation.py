"""Fast check of paired statistics on hand-computed counts."""

import unittest

from src.statistics.paired import summary


class StatisticsTest(unittest.TestCase):
    def test_paired_difference_units(self):
        result = summary(
            [
                dict(n=1000, B=80, Jphi=50, saved=30, reduction_pp=3),
                dict(n=1000, B=60, Jphi=70, saved=-10, reduction_pp=-1),
            ]
        )
        self.assertEqual(result["improved"], 1)
        self.assertEqual(result["saved"], 10)
        self.assertAlmostEqual(result["B_pct"], 7)
        self.assertAlmostEqual(result["Jphi_pct"], 6)
        self.assertEqual(result["reduction_pp"], 1)
        self.assertAlmostEqual(result["hi95_pp"], 26.41240947, places=6)
        self.assertAlmostEqual(result["lo95_pp"], -24.41240947, places=6)
