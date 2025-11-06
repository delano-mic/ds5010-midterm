import unittest
import sys
import os

# Cannot import outside of the tests folder without this...
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.strategies.utils.combination_matrix import CombinationMatrix

class TestCombinationMatrix(unittest.TestCase):
    def test_initialization(self):
        matrix = CombinationMatrix(10, 20, 30)
        self.assertEqual(matrix.max_value1, 10)
        self.assertEqual(matrix.max_value2, 20)
        self.assertEqual(matrix.max_value3, 30)
    
    def test_total_combinations(self):
        matrix = CombinationMatrix(2, 3, 4)
        # (0-2) * (0-3) * (0-4) = 3 * 4 * 5 = 60
        self.assertEqual(matrix.get_total_combinations(), 60)
        
        matrix_large = CombinationMatrix(999, 999, 999)
        self.assertEqual(matrix_large.get_total_combinations(), 10e8) #1Bn
    
    def test_generator(self):
        matrix = CombinationMatrix(1, 1, 1)
        combinations = list(matrix.generate_combinations_generator())
        
        expected = [
            (0, 0, 0), (0, 0, 1),
            (0, 1, 0), (0, 1, 1),
            (1, 0, 0), (1, 0, 1),
            (1, 1, 0), (1, 1, 1)
        ]
        
        self.assertEqual(combinations, expected)
    
    def test_zero_based_cases(self):
        # All zeros - should produce single combination (0, 0, 0)
        matrix_all_zero = CombinationMatrix(0, 0, 0)
        combinations = list(matrix_all_zero.generate_combinations_generator())
        self.assertEqual(len(combinations), 1)
        self.assertEqual(combinations, [(0, 0, 0)])
        self.assertEqual(matrix_all_zero.get_total_combinations(), 1)
        
        # One zero - should produce combinations with that variable always 0
        matrix_one_zero = CombinationMatrix(1, 0, 1)
        combinations = list(matrix_one_zero.generate_combinations_generator())
        expected = [
            (0, 0, 0), (0, 0, 1),
            (1, 0, 0), (1, 0, 1)
        ]
        self.assertEqual(len(combinations), 4)
        self.assertEqual(combinations, expected)
        self.assertEqual(matrix_one_zero.get_total_combinations(), 4)
    
    def test_large_matrix_total(self):
        matrix = CombinationMatrix(999, 999, 999)
        
        # Should be able to calculate total without memory issues
        total = matrix.get_total_combinations()
        self.assertEqual(total, 10e8)


if __name__ == '__main__':
    unittest.main()
