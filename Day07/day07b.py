import sympy as sp

class Constraint:
    def __init__(self, pt):
        self.pt = pt

    def get_pts(self):
        return [self.pt]

    def get_symbols(self):
        syms = []
        for pt in self.get_pts():
            syms.append(f"{pt}_x")
            syms.append(f"{pt}_y")
        return syms

    def get_equations(self, symbols: dict[str, sp.Symbol]):
        raise NotImplementedError

class ExactConstraint(Constraint):
    def __init__(self, text):
        pt, coords = text.split(" is at ")
        coords = coords.split(',')
        super().__init__(pt)
        self.coords = (int(coords[0]), int(coords[1]))

    def __repr__(self) -> str:
        return f"{self.pt} is at {self.coords[0],self.coords[1]}"

    def get_equations(self, symbols: dict[str, sp.Symbol]):
        return [
            sp.Eq(symbols[f"{self.pt}_x"], self.coords[0]),
            sp.Eq(symbols[f"{self.pt}_y"], self.coords[1])
        ]

class RelativeConstraint(Constraint):
    def __init__(self, text):
        pt, later = text.split(" is ")
        coords, second_pt = later.split(" from ")
        coords = coords.split(',')
        super().__init__(pt)
        self.rel_coords = (int(coords[0]), int(coords[1]))
        self.second_pt = second_pt

    def __repr__(self) -> str:
        return f"{self.pt} is {self.rel_coords[0],self.rel_coords[1]} from {self.second_pt}"

    def get_pts(self):
        return [self.pt, self.second_pt]

    def get_equations(self, symbols: dict[str, sp.Symbol]):
        return [
            sp.Eq(symbols[f"{self.second_pt}_x"] + self.rel_coords[0], symbols[f"{self.pt}_x"]),
            sp.Eq(symbols[f"{self.second_pt}_y"] + self.rel_coords[1], symbols[f"{self.pt}_y"])
        ]
    
class BetweenConstraint(Constraint):
    def __init__(self, text):
        pt, later = text.split(" is between ")
        side_1, side_2 = later.split(" and ")
        super().__init__(pt)
        self.side_1 = side_1
        self.side_2 = side_2

    def __repr__(self) -> str:
        return f"{self.pt} is between {self.side_1} and {self.side_2}"

    def get_pts(self):
        return [self.pt, self.side_1, self.side_2]

    def get_equations(self, symbols: dict[str, sp.Symbol]):
        return [
            sp.Eq(symbols[f"{self.side_1}_x"] + symbols[f"{self.side_2}_x"], 2 * symbols[f"{self.pt}_x"]),
            sp.Eq(symbols[f"{self.side_1}_y"] + symbols[f"{self.side_2}_y"], 2 * symbols[f"{self.pt}_y"])
        ]

def main():
    with open("Day07/day07.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    constraints: list[Constraint] = []

    for line in lines:
        if "is at" in line:
            constraints.append(ExactConstraint(line))
        elif "is between" in line:
            constraints.append(BetweenConstraint(line))
        elif "from" in line:
            constraints.append(RelativeConstraint(line))
        else:
            raise Exception(f"Couldn't make constraint from {line}")

    symbols: dict[str, sp.Symbol] = {}
    for c in constraints:
        for sym in c.get_symbols():
            symbols[sym] = sp.Symbol(sym, integer=True)

    equations = []
    for c in constraints:
        equations.extend(c.get_equations(symbols))

    all_syms = list(symbols.values())
    sol = sp.linsolve(equations, all_syms)
    for item in sol:
        for pair in zip(all_syms, item):
            if 'X_' in pair[0].name:
                print(pair)
    