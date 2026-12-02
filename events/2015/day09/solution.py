from common.puzzle import Puzzle


class RouteHelper:
    """
    Not really proud of this solution, but it was my first idea, I got it quick, and turns out it works well, so....

    Idea:
      - first get rid of some path: with A, B and C beeing 3 locations, if dist(A,B) + dist(B,C) is shorter than dist(A,C),
        then we don't need the route between A and C ever (as we can go to B and it's shorter)
      - to find the max for part 2... just use part 1 but with all numbers being negatives...
        I'm not yet fully sure how it works, but it works xD
    """

    locations: set[str]
    mapped_paths: dict[str, list[str]]

    @classmethod
    def remove_paths(cls, distances: dict[str, int], is_neg: bool = False) -> dict[str, int]:
        """For any 2 locations, try to find a 3rd one than shorten the distance."""
        shortest_paths: dict[str, int] = dict()

        for loc_1 in cls.locations:
            for loc_2 in (loc for loc in cls.locations if loc != loc_1):
                dist_1_to_2 = distances.get(f"{loc_1}-{loc_2}")

                # try to find a third location which shorten the distance between location 1 and 2
                exist_shortcut: bool = False
                for loc_intermediate in (loc for loc in cls.locations if loc not in (loc_1, loc_2)):
                    dist_1_to_inter = distances[f"{loc_1}-{loc_intermediate}"]
                    dist_inter_to_2 = distances[f"{loc_intermediate}-{loc_2}"]

                    sum_dist = (dist_1_to_inter - dist_inter_to_2) if is_neg else (dist_1_to_inter + dist_inter_to_2)
                    if sum_dist < dist_1_to_2:
                        exist_shortcut = True
                        # print(
                        #     f"[{loc_1}-{loc_2} ({dist_1_to_2})] Shortcut: {loc_intermediate} ({dist_1_to_inter} + {dist_inter_to_2})"
                        # )
                        break

                if exist_shortcut:
                    continue

                # look's like no shortcut exists, current distance between loc_1 and loc_2 is the shortest possible
                shortest_paths[f"{loc_1}-{loc_2}"] = dist_1_to_2
                shortest_paths[f"{loc_2}-{loc_1}"] = dist_1_to_2

        return shortest_paths

    @classmethod
    def find_full_routes(cls, full_routes: set[str], route: str):
        if route.count("-") == len(cls.mapped_paths.keys()) - 1:
            full_routes.add(route)

        *_, last_location = route.split("-")
        next_locations = list(filter(lambda loc: loc not in route, cls.mapped_paths[last_location]))

        for location in next_locations:
            cls.find_full_routes(full_routes, route + "-" + location)


class Puzzle1(Puzzle, RouteHelper, part="part1"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        cls.locations = set()
        distances: dict[str, int] = dict()

        for path in puzzle_input.split(";"):
            cities, distance = path.split(" = ")
            loc_1, loc_2 = cities.split(" to ")

            cls.locations.add(loc_1)
            cls.locations.add(loc_2)
            distances[f"{loc_1}-{loc_2}"] = int(distance)
            distances[f"{loc_2}-{loc_1}"] = int(distance)

        shortest_paths = cls.remove_paths(distances)

        # reshape the solution a bit for next steps
        cls.mapped_paths = dict()
        for path in shortest_paths.keys():
            loc_1, loc_2 = path.split("-")
            if loc_1 not in cls.mapped_paths:
                cls.mapped_paths[loc_1] = []
            cls.mapped_paths[loc_1].append(loc_2)

        full_routes = set()
        for location in cls.mapped_paths.keys():
            cls.find_full_routes(full_routes, location)

        def calc_dist(full_route: str):
            locs = full_route.split("-")
            return sum(shortest_paths[f"{locs[i]}-{locs[i + 1]}"] for i in range(len(locs) - 1))

        return min(calc_dist(full_route) for full_route in full_routes)


class Puzzle2(Puzzle, RouteHelper, part="part2"):
    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        cls.locations = set()
        neg_distances: dict[str, int] = dict()

        for route in puzzle_input.split(";"):
            cities, distance = route.split(" = ")
            loc_1, loc_2 = cities.split(" to ")

            cls.locations.add(loc_1)
            cls.locations.add(loc_2)
            neg_distances[f"{loc_1}-{loc_2}"] = -int(distance)
            neg_distances[f"{loc_2}-{loc_1}"] = -int(distance)

        shortest_paths = cls.remove_paths(neg_distances, True)

        # reshape the solution a bit for next steps
        cls.mapped_paths = dict()
        for route in shortest_paths.keys():
            loc_1, loc_2 = route.split("-")
            if loc_1 not in cls.mapped_paths:
                cls.mapped_paths[loc_1] = []
            cls.mapped_paths[loc_1].append(loc_2)

        full_routes = set()
        for location in cls.mapped_paths.keys():
            cls.find_full_routes(full_routes, location)

        def calc_dist(full_route: str):
            locs = full_route.split("-")
            return sum(shortest_paths[f"{locs[i]}-{locs[i + 1]}"] for i in range(len(locs) - 1))

        return -min(calc_dist(full_route) for full_route in full_routes)


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
