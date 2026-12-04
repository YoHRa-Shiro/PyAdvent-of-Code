from common.puzzle import Puzzle


class Printer:
    @classmethod
    def number_instructions(cls, barcode: str) -> int:
        nb_instru = 0
        while True:
            nb_instru += 1

            if all(len(set(barcode[i::nb_instru].replace("?", ""))) <= 1 for i in range(nb_instru)):
                return nb_instru


class Puzzle1(Puzzle, Printer, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        barcodes: str = puzzle_input.split(";")
        return sum(cls.number_instructions(barcode) for barcode in barcodes)


class Puzzle2(Puzzle, Printer, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        barcode: str = puzzle_input.replace(";", "")
        return cls.number_instructions(barcode)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
