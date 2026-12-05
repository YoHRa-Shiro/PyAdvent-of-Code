from functools import lru_cache

from common.puzzle import Puzzle


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def count_path(self, hash_map: dict, key: str):

        @lru_cache
        def test(key: str):
            if "out" == key:
                return 1

            res = 0
            for k in hash_map[key]:
                res += test(k)
            return res

        return test(key)

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        hash_map = {}
        for data in puzzle_input.split(";"):
            key, val = data.split(":")
            hash_map[key] = val.strip().split(" ")

        return cls.count_path(hash_map, "you")


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def count_path(self, hash_map: dict, key: str):

        @lru_cache
        def test(key: str):
            if "out" == key:
                return {"nothing": 1, "only_dac": 0, "only_fft": 0, "all": 0}

            res = {"nothing": 0, "only_dac": 0, "only_fft": 0, "all": 0}
            for k in hash_map[key]:
                new_res = test(k)
                res["nothing"] += new_res["nothing"]
                res["only_dac"] += new_res["only_dac"]
                res["only_fft"] += new_res["only_fft"]
                res["all"] += new_res["all"]

            if "dac" == key:
                res["only_dac"] += res["nothing"]
                res["all"] += res["only_fft"]
                res["nothing"] = 0
                res["only_fft"] = 0
            elif "fft" == key:
                res["only_fft"] += res["nothing"]
                res["all"] += res["only_dac"]
                res["nothing"] = 0
                res["only_dac"] = 0

            return res

        return test(key)["all"]

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        hash_map = {}

        for data in puzzle_input.split(";"):
            key, val = data.split(":")
            hash_map[key] = val.strip().split(" ")

        return cls.count_path(hash_map, "svr")


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
