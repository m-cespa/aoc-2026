class Solution:
    def __init__(self):
        with open("day8/input.txt", "r") as f:
            for line in f:
                line = line.strip().replace(" ", "").replace(":", "")
                match line:
                    case _ if line.startswith("Seed"):
                        self.seed = line.removeprefix("Seed")
                    case _ if "start" in line:
                        self.start = int("".join(i for i in line if i.isdigit()))
                    case _ if "length" in line:
                        self.length = int("".join(i for i in line if i.isdigit()))

        self.N = len(self.seed)

    def find_passcode(self, offset: int = 0) -> str:
        start = self.start + offset
        end = start + self.length - 1

        T = lambda n: n * (n + 1) // 2

        def find_row(i: int) -> int:
            """
            Binary search to solve condition:
                T(mid - 1) < i <= T(mid)
            """
            lo, hi = 1, int((2 * i) ** 0.5) + 1
            mid = (lo + hi) // 2

            condition = lambda mid: T(mid - 1) < i <= T(mid)
            while not condition(mid):
                if T(mid) > i:
                    hi = mid
                    mid = (lo + hi) // 2
                else:
                    lo = mid + 1
                    mid = (lo + hi) // 2

            return mid

        def _search_recur(start: int, end: int) -> str:
            """
            Recursive search using endpoint inclusive 1-indexing
            """
            # both indices are in the seed
            if end <= self.N:
                return self.seed[start - 1 : end]  # back to 0-indexing

            # part of the substring in the seed
            if start <= self.N:
                return _search_recur(start, self.N) + _search_recur(self.N + 1, end)

            start_row = find_row(start - self.N)
            end_row = find_row(end - self.N)
            pieces = []

            for row in range(start_row, end_row + 1):
                row_start = self.N + T(row - 1) + 1
                row_end = self.N + T(row)

                # guard for first and last iterations
                chunk_start = max(start, row_start)
                chunk_end = min(end, row_end)

                # relative indices in the triangular row (1-indexed)
                idx_start = chunk_start - (self.N + T(row - 1))
                idx_end = chunk_end - (self.N + T(row - 1))
                source_start = 2 * row - idx_end
                source_end = 2 * row - idx_start
                pieces.append(_search_recur(source_start, source_end)[::-1])

            return "".join(pieces)

        return _search_recur(start, end)


if __name__ == "__main__":
    sol = Solution()
    print(sol.find_passcode())
    print(sol.find_passcode(offset=int(1e14)))
