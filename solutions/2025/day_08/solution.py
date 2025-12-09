# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/8

from functools import reduce
from operator import mul

from scipy.spatial import distance

from ...base import IntSplit2RowSolution


class Solution(IntSplit2RowSolution):
    _year = 2025
    _day = 8

    separator2 = ","

    def solve(self) -> tuple[int, int]:
        self.debug(self.input)

        n = 10 if self.use_test_data else 1000
        part1 = 0
        part2 = 0

        # Find the distances between all junction boxes
        distances = {}
        circuits = []
        for index, jbox1 in enumerate(self.input):
            for jbox2 in self.input[index + 1 :]:
                dist = distance.euclidean(jbox1, jbox2)
                distances[dist] = (tuple(jbox1), tuple(jbox2))
                # self.debug(f"{jbox1} -> {jbox2} = {dist}")
            circuits.append({tuple(jbox1)})

        # Filter the n-th shortest distances
        shortest = sorted(distances.keys())
        self.debug(f"Shortest {n} => {shortest}\n\nCircuits => {circuits}")

        # built up the circuits for the n-shortest junction boxes
        count1 = 0
        count2 = len(circuits)
        for dist in shortest:
            jbox1, jbox2 = distances[dist]
            self.debug(f"{dist} = {jbox1} -> {jbox2}")
            for idx1, circuit1 in enumerate(circuits):
                for idx2, circuit2 in enumerate(circuits[idx1 + 1 :]):
                    if circuit1 is None or circuit2 is None:
                        continue
                    # self.debug(f"==> C1 {circuit1} C2 {circuit2}")
                    if (jbox1 in circuit1 and jbox2 in circuit2) or (
                        jbox2 in circuit1 and jbox1 in circuit2
                    ):
                        self.debug(f"Mashing {circuit1} {circuit2}")
                        circuits[idx1] = circuit1.union(circuit2)
                        circuits[idx1 + idx2 + 1] = {}
                        count2 -= 1

            count1 += 1

            if count1 == n:
                sorted_circuits = sorted(circuits, key=len, reverse=True)
                self.debug(sorted_circuits[:10])
                part1 = reduce(mul, [len(circuit) for circuit in sorted_circuits[:3]])

            if count2 == 1:
                self.debug("One single circuit")
                part2 = jbox1[0] * jbox2[0]
                break

        self.debug(circuits)

        return [part1, part2]
