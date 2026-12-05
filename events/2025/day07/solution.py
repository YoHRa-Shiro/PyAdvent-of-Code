from functools import lru_cache

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def fill_manifold(cls, manifold: list[list[str]], line: int, col: int):
        if line == len(manifold):
            return

        elem = manifold[line][col]
        if "|" == elem:
            return
        if "^" == elem:
            manifold[line][col] = "x"
            cls.fill_manifold(manifold, line, col - 1)
            cls.fill_manifold(manifold, line, col + 1)
        if "." == elem:
            manifold[line][col] = "|"
            cls.fill_manifold(manifold, line + 1, col)

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        manifold = [list(line) for line in puzzle_input.split(";")]
        start_pos = manifold[0].index("S")
        cls.fill_manifold(manifold, 1, start_pos)

        flat_manifold: str = "".join(["".join(line) for line in manifold])
        return flat_manifold.count("x")


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    @lru_cache
    def count_timeline_manifold(cls, manifold: tuple[list[str]], line: int, col: int):
        if line == len(manifold):
            return 1

        if "^" == manifold[line][col]:
            return cls.count_timeline_manifold(manifold, line, col - 1) + cls.count_timeline_manifold(manifold, line, col + 1)

        return cls.count_timeline_manifold(manifold, line + 1, col)

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        manifold = [tuple(line) for line in puzzle_input.split(";")]
        start_pos = manifold[0].index("S")
        return cls.count_timeline_manifold(tuple(manifold), 1, start_pos)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
