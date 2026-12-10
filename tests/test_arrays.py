import unittest
from calc.arrays import shuffle

class ShuffleTests(unittest.TestCase):
    def test_composition_preserved(self):
        original = [2, 2, -1, 5]
        values = list(original) 
        
        result = shuffle(values, seed=1)
        
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))
        self.assertEqual(len(values), len(original))

    def test_empty_list(self):
        empty_list = []
        result = shuffle(empty_list, seed=1)
        self.assertIsNone(result)
        self.assertEqual(empty_list, [])

    def test_single_element(self):
        single = [42]
        shuffled = list(single)
        shuffle(shuffled, seed=10)
        self.assertEqual(shuffled[0], 42)

if __name__ == '__main__':
    unittest.main()