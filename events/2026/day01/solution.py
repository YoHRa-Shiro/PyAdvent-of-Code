from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        ids = puzzle_input.split(";")

        ids_count = [f"{ids.count(i)}-{i}" for i in set(ids)]
        ids_count.sort(key=lambda id_count: int(id_count.split("-")[0]), reverse=True)
        ids_sorted = map(lambda id_cout: int(id_cout.split("-")[1]), ids_count)

        contraptions, gizmos, apparatuses, *_ = ids_sorted
        return contraptions * gizmos * apparatuses


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        ids = puzzle_input.split(";")

        ids_count = [f"{ids.count(i)}-{i}" for i in set(ids)]
        ids_count.sort(key=lambda id_count: int(id_count.split("-")[0]), reverse=False)
        ids_sorted = map(lambda id_cout: int(id_cout.split("-")[1]), ids_count)

        thingamabobs, thingamajigs, screws, *_ = ids_sorted
        return thingamabobs * thingamajigs * screws


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
