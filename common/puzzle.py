import re
import sys
from abc import ABC, abstractmethod

from common.puzzle_data import Example
from utils.enum import Colors
from utils.loader import load_data, load_lore
from utils.ustr import errors_report, single_example_error_message, success_report


class Puzzle(ABC):
    def __init_subclass__(cls, *, part: str, **kwargs):
        super().__init_subclass__(**kwargs)

        cls.module_file = sys.modules[cls.__module__].__file__
        cls.part = part
        cls.puzzle_data = load_data(cls.module_file, part)

    @classmethod
    def input(cls) -> str:
        """Return the main puzzle input of the current puzzle"""
        return cls.puzzle_data.input

    @classmethod
    def examples(cls) -> list[Example]:
        """Return all examples of the current puzzle"""
        return cls.puzzle_data.examples

    @classmethod
    def display_lore(cls) -> None:
        """Display the lore of the current puzzle"""
        print(f"{Colors.GRAY}{load_lore(cls.module_file, cls.part)}{Colors.RESET}")

    @classmethod
    @abstractmethod
    def solver(cls, puzzle_input: str) -> int | str:
        """Algorithm that solve the puzle for a given `puzzle_input`"""
        raise NotImplementedError("Missing function 'solvers' definition")

    @classmethod
    def solution(cls) -> int:
        """Display the solution of the current puzzle"""
        print(f"{Colors.CYAN}Solution for this problem: {Colors.BOLD}{Colors.RED}{cls.solver(cls.input())}{Colors.RESET}")

    @classmethod
    def verify(cls):
        """Test the solver algorithm with all given examples"""
        errors_message: list[str] = []

        for example in cls.examples():
            computed_result = cls.solver(example.input)

            if example.result != computed_result:
                errors_message.append(single_example_error_message(example.input, example.result, computed_result))

        if errors_message:
            print(errors_report(len(errors_message), len(cls.examples())))
            print("\n".join(errors_message))
            exit()

        print(success_report(len(cls.examples())))

    @classmethod
    def resolve(cls, show_lore=False) -> None:
        """Pretty print the full problem lore, tests and solution"""
        lore_header: str = load_lore(cls.module_file, "part1").split("\n")[0]
        puzzle_title: str = re.sub(r"\s*---\s*", "", lore_header)

        print(f"{Colors.GRAY}--------{Colors.RESET}")
        print(f"{Colors.CYAN}{puzzle_title} - {Colors.MAGENTA}{cls.part}{Colors.RESET}")
        if show_lore:
            cls.display_lore()
            print()
        cls.verify()
        cls.solution()
        print(f"{Colors.GRAY}--------{Colors.RESET}")
