import util
import math

class Constraint:
    def __init__(self, pt):
        self.pt = pt

class ExactConstraint(Constraint):
    def __init__(self, text):
        pt, coords = text.split(" is at ")
        coords = coords.split(',')
        super().__init__(pt)
        self.coords = (int(coords[0]), int(coords[1]))

    def __repr__(self) -> str:
        return f"{self.pt} is at {self.coords[0],self.coords[1]}"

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

    def get_exact(self, cs: list[ExactConstraint]):
        side_1_exact = None
        for c in cs:
            if c.pt == self.second_pt:
                side_1_exact = c.coords

        if side_1_exact:
            my_pos = (side_1_exact[0] + self.rel_coords[0],
                      side_1_exact[1] + self.rel_coords[1])
            new_c = ExactConstraint(f"{self.pt} is at 0,0")
            new_c.coords = my_pos
            return new_c
        
        return None

class BetweenConstraint(Constraint):
    def __init__(self, text):
        pt, later = text.split(" is between ")
        side_1, side_2 = later.split(" and ")
        super().__init__(pt)
        self.side_1 = side_1
        self.side_2 = side_2

    def __repr__(self) -> str:
        return f"{self.pt} is between {self.side_1} and {self.side_2}"

    def get_exact(self, cs: list[ExactConstraint]):
        side_1_exact = None
        side_2_exact = None
        for c in cs:
            if c.pt == self.side_1:
                side_1_exact = c.coords
            if c.pt == self.side_2:
                side_2_exact = c.coords

        if side_1_exact and side_2_exact:
            my_pos = (math.floor((side_1_exact[0] + side_2_exact[0]) / 2), 
                      math.floor((side_1_exact[1] + side_2_exact[1]) / 2))
            new_c = ExactConstraint(f"{self.pt} is at 0,0")
            new_c.coords = my_pos
            return new_c
        return None
            
    
def main():
    with open("Day07/day07.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    constraints = []
    for line in lines:
        if "is at" in line:
            constraints.append(ExactConstraint(line))
        elif "is between" in line:
            constraints.append(BetweenConstraint(line))
        elif "from" in line:
            constraints.append(RelativeConstraint(line))
        else:
            raise Exception(f"Couldn't make constraint from {line}")

    exact_constraints: list[ExactConstraint] = []

    done = False
    while not done:
        next_constraints = []
        for c in constraints:
            if isinstance(c, ExactConstraint):
                exact_constraints.append(c)

            elif isinstance(c, BetweenConstraint) or isinstance(c, RelativeConstraint):
                exact = c.get_exact(exact_constraints)
                if exact is not None:
                    exact_constraints.append(exact)
                else:
                    next_constraints.append(c)

            else:
                raise Exception(f"Didn't handle {type(c)}")

        for c in exact_constraints:
            if c.pt == "SHOVEL":
                print(c)
                done = True

        constraints = next_constraints