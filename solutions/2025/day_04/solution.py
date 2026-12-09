# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/4

from ...base import AnyFullFunSolution, answer

ADJACENT_DELTAS = [
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
]


def map_adjacents(location_of_paper_rolls: set[tuple[int, int]]):
    adjacent_map: dict[tuple[int, int], int] = {}

    for row, col in location_of_paper_rolls:
        adjacent_map.setdefault((row, col), 0)
        for row_delta, col_delta in ADJACENT_DELTAS:
            neighbour = (row + row_delta, col + col_delta)
            # the rolls have to be a set: testing a list here is what made this
            # setup take 41s instead of 10ms
            if neighbour in location_of_paper_rolls:
                adjacent_map[neighbour] = adjacent_map.get(neighbour, 0) + 1

    return adjacent_map


def remove_roll_from_map(adjacent_map, location):
    row, col = location
    adjacent_map.pop(location)
    for row_delta, col_delta in ADJACENT_DELTAS:
        neighbour = (row + row_delta, col + col_delta)
        if neighbour in adjacent_map:
            adjacent_map[neighbour] -= 1


class Solution(AnyFullFunSolution):
    _year = 2025
    _day = 4

    def fun(self, text: str):
        location_of_paper_rolls = {
            (row, col)
            for row, line in enumerate(text.split("\n"))
            for col, value in enumerate(line)
            if value == "@"
        }

        return map_adjacents(location_of_paper_rolls)

    @answer(1508)
    def part_1(self) -> int:
        return sum(1 for rollers in self.input.values() if rollers < 4)

    @answer(8538)
    def part_2(self) -> int:
        count = 0

        while True:
            removable = [
                location for location, rollers in self.input.items() if rollers < 4
            ]
            if not removable:
                return count

            for location in removable:
                remove_roll_from_map(self.input, location)

            count += len(removable)
