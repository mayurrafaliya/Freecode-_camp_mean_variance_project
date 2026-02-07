import unittest
from mean_var_std import calculate


class UnitTests(unittest.TestCase):
    def test_calculate_with_valid_input(self):
        result = calculate([0, 1, 2, 3, 4, 5, 6, 7, 8])
        expected = {
            'mean': [[3.0, 4.0, 5.0], [1.0, 4.0, 7.0], 4.0],
            'variance': [[6.0, 6.0, 6.0], [0.6666666666666666, 0.6666666666666666, 0.6666666666666666], 6.666666666666667],
            'standard deviation': [[2.449489742783178, 2.449489742783178, 2.449489742783178], [0.816496580927726, 0.816496580927726, 0.816496580927726], 2.581988897471611],
            'max': [[6, 7, 8], [2, 5, 8], 8],
            'min': [[0, 1, 2], [0, 3, 6], 0],
            'sum': [[9, 12, 15], [3, 12, 21], 36]
        }
        self.assertEqual(result, expected)

    def test_calculate_with_few_digits(self):
        with self.assertRaisesRegex(ValueError, "List must contain nine numbers."):
            calculate([2, 6, 2, 8, 4, 0, 1])

    def test_calculate_with_too_many_digits(self):
        """Input with more than 9 numbers should raise ValueError with the correct message."""
        with self.assertRaisesRegex(ValueError, "List must contain nine numbers."):
            calculate([2, 6, 2, 8, 4, 0, 1, 3, 5, 7])

    def test_calculate_with_empty_list(self):
        with self.assertRaisesRegex(ValueError, "List must contain nine numbers."):
            calculate([])

    def test_calculate_with_exactly_nine(self):
        result = calculate([2, 6, 2, 8, 4, 0, 1, 5, 7])
        self.assertIn('mean', result)
        self.assertIn('variance', result)
        self.assertIn('standard deviation', result)
        self.assertIn('max', result)
        self.assertIn('min', result)
        self.assertIn('sum', result)


if __name__ == "__main__":
    unittest.main()
