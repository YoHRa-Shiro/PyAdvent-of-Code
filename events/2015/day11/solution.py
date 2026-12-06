import re
import string

from common.puzzle import Puzzle


class PasswordManager:
    BANNED_LETTERS_PATTERN: re.Pattern = re.compile("(i|l|o)")
    STRIGHTS_PATTERN: re.Pattern = re.compile(
        f"({'|'.join([string.ascii_lowercase[i : i + 3] for i in range(len(string.ascii_lowercase) - 2)])})"
    )
    PAIRS_PATTERN: re.Pattern = re.compile(r"(.+?)\1+")

    # ALLOWED_LETTERS: str = BANNED_LETTERS_PATTERN.sub("", string.ascii_lowercase)
    ALLOWED_LETTERS: str = string.ascii_lowercase

    def __init__(self, password: str):
        self.password: str = password

    def clean_password(self) -> None:
        # Too lazy to make this dynamic based on BANNED_LETTERS
        cleaned_password: str = ""

        # when we found the first banned letter, replace it and fill the rest behind with 'a'
        for letter in self.password:
            if letter not in (""):
                cleaned_password += letter
                continue

            cleaned_password += {"i": "j", "l": "m", "o": "p"}[letter]
            cleaned_password.ljust("a", len(self.password))

        self.password = cleaned_password

    def increment(self) -> None:
        index_to_increment: int = len(self.password) - 1
        letter: str = self.password[index_to_increment]
        next_letter_index: int = (PasswordManager.ALLOWED_LETTERS.index(letter) + 1) % len(PasswordManager.ALLOWED_LETTERS)

        # handle carries (go from 'z' to 'a')
        while next_letter_index == 0:
            self.password = (
                f"{self.password[:index_to_increment]}{self.ALLOWED_LETTERS[next_letter_index]}{self.password[index_to_increment + 1 :]}"
            )
            index_to_increment -= 1
            letter = self.password[index_to_increment]
            next_letter_index = (PasswordManager.ALLOWED_LETTERS.index(letter) + 1) % len(PasswordManager.ALLOWED_LETTERS)

        self.password = (
            f"{self.password[:index_to_increment]}{self.ALLOWED_LETTERS[next_letter_index]}{self.password[index_to_increment + 1 :]}"
        )

    def is_valid(self) -> bool:
        return all(
            [
                not self.BANNED_LETTERS_PATTERN.search(self.password),
                self.STRIGHTS_PATTERN.search(self.password),
                len(set(self.PAIRS_PATTERN.findall(self.password))) > 1,
            ]
        )


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        password_manager = PasswordManager(puzzle_input)

        password_manager.clean_password()
        password_manager.increment()
        while not password_manager.is_valid():
            password_manager.increment()

        return password_manager.password


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        return Puzzle1.solver(puzzle_input)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
