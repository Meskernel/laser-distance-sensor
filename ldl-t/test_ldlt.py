import unittest
from ldlt import sampling, distance


class TestCalculations(unittest.TestCase):
    def test_motion(self):
        self.assertEqual(sampling(0.5, 10, 100), (50, 5))
        self.assertEqual(sampling(2, 10, 100), (200, 20))

    def test_bad_motion(self):
        for value in (0, -1, float("nan"), float("inf")):
            with self.assertRaises(ValueError):
                sampling(1, value, 100)

    def test_loop(self):
        for current, expected in [(4, 0.2), (12, 4.2), (20, 8.2)]:
            self.assertAlmostEqual(distance(current, 0.2, 8.2), expected)
            self.assertAlmostEqual(distance(24-current, 8.2, 0.2), expected)

    def test_bad_loop(self):
        for args in [(3, 0, 10), (21, 0, 10), (12, 1, 1)]:
            with self.assertRaises(ValueError):
                distance(*args)
