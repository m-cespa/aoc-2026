from collections import Counter
from itertools import permutations


class Solution:
    def __init__(self):
        self.pattern = "roygbv"
        with open("day2/input.txt", "r") as f:
            self.code = f.read().strip()

        self._construct_dict()

    def _construct_dict(self) -> None:
        # nested dict: dist_dict['r']['r'] = 6
        # first key is waypoint you are at, second key is instruction
        self.dist_dict = {key: {} for key in self.pattern}
        for i, k1 in enumerate(self.pattern):
            for j, k2 in enumerate(self.pattern):
                if i >= j:
                    dist = 6 - (i - j)
                else:
                    dist = j - i
                self.dist_dict[k1][k2] = dist

    def part_1(self) -> int:
        total_dist = 0
        for i, key in enumerate(self.code):
            if i == 0:
                total_dist += self.dist_dict["r"][key]  # start on 'r'
            else:
                total_dist += self.dist_dict[self.code[i - 1]][key]

        return total_dist

    def part_2(self) -> int:
        perms = list(permutations(self.pattern))
        count = Counter(self.code)
        max_dist = 0

        def eval_perm(p):
            d = 0
            for i, key in enumerate(p):
                if i == 0:
                    d += self.dist_dict["r"][key]  # first move
                    d += self.dist_dict[key][key] * (count[key] - 1)  # repeated moves
                else:
                    d += self.dist_dict[p[i - 1]][key]  # first move
                    d += self.dist_dict[key][key] * (count[key] - 1)  # repeated moves
            return d

        for p in perms:
            dist = eval_perm(p)
            max_dist = max(dist, max_dist)

        return max_dist


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1())
    print(sol.part_2())
