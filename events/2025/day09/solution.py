import numpy as np

from common.puzzle import Puzzle
from dataclass.point2d import Point2D
from utils.umaths import area


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        data: list[list[str]] = [point.split(",") for point in puzzle_input.split(";")]
        points: list[Point2D] = [Point2D(int(p[0]), int(p[1])) for p in data]

        max_area = 0
        for i, p1 in enumerate(points):
            for p2 in points[i + 1 :]:
                curr_area = area(p1, p2)
                max_area = max(max_area, curr_area)
        return max_area


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def generate_border_shape(cls, shape: np.array, points: list[Point2D]):
        xs = np.array([p.x for p in points])
        ys = np.array([p.y for p in points])

        shape[xs, ys] = "#"
        for curr_p, next_p in zip(points, points[1:] + [points[0]], strict=True):
            if curr_p.x == next_p.x:  # move along y
                shape[curr_p.x, min(curr_p.y, next_p.y) + 1 : max(curr_p.y, next_p.y)] = "X"
            elif curr_p.y == next_p.y:  # move along x
                shape[min(curr_p.x, next_p.x) + 1 : max(curr_p.x, next_p.x), curr_p.y] = "X"

    @classmethod
    def compressor(cls, coords: list[int]):

        def compress(coord: int):
            # at which position will coord go inside coords if everything is sorted up ?
            all_coords = sorted(coords + [coord])
            coord_position = all_coords.index(coord)

            if coord_position == len(coords):
                return 2 * coord_position
            if coords[coord_position] == coord:
                return 2 * coord_position + 1
            return 2 * coord_position

        return compress

    @classmethod
    def is_outside(cls, shape: np.array, x: int, y: int):
        if x < 0 or y < 0 or x >= len(shape) or y >= len(shape[0]):
            return False
        if shape[x, y] != ".":
            return False

        xmin = max(0, x - 1)
        ymin = max(0, y - 1)
        return " " in shape[xmin : x + 2, ymin : y + 2]

    @classmethod
    def filled_outside(cls, shape: np.array):
        found_outside_tile = True
        while found_outside_tile:
            found_outside_tile = False
            for x in range(len(shape)):
                for y in range(len(shape)):
                    if cls.is_outside(shape, x, y):
                        found_outside_tile = True
                        shape[x, y] = " "

    @classmethod
    def filled_inside(cls, shape: np.array):
        shape[shape == "."] = "X"

    @classmethod
    def get_filled_shape(cls, points: list[Point2D]):

        xs = sorted(list(set(p.x for p in points)))
        ys = sorted(list(set(p.y for p in points)))
        x_compressor = cls.compressor(xs)
        y_compressor = cls.compressor(ys)

        points_shrink = [Point2D(x_compressor(p.x), y_compressor(p.y)) for p in points]

        max_x = max(points_shrink, key=lambda p: p.x).x + 2
        max_y = max(points_shrink, key=lambda p: p.y).y + 2
        shape = np.full((max_x, max_y), ".")
        shape[max_x - 1 :,] = " "
        shape[:, max_y - 1] = " "

        cls.generate_border_shape(shape, points_shrink)
        cls.filled_outside(shape)
        cls.filled_inside(shape)

        return shape, points_shrink

    @classmethod
    def is_contained(cls, shape: np.array, p1: Point2D, p2: Point2D):
        all_xs = [x for x in range(min(p1.x, p2.x), max(p1.x, p2.x) + 1)]
        all_ys = [y for y in range(min(p1.y, p2.y), max(p1.y, p2.y) + 1)]

        border_points = [Point2D(p1.x, y) for y in all_ys]
        border_points += [Point2D(p2.x, y) for y in all_ys]
        border_points += [Point2D(x, p1.y) for x in all_xs]
        border_points += [Point2D(x, p2.y) for x in all_xs]

        xs = np.array([p.x for p in border_points])
        ys = np.array([p.y for p in border_points])

        return not any(point == " " for point in shape[xs, ys])

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        data: list[list[str]] = [point.split(",") for point in puzzle_input.split(";")]
        points: list[Point2D] = [Point2D(int(p[0]), int(p[1])) for p in data]

        shape_shrink, points_shrink = cls.get_filled_shape(points)

        max_area = 0
        for i, p1 in enumerate(points_shrink):
            for j, p2 in enumerate(points_shrink[i + 1 :]):
                real_p1, real_p2 = points[i], points[j + i + 1]
                curr_area = area(real_p1, real_p2)
                if curr_area > max_area and cls.is_contained(shape_shrink, p1, p2):
                    max_area = curr_area
        return max_area


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
