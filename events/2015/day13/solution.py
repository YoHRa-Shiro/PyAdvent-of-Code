import itertools
import re

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        sentences = puzzle_input.replace("lose ", "-").replace("gain  ", "").replace(".", "").split(";")
        matches = [re.search(r"^(\w+).*\s(-?\d+)\s.*\s(\w+)$", sentence) for sentence in sentences]

        # read happiness for one person towards another
        peoples: set[str] = set(match.group(1) for match in matches)
        individual_happiness: dict[str, int] = {f"{match.group(1)}-{match.group(3)}": int(match.group(2)) for match in matches}

        # now compute happiness between 2 people
        linked_happiness: dict[str, int] = {
            f"{p1}-{p2}": individual_happiness[f"{p1}-{p2}"] + individual_happiness[f"{p2}-{p1}"]
            for p1 in peoples
            for p2 in peoples
            if p1 != p2
        }

        return max(
            sum(linked_happiness[f"{p1}-{p2}"] for p1, p2 in zip(order, list(order[1:]) + [order[0]], strict=True))
            for order in itertools.permutations(peoples)
        )


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        sentences = puzzle_input.replace("lose ", "-").replace("gain  ", "").replace(".", "").split(";")
        matches = [re.search(r"^(\w+).*\s(-?\d+)\s.*\s(\w+)$", sentence) for sentence in sentences]

        # read happiness for one person towards another
        peoples: set[str] = set(match.group(1) for match in matches)
        individual_happiness: dict[str, int] = {f"{match.group(1)}-{match.group(3)}": int(match.group(2)) for match in matches}

        # add myself
        myself = "Shiro"
        individual_happiness.update({f"{myself}-{people}": 0 for people in peoples})
        individual_happiness.update({f"{people}-{myself}": 0 for people in peoples})
        peoples.add(myself)

        # now compute happiness between 2 peoples
        linked_happiness: dict[str, int] = {
            f"{p1}-{p2}": individual_happiness[f"{p1}-{p2}"] + individual_happiness[f"{p2}-{p1}"]
            for p1 in peoples
            for p2 in peoples
            if p1 != p2
        }

        return max(
            sum(linked_happiness[f"{p1}-{p2}"] for p1, p2 in zip(order, list(order[1:]) + [order[0]], strict=True))
            for order in itertools.permutations(peoples)
        )


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
