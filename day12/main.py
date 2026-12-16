from collections import deque
from heapq import heappop, heappush


def dot_index(i: int, j: int, n: int) -> int:
    return i * n + j


class Solution:
    def __init__(self):
        self.room_types = {}
        with open("day12/input.txt", "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if line.startswith("Room"):
                    curr_room = line[-3:-2]
                    continue
                if line[0].isalnum():
                    mode = "recursive"
                else:
                    mode = "mundane"

                if curr_room not in self.room_types:
                    self.room_types[curr_room] = {}
                if mode not in self.room_types[curr_room]:
                    self.room_types[curr_room][mode] = []
                self.room_types[curr_room][mode].append(line)

        # NOTE: all the rooms have symmetric entry/exit points on each edge
        self.paths = {}

        for room in self.room_types:
            self.paths[room] = self.solve_room(self.room_types[room]["mundane"])

        x = next(iter(self.room_types))
        self.N = len(self.room_types[x]["mundane"])

    def _match_edge(
        self, edge: str, m: int, n: int
    ) -> tuple[tuple[int, int], tuple[int, int]]:
        match edge:
            case "left":
                return ((0, m), (0, 1))
            case "top":
                return ((0, 1), (0, n))
            case "right":
                return ((0, m), (n - 1, n))
            case "bottom":
                return ((m - 1, m), (0, n))

    def _is_on_edge(self, edge: int, i: int, j: int, m: int, n: int) -> bool:
        edge = self._match_edge(edge, m, n)
        return (edge[0][0] <= i < edge[0][1]) and (edge[1][0] <= j < edge[1][1])

    def solve_room(self, room: list[str]) -> dict[str, dict[str, int]]:
        """
        For edges E_1, E_2, E_3, E_4 solves for all paths connecting
        E_i to E_j for i != j

        NOTE: let (i, 0) = E_1, (0, j) = E_2, (i, n-1) = E_3, (m-1, j) = E_4
        """
        m, n = len(room), len(room[0])
        paths = {}

        def _solve(edge1: str, edge2: str) -> None:
            queue = deque()

            # find start points along edge1
            start_i, start_j = self._match_edge(edge1, m, n)
            for i in range(*start_i):
                for j in range(*start_j):
                    if room[i][j] == ".":
                        # (start, current coords, steps, visited bit mask)
                        state = ((i, j), (i, j), 0, 0)
                        queue.appendleft(state)
                        # add the start edge to the dictionary
                        paths.setdefault(edge1, {})

            while queue:
                start, node, steps, visited = queue.pop()
                if self._is_on_edge(edge2, *node, m, n):
                    paths[edge1][edge2] = min(
                        steps, paths[edge1].get(edge2, float("inf"))
                    )

                if visited & (1 << dot_index(*node, n)):
                    continue

                visited |= 1 << dot_index(*node, n)

                for di, dj in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    ni, nj = node[0] + di, node[1] + dj
                    if not ((0 <= ni < m) and (0 <= nj < n)):
                        continue
                    if room[ni][nj] == ".":
                        state = (start, (ni, nj), steps + 1, visited)
                        queue.appendleft(state)

        for edge1 in ["left", "right", "top", "bottom"]:
            for edge2 in ["left", "right", "top", "bottom"]:
                if edge1 == edge2:
                    continue
                _solve(edge1, edge2)

        # prune
        paths = {k: v for k, v in paths.items() if v}

        return paths

    def part_1(self, recursion_depth: int) -> int:
        # NOTE: at every recursion level, there exist only paths which
        # enter and exit on the middle of grid edges

        doors = {
            "left": (self.N // 2, 0),
            "right": (self.N // 2, self.N - 1),
            "top": (0, self.N // 2),
            "bottom": (self.N - 1, self.N // 2),
        }
        steps = {
            (0, 1): ("right", "left"),  # exiting out of, entering in from
            (1, 0): ("bottom", "top"),
            (0, -1): ("left", "right"),
            (-1, 0): ("top", "bottom"),
        }

        # keys are (room, enter, exit, depth)
        memo = {}

        def _recur_solve(room: str, enter: str, exit: str, depth: int) -> int:
            """
            Finds the shortest path through a given room for given depth entering from
            `enter` and exiting from `exit`
            """
            if depth == recursion_depth:
                return self.paths[room].get(enter, {}).get(exit, float("inf"))

            key = (room, enter, exit, depth)
            if key in memo:
                return memo[key]

            start = doors[enter]
            end = doors[exit]

            queue = [(0, start, enter)]
            best = {(start, enter): 0}

            while queue:
                distance, node, enter_edge = heappop(queue)

                # if you have already reached this node with shorter distance with this entrance, skip
                if distance > best[(node, enter_edge)]:
                    continue

                i, j = node
                curr_room = self.room_types[room]["recursive"][i][j]

                if node == end:
                    distance_to_cross_curr = _recur_solve(
                        curr_room, enter_edge, exit, depth + 1
                    )
                    result = distance + distance_to_cross_curr  # no +1, have finished
                    best[(end, exit)] = min(best.get((end, exit), float("inf")), result)
                    continue

                for (di, dj), (exit_edge, next_enter_edge) in steps.items():
                    ni, nj = i + di, j + dj

                    if not ((0 <= ni < self.N) and (0 <= nj < self.N)):
                        continue

                    distance_to_cross_curr = _recur_solve(
                        curr_room, enter_edge, exit_edge, depth + 1
                    )
                    if distance_to_cross_curr == float("inf"):
                        continue

                    total_distance = distance + distance_to_cross_curr + 1
                    best[((ni, nj), next_enter_edge)] = min(
                        best.get(((ni, nj), next_enter_edge), float("inf")),
                        total_distance,
                    )
                    next_state = (total_distance, (ni, nj), next_enter_edge)
                    heappush(queue, next_state)

            result = best.get((end, exit), float("inf"))
            memo[key] = result
            return result

        return _recur_solve("T", "left", "right", -1)


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1(recursion_depth=8))
