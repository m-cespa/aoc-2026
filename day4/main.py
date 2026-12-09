class Solution:
    def __init__(self):
        with open("day4/input.txt", "r") as f:
            self.codes = [line.strip() for line in f]

    def _match(self, code: str, pattern: str, m: int) -> tuple[bool, str | None]:
        # check that two strings are the same
        # ? marks a wild-card
        for i in range(m):
            if code[i] == "?":
                continue
            if pattern[i] == "?":
                pattern = pattern[:i] + code[i] + pattern[i + 1 :]
                continue
            if code[i] != pattern[i]:
                return False, None

        return True, pattern

    def _check(self, code: str, pattern: str, m: int, n: int) -> bool:
        for i in range(0, n, m):
            length = n - i if (i + m > n) else m
            success, new_pattern = self._match(
                code[i : i + length], pattern[:length], length
            )
            if not success:
                return False
            pattern = new_pattern

        return True

    def find_min_pattern(self, code: str) -> int:
        # we can stop the search as soon as we get a match
        # first match is minimum length pattern
        n = len(code)
        for m in range(1, n + 1):
            pattern = code[:m]
            if self._check(code, pattern, m, n):
                return m


if __name__ == "__main__":
    sol = Solution()
    print(sum(sol.find_min_pattern(c) for c in sol.codes))
    long_code = "".join(ele for sub_code in sol.codes for ele in sub_code)
    print(sol.find_min_pattern(long_code))
