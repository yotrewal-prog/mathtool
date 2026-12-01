import unittest

from calc.sorting import METHODS


class SortingTests(unittest.TestCase):

    def test_methods_both_orders(self):
        cases = [
            [5],
            [2, 1],
            [3, 1, 3, 2, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [0, -5, 5, -5, 10, 0],
            [7, 7, 7, 7],
        ]
        for name, method in METHODS.items():
            for descending in (False, True):
                for original in cases:
                    with self.subTest(method=name, descending=descending,
                                      values=original):
                        expected = sorted(original, reverse=descending)
                        values = original[:]
                        result = method(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(values, expected)
                        self.assertEqual(sorted(values), sorted(original))
