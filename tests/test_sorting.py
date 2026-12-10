import unittest
from calc.sorting import bubble, selection, insertion, counting, quick, merge, heap


METHODS = {
    'bubble': bubble,
    'selection': selection,
    'insertion': insertion,
    'counting': counting,
    'quick': quick,
    'merge': merge,
    'heap': heap,
}

DATASETS = [
    [],
    [7],
    [3, 1, 3, 2, 1],
    [1, 2, 3, 4],
    [4, 3, 2, 1],
    [5, -2, 0, -2, 5],
]

class SortingTests(unittest.TestCase):
    def test_all_methods(self):
        for name, sort in METHODS.items():
            for descending in (False, True):
                for data in DATASETS:
                    with self.subTest(method=name, descending=descending, data=data):
                        values = list(data) # Создаем копию списка для каждого теста
                        result = sort(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(sorted(list(data), reverse=descending), values)

if __name__ == '__main__':
    unittest.main()