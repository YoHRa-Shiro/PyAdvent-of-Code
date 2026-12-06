from common.puzzle import Puzzle
from dataclass.point3d import Point3D
from utils.umaths import distance3


class Puzzle1(Puzzle, part="part1"):
    @classmethod
    def find_closest_points(cls, distances: list[tuple[int, Point3D, Point3D]]):
        closest = min(distances, key=lambda item: item[0])
        distances.pop(distances.index(closest))
        return closest

    @classmethod
    def construct_connections(cls, distances: list[tuple[int, Point3D, Point3D]]):
        connections: list[set[Point3D]] = []
        for distance in distances:
            p1, p2 = distance[1], distance[2]
            ip1, ip2 = -1, -1
            # check where are p1 and p2 already
            for i, connection in enumerate(connections):
                if p1 in connection:
                    ip1 = i
                if p2 in connection:
                    ip2 = i
            if ip1 == ip2 == -1:  # both points are not presetn, open new connection
                connections.append(set([p1, p2]))
            elif ip1 == ip2:  # both point are in same cluster, do nothing
                continue
            elif ip1 == -1:  # p2 is somewhere, add p1 to the set
                connections[ip2].add(p1)
            elif ip2 == -1:  # p1 is somewhere, add p2 to the set
                connections[ip1].add(p2)
            else:  # p1 and p2 are in two differents sets, merge them
                connections[ip1] = connections[ip1].union(connections[ip2])
                del connections[ip2]
        return connections

    @classmethod
    def solver(cls, puzzle_input: str | None) -> int:
        data: list[list[str]] = [point.split(",") for point in puzzle_input.split(";")]
        playgroud: list[Point3D] = [Point3D(int(p[0]), int(p[1]), int(p[2])) for p in data]

        distances = []
        for i, p1 in enumerate(playgroud):
            for p2 in playgroud[i + 1 :]:
                distances.append((distance3(p1, p2), p1, p2))
        distances.sort(key=lambda item: item[0])

        nb_connections = 10 if len(playgroud) == 20 else 1000
        connections = cls.construct_connections(distances[:nb_connections])

        connections.sort(key=lambda connection: -len(connection))
        return len(connections[0]) * len(connections[1]) * len(connections[2])


class Puzzle2(Puzzle, part="part2"):
    @classmethod
    def find_closest_points(cls, distances: list[tuple[int, Point3D, Point3D]]):
        closest = min(distances, key=lambda item: item[0])
        distances.pop(distances.index(closest))
        return closest

    @classmethod
    def find_last_connection(cls, distances: list[tuple[int, Point3D, Point3D]], total_points: int):
        connections: list[set[Point3D]] = []
        idist = 0
        p1, p2 = distances[idist][1], distances[idist][2]
        while not (len(connections) == 1 and len(connections[0]) == total_points):
            distance = distances[idist]
            idist += 1
            p1, p2 = distance[1], distance[2]
            ip1, ip2 = -1, -1
            # check where are p1 and p2 already
            for i, connection in enumerate(connections):
                if p1 in connection:
                    ip1 = i
                if p2 in connection:
                    ip2 = i
            if ip1 == ip2 == -1:  # both points are not presetn, open new connection
                connections.append(set([p1, p2]))
            elif ip1 == ip2:  # both point are in same cluster, do nothing
                continue
            elif ip1 == -1:  # p2 is somewhere, add p1 to the set
                connections[ip2].add(p1)
            elif ip2 == -1:  # p1 is somewhere, add p2 to the set
                connections[ip1].add(p2)
            else:  # p1 and p2 are in two differents sets, merge them
                connections[ip1] = connections[ip1].union(connections[ip2])
                del connections[ip2]
        return p1, p2

    @classmethod
    def solver(cls, puzzle_input: str) -> int:
        data: list[list[str]] = [point.split(",") for point in puzzle_input.split(";")]
        playgroud: list[Point3D] = [Point3D(int(p[0]), int(p[1]), int(p[2])) for p in data]

        distances = []
        for i, p1 in enumerate(playgroud):
            for p2 in playgroud[i + 1 :]:
                distances.append((distance3(p1, p2), p1, p2))
        distances.sort(key=lambda item: item[0])

        p1, p2 = cls.find_last_connection(distances, len(playgroud))

        return p1.x * p2.x


if __name__ == "__main__":
    Puzzle1.resolve()
    Puzzle2.resolve()
