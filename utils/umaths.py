from collections.abc import Iterable
from functools import reduce


def mult(digits: Iterable[int]):
    """Return the product of all list elements."""
    return reduce(lambda n1, n2: n1 * n2, digits, 1)
