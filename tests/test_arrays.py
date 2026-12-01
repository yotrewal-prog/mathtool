import unittest

from calc.arrays import shuffle


class ShuffleTests(unittest.TestCase):

    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(len(values), len(original))
        self.assertEqual(sorted(values), sorted(original))

    def test_empty(self):
        values = []
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [7]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, [7])

    def test_equal_values(self):
        original = [5] * 10
        values = original[:]
        self.assertIsNone(shuffle(values, seed=1))
        self.assertEqual(values, original)

    def test_duplicates(self):
        original = [3, 1, 3, 2, 1, -4, 0]
        values = original[:]
        shuffle(values, seed=2)
        self.assertEqual(sorted(values), sorted(original))

    def test_same_seed(self):
        original = [9, -2, 5, 5, 0, 1, -2, 7]
        first = original[:]
        second = original[:]
        self.assertIsNone(shuffle(first, seed=42))
        self.assertIsNone(shuffle(second, seed=42))
        self.assertEqual(first, second)
        self.assertEqual(sorted(first), sorted(original))
