# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/9

from shapely import box
from shapely.geometry import Polygon
from shapely.prepared import prep

from ...base import IntSplit2RowSolution, answer


def area(tile1, tile2):
    # tiles are unit squares, so both opposite corners are counted
    return (abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1)


class Solution(IntSplit2RowSolution):
    _year = 2025
    _day = 9

    separator2 = ","

    @answer(4748826374)
    def part_1(self) -> int:
        max_area = 0
        for index, tile1 in enumerate(self.input):
            for tile2 in self.input[index + 1 :]:
                max_area = max(area(tile1, tile2), max_area)

        return max_area

    @answer(1554370486)
    def part_2(self) -> int:
        # The red tiles, connected in input order, are the boundary of the loop.
        # A tile is red/green iff its center lies on or inside that polygon, and
        # the rectangle between two tiles is all red/green iff its whole box is.
        loop = prep(Polygon(self.input))

        max_area = 0
        for index, tile1 in enumerate(self.input):
            x1, y1 = tile1
            for tile2 in self.input[index + 1 :]:
                candidate = area(tile1, tile2)
                if candidate <= max_area:
                    continue
                if loop.covers(box(x1, y1, tile2[0], tile2[1])):
                    max_area = candidate

        return max_area
