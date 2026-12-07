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

    center_idx = math.floor(len(grid) / 2)
    print(grid[center_idx][center_idx])
