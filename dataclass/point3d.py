import math
from dataclasses import dataclass


@dataclass
class Point3D:
    x: int
    y: int
    z: int

    def __repr__(self):
        return f"({self.x},{self.y},{self.z})"

    def __hash__(self):
        return hash(math.sqrt(self.x**2 + self.y**2 + self.z**2))
