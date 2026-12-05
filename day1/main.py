from collections import Counter
from math import prod


class Solution:
    def __init__(self):
        with open("day1/input.txt", "r") as f:
            lst = f.readlines()

        filt = lambda x: int("".join([chara for chara in x if chara.isalnum()]))
        lst = [filt(ele) for ele in lst]
        count = Counter(lst)
        self.ids_sorted = [
            x[0] for x in sorted(count.items(), key=lambda x: x[1], reverse=True)
        ]

    def solve(self, is_part_1: bool) -> int:
        if is_part_1:
            return prod(self.ids_sorted[:3])
        else:
            return prod(self.ids_sorted[-3:])


if __name__ == "__main__":
    sol = Solution()
    print(sol.solve(is_part_1=True))
    print(sol.solve(is_part_1=False))
