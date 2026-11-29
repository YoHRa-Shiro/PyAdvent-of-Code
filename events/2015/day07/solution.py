import functools
import re

import numpy as np

from common.puzzle import Puzzle

"""
LESSON ABOUT BITWISE LOGIC

1) BITWISE AND
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_AND

def:
Return a number whose binary reprensatation has a 1 in each bit position 
for which the corresponding bits of both operands are 1

example:
    a = 123      // 0000000001111011
    b = 456      // 0000000111001000
    a & b = 72   // 0000000001001000

2) BITWISE OR
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_OR

def:
Return a number whose binary reprensatation has a 1 in each bit position 
for which the corresponding bits of either or both operands are 1.

example:
    a = 105      // 0000000001101001
    b = 45       // 0000000000101101
    a | b = 109  // 0000000001101101

3) BITWISE LEFT SHIFT
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Left_shift

def:
Return a number whose binary reprensatation is the first operand shifted 
by the specific number of bits to the left.
Excess bits shifted off to the left are discards, 
and zero bits are shifted in from the right.

example:
    a = 10       // 0000000000001010
    b = 3        // 0000000000000011
    a << b = 80  // 0000000001010000 -- moved '1010' 3 times to the left

4) BITWISE RIGHT SHIFT
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Right_shift

def:
Return a number whose binary reprensatation is the first operand shifted 
by the specific number of bits to the right.
Excess bits shifted off to the left are discards, 
and copies of the leftmost bits are shifted in from the right (keeping the first operand's sign for the result).

example:
    a = 13       // 0000000000001101
    b = 2        // 0000000000000010
    a >> b = 3   // 0000000000000011 -- moved '1101' 2 times to the right

5) BITWISE NOT
https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Bitwise_NOT

def:
Return a number whose binary reprensatation has a 1 in each bit position
for which the corresponding bit of the operand is 0, and a 0 otherwise

example:
    a = 13       // 0000000000001101
    ~a = 65522   // 1111111111110010
"""


class WireSignal:
    GATES = {"AND": "&", "OR": "|", "NOT": "~", "LSHIFT": "<<", "RSHIFT": ">>"}
    instructions: list[str]

    @classmethod
    @functools.lru_cache
    def read_signal(cls, wire: str) -> str:
        if "" == wire:
            return ""
        try:
            return f"np.uint16({np.uint16(wire)})"
        except ValueError:
            return cls.calculate_signal(wire)

    @classmethod
    def calculate_signal(cls, target_wire: str = "a") -> np.uint16:
        instruction = next(instru for instru in cls.instructions if instru.endswith(f"-> {target_wire}"))

        bitwise_gate, _ = instruction.split(" -> ")

        # case for simple assignement
        if not re.search(r"\s?(AND|OR|NOT|LSHIFT|RSHIFT)\s?", bitwise_gate):
            return cls.read_signal(bitwise_gate)

        # case for gate logic
        left_wire, gate, right_wire = re.split(r"\s?(AND|OR|NOT|LSHIFT|RSHIFT)\s?", bitwise_gate)

        left_signal = cls.read_signal(left_wire)
        right_signal = cls.read_signal(right_wire)
        bitwise_gate = cls.GATES[gate]

        return str(eval(f"{left_signal} {bitwise_gate} {right_signal}"))


class Puzzle1(Puzzle, WireSignal, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        # clear cache so memoize doesn't keep values from one puzzle to another
        cls.read_signal.cache_clear()

        cls.instructions = puzzle_input.split(";")
        return int(cls.calculate_signal())


class Puzzle2(Puzzle, WireSignal, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        # clear cache so memoize doesn't keep values from one puzzle to another
        cls.read_signal.cache_clear()

        cls.instructions = puzzle_input.split(";")
        first_result = cls.calculate_signal()

        # clear cache to restart the process over again
        cls.read_signal.cache_clear()
        cls.instructions = re.sub(r"[^;]*-> b;", f"{first_result} -> b;", puzzle_input).split(";")

        return int(cls.calculate_signal())


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
