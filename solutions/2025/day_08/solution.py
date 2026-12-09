# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/8

import numpy as np
from scipy.spatial.distance import pdist

from ...base import IntSplit2RowSolution, answer


class Solution(IntSplit2RowSolution):
    _year = 2025
    _day = 8

    separator2 = ","

    @answer((140008, 9253260633))
    def solve(self) -> tuple[int, int]:
        boxes = np.asarray(self.input, dtype=np.int64)
        target = 10 if self.use_test_data else 1000

        # sort the ~500k junction box pairs by distance once, then sweep them
        # with a union-find instead of rescanning every circuit per pair
        ordered = np.argsort(pdist(boxes), kind="stable")
        firsts, seconds = np.triu_indices(len(boxes), 1)

        parent = list(range(len(boxes)))
        size = [1] * len(boxes)
        circuits = len(boxes)
        part_1 = part_2 = 0

        def find(node: int) -> int:
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        for count, distance_index in enumerate(ordered, start=1):
            box_1 = int(firsts[distance_index])
            box_2 = int(seconds[distance_index])

            root_1 = find(box_1)
            root_2 = find(box_2)
            if root_1 != root_2:
                if size[root_1] < size[root_2]:
                    root_1, root_2 = root_2, root_1
                parent[root_2] = root_1
                size[root_1] += size[root_2]
                circuits -= 1

                if circuits == 1:
                    part_2 = int(boxes[box_1][0] * boxes[box_2][0])
                    if count > target:
                        break

            if count == target:
                biggest = sorted(
                    (size[node] for node in range(len(boxes)) if parent[node] == node),
                    reverse=True,
                )[:3]
                part_1 = biggest[0] * biggest[1] * biggest[2]

        return part_1, part_2
