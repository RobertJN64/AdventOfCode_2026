from collections import deque
import util
import time

start = 0

def solve_grid(grid):
    print("new grid")
    grid = [list(row) for row in grid.split('\n')]

    

    directions = 'DDDDDRRUUUURRRRDLLDDLLDDRRRR'
    for idx, d in enumerate(directions):
        input(directions[idx:])
        robot_locs = []
        robot_end_locs = set()
        for y, row in enumerate(grid):
            for x, c in enumerate(row):
                if c == '@':
                    robot_locs.append((x, y))
                if c == 'S':
                    robot_end_locs.add((x, y))

        for x, y in robot_locs:
            grid[y][x] = '.'

            n_y = y
            n_x = x
            if d == 'U':
                n_y -= 1
            if d == 'D':
                n_y += 1
            if d == 'L':
                n_x -= 1
            if d == 'R':
                n_x += 1

            if grid[n_y][n_x] != '#':
                grid[n_y][n_x] = '@'
            else:
                grid[y][x] = '@'

        util.print_grid(grid)

    print(len(directions))

def main():
    global start
    start = time.time()

    with open("Day10/day10.txt") as f:
        groups = f.read().replace('\r', '').split('\n\n')

    for grid in groups:
        solve_grid(grid)

    # print(answer)
