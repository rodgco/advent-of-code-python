# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/2

from bisect import bisect_right

from ...base import IntSplit2RowSolution, answer


def generate_repeated(max_digits: int) -> tuple[set[int], set[int]]:
    """Numbers that are a digit string repeated twice, and repeated 2+ times."""
    exactly_twice: set[int] = set()
    repeated: set[int] = set()

    for unit_length in range(1, max_digits // 2 + 1):
        for unit in range(10 ** (unit_length - 1), 10**unit_length):
            text = str(unit)
            for repeats in range(2, max_digits // unit_length + 1):
                value = int(text * repeats)
                repeated.add(value)
                if repeats == 2:
                    exactly_twice.add(value)

    return exactly_twice, repeated


class Solution(IntSplit2RowSolution):
    _year = 2025
    _day = 2

    separator = ","
    separator2 = "-"

    def ranges(self) -> tuple[list[int], list[int]]:
        ordered = sorted(tuple(rng) for rng in self.input)
        return [low for low, _ in ordered], [high for _, high in ordered]

    def total(self, candidates: set[int]) -> int:
        lows, highs = self.ranges()
        total = 0

        for candidate in candidates:
            index = bisect_right(lows, candidate) - 1
            if index >= 0 and candidate <= highs[index]:
                total += candidate

        return total

    @answer(54234399924)
    def part_1(self) -> int:
        # only ~100k candidates exist at all, far fewer than the 2.6M ids in
        # the ranges, so generate the invalid ones instead of testing every id
        max_digits = len(str(max(rng[1] for rng in self.input)))
        exactly_twice, _ = generate_repeated(max_digits)

        return self.total(exactly_twice)

    @answer(70187097315)
    def part_2(self) -> int:
        max_digits = len(str(max(rng[1] for rng in self.input)))
        _, repeated = generate_repeated(max_digits)

        return self.total(repeated)
