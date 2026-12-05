import functools
import itertools
import re

import numpy as np
import z3

from common.puzzle import Puzzle


class State:
    def __init__(self, light_pos: list, nb_lights: int):
        self.state = np.full(nb_lights, False)
        self.state[[int(pos) for pos in light_pos]] = True

    def add(self, other):
        self.state = np.logical_xor(self.state, other.state)
        return self

    def __repr__(self):
        return f"[{''.join(['#' if light else '.' for light in self.state])}]"


class Machine:
    def __init__(self, target_state: str, states):
        self.target_state: State = State([i for i, light in enumerate(target_state) if light == "#"], len(target_state))
        self.states = states
        self.nb_lights = len(target_state)
        self.nb_buttons = len(states)

    def __repr__(self):
        return f"[{''.join(['#' if light else '.' for light in self.state])}]"

    def reset_state(self):
        self.states = np.full(self.target_state.shape[0], False)

    def start(self):
        nb_state = 1
        while nb_state < 20:
            for state_pos in itertools.combinations(range(self.nb_buttons), nb_state):
                final_state = sum_states(self.states[list(state_pos)], self.nb_lights)
                if all(final_state.state == self.target_state.state):
                    return nb_state

            nb_state += 1


def sum_states(states: list[State], nb_lights: int):
    return functools.reduce(lambda s1, s2: s1.add(s2), states, State([], nb_lights))


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        data = puzzle_input.split(";")
        count = 0
        for machine_data in data:
            target_state = re.search(r"(?<=\[).+(?=\])", machine_data)[0]
            nb_lights = len(target_state)

            states_data = re.findall(r"(?<=\().+?(?=\))", machine_data)
            states = np.array([State(state.split(","), nb_lights) for state in states_data])
            machine = Machine(target_state, states)

            count += machine.start()
        return count


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def get_variables(cls, states: list[str], joltages: str):
        Y = [int(joltage) for joltage in joltages.split(",")]

        buttons_str = [button.split(",") for button in states]
        buttons = [[int(val) for val in button] for button in buttons_str]
        M = np.full((len(Y), len(buttons)), 0, dtype=int)
        for i, button in enumerate(buttons):
            M[button, i] = 1

        X = [z3.Int(f"x{i + 1}") for i in range(len(buttons))]

        return M, X, Y

    @classmethod
    def find_best_model(cls, M, X, Y):
        maximum_click = sum(Y)
        previous_model = None

        while maximum_click > 0:
            # define model
            S = z3.Solver()

            for equation, y in zip(M, Y, strict=True):
                S.add(sum([value * x for value, x in zip(equation, X, strict=True)]) == y)
            for x in X:
                S.add(x <= max(Y))
                S.add(x > -1)
            S.add(sum(X) < maximum_click)

            if S.check() == z3.unsat:
                return previous_model

            previous_model = S
            maximum_click = cls.eval_model(S.model(), X)

    @classmethod
    def eval_model(cls, model, X):
        return sum([model[x].as_long() for x in X])

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        data = puzzle_input.split(";")
        count = 0

        for machine_data in data:
            states = re.findall(r"(?<=\().+?(?=\))", machine_data)
            joltages = re.findall(r"(?<={).+?(?=\})", machine_data)[0]

            M, X, Y = cls.get_variables(states, joltages)
            solver = cls.find_best_model(M, X, Y)
            count += cls.eval_model(solver.model(), X)

        return count


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
