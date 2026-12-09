# Generated using @rodgco's AoC Python Template: https://github.com/rodgco/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2025/day/10

import re
from collections import deque

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from ...base import StrSplitSolution, answer

DIAGRAM = re.compile(r"\[(.*?)\]")
BUTTON = re.compile(r"\((.*?)\)")
JOLTAGE = re.compile(r"\{(.*?)\}")


def parse(line: str) -> tuple[int, list[list[int]], list[int]]:
    diagram_match = DIAGRAM.search(line)
    joltage_match = JOLTAGE.search(line)
    if diagram_match is None or joltage_match is None:
        raise ValueError(f"cannot parse machine: {line!r}")

    diagram = diagram_match.group(1)
    target = sum(1 << i for i, ch in enumerate(diagram) if ch == "#")

    buttons = [
        [int(light) for light in match.split(",")] for match in BUTTON.findall(line)
    ]
    joltages = [int(j) for j in joltage_match.group(1).split(",")]

    return target, buttons, joltages


def press_counts(buttons: list[list[int]], joltages: list[int]) -> int:
    """Fewest presses such that every counter is hit exactly `joltages[i]` times."""
    matrix = np.zeros((len(joltages), len(buttons)))
    for index, button in enumerate(buttons):
        matrix[button, index] = 1

    # scipy's stubs only allow a scalar lb/ub, but HiGHS takes one per row
    target = np.asarray(joltages, dtype=float)
    result = milp(
        c=np.ones(len(buttons)),
        constraints=LinearConstraint(matrix, target, target),  # pyright: ignore[reportArgumentType]
        integrality=np.ones(len(buttons)),
        bounds=Bounds(0, np.inf),
    )
    if result.x is None:
        raise RuntimeError(f"no joltage configuration found: {result.message}")

    return round(result.fun)


class Solution(StrSplitSolution):
    _year = 2025
    _day = 10

    @answer(578)
    def part_1(self) -> int:
        total = 0

        for line in self.input:
            target, buttons, _ = parse(line)
            masks = [sum(1 << light for light in button) for button in buttons]

            # pressing a button twice is a no-op, so a shortest path over light
            # states (button masks are toggles) gives the fewest presses
            seen = {0: 0}
            queue = deque([0])
            while target not in seen:
                state = queue.popleft()
                for mask in masks:
                    following = state ^ mask
                    if following not in seen:
                        seen[following] = seen[state] + 1
                        queue.append(following)

            total += seen[target]

        return total

    @answer(20709)
    def part_2(self) -> int:
        total = 0

        for line in self.input:
            _, buttons, joltages = parse(line)
            total += press_counts(buttons, joltages)

        return total
