from dataclasses import dataclass
from numbers import Real


class Vector:
    def __init__(self, x: Real, y: Real):
        self.x = x
        self.y = y

    def __add__(self, other: "Vector") -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x + other.x, self.y + other.y)
        return NotImplemented

    def __sub__(self, other: "Vector") -> "Vector":
        if isinstance(other, Vector):
            return Vector(self.x - other.x, self.y - other.y)
        return NotImplemented

    def __mul__(self, scalar: float) -> "Vector":
        if isinstance(scalar, (Real, bool)):
            return Vector(self.x * scalar, self.y * scalar)
        return NotImplemented

    def __truediv__(self, scalar: float) -> "Vector":
        if isinstance(scalar, (Real, bool)):
            if scalar == 0:
                raise ZeroDivisionError
            return Vector(self.x / scalar, self.y / scalar)
        return NotImplemented

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"


@dataclass(frozen=True)
class Location:
    node: str
    location: Vector


@dataclass(frozen=True)
class LinearConstraint:
    terms: tuple[tuple[str, float], ...]
    rhs: Vector


class Solution:
    def __init__(self):
        self.constraints: set[LinearConstraint] = set()
        self.known_nodes = {}
        with open("day7/input.txt", "r") as f:
            for line in f:
                parsed = self.parse(line)
                if isinstance(parsed, Location):
                    self.known_nodes[parsed.node] = parsed.location
                else:
                    self.constraints.add(parsed)

    @staticmethod
    def parse(s: str) -> Location | LinearConstraint:
        s = s.strip().replace(" ", "")
        node, constraint = s.split("is")
        match constraint:
            case _ if constraint.startswith("at"):
                x, y = constraint.removeprefix("at").split(",")
                return Location(node, Vector(int(x), int(y)))
            case _ if "from" in constraint:
                rel_vec, origin = constraint.split("from")
                x, y = rel_vec.split(",")
                return LinearConstraint(
                    terms=((node, 1), (origin, -1)),
                    rhs=Vector(int(x), int(y)),
                )
            case _ if "between" in constraint:
                pA, pB = constraint.replace("between", "").split("and")
                return LinearConstraint(
                    terms=((node, 2), (pA, -1), (pB, -1)),
                    rhs=Vector(0, 0),
                )

    def _solve_simultaneous(
        self, constraints: set[LinearConstraint]
    ) -> set[LinearConstraint]:
        nodes = {name for constraint in constraints for name, _ in constraint.terms}
        names = sorted(nodes - set(self.known_nodes))
        index = {name: i for i, name in enumerate(names)}
        size = len(names)
        rows = []

        for constraint in constraints:
            row = [0 for _ in range(size + 1)]
            rhs = constraint.rhs
            for name, coefficient in constraint.terms:
                if name in index:
                    row[index[name]] += coefficient
                else:
                    location = self.known_nodes[name]
                    rhs = rhs - location * coefficient
            row[size] = rhs
            rows.append(row)

        pivot_rows = []
        i = 0
        for column in range(size):
            # let x denote the variable in the current column
            # find first row with non-zero coefficient for x
            pivot_idx = next(
                (r for r in range(i, len(rows)) if rows[r][column]),
                None,
            )
            if pivot_idx is None:
                continue

            # move the pivot row to the top
            rows[i], rows[pivot_idx] = rows[pivot_idx], rows[i]

            # make coefficient of x be 1 in the pivot row (now at index i)
            divisor = rows[i][column]
            rows[i] = [value / divisor for value in rows[i]]

            # for any other row with non-zero coefficient of x, perform Gaussian Elimination
            for r in range(len(rows)):
                if r != i and rows[r][column]:
                    factor = rows[r][column]
                    rows[r] = [
                        value - pivot_value * factor
                        for value, pivot_value in zip(rows[r], rows[i])
                    ]
            pivot_rows.append(i)
            i += 1

        derived = set()
        for row_index in pivot_rows:
            row = rows[row_index]
            terms = tuple((names[i], row[i]) for i in range(size) if row[i])
            if terms:
                derived.add(LinearConstraint(terms=terms, rhs=row[size]))

        return derived - constraints

    def solve_node(self, target: str) -> Vector:
        unresolved = set(self.constraints)

        while target not in self.known_nodes:
            solved = set()
            for constraint in unresolved:
                unknown = []
                rhs = constraint.rhs
                for name, coefficient in constraint.terms:
                    if name in self.known_nodes:
                        location = self.known_nodes[name]
                        rhs = rhs - location * coefficient
                    else:
                        unknown.append((name, coefficient))

                if len(unknown) == 1:
                    name, coefficient = unknown[0]
                    self.known_nodes[name] = rhs / coefficient
                    solved.add(constraint)
                elif not unknown:
                    solved.add(constraint)

            unresolved -= solved
            if not solved:
                derived = self._solve_simultaneous(unresolved)
                if not derived:
                    break
                unresolved.update(derived)

        return self.known_nodes[target]


if __name__ == "__main__":
    sol = Solution()
    print(sol.solve_node("SHOVEL"))
    print(sol.solve_node("X"))
