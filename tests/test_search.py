import unittest

from calc.arrays import binary_search


class SearchTests(unittest.TestCase):

    def test_found(self):
        values = [1, 3, 5, 7, 9]
        for target in (1, 5, 9):
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_not_found(self):
        values = [1, 3, 5, 7, 9]
        for target in (0, 2, 10):
            with self.subTest(target=target):
                self.assertIsNone(binary_search(values, target))

    def test_duplicates(self):
        values = [1, 1, 5, 5, 5]
        index = binary_search(values, 5)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 5)

    def test_single_element(self):
        self.assertEqual(binary_search([4], 4), 0)
        self.assertIsNone(binary_search([4], 3))

    def test_empty(self):
        self.assertIsNone(binary_search([], 1))
