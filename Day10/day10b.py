import util
import time
import heapq

start = 0

def solve_grid(grid):
    print("new grid")
    grid = grid.split('\n')

    maze_costs = [[-1] * len(grid[0]) for _ in grid]
    
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == 'S':
                maze_costs[y][x] = 0
    
    done = False
    search_value = 0
    while not done:
        done = True
        for y in range(0, len(maze_costs)):
            for x in range(0, len(maze_costs[y])):
                if maze_costs[y][x] == search_value:
                    for dx, dy in util.cardinal:
                        n_x = x + dx
                        n_y = y + dy
                        #print(f'checking {(n_x, n_y)} {grid[n_]}')
                        if not util.out_of_bounds(maze_costs, n_x, n_y) and maze_costs[n_y][n_x] == -1:
                            if grid[n_y][n_x] != '#':
                                maze_costs[n_y][n_x] = search_value + 1
                                done = False
            
        search_value += 1

    highest_reached = 0

    reached = {}
    unchecked: list[tuple[int, tuple, int, str]] = []

    robot_start_locs = []
    furthest_dist = 0
    robot_end_locs = set()
    for y, row in enumerate(grid):
        for x, c in enumerate(row):
            if c == '@':
                robot_start_locs.append((x, y))
                furthest_dist = max(furthest_dist, maze_costs[y][x])
            if c == 'S':
                robot_end_locs.add((x, y))

    heapq.heappush(unchecked, (0 + furthest_dist, tuple(robot_start_locs), 0, ''))

    while unchecked:
        prev_hr, pos, steps, prev_steps = heapq.heappop(unchecked)

        if steps > highest_reached:
            highest_reached = steps
            #print("Checking steps: ", highest_reached)

        if set(pos) == robot_end_locs:
            print(time.time() - start)
            print(f"Solved in {steps}, {prev_steps}, {prev_hr}")
            return steps

        for direction, (dx, dy) in zip('DRUL', util.cardinal):
            new_pos = []
            for (x, y) in pos:
                n_x = x + dx
                n_y = y + dy

                if grid[n_y][n_x] != '#':
                    new_pos.append((n_x, n_y))
                else:
                    new_pos.append((x, y))

            furthest_dist = 0
            for (x, y) in new_pos:
                furthest_dist = max(furthest_dist, maze_costs[y][x])

            if (tuple(new_pos) not in reached) or (reached[tuple(new_pos)] > (steps + 1)):
                reached[tuple(new_pos)] = steps + 1
                heapq.heappush(unchecked, (steps + 1 + furthest_dist, tuple(new_pos), steps + 1, prev_steps + direction))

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
