import unittest
from calc.arrays import binary_search

class SearchTests(unittest.TestCase):
    def test_every_value(self):
        values = [1, 3, 3, 7, 9]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_missing_value(self):
        values = [1, 3, 3, 7, 9]
        for target in [0, 4, 10]:
            with self.subTest(target=target):
                self.assertIsNone(binary_search(values, target))
        self.assertIsNone(binary_search([], 5))

    def test_first_position(self):
        values = [1, 3, 3, 7, 9]
        index = binary_search(values, 1)
        self.assertIsNotNone(index)
        self.assertEqual(index, 0)

if __name__ == '__main__':
    unittest.main()