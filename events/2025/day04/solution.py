from common.puzzle import Puzzle


class Paper:
    @classmethod
    def count_paper(cls, garage, i, j):
        return sum(
            [
                garage[i - 1][j - 1] == "@",
                garage[i][j - 1] == "@",
                garage[i + 1][j - 1] == "@",
                garage[i - 1][j] == "@",
                garage[i + 1][j] == "@",
                garage[i - 1][j + 1] == "@",
                garage[i][j + 1] == "@",
                garage[i + 1][j + 1] == "@",
            ]
        )

    @classmethod
    def remove_paper(cls, garage: list):
        nb_accessible_paper = 0
        garage_copy = garage.copy()

        for i in range(1, len(garage) - 1):
            for j in range(1, len(garage[0]) - 1):
                if garage[i][j] != "@":
                    continue
                if cls.count_paper(garage, i, j) < 4:
                    nb_accessible_paper += 1
                    garage_copy[i] = garage_copy[i][:j] + "." + garage_copy[i][j + 1 :]

        return nb_accessible_paper, garage_copy


class Puzzle1(Puzzle, Paper, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        garage = [f".{line}." for line in puzzle_input.split(";")]
        garage = ["." * len(garage[0]), *garage, "." * len(garage[0])]

        nb_accessible_paper = 0
        for i in range(1, len(garage) - 1):
            for j in range(1, len(garage[0]) - 1):
                if garage[i][j] != "@":
                    continue
                nb_accessible_paper += cls.count_paper(garage, i, j) < 4
        return nb_accessible_paper


class Puzzle2(Puzzle, Paper, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        garage = [f".{line}." for line in puzzle_input.split(";")]
        garage = ["." * len(garage[0]), *garage, "." * len(garage[0])]
        nb_accessible_paper, removed_paper = -1, 0

        while nb_accessible_paper != 0:
            nb_accessible_paper, garage = cls.remove_paper(garage)
            removed_paper += nb_accessible_paper

        return removed_paper


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
