from common.puzzle import Puzzle


class Program:
    # I moved 'r' at the end, the cycle is the same but math are simpler for part 2 :eyes:
    WAYPOINTS_ORDER: str = "oygbvr"

    @classmethod
    def compute_distance(cls, starting_waypoint: str, target_waypoint: str) -> int:

        if starting_waypoint == target_waypoint:
            return len(cls.WAYPOINTS_ORDER)

        return (cls.WAYPOINTS_ORDER.index(target_waypoint) - cls.WAYPOINTS_ORDER.index(starting_waypoint)) % len(cls.WAYPOINTS_ORDER)


class Puzzle1(Puzzle, Program, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        # we start on 'r'
        program = "r" + puzzle_input

        return sum(cls.compute_distance(program[i], program[i + 1]) for i in range(len(program) - 1))


class Puzzle2(Puzzle, Program, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        # we start on 'r'
        program = "r" + puzzle_input
        # sort everything in order: first red, then violet, then blue, then ...
        sorted_program = "".join(waypoint * program.count(waypoint) for waypoint in cls.WAYPOINTS_ORDER[::-1])

        return sum(cls.compute_distance(sorted_program[i], sorted_program[i + 1]) for i in range(len(sorted_program) - 1))


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
