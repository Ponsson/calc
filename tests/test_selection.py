import unittest
from calc.selection import statistic

class StatisticTests(unittest.TestCase):
    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank_zero(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks_loop_version(self):
        original = [5, -1, 2, 2]
        expected_sorted = sorted(original)
        
        for k in range(1, len(original) + 1):
            values_copy = list(original) 
            result = statistic(values_copy, k, seed=1)
            
            self.assertEqual(result, expected_sorted[k-1])

    def test_invalid_bool_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

if __name__ == '__main__':
    unittest.main()