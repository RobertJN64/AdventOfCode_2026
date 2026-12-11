from collections import deque
import util
import time

start = 0

def solve_grid(grid):
    print("new grid")
    grid = grid.split('\n')

    highest_reached = 0

    reached = set()
    unchecked: deque[tuple[tuple, int]] = deque()

    robot_start_locs = []
    robot_end_locs = set()
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == '@':
                robot_start_locs.append((x, y))
            if c == 'S':
                robot_end_locs.add((x, y))

    unchecked.append((tuple(robot_start_locs), 0))

    while unchecked:
        pos, steps = unchecked.popleft()
        if steps > highest_reached:
            highest_reached = steps
            print("Checking steps: ", highest_reached)

        if set(pos) == robot_end_locs:
            print(time.time() - start)
            print(f"Solved in {steps}")
            return steps

        reached.add(pos)

        for (dx, dy) in util.cardinal:
            new_pos = []
            for (x, y) in pos:
                n_x = x + dx
                n_y = y + dy

                if grid[n_y][n_x] != '#':
                    new_pos.append((n_x, n_y))
                else:
                    new_pos.append((x, y))

            if tuple(new_pos) not in reached:
                reached.add(tuple(new_pos))
                unchecked.append((tuple(new_pos), steps + 1))

    raise Exception("Could not solve")

def main():
    global start
    start = time.time()

    with open("Day10/day10.txt") as f:
        groups = f.read().replace('\r', '').split('\n\n')

    answer = 1
    for grid in groups:
        answer *= solve_grid(grid)

    print(answer)
