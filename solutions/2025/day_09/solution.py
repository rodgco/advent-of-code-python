# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/9

from shapely.geometry import Polygon, box

from ...base import IntSplit2RowSolution


def area(tile1, tile2):
    return abs(tile1[0] - tile2[0] + 1) * abs(tile1[1] - tile2[1] + 1)


class Solution(IntSplit2RowSolution):
    _year = 2025
    _day = 9

    separator2 = ","

    def part_1(self) -> int:
        self.debug(self.input)
        max_area = 0
        for index, tile1 in enumerate(self.input):
            for tile2 in self.input[index + 1 :]:
                max_area = max(area(tile1, tile2), max_area)

        return max_area

    def part_2(self) -> int:
        coordinates = self.input
        # Create polygon from red tile coordinates
        polya = Polygon(coordinates)
        self.debug(polya)

        max_area = 0
        for index, tile1 in enumerate(coordinates):
            for tile2 in coordinates[index + 1 :]:
                # Create rectangle between two red tiles (as opposite corners)
                polyb = Polygon(
                    [tile1, (tile1[0], tile2[1]), tile2, (tile2[0], tile1[1])]
                )
                self.debug(polyb)

                # Check if rectangle is fully contained in the polygon
                if polya.contains(polyb):
                    self.debug(f"I'm in {polyb} - {area(tile1, tile2)}")
                    max_area = max(area(tile1, tile2), max_area)

        return max_area

    # @answer((1234, 4567))
    #     pass
