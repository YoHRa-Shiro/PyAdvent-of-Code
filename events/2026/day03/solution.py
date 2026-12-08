import numpy as np

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    """
    Note: I first think about looking at the empty spot instead of the trees, and deduce the number of squares that I can eliminate.
    But I was afraid of collisions, so let's brute force the problem.
    """

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        forest = np.array([list(row) for row in puzzle_input.split(";")])
        binary_forest = forest == "#"

        return sum(
            sum(sum(binary_forest[np.ix_([row, row + square_size], [col, col + square_size])])) == 4
            for row in range(len(binary_forest) - 1)
            for col in range(len(binary_forest[0]) - 1)
            for square_size in range(1, min(len(binary_forest) - row, len(binary_forest[0]) - col))
        )


class Puzzle2(Puzzle, part="part2"):
    """
    Brute force is not a thing anymore here...
    Idea: check each pair of trees, compute the 2 remaining tree positions, and check if there are trees as well.
    I could do the same for first part, but it was my original slow-ass idea, I keep it :snake:
    """

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        forest = np.array([list(row) for row in puzzle_input.split(";")])
        tree_indeces: list[str] = np.where(forest == "#")
        forest_size: int = len(forest)

        square_checked: set[str] = set()
        square_count: int = 0

        for x1, y1 in zip(*tree_indeces, strict=True):
            for x2, y2 in zip(*tree_indeces, strict=True):
                if x1 == x2 and y1 == y2:
                    continue

                dy = y2 - y1
                dx = x2 - x1

                x3, y3 = x1 + dy, y1 - dx
                x4, y4 = x2 + dy, y2 - dx

                if not all(-1 < coord < forest_size for coord in (x3, y3, x4, y4)):
                    # at least 1 point is out of bounds
                    continue

                if not (forest[x3][y3] == forest[x4][y4] == "#"):
                    # at least 1 point is not a tree
                    continue

                square_id = ";".join(sorted([f"{x1},{y1}", f"{x2},{y2}", f"{x3},{y3}", f"{x4},{y4}"]))
                if square_id in square_checked:
                    # this square was already count before
                    continue

                square_checked.add(square_id)
                square_count += 1

        return square_count


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
