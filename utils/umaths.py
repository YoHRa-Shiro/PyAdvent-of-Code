import math
from collections.abc import Iterable
from functools import reduce

from dataclass.point2d import Point2D
from dataclass.point3d import Point3D


def mult(digits: Iterable[int]) -> int:
    """Return the product of all list elements."""
    return reduce(lambda n1, n2: n1 * n2, digits, 1)


def distance3(p1: Point3D, p2: Point3D) -> int:
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2 + (p1.z - p2.z) ** 2)


def distance2(p1: Point2D, p2: Point2D) -> int:
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)


def area(p1: Point2D, p2: Point2D) -> int:
    return (max(p1.x, p2.x) - min(p1.x, p2.x) + 1) * (max(p1.y, p2.y) - min(p1.y, p2.y) + 1)
