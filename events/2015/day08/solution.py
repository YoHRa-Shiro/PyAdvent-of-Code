from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        # no part of the problem, but due to the way I read input, I need to do this manually...
        # \\\\ TO \\\\\\\\
        # \\x([0-9a-f]{2}) TO \\x\1
        # "\n" TO \\";\\"
        santa_list = puzzle_input.split(";")

        nb_in_string_literals = sum(map(lambda elem: len(elem.replace('"', r"\"")) - 2, santa_list))
        nb_in_memory = sum(map(lambda elem: len(bytes(elem, "utf-8").decode("unicode_escape")) - 2, santa_list))

        return nb_in_string_literals - nb_in_memory


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        # fact: the number of \ needed to be add is litterally the number of " and \ in the input
        santa_list = puzzle_input.replace('"', r"\"")

        return santa_list.count("\\") + santa_list.count('"')


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
