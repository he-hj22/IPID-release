import unittest
import numpy as np
from src.traffic.scores import holdout


class HoldoutTest(unittest.TestCase):
    def test_tied_training_counts_use_smallest_and_omit_invalid_positions(self):
        hits, valid = holdout(np.array([-1, 3, 2, -1, 2, 3]))
        self.assertEqual(int(valid.sum()), 2)
        self.assertEqual(int(hits.sum()), 1)
        self.assertTrue(hits[1])

    def test_no_training_does_not_create_hits(self):
        hits, valid = holdout(np.array([-1, -1, 3, 3]))
        self.assertFalse(valid.any())
        self.assertFalse(hits.any())
