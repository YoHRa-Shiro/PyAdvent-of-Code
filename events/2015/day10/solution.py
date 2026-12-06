import re

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def look_and_say(cls, sequence: str) -> str:
        # inspire from the "prime regex" formula.
        # return a list of tuple, first elem will give us the len, second the digit
        matches = re.findall(r"((\d+?)\2*)", sequence)
        return "".join(str(len(rep)) + digit for rep, digit in matches)

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        sequence, rep = puzzle_input.split(";")
        for _ in range(int(rep)):
            sequence = cls.look_and_say(sequence)
        return len(sequence)


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        return Puzzle1.solver(puzzle_input)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
