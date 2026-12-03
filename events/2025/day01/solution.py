from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        count_0, position = 0, 50
        for instruction in puzzle_input.split(";"):
            rotation, amount = instruction[0], int(instruction[1:])

            position = (position + amount) % 100 if "R" == rotation else (position - amount) % 100
            count_0 += 0 == position

        return count_0


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        count_0, current_position = 0, 50
        for instruction in puzzle_input.split(";"):
            rotation, amount, full_rotation = instruction[0], int(instruction[1:]) % 100, int(instruction[1:]) // 100

            count_0 += full_rotation
            next_position = current_position + amount if "R" == rotation else current_position - amount

            if current_position == 0:
                pass
            elif next_position < 1 or 99 < next_position:
                count_0 += 1

            current_position = next_position % 100

        return count_0


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
