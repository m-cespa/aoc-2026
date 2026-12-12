from collections import deque
from heapq import heappop, heappush
from math import prod


def dot_index(i: int, j: int, n: int) -> int:
    return i * n + j


class Solution:
    def __init__(self):
        self.regions = [[]]
        with open("day10/input.txt", "r") as f:
            for line in f:
                if not line.strip():
                    self.regions.append([])
                else:
                    self.regions[-1].append(list(line.strip()))

    def _bfs_solve(
        self,
        arr: list[list[str]],
        start: tuple[int, int],
        end: tuple[int, int],
        m: int,
        n: int,
    ) -> int:
        visited = 0
        visited |= 1 << dot_index(*start, n)
        queue = deque([(start, 0, visited)])

        while queue:
            node, steps, visited = queue.pop()

            if node == end:
                return steps

            for d in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                ni, nj = node[0] + d[0], node[1] + d[1]
                if not ((0 <= ni < m) and (0 <= nj < n)) or not arr[ni][nj] in (
                    ".",
                    "S",
                ):
                    continue
                next_idx = dot_index(ni, nj, n)
                if visited & (1 << next_idx):
                    continue
                next_visited = visited | (1 << next_idx)
                queue.appendleft(((ni, nj), steps + 1, next_visited))

        return -1

    def _solve_region(self, region: list[list[str]]) -> int:
        # find all robots and all end points
        robots = []
        shelters = []
        m, n = len(region), len(region[0])

        for i in range(m):
            for j in range(n):
                if region[i][j] == "@":
                    robots.append((i, j))
                if region[i][j] == "S":
                    shelters.append((i, j))

        tot_time = 0

        for start, end in zip(robots, shelters):
            distance = self._bfs_solve(region, start, end, m, n)
            tot_time += distance

        return tot_time

    def part_1(self) -> int:
        return prod(self._solve_region(region) for region in self.regions)

    def _bfs_parallel(
        self,
        arr: list[list[str]],
        starts: list[tuple[int, int]],
        ends: list[tuple[int, int]],
        m: int,
        n: int,
    ) -> int:
        # store all states as bit masks
        def to_mask(node: tuple[int, int]) -> int:
            """Returns 2 ** (i*n + j) as binary string"""
            return 1 << dot_index(*node, n)

        def from_mask(mask: int) -> tuple[int, int]:
            idx = mask.bit_length() - 1  # find power of 2 i.e. i*n + j
            return divmod(idx, n)  # returns (i, j)

        start_masks = tuple(to_mask(start) for start in starts)
        end_masks = tuple(to_mask(end) for end in ends)

        # pre-compute shortest distance from any given cell to endpoint
        # repeats for all robots' endpoints
        distances = []
        for end in ends:
            distance = [[-1] * n for _ in range(m)]
            distance[end[0]][end[1]] = 0
            queue = deque([end])

            while queue:
                i, j = queue.popleft()
                for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    ni, nj = i + di, j + dj
                    if not (0 <= ni < m and 0 <= nj < n):
                        continue
                    if arr[ni][nj] not in (".", "S", "@"):
                        continue
                    if distance[ni][nj] != -1:  # unvisited
                        continue
                    distance[ni][nj] = distance[i][j] + 1
                    queue.append((ni, nj))
            distances.append(distance)

        def heuristic(masks: tuple[int, ...]) -> int:
            """A* search heuristic: max(distances to targets)"""
            values = []
            for i, mask in enumerate(masks):
                node = from_mask(mask)
                value = distances[i][node[0]][node[1]]
                if value == -1:
                    return float("inf")
                values.append(value)
            return max(values, default=0)

        # states are (h, g, nodes) with h=heuristic, g=distance travelled
        queue = [(heuristic(start_masks), 0, start_masks)]
        visited = {start_masks: 0}

        while queue:
            _, steps, masks = heappop(queue)

            if steps != visited.get(masks):
                continue

            if masks == end_masks:
                return steps

            for di, dj in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                next_masks = []
                for mask in masks:
                    i, j = from_mask(mask)
                    ni, nj = i + di, j + dj
                    if not (0 <= ni < m and 0 <= nj < n) or arr[ni][nj] not in (
                        ".",
                        "S",
                        "@",
                    ):
                        next_node = (i, j)
                    else:
                        next_node = (ni, nj)
                    next_masks.append(to_mask(next_node))

                next_masks = tuple(next_masks)
                next_steps = steps + 1
                if next_steps >= visited.get(next_masks, float("inf")):
                    continue

                visited[next_masks] = next_steps
                heappush(
                    queue,
                    (
                        next_steps + heuristic(next_masks),
                        next_steps,
                        next_masks,
                    ),
                )

        return -1

    def _solve_region_parallel(self, region: list[list[str]]) -> int:
        # find all robots and all end points
        robots = []
        shelters = []
        m, n = len(region), len(region[0])

        for i in range(m):
            for j in range(n):
                if region[i][j] == "@":
                    robots.append((i, j))
                if region[i][j] == "S":
                    shelters.append((i, j))

        return self._bfs_parallel(region, robots, shelters, m, n)

    def part_2(self) -> int:
        return prod(self._solve_region_parallel(region) for region in self.regions)


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1())
    print(sol.part_2())
