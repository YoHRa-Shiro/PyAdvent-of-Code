import itertools
import re
from functools import partial

from common.puzzle import Puzzle


class FancyMicrowave:
    screen: str

    @classmethod
    def reset_screen(cls) -> None:
        cls.screen = "0"

    @classmethod
    def set_screen(cls, value: str) -> None:
        cls.screen = value

    @classmethod
    def fail_safe(cls, value: str):
        if len(value) > 4:
            return
        cls.screen = value

    @classmethod
    def append(cls, value: str):
        cls.fail_safe(value if cls.screen == "0" else cls.screen + value)

    @classmethod
    def multiplies(cls, value: str):
        cls.fail_safe(str(int(cls.screen) * int(value)))

    @classmethod
    def divide(cls, value: str):
        cls.fail_safe(str(int(cls.screen) // int(value)))

    @classmethod
    def replace(cls, old: str, new: str):
        cls.fail_safe(cls.screen.replace(old, new))

    @classmethod
    def oct(cls):
        cls.fail_safe(f"{int(cls.screen):o}")

    @classmethod
    def bksp(cls):
        cls.fail_safe("0" if len(cls.screen) == 1 else cls.screen[:-1])


class Program:
    @classmethod
    def get_button_calls(cls, buttons: str):
        button_calls = {}

        for button in buttons:
            if button == "oct":
                button_calls[button] = partial(FancyMicrowave.oct)
            elif button == "bksp":
                button_calls[button] = partial(FancyMicrowave.bksp)
            elif "->" in button:
                button_calls[button] = partial(FancyMicrowave.replace, *button.split("->"))
            elif "/" in button:
                button_calls[button] = partial(FancyMicrowave.divide, button.replace("/", ""))
            elif "*" in button:
                button_calls[button] = partial(FancyMicrowave.multiplies, button.replace("*", ""))
            else:
                button_calls[button] = partial(FancyMicrowave.append, button)

        return button_calls


class Puzzle1(Puzzle, Program, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        buttons = re.sub(r"\[|\]", "", puzzle_input).split(" ")
        button_call = cls.get_button_calls(buttons)

        reachable_outputs = set()

        maximum_button: int = 3
        for nb in range(maximum_button + 1):
            for sequence in itertools.product(buttons, repeat=nb):
                FancyMicrowave.reset_screen()
                for button in sequence:
                    button_call[button]()
                reachable_outputs.add(int(FancyMicrowave.screen))

        return sum(reachable_outputs)


class Puzzle2(Puzzle, Program, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        buttons = re.sub(r"\[|\]", "", puzzle_input).split(" ")
        button_call = cls.get_button_calls(buttons)

        reachable_outputs: set[str] = set()
        options_to_explore: set[str] = set("0")

        while len(options_to_explore) != 0:
            for value in options_to_explore.copy():
                new_values_found: set[str] = set()

                for button in buttons:
                    FancyMicrowave.set_screen(value)
                    button_call[button]()
                    output = FancyMicrowave.screen
                    if output not in reachable_outputs and output not in options_to_explore:
                        new_values_found.add(output)

                if len(new_values_found):
                    # new values found for current value
                    reachable_outputs.update(new_values_found)
                    options_to_explore.update(new_values_found)
                else:
                    # remove current value from options_to_explore, as all possible outputs are already found for this one
                    options_to_explore.remove(value)

        return sum(int(value) for value in reachable_outputs)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
