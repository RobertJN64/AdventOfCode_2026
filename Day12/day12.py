import util

def get_costs(grid: list[str], start):
    costs = [[-1] * len(grid[0]) for row in grid]
    q = [(start[0], start[1], 0)]
    while q:
        x, y, cost = q.pop()
        if x < 0 or y < 0 or x >= len(grid[0]) or y >= len(grid):
            continue
        if grid[y][x] == '.' and (costs[y][x] == -1 or costs[y][x] > cost):
            costs[y][x] = cost
            for dx, dy in util.cardinal:
                q.append((x + dx, y + dy, cost + 1))

    return costs


class Room():
    def __init__(self, raw: str):
        name, recurse, mundane = raw.split('\n\n')
        self.name = name.split(' ')[1].replace('"', '').replace(':', '')
        self.recurse = recurse.split('\n')
        self.mundane = mundane.split('\n')
        self.dim = len(self.recurse)

        coords: list[tuple[int, int]] = []
        for x in range(0, len(self.mundane[0])):
            if self.mundane[0][x] == '.':
                coords.append((x, 0))
            if self.mundane[-1][x] == '.':
                coords.append((x, len(self.mundane[0]) - 1))

        for y in range(0, len(self.mundane)):
            if self.mundane[y][0] == '.':
                coords.append((0, y))
            if self.mundane[y][-1] == '.':
                coords.append((len(self.mundane) - 1, y))

        mundane_nav_costs: dict[tuple[int, int], list[tuple[tuple[int, int], int]]] = {}
        
        for c in coords:
            costs = get_costs(self.mundane, c)
            reachable: list[tuple[tuple[int, int], int]] = []
            for d in coords:
                if c != d and costs[d[1]][d[0]] != -1:
                    reachable.append((d, costs[d[1]][d[0]]))
            if reachable:
                mundane_nav_costs[c] = reachable

        self.nav_costs = [mundane_nav_costs]


    def get_recursive_nav_costs(self, rooms: dict[str, Room], level: int):
        sub_room_dim = self.dim ** level
        room_dim = self.dim ** (level + 1)

        nav_costs: dict[tuple[int, int], list[tuple[tuple[int, int], int]]] = {}
        for y, row in enumerate(self.recurse):
            for x, room in enumerate(row):
                room_mesh = rooms[room].nav_costs[level - 1]
                for (c_x, c_y), reachables in room_mesh.items():
                    new_c = (c_x + sub_room_dim * x, c_y + sub_room_dim * y)
                    new_reachables = []
                    for ((d_x, d_y), cost) in reachables:
                        new_d = (d_x + sub_room_dim * x, d_y + sub_room_dim * y)
                        new_reachables.append((new_d, cost))
                    nav_costs[new_c] = new_reachables

        # now determine the other edge points that each edge can reach, and the cost to reach them
        paths: dict[tuple[int, int], list[tuple[tuple[int, int], int]]] = {}
        for c, steps in nav_costs.items():
            if c[0] == 0 or c[1] == 0 or c[0] == room_dim - 1 or c[1] == room_dim - 1:
                reached = {c: 0}
                
                q = [(d, cost, 0) for (d, cost) in steps]
                while q:
                    new_pt, new_cost, prev_cost = q.pop()
                    if new_pt not in reached or reached[new_pt] > (new_cost + prev_cost):
                        reached[new_pt] = new_cost + prev_cost
                        for dx, dy in util.cardinal:
                            new_step_pt = (new_pt[0] + dx, new_pt[1] + dy)
                            if new_step_pt in nav_costs:
                                #print(f"From edge {c}, we went to {new_pt}->{new_step_pt} and found {nav_costs[new_step_pt]}")
                                q.extend([(d, cost, new_cost + prev_cost + 1) for (d, cost) in nav_costs[new_step_pt]])

                edge_reachables = []
                for r, cost in reached.items():
                    if r[0] == 0 or r[1] == 0 or r[0] == room_dim - 1 or r[1] == room_dim - 1:
                        if cost > 0:
                            edge_reachables.append((r, cost))
                if edge_reachables:
                    paths[c] = edge_reachables


        assert len(self.nav_costs) == level
        self.nav_costs.append(paths)

def main():
    with open("Day12/day12.txt") as f:
        room_list = [Room(x) for x in f.read().strip().replace('\r', '').split('\n\n\n')]

    rooms: dict[str, Room] = {}
    for room in room_list:
        rooms[room.name] = room

    for level in range(1, 9):
        for room in room_list:
            room.get_recursive_nav_costs(rooms, level)

    rooms['T'].get_recursive_nav_costs(rooms, 9)
    print(rooms['T'].nav_costs[-1])
