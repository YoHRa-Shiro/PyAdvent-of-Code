import math

import numpy as np

from common.puzzle import Puzzle
from dataclass.point2d import Point2D
from utils.umaths import distance2


class LightingManual:
    @classmethod
    def get_light_connections(cls, instructions: list[str]) -> dict[str, set[str]]:
        light_connections: dict[str, set[str]] = dict()

        for instruction in instructions:
            light_id, wires = instruction.split("-")
            light_id = int(light_id)
            wires = list(int(wire) for wire in wires.split(","))

            if light_id not in light_connections:
                light_connections[light_id] = set()
            light_connections[light_id].update(wires)

            for wire in wires:
                if wire not in light_connections:
                    light_connections[wire] = set()
                light_connections[wire].add(light_id)

        return light_connections

    @classmethod
    def get_light_grid(cls, light_connections: dict[str, set[str]]):
        grid_shape = int(math.sqrt(len(light_connections)))
        light_grid = np.zeros((grid_shape, grid_shape), dtype=int)

        # init first column:
        corners = [light_id for light_id, wires in light_connections.items() if len(wires) == 2]
        light_grid[0, 0] = corners[0]

        for row in range(1, grid_shape):
            above_light_id = light_grid[row - 1, 0]
            # remove light ids that are already in the grid
            remaining_lights_ids = [light for light in light_connections[above_light_id] if light not in light_grid]
            # keep only light from the edge (3 wires max)
            remaining_lights_ids = [light for light in remaining_lights_ids if len(light_connections[light]) < 4]

            light_grid[row, 0] = remaining_lights_ids[0]

        # init other columns
        for col in range(1, grid_shape):
            for row in range(0, grid_shape):
                left_light_id = light_grid[row, col - 1]
                # remove lights already mapped
                remaining_lights_ids = [light for light in light_connections[left_light_id] if light not in light_grid]

                light_grid[row, col] = remaining_lights_ids[0]

        return light_grid


class Puzzle1(Puzzle, LightingManual, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        instructions: list[str] = puzzle_input.split(";")

        light_connections = cls.get_light_connections(instructions)
        light_grid = cls.get_light_grid(light_connections)

        return np.take(light_grid, light_grid.size // 2)


class Puzzle2(Puzzle, LightingManual, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str) -> str:
        instructions: list[str] = puzzle_input.split(";")

        light_connections = cls.get_light_connections(instructions)
        light_grid = cls.get_light_grid(light_connections)

        final_light_1_coord = Point2D(47, 30)
        final_light_2_coord = Point2D(29, 59)
        final_light_3_coord = Point2D(56, 35)

        # first find the correct rotation
        rotate_light_grid = np.copy(light_grid)
        found = False
        for light_grid_copy in (light_grid, np.flip(light_grid, axis=0)):
            if found:
                break
            for rotation in range(4):
                rotate_light_grid = np.rot90(light_grid_copy, rotation)

                ligth_1 = np.where(rotate_light_grid == 1)
                ligth_2 = np.where(rotate_light_grid == 2)
                ligth_3 = np.where(rotate_light_grid == 3)

                light_1_coord = Point2D(ligth_1[0][0], ligth_1[1][0])
                light_2_coord = Point2D(ligth_2[0][0], ligth_2[1][0])
                light_3_coord = Point2D(ligth_3[0][0], ligth_3[1][0])

                if (
                    distance2(light_1_coord, final_light_1_coord)
                    == distance2(light_2_coord, final_light_2_coord)
                    == distance2(light_3_coord, final_light_3_coord)
                ):
                    found = True
                    break

        if not found:
            return "-1,-1"

        # compute translation
        dx = final_light_1_coord.x - light_1_coord.x
        dy = final_light_1_coord.y - light_1_coord.y

        ligth_2026 = np.where(rotate_light_grid == 2026)
        return f"{ligth_2026[0][0] + dx},{ligth_2026[1][0] + dy}"


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
