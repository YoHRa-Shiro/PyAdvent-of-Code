from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def largest_joltage(cls, bank: str):
        first_battery = max(bank[:-1])
        second_battery = max(bank[bank.index(first_battery) + 1 :])
        return int(first_battery + second_battery)

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        max_joltages = []
        for bank in puzzle_input.split(";"):
            max_joltages.append(cls.largest_joltage(bank))

        return sum(max_joltages)


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def largest_joltage(cls, bank: str, battery_left: int):
        if battery_left == 0:
            return ""

        max_battery = max(bank[: len(bank) - battery_left + 1])
        max_index = bank.index(max_battery)
        return max_battery + cls.largest_joltage(bank[max_index + 1 :], battery_left - 1)

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        max_joltages = []
        for bank in puzzle_input.split(";"):
            max_joltages.append(int(cls.largest_joltage(bank, 12)))

        return sum(max_joltages)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
