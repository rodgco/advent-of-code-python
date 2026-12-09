# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2024/day/2

from ...base import AnyFunSolution, answer


def is_safe(levels: list[int]) -> bool:
    """All levels rise or all fall, by 1 to 3 each step."""
    differences = [second - first for first, second in zip(levels, levels[1:])]

    return all(1 <= difference <= 3 for difference in differences) or all(
        -3 <= difference <= -1 for difference in differences
    )


class Solution(AnyFunSolution):
    _year = 2024
    _day = 2

    def fun(self, text: str):
        return [int(level) for level in text.split(" ")]

    @answer(421)
    def part_1(self) -> int:
        return sum(is_safe(report) for report in self.input)

    @answer(476)
    def part_2(self) -> int:
        # the dampener may drop one level, so try the report with each removed
        return sum(
            is_safe(report)
            or any(
                is_safe(report[:index] + report[index + 1 :])
                for index in range(len(report))
            )
            for report in self.input
        )
