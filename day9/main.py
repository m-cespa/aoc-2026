class Solution:
    def __init__(self):
        self.directions_opposite = {
            "N": (-1, 0, "S"),
            "E": (0, 1, "W"),
            "S": (1, 0, "N"),
            "W": (0, -1, "E"),
        }
        self.directions = {"N", "E", "S", "W"}

        self._arr = []
        with open("day9/input.txt", "r") as f:
            for line in f:
                self._arr.append(list(line.strip()))

        self.m, self.n = len(self._arr), len(self._arr[0])
        self.traces = {
            "|": {
                "dir": {"N", "S"},
                "time": 2,
                "check": lambda i, j: self._is_piece(i, j, "|"),
                "step": {"S": (+1, 0, "S"), "N": (-1, 0, "N")},
            },
            "-": {
                "dir": {"E", "W"},
                "time": 3,
                "check": lambda i, j: self._is_piece(i, j, "-"),
                "step": {"E": (0, +1, "E"), "W": (0, -1, "W")},
            },
            "F": {
                "dir": {"S", "E"},
                "time": 5,
                "check": lambda i, j: self._is_piece(i, j, "F"),
                "step": {"N": (0, 1, "E"), "W": (1, 0, "S")},
            },
            "7": {
                "dir": {"S", "W"},
                "time": 7,
                "check": lambda i, j: self._is_piece(i, j, "7"),
                "step": {"N": (0, -1, "W"), "E": (1, 0, "S")},
            },
            "L": {
                "dir": {"N", "E"},
                "time": 11,
                "check": lambda i, j: self._is_piece(i, j, "L"),
                "step": {"S": (0, 1, "E"), "W": (-1, 0, "N")},
            },
            "J": {
                "dir": {"N", "W"},
                "time": 13,
                "check": lambda i, j: self._is_piece(i, j, "J"),
                "step": {"S": (0, -1, "W"), "E": (-1, 0, "N")},
            },
        }

    def arr(self, node: tuple[int, int]) -> str:
        return self._arr[node[0]][node[1]]

    def _is_in_arr(self, i: int, j: int) -> bool:
        return (0 <= i < self.m) and (0 <= j < self.n)

    def _is_blocking(self, i: int, j: int, direction: str) -> bool:
        di, dj, opposite = self.directions_opposite[direction]
        ni, nj = i + di, j + dj
        if not self._is_in_arr(ni, nj):
            return True

        neighbor = self._arr[ni][nj]
        if neighbor == "#":
            return True
        return neighbor in self.traces and opposite not in self.traces[neighbor]["dir"]

    def _is_connected(self, i: int, j: int, direction: str) -> bool:
        di, dj, opposite = self.directions_opposite[direction]
        ni, nj = i + di, j + dj
        if not self._is_in_arr(ni, nj):
            return False

        neighbor = self._arr[ni][nj]
        return neighbor in self.traces and opposite in self.traces[neighbor]["dir"]

    def _is_piece(self, i: int, j: int, s: str) -> bool:
        open_dirs = self.traces[s]["dir"]
        closed_dirs = self.directions - open_dirs
        return all(
            self._is_blocking(i, j, direction) for direction in closed_dirs
        ) or all(self._is_connected(i, j, direction) for direction in open_dirs)

    def _solve_cell(self, i: int, j: int) -> bool:
        if self._arr[i][j] != ".":
            return False

        for s in self.traces:
            if self.traces[s]["check"](i, j):
                self._arr[i][j] = s
                return True

        return False

    def _count_time(self) -> int:
        count = 0
        for i in range(self.m):
            for j in range(self.n):
                ele = self._arr[i][j]
                if ele in self.traces:
                    count += self.traces[ele]["time"] * (1 + i + 1000 * j)

        return count

    def part_1(self) -> int:
        while True:
            did_change = False
            for i in range(self.m):
                for j in range(self.n):
                    did_change = max(did_change, self._solve_cell(i, j))

            if not did_change:
                break

        return self._count_time()

    def part_2(self) -> int:
        pass


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1())
