from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def get_available_area(self, area: str):
        dims, _ = area.split(": ")
        return int(dims.split("x")[0]) * int(dims.split("x")[1])

    @classmethod
    def get_gifts_box_area(self, area: str):
        _, gifts_nb = area.split(": ")
        return 9 * sum(int(gift_nb) for gift_nb in gifts_nb.split(" "))

    @classmethod
    def get_gifts_area(self, area: str, gifts_size: list[int]):
        _, gifts_nb = area.split(": ")
        return sum(gifts_size[i] * int(gift_nb) for i, gift_nb in enumerate(gifts_nb.split(" ")))

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        *gifts, areas = puzzle_input.split(";;")
        gifts_size = [gift.count("#") for gift in gifts]

        obvious = 0
        for area in areas.split(";"):
            available_area = cls.get_available_area(area)
            gift_box_area = cls.get_gifts_box_area(area)
            gift_area = cls.get_gifts_area(area, gifts_size)

            if available_area >= gift_box_area:
                obvious += 1
            elif gift_area <= available_area:
                raise MemoryError("You're screwed")
        return obvious


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        # No part 2 here
        pass


if __name__ == "__main__":
    Puzzle1.resolve()
    # Puzzle2.resolve()
