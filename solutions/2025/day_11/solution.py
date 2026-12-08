# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/11

from functools import cache

from ...base import StrSplitSolution, answer


def parse(line: str) -> tuple[str, list[str]]:
    name, _, outputs = line.partition(":")
    return name, outputs.split()


class Solution(StrSplitSolution):
    _year = 2025
    _day = 11

    def graph(self) -> dict[str, list[str]]:
        return dict(parse(line) for line in self.input)

    @answer(662)
    def part_1(self) -> int:
        graph = self.graph()

        @cache
        def paths(device: str) -> int:
            if device == "out":
                return 1

            return sum(paths(output) for output in graph.get(device, []))

        return paths("you")

    @answer(429399933071120)
    def part_2(self) -> int:
        graph = self.graph()
        must_visit = {"dac": 1, "fft": 2}
        complete = sum(must_visit.values())

        @cache
        def paths(device: str, seen: int) -> int:
            seen |= must_visit.get(device, 0)
            if device == "out":
                return int(seen == complete)

            return sum(paths(output, seen) for output in graph.get(device, []))

        return paths("svr", 0)
