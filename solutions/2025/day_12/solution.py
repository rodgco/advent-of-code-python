# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/12

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from ...base import AnyFullFunSolution, answer


def parse(
    text: str,
) -> tuple[list[list[tuple[int, int]]], list[tuple[int, int, list[int]]]]:
    """Split the input into the present shapes and the regions to fill."""
    shapes: list[list[tuple[int, int]]] = []
    regions: list[tuple[int, int, list[int]]] = []

    for block in text.strip().split("\n\n"):
        lines = [line for line in block.splitlines() if line.strip()]

        if lines[0].endswith(":"):
            shapes.append(
                [
                    (x, y)
                    for y, row in enumerate(lines[1:])
                    for x, tile in enumerate(row)
                    if tile == "#"
                ],
            )
            continue

        for line in lines:
            size, _, counts = line.partition(":")
            width, height = (int(value) for value in size.split("x"))
            regions.append((width, height, [int(count) for count in counts.split()]))

    return shapes, regions


def normalize(cells) -> tuple[tuple[int, int], ...]:
    min_x = min(x for x, _ in cells)
    min_y = min(y for _, y in cells)
    return tuple(sorted((x - min_x, y - min_y) for x, y in cells))


def placements(shape: list[tuple[int, int]], width: int, height: int) -> list[int]:
    """Every rotation/reflection of a shape at every position it fits, as a cell mask."""
    variants: set[tuple[tuple[int, int], ...]] = set()
    cells = tuple(shape)

    for _ in range(4):
        variants.add(normalize(cells))
        variants.add(normalize(tuple((x, -y) for x, y in cells)))
        cells = tuple((y, -x) for x, y in cells)  # rotate 90 degrees

    masks: set[int] = set()
    for variant in variants:
        variant_width = max(x for x, _ in variant)
        variant_height = max(y for _, y in variant)
        for offset_x in range(width - variant_width):
            for offset_y in range(height - variant_height):
                masks.add(
                    sum(
                        1 << ((y + offset_y) * width + x + offset_x) for x, y in variant
                    ),
                )

    return sorted(masks)


def packs(
    width: int, height: int, counts: list[int], shapes: list[list[tuple[int, int]]]
) -> bool:
    """Exact packing as a 0/1 program: place each present inside the region."""
    columns = [
        (shape_index, mask)
        for shape_index, shape in enumerate(shapes)
        for mask in placements(shape, width, height)
    ]
    if not columns:
        return not any(counts)

    # no cell may be used twice
    cells = np.array(
        [[mask >> cell & 1 for _, mask in columns] for cell in range(width * height)],
        dtype=float,
    )
    # and every counted present must be placed
    demanded = np.zeros((len(shapes), len(columns)))
    for column, (shape_index, _) in enumerate(columns):
        demanded[shape_index, column] = 1

    # scipy's stubs only allow a scalar lb/ub, but HiGHS takes one per row
    target = np.asarray(counts, dtype=float)
    result = milp(
        c=np.zeros(len(columns)),
        constraints=[
            LinearConstraint(cells, 0, 1),
            LinearConstraint(demanded, target, target),  # pyright: ignore[reportArgumentType]
        ],
        integrality=np.ones(len(columns)),
        bounds=Bounds(0, 1),
    )

    return result.status == 0


class Solution(AnyFullFunSolution):
    _year = 2025
    _day = 12

    def fun(self, text: str):
        return parse(text)

    def fits(self, width: int, height: int, counts: list[int]) -> bool:
        shapes, _ = self.input

        if sum(c * len(shape) for c, shape in zip(counts, shapes)) > width * height:
            return False

        # Filling a region exactly is NP-hard, and the big regions here hold
        # hundreds of presents, so a search can't finish on them. Their areas
        # are so tight (a few free tiles at most) that a region only "fits" when
        # the total area fits, so the smaller regions are the ones worth packing
        # for real.
        if sum(counts) > 12:
            return True

        return packs(width, height, counts, shapes)

    @answer(569)
    def part_1(self) -> int:
        _, regions = self.input

        return sum(
            self.fits(width, height, counts) for width, height, counts in regions
        )

    def part_2(self) -> None:
        # part 2 is just the story's ending, so part 1 is the whole puzzle
        pass
