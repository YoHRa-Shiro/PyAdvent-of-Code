import re

import numpy as np

from common.puzzle import Puzzle
from utils.umaths import mult


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        calculs = np.array([re.split(r"\s+", line.strip()) for line in puzzle_input.split(";")])

        total = 0
        for col in range(len(calculs[0])):
            digits = [int(n) for n in calculs[:-1, col]]
            operator = calculs[-1, col]

            if "+" == operator:
                total += sum(digits)
            if "*" == operator:
                total += mult(digits)

        return total


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        data = puzzle_input.split(";")
        operator_lines = re.findall(r"[\*\+]\s+(?=\s[\*\+]|$)", data[-1])

        total = 0
        pointer = 0
        for operator in operator_lines:
            nb_char = len(operator)
            digits = np.array(np.array([list(d[pointer : pointer + nb_char]) for d in data[:-1]]))
            digits = [int("".join(d)) for d in digits.T]

            if "+" in operator:
                total += sum(digits)
            if "*" in operator:
                total += mult(digits)
            pointer += nb_char + 1

        return total


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
