import math
from dataclasses import dataclass


@dataclass
class Point2D:
    x: int
    y: int

    def __repr__(self):
        return f"({self.x},{self.y})"

    def __hash__(self):
        return hash(math.sqrt(self.x**2 + self.y**2))
