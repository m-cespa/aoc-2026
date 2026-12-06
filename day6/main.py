from collections import deque


class Vector:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector") -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Vector") -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)

    def __matmul__(self, other: "Vector") -> int:
        if isinstance(other, Vector):
            return (self.x * other.x) + (self.y * other.y)

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def rotate(self, angle: int) -> None:
        # rotates vector anti-clockwise in right-angles
        a, b = self.x, self.y
        match angle:
            case 90:
                self.x, self.y = -b, a
            case 180:
                self.x, self.y = -a, -b
            case 270:
                self.x, self.y = b, -a


class Solution:
    def __init__(self):
        self.lights_dict = {}
        with open("day6/input.txt", "r") as f:
            for line in f:
                line = line[:-1]
                root, lst = line.split("-")
                root = int(root)
                lst = set(map(int, lst.split(",")))

                if root not in self.lights_dict:
                    self.lights_dict[root] = lst
                else:
                    self.lights_dict[root].update(lst)

                for ele in lst:
                    if ele not in self.lights_dict:
                        self.lights_dict[ele] = {root}
                    else:
                        self.lights_dict[ele].add(root)

        self._construct_grid()

    def _get_neighbours(self, arr: list[list[int]], i: int, j: int) -> set[int]:
        candidates = [arr[i + 1][j], arr[i - 1][j], arr[i][j + 1], arr[i][j - 1]]

        return {ele for ele in candidates if ele is not None}

    def _construct_grid(self) -> None:
        # know that grid is a square
        n = int(len(self.lights_dict) ** 0.5)
        self.n = n
        self.grid = [[None] * n for _ in range(n)]

        # NOTE: this is in (x, y) coordinates 0-indexed
        self.coords_map = {}

        to_visit = set(self.lights_dict.keys())

        border = self._construct_border()

        for j in range(n):
            node = border[0][j]
            self.grid[0][j] = node
            to_visit.remove(node)
            self.coords_map[node] = (j, 0)

        for i in range(1, n):
            node = border[1][i]
            self.grid[i][-1] = node
            to_visit.remove(node)
            self.coords_map[node] = (n - 1, i)

        for j in range(n - 2, -1, -1):
            node = border[2][(n - 1) - j]
            self.grid[-1][j] = node
            to_visit.remove(node)
            self.coords_map[node] = (j, n - 1)

        for i in range(n - 2, 0, -1):
            node = border[3][(n - 1) - i]
            self.grid[i][0] = node
            to_visit.remove(node)
            self.coords_map[node] = (0, i)

        for i in range(1, n - 1):
            for j in range(1, n - 1):
                neighbours = self._get_neighbours(self.grid, i, j)
                for node in to_visit:
                    if neighbours <= self.lights_dict[node]:
                        self.grid[i][j] = node
                        self.coords_map[node] = (j, i)
                        to_visit.remove(node)
                        break

    def _construct_border(self) -> list[list[int]]:
        # starting from arbitrary corner, bfs to solve for border
        corners = {k: False for k in self.lights_dict if len(self.lights_dict[k]) == 2}
        border = []

        root = next(iter(corners.keys()))
        queue = deque([(root, [root])])
        visited = set()

        while len(queue) > 0:
            node, path = queue.pop()

            # found next corner
            if path != [root] and node in corners and not corners[node]:
                corners[node] = True
                border.append(path)
                path = [node]
                queue = deque()  # wipe the current queue

            visited.add(node)

            neighbours = self.lights_dict[node]
            for n in neighbours:
                if len(self.lights_dict[n]) == 4:  # avoid entering core
                    continue
                if n not in visited:
                    new_path = path + [n]
                    queue.appendleft((n, new_path))

        # now have 3 of the sides mapped out
        root = border[-1][-1]
        target = border[0][0]

        queue = deque([(root, [root])])
        visited = set()

        while len(queue) > 0:
            node, path = queue.pop()

            # found next corner
            if path != [root] and node == target and not corners[node]:
                corners[node] = True
                border.append(path)
                break

            visited.add(node)

            neighbours = self.lights_dict[node]
            for n in neighbours:
                if len(self.lights_dict[n]) == 4:  # avoid entering core
                    continue
                if n not in visited:
                    new_path = path + [n]
                    queue.appendleft((n, new_path))

        return border

    def part_1(self) -> int:
        mid = self.n // 2
        return self.grid[mid][mid]

    def part_2(self, coord1: tuple[int], coord2: tuple[int], target: int) -> int:
        # rotations (ac), (a, b) goes to
        # 90°: (-b, a) | 180°: (-a, -b) | 270°: (b, -a)
        # three vectors to triangulate
        vec_1_2_curr = Vector(*self.coords_map[2]) - Vector(*self.coords_map[1])
        vec_1_2_targ = Vector(*coord2) - Vector(*coord1)

        def _find_angle(v1: Vector, v2: Vector) -> int:
            a, b = v1.x, v1.y
            c, d = v2.x, v2.y
            s = v1 @ v2
            match s:
                case -1:
                    return 180
                case 0:
                    return 90 if (c, d) == (-b, a) else 270

        angle = _find_angle(vec_1_2_curr, vec_1_2_targ)
        vec_1_targ_curr = Vector(*self.coords_map[target]) - Vector(*self.coords_map[1])
        vec_1_targ_curr.rotate(angle)

        target_location = Vector(*coord1) + vec_1_targ_curr

        return str(target_location)


if __name__ == "__main__":
    sol = Solution()
    print(sol.part_1())
    print(sol.part_2((47, 30), (29, 59), target=2026))
