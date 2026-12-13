import math
import unittest

from statistics_chapter1 import (
    calculate_ranks,
    coefficient_of_determination,
    correlation_from_regression,
    pearson_correlation,
    regression_coefficients_from_r,
    regression_x_on_y,
    regression_y_on_x,
    spearman_correlation,
)
from server import solve


class ChapterOneBetaTests(unittest.TestCase):
    def test_basic_calculations(self):
        x, y = [1, 2, 3, 4], [2, 5, 5, 8]
        a, b = regression_y_on_x(x, y)
        c, d = regression_x_on_y(x, y)
        self.assertAlmostEqual(a, 0.5)
        self.assertAlmostEqual(b, 1.8)
        self.assertAlmostEqual(c, 0)
        self.assertAlmostEqual(d, 0.5)
        self.assertAlmostEqual(pearson_correlation(x, y), 3 / math.sqrt(10))
        self.assertAlmostEqual(coefficient_of_determination(0.5), 0.25)

    def test_regression_direction_allows_constant_dependent_variable(self):
        self.assertEqual(regression_y_on_x([1, 2, 3], [5, 5, 5]), (5, 0))
        self.assertEqual(regression_x_on_y([7, 7, 7], [1, 2, 3]), (7, 0))

    def test_regression_direction_rejects_constant_predictor(self):
        with self.assertRaises(ValueError):
            regression_y_on_x([7, 7, 7], [1, 2, 3])
        with self.assertRaises(ValueError):
            regression_x_on_y([1, 2, 3], [7, 7, 7])

    def test_validation_and_ties(self):
        for bad in ([], [1], [True, 2], [1, math.nan], [1, math.inf]):
            with self.subTest(data=bad), self.assertRaises((TypeError, ValueError)):
                pearson_correlation(bad, [1, 2, 3] if len(bad) != 2 else [2, 3])
        with self.assertRaises(ValueError):
            pearson_correlation([1, 2], [1])
        self.assertEqual(calculate_ranks([20, 10, 10, 30]), [3.0, 1.5, 1.5, 4.0])
        self.assertAlmostEqual(spearman_correlation([1, 1, 3, 4], [4, 2, 3, 1]), -3 / math.sqrt(22.5))

    def test_scalar_validators(self):
        self.assertEqual(regression_coefficients_from_r(0.5, 2, 4), (1, 0.25))
        self.assertAlmostEqual(correlation_from_regression(-0.5, -0.5), -0.5)
        for fn, args in ((coefficient_of_determination, (True,)),
                         (coefficient_of_determination, (math.nan,)),
                         (coefficient_of_determination, (1.1,)),
                         (regression_coefficients_from_r, (0.5, 0, 1)),
                         (correlation_from_regression, (2, 2))):
            with self.subTest(function=fn.__name__, args=args), self.assertRaises((TypeError, ValueError)):
                fn(*args)

    def test_local_api(self):
        response = solve({"method": "pearson_correlation", "x": [1, 2, 3, 4], "y": [2, 5, 5, 8]})
        self.assertAlmostEqual(response["value"], 3 / math.sqrt(10))


if __name__ == "__main__":
    unittest.main(verbosity=2)
