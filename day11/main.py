import re
from collections.abc import Callable
from numbers import Real


class Solution:
    def __init__(self):
        delimiters = {" + ", " - ", " if acc < ", " if acc > "}
        self.operations = "|".join(
            map(re.escape, sorted(delimiters, key=len, reverse=True))
        )

        forward = None
        reverse = []
        with open("day11/input.txt", "r") as f:
            for line in f:
                if forward is None:
                    forward = lambda x, line=line: self.parse(line)(x)
                else:
                    curr_function = lambda x, line=line, forward=forward: self.parse(
                        line
                    )(forward(x))
                    forward = curr_function

                reverse.append(self.parse_inverse(line))

        self.forward = forward
        self.reverse = reverse[::-1]

    def parse(self, line: str) -> Callable:
        line = line.strip().replace("acc = ", "")
        if "if" in line:
            line += " else acc"

        return lambda acc: eval(line)

    def part_1(self, item_id: int) -> int:
        return self.forward(item_id)

    @staticmethod
    def interval_intersect(
        interval1: tuple[Real, Real], interval2: tuple[Real, Real]
    ) -> tuple[Real, Real] | None:
        # NOTE: inervals are left-inclusive, right-exclusive
        a, b = interval1
        c, d = interval2

        if b <= c or d <= a:
            return None

        sorted_ele = sorted([a, b, c, d])
        return (sorted_ele[1], sorted_ele[2])

    def parse_inverse(self, line: str) -> dict[tuple[Real, Real], tuple[Callable, ...]]:
        line = line.strip().replace("acc = ", "")
        line_split = list(map(str.strip, re.split(f"({self.operations})", line)))
        first, op, second = line_split[:3]

        if first.strip("-").isnumeric():
            slope = 1 if op == "+" else -1
            intercept = int(first)
        else:
            slope = 1
            intercept = int(second)

        if len(line_split) == 3:
            return {
                (-float("inf"), float("inf")): (lambda y: (y - intercept) // slope,)
            }  # y = mx + c inverse

        solutions = {}

        # deal with conditional case
        bound = int(line_split[-1])
        ineq = line_split[-2].removeprefix("if acc ")

        # NOTE: define all intervals as lower inclusive, upper exclusive by convention

        candidates: list[tuple[tuple[Real, Real], Callable]] = []

        if slope == 1:
            if ineq == "<":
                candidates.append(
                    ((-float("inf"), bound + intercept), lambda y: y - intercept)
                )
                candidates.append(((bound, float("inf")), lambda y: y))
            else:
                candidates.append(
                    ((bound + intercept + 1, float("inf")), lambda y: y - intercept)
                )
                candidates.append(((-float("inf"), bound + 1), lambda y: y))
        else:
            if ineq == "<":
                candidates.append(
                    ((intercept - bound + 1, float("inf")), lambda y: intercept - y)
                )
                candidates.append(((bound, float("inf")), lambda y: y))
            else:
                candidates.append(
                    ((-float("inf"), intercept - bound), lambda y: intercept - y)
                )
                candidates.append(((-float("inf"), bound + 1), lambda y: y))

        boundaries = {-float("inf"), float("inf")}
        for interval, _ in candidates:
            boundaries.update(interval)

        ordered_boundaries = sorted(boundaries)
        for lower, upper in zip(ordered_boundaries[:-1], ordered_boundaries[1:]):  # noqa
            if lower == upper:
                continue
            interval = (lower, upper)
            inverses = tuple(
                inverse
                for candidate_interval, inverse in candidates
                if self.interval_intersect(candidate_interval, interval) == interval
            )
            if inverses:
                solutions[interval] = inverses

        return solutions

    @staticmethod
    def merge_intervals(intervals: list[tuple]) -> list[tuple]:
        # NOTE: all intervals are left-inclusive, right-exlusive
        if not intervals:
            return []

        sorted_by_lower = sorted(intervals, key=lambda x: x[0])
        lst = []

        curr = sorted_by_lower[0]
        for ele in sorted_by_lower:
            if ele[0] <= curr[1]:
                curr = (curr[0], max(curr[1], ele[1]))
            else:
                lst.append(curr)
                curr = ele

        lst.append(curr)
        return lst

    def part_2(self, item_id: int) -> int:
        curr_intervals = [(item_id, item_id + 1)]  # store elements as intervals [a, b)

        for inverse in self.reverse:
            new_intervals = []
            for a, b in curr_intervals:
                for interval in inverse:
                    intersection = self.interval_intersect((a, b), interval)
                    if intersection is not None:
                        lo, hi = intersection
                        for func in inverse[interval]:
                            lo_mapped = func(lo)
                            hi_mapped = func(hi - 1)  # upper-exclusive intersection
                            new_intervals.append(
                                (
                                    min(lo_mapped, hi_mapped),
                                    max(lo_mapped, hi_mapped) + 1,
                                )
                            )

            curr_intervals = self.merge_intervals(new_intervals)

        count = 0
        for a, b in curr_intervals:
            count += b - a

        return count


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1(item_id=2026))
    print(sol.part_2(item_id=2026))
