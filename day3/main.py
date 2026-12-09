class Solution:
    def __init__(self):
        with open("day3/input.txt", "r") as f:
            self.arr = [list(line.strip()) for line in f]

        self.m = len(self.arr)
        self.n = len(self.arr[0])

    def _count_squares(self, i: int, j: int) -> int:
        count = 0
        max_side = min(self.m - i - 1, self.n - j - 1)

        for k in range(1, max_side):
            if (
                self.arr[i + k][j] == "#"
                and self.arr[i][j + k] == "#"
                and self.arr[i + k][j + k] == "#"
            ):
                count += 1

        return count

    def _check(self, vector: tuple[int, int], root: tuple[int, int]) -> bool:
        i = root[0] + vector[0]
        j = root[1] + vector[1]
        if not ((0 <= i < self.m) and (0 <= j < self.n)):
            return False
        return self.arr[i][j] == "#"

    def _count_squares_any(self, i: int, j: int) -> int:
        count = 0
        # search bottom-left quadrant from (i, j)
        # construct vector (a, b) and rotate it
        for a in range(1, self.n - i):
            for b in range(-j, 1):
                vector_1 = (a, b)
                if self._check(vector_1, (i, j)):
                    # search for 90° rotated correspondent
                    vector_2 = (-b, a)
                    if self._check(vector_2, (i, j)):
                        vector_3 = (a - b, b + a)
                        if self._check(vector_3, (i, j)):
                            count += 1

        return count

    def solve(self, is_part_1: bool) -> int:
        count = 0
        for i in range(self.m - 1):
            for j in range(self.n - 1):
                if self.arr[i][j] == ".":
                    continue

                if is_part_1:
                    count += self._count_squares(i, j)
                else:
                    count += self._count_squares_any(i, j)

        return count


if __name__ == "__main__":
    sol = Solution()
    print(sol.solve(is_part_1=True))
    print(sol.solve(is_part_1=False))
