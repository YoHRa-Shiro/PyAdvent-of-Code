import re

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def is_invalid(cls, id: int):
        str_id = str(id)
        size = len(str_id)
        if size % 2 == 1:
            return False  # odd lenght numbers cannot be invalid
        return str_id[: size // 2] == str_id[size // 2 :]

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        invalid_ids: list[int] = []

        for ids_range in puzzle_input.split(";"):
            first_id, last_id = ids_range.split("-")

            for id in range(int(first_id), int(last_id) + 1):
                if cls.is_invalid(id):
                    invalid_ids.append(id)

        return sum(invalid_ids)


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def is_invalid(cls, id: int):
        str_id = str(id)
        return re.match(r"^(\d+)\1+$", str_id)

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        invalid_ids: list[int] = []

        for ids_range in puzzle_input.split(";"):
            first_id, last_id = ids_range.split("-")

            for id in range(int(first_id), int(last_id) + 1):
                if cls.is_invalid(id):
                    invalid_ids.append(id)

        return sum(invalid_ids)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
