from collections import deque


class Solution:
    def __init__(self):
        with open("day5/input.txt", "r") as f:
            self.codes = f.read().strip().split(" ")

    @staticmethod
    def parse(s):
        match s[1:-1]:
            case "oct":
                return lambda x: int(f"{x:o}")
            case "bksp":
                return lambda x: x // 10
            case st if st.startswith("*"):
                a = int(st[1:])
                return lambda x: x * a
            case st if st.startswith("/"):
                a = int(st[1:])
                return lambda x: x // a
            case st if st.isdigit():
                return lambda x: 10 * x + int(st)
            case st if "->" in st:
                a, b = st.split("->")
                return lambda x: int(str(x).replace(a, b))

    def part_1(self, steps: int) -> int:
        # Brute Force
        keys = [self.parse(s) for s in self.codes]
        curr = {0}

        for _ in range(steps):
            curr = {f(x) for f in keys for x in curr}

        return sum(curr)

    def part_2(self, max_digits: int) -> int:
        # BFS
        MAX_INT = 10**max_digits - 1

        seen = set()
        queue = deque([0])
        keys = [self.parse(s) for s in self.codes]

        while len(queue) > 0:
            curr = queue.pop()
            if curr > MAX_INT:
                continue
            if curr in seen:
                continue

            seen.add(curr)
            for f in keys:
                queue.appendleft(f(curr))

        return sum(seen)


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1(steps=3))
    print(sol.part_2(max_digits=4))
