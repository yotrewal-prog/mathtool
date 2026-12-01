import unittest

from calc.selection import statistic


class StatisticTests(unittest.TestCase):

    def test_example_ranks(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        for k, expected in ((1, 11), (4, 35), (9, 87)):
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=1), expected)
                self.assertEqual(sorted(values), sorted(original))

    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)
        self.assertEqual(sorted(values), [2, 2, 5, 9])

    def test_single_element(self):
        self.assertEqual(statistic([42], 1, seed=1), 42)

    def test_one_element_rank_invalid(self):
        with self.assertRaises(ValueError):
            statistic([42], 2)

    def test_ordered(self):
        original = [1, 2, 3, 4, 5]
        for k, expected in ((1, 1), (3, 3), (5, 5)):
            with self.subTest(k=k):
                self.assertEqual(statistic(original[:], k, seed=1), expected)

    def test_reverse_order(self):
        original = [5, 4, 3, 2, 1]
        for k, expected in ((1, 1), (3, 3), (5, 5)):
            with self.subTest(k=k):
                self.assertEqual(statistic(original[:], k, seed=1), expected)

    def test_negative_values(self):
        original = [-5, -1, -9, -3]
        self.assertEqual(statistic(original[:], 1, seed=2), -9)
        self.assertEqual(statistic(original[:], 4, seed=2), -1)

    def test_all_equal(self):
        original = [7, 7, 7, 7]
        for k in range(1, 5):
            with self.subTest(k=k):
                values = original[:]
                self.assertEqual(statistic(values, k, seed=3), 7)
                self.assertEqual(values, original)

    def test_invalid_ranks(self):
        for k in (0, -1, 4, 1.5, True, False, None):
            with self.subTest(k=k):
                with self.assertRaises(ValueError):
                    statistic([1, 2, 3], k)

    def test_empty_values(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks_and_seeds(self):
        cases = [
            [5, -1, 2, 2],
            [3, 1, 2],
            [1, 2, 3, 4],
            [9, -4, 0, 9, -4],
            [2, 2, 2],
        ]
        for original in cases:
            expected = sorted(original)
            for seed in (None, 0, 1, 42):
                for k in range(1, len(original) + 1):
                    with self.subTest(original=original, seed=seed, k=k):
                        values = original[:]
                        result = statistic(values, k, seed=seed)
                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)
