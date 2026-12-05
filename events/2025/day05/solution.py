from common.puzzle import Puzzle
from dataclass.interval import Interval


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def is_id_in_range(self, food_id: int, food_ranges: list[range]):
        return any(food_id in food_range for food_range in food_ranges)

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        food_ranges, food_ids = puzzle_input.split(";;")

        food_ranges = [range(int(food_range.split("-")[0]), int(food_range.split("-")[1]) + 1) for food_range in food_ranges.split(";")]
        food_ids = [int(food_id) for food_id in food_ids.split(";")]

        return sum([cls.is_id_in_range(food_id, food_ranges) for food_id in food_ids])


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def is_id_in_range(self, food_id: int, food_ranges: list[range]):
        return any(food_id in food_range for food_range in food_ranges)

    @classmethod
    def merge_ranges(cls, range1: str, range2: str) -> str:
        frange1 = Interval(int(range1.split("-")[0]), int(range1.split("-")[1]))
        frange2 = Interval(int(range2.split("-")[0]), int(range2.split("-")[1]))

        if frange2.start > frange1.end:
            return f"{frange1.start}-{frange1.end};{frange2.start}-{frange2.end};"
        if frange2.end > frange2.end:
            return f"{frange1.start}-{frange2.end};"
        if frange2.end <= frange2.end:
            return f"{frange1.start}-{frange1.end};"

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        food_ranges, _ = puzzle_input.split(";;")

        food_ranges = [Interval(int(food_range.split("-")[0]), int(food_range.split("-")[1])) for food_range in food_ranges.split(";")]
        food_ranges.sort(key=lambda x: x.start)

        last_range_end, nb_fresh_food = food_ranges[0].end, len(food_ranges[0])
        for food_range in food_ranges[1:]:
            if food_range.start > last_range_end:
                nb_fresh_food += len(food_range)
            elif food_range.end > last_range_end:
                nb_fresh_food += len(Interval(last_range_end + 1, food_range.end))
            last_range_end = max(food_range.end, last_range_end)

        return nb_fresh_food


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
