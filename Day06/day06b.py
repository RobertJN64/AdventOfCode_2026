import util
import math

all_conns: dict[str, set] = {}

def add_conn(a, b):
    a_conn = all_conns.get(a, set())
    a_conn.add(b)
    all_conns[a] = a_conn

    b_conn = all_conns.get(b, set())
    b_conn.add(a)
    all_conns[b] = b_conn

def in_grid(grid: list[list[str]], x: str):
    for row in grid:
        if x in row:
            return True
    return False

def find(grid: list[list[str]], value: str):
    for x, row in enumerate(grid):
        for y, v in enumerate(row):
            if v == value:
                return (x, y)
    raise ValueError("Value not found")

def main():
    with open("Day06/day06.txt") as f:
        lines = [(line.strip().split('-')[0], line.strip().split('-')[1].split(',')) for line in f.readlines()]
    print(lines[0:10])

    for s, e_list in lines:
        for e in e_list:
            add_conn(s, e)

    # fill first row - find corner
    grid = [[]]
    for num, conns in all_conns.items():
        if len(conns) == 2:
            grid[0].append(num)
            break

    # fill first row
    done = False
    while not done:
        opts = all_conns[grid[0][-1]]
        for opt in opts:
            if len(all_conns[opt]) == 3 and not in_grid(grid, opt):
                grid[0].append(opt)
                break
            if len(all_conns[opt]) == 2 and not in_grid(grid, opt):
                grid[0].append(opt)
                done = True
                break

    # fill remaining rows
    while len(grid) < len(grid[0]):
        grid.append([])
        opts = all_conns[grid[-2][0]]
        for opt in opts:
            if not in_grid(grid, opt):
                grid[-1].append(opt)
                break

        while True:
            opts = all_conns[grid[-1][-1]]
            for opt in opts:
                if grid[-2][len(grid[-1])] in all_conns[opt] and not in_grid(grid, opt):
                    grid[-1].append(opt)
                    break
            if len(grid[-1]) == len(grid[0]):
                break
        
    print(grid)
    util.print_grid_spaced(grid, 5)


    # solve light pos
    # goal = "7"
    # light_coords = {
    #     "1": (11, 20),
    #     "2": (10, 22),
    #     "3": (12, 20)
    # }

    goal = "2026"
    light_coords = {
        "1": (47, 30),
        "2": (29, 59),
        "3": (56, 35)
    }

    grid_coord_1 = find(grid, "1")
    grid_coord_2 = find(grid, "2")
    grid_coord_3 = find(grid, "3")
    grid_coord_goal = find(grid, goal)

    grid_diff_12 = (grid_coord_1[0] - grid_coord_2[0], grid_coord_1[1] - grid_coord_2[1])
    grid_diff_13 = (grid_coord_1[0] - grid_coord_3[0], grid_coord_1[1] - grid_coord_3[1])
    grid_diff_1goal = (grid_coord_1[0] - grid_coord_goal[0], grid_coord_1[1] - grid_coord_goal[1])

    true_diff_12 = (light_coords["1"][0] - light_coords["2"][0], light_coords["1"][1] - light_coords["2"][1])
    true_diff_13 = (light_coords["1"][0] - light_coords["3"][0], light_coords["1"][1] - light_coords["3"][1])

    flip_xy = (abs(grid_diff_12[0]) == abs(true_diff_12[1]) and 
               abs(grid_diff_12[1]) == abs(true_diff_12[0]) and 
               abs(grid_diff_13[0]) == abs(true_diff_13[1]) and 
               abs(grid_diff_13[1]) == abs(true_diff_13[0]))

    #print("FLIP XY:", flip_xy)

    if flip_xy:
        grid_diff_12 = (grid_diff_12[1], grid_diff_12[0])
        grid_diff_13 = (grid_diff_13[1], grid_diff_13[0])
        grid_diff_1goal = (grid_diff_1goal[1], grid_diff_1goal[0])

    negate_x = (grid_diff_12[0] == -true_diff_12[0] and 
                grid_diff_13[0] == -true_diff_13[0])

    negate_y = (grid_diff_12[1] == -true_diff_12[1] and 
                grid_diff_13[1] == -true_diff_13[1])
    

    if negate_x:
        grid_diff_12 = (-grid_diff_12[0], grid_diff_12[1])
        grid_diff_13 = (-grid_diff_13[0], grid_diff_13[1])
        grid_diff_1goal = (-grid_diff_1goal[0], grid_diff_1goal[1])

    if negate_y:
        grid_diff_12 = (grid_diff_12[0], -grid_diff_12[1])
        grid_diff_13 = (grid_diff_13[0], -grid_diff_13[1])
        grid_diff_1goal = (grid_diff_1goal[0], -grid_diff_1goal[1])

    print(grid_diff_12, true_diff_12)
    print(grid_diff_13, true_diff_13)
    true_diff_1goal = grid_diff_1goal

    print(light_coords["1"])
    print(true_diff_1goal)
    true_coord_goal = (light_coords["1"][0] - true_diff_1goal[0], light_coords["1"][1] - true_diff_1goal[1])

    print(f"{true_coord_goal[0]},{true_coord_goal[1]}")

    # center_idx = math.floor(len(grid) / 2)
    # print(grid[center_idx][center_idx])
