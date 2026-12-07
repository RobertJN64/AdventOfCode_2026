import util
import math

class Constraint:
    def __init__(self, pt):
        self.pt = pt

    def get_pts(self):
        return [self.pt]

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


    def get_project(self, cs: list[ExactConstraint]):
        my_exact = None
        for c in cs:
            if c.pt == self.pt:
                my_exact = c.coords

        if my_exact:
            second_pos = (my_exact[0] - self.rel_coords[0],
                          my_exact[1] - self.rel_coords[1])
            new_c = ExactConstraint(f"{self.second_pt} is at 0,0")
            new_c.coords = second_pos
            return new_c
        
        return None

    def get_pts(self):
            return [self.pt, self.second_pt]
    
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
        me_exact = None
        for c in cs:
            if c.pt == self.side_1:
                side_1_exact = c.coords
            if c.pt == self.side_2:
                side_2_exact = c.coords
            if c.pt == self.pt:
                me_exact = c.coords

        if side_1_exact and side_2_exact:
            my_pos = (math.floor((side_1_exact[0] + side_2_exact[0]) / 2), 
                      math.floor((side_1_exact[1] + side_2_exact[1]) / 2))
            new_c = ExactConstraint(f"{self.pt} is at 0,0")
            new_c.coords = my_pos
            return new_c

        if side_1_exact and me_exact:
            second_pos = (me_exact[0] * 2 - side_1_exact[0], me_exact[1] * 2 - side_1_exact[1])
            new_c = ExactConstraint(f"{self.side_2} is at 0,0")
            new_c.coords = second_pos
            return new_c

        if side_2_exact and me_exact:
            first_pos = (me_exact[0] * 2 - side_2_exact[0], me_exact[1] * 2 - side_2_exact[1])
            new_c = ExactConstraint(f"{self.side_1} is at 0,0")
            new_c.coords = first_pos
            return new_c
        
        return None

    def get_project(self, cs: list[ExactConstraint]): # handled in get exact
        return None

    def get_pts(self):
        return [self.pt, self.side_1, self.side_2]

def main():
    with open("Day07/day07.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    constraints = []
    for line in lines:
        if "is at" in line:
            constraints.append(ExactConstraint(line))
        elif "is between" in line:
            bc = BetweenConstraint(line)
            for c in constraints:
                if (isinstance(c, BetweenConstraint) and 
                    set((bc.side_1, bc.side_2)) == set((c.side_1, c.side_2))):
                    constraints.append(RelativeConstraint(f"{bc.pt} is 0,0 from {c.pt}"))
                    break

                if isinstance(c, BetweenConstraint) and c.pt == bc.pt:
                    if c.side_1 == bc.side_1:
                        constraints.append(RelativeConstraint(f"{c.side_2} is 0,0 from {bc.side_2}"))
                    if c.side_2 == bc.side_1:
                        constraints.append(RelativeConstraint(f"{c.side_1} is 0,0 from {bc.side_2}"))
                    if c.side_1 == bc.side_2:
                        constraints.append(RelativeConstraint(f"{c.side_2} is 0,0 from {bc.side_1}"))
                    if c.side_2 == bc.side_2:
                        constraints.append(RelativeConstraint(f"{c.side_1} is 0,0 from {bc.side_1}"))

            else:
                constraints.append(bc)

        elif "from" in line:
            constraints.append(RelativeConstraint(line))
        else:
            raise Exception(f"Couldn't make constraint from {line}")

    exact_constraints: list[ExactConstraint] = []
    last_num = 0

    done = False
    while not done:
        next_constraints: list[Constraint] = []
        for c in constraints:
            if isinstance(c, ExactConstraint):
                exact_constraints.append(c)

            elif isinstance(c, BetweenConstraint) or isinstance(c, RelativeConstraint):
                exact = c.get_exact(exact_constraints)
                if exact is not None:
                    exact_constraints.append(exact)
                else:
                    project = c.get_project(exact_constraints)
                    if project is not None:
                        exact_constraints.append(project)
                    else:
                        next_constraints.append(c)

            else:
                raise Exception(f"Didn't handle {type(c)}")

        
        for c in exact_constraints:
            if c.pt == "X":
                print(c)
                done = True

        print(len(exact_constraints), len(next_constraints))
        if len(exact_constraints) == last_num:
            done = True
        last_num = len(exact_constraints)

        c_to_remove = []
        for c in next_constraints:
            all_pts_exist = True
            for pt in c.get_pts():
                exists = False
                for c2 in exact_constraints:
                    if pt in c2.get_pts():
                        exists = True
                for c2 in next_constraints:
                    if pt in c2.get_pts() and c != c2:
                        exists = True
                if pt == "SHOVEL" or pt == "X":
                    exists = True
                if not exists:
                    all_pts_exist = False
            if not all_pts_exist:
                c_to_remove.append(c)

        for c in c_to_remove:
            print("Removing", c)
            next_constraints.remove(c)


        constraints = next_constraints

    with open('known.txt', 'w+') as f:
        f.write("\n".join(map(str, exact_constraints)))
    with open('dep.txt', 'w+') as f:
        f.write("\n".join(map(str, constraints)))

    

    