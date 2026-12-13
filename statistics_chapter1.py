"""Pure-Python numerical solvers for the Chapter 1 local beta."""

from math import isfinite, sqrt


def validate_finite_numbers(*values):
    if not all(
        isinstance(value, (int, float)) and not isinstance(value, bool)
        for value in values
    ):
        raise TypeError("Inputs must be numeric.")

    try:
        finite = all(isfinite(value) for value in values)
    except OverflowError as error:
        raise ValueError("Inputs must be finite numbers in the supported range.") from error

    if not finite:
        raise ValueError("Inputs must be finite numbers.")


def validate_paired_data(x, y):
    if not isinstance(x, (list, tuple)) or not isinstance(y, (list, tuple)):
        raise TypeError("X and Y must be lists or tuples.")
    if len(x) != len(y):
        raise ValueError("X and Y must have equal lengths.")
    if len(x) < 2:
        raise ValueError("At least two observations are required.")
    validate_finite_numbers(*x, *y)


def _centered_sums(x, y):
    x_bar = sum(x) / len(x)
    y_bar = sum(y) / len(y)
    s_xy = sum((a - x_bar) * (b - y_bar) for a, b in zip(x, y))
    s_xx = sum((a - x_bar) ** 2 for a in x)
    s_yy = sum((b - y_bar) ** 2 for b in y)
    return x_bar, y_bar, s_xy, s_xx, s_yy


def regression_y_on_x(x, y):
    """Return (intercept a, slope b) for predicted Y from X."""
    validate_paired_data(x, y)
    x_bar, y_bar, s_xy, s_xx, _ = _centered_sums(x, y)
    if s_xx == 0:
        raise ValueError("X values must not be identical.")
    b = s_xy / s_xx
    return y_bar - b * x_bar, b


def regression_x_on_y(x, y):
    """Return (intercept c, slope d) for predicted X from Y."""
    validate_paired_data(x, y)
    x_bar, y_bar, s_xy, _, s_yy = _centered_sums(x, y)
    if s_yy == 0:
        raise ValueError("Y values must not be identical.")
    d = s_xy / s_yy
    return x_bar - d * y_bar, d


def pearson_correlation(x, y):
    validate_paired_data(x, y)
    _, _, s_xy, s_xx, s_yy = _centered_sums(x, y)
    if s_xx == 0 or s_yy == 0:
        raise ValueError("Correlation cannot be calculated when either variable is constant.")
    return s_xy / sqrt(s_xx * s_yy)


def regression_coefficients_from_r(r, sx, sy):
    validate_finite_numbers(r, sx, sy)
    if not -1 <= r <= 1:
        raise ValueError("Correlation must be between -1 and 1.")
    if sx <= 0 or sy <= 0:
        raise ValueError("Standard deviations must be positive.")
    return r * sy / sx, r * sx / sy


def correlation_from_regression(b_yx, b_xy):
    validate_finite_numbers(b_yx, b_xy)
    product = b_yx * b_xy
    if product < 0:
        raise ValueError("Regression coefficients must have the same sign.")
    if product > 1:
        raise ValueError("The product of regression coefficients cannot exceed 1.")
    if product == 0:
        return 0.0
    return (-1 if b_yx < 0 else 1) * sqrt(product)


def coefficient_of_determination(r):
    validate_finite_numbers(r)
    if not -1 <= r <= 1:
        raise ValueError("Correlation must be between -1 and 1.")
    return r**2


def calculate_ranks(values):
    if not isinstance(values, (list, tuple)):
        raise TypeError("Values must be a list or tuple.")
    if not values:
        raise ValueError("Data cannot be empty.")
    validate_finite_numbers(*values)

    ordered = sorted(enumerate(values), key=lambda pair: pair[1])
    ranks = [0.0] * len(values)
    i = 0
    while i < len(ordered):
        j = i + 1
        while j < len(ordered) and ordered[j][1] == ordered[i][1]:
            j += 1
        average_rank = ((i + 1) + j) / 2
        for position in range(i, j):
            ranks[ordered[position][0]] = average_rank
        i = j
    return ranks


def spearman_correlation(x, y):
    validate_paired_data(x, y)
    return pearson_correlation(calculate_ranks(x), calculate_ranks(y))
