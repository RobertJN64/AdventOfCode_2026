import util

def main():
    with open("Day10/day10.txt") as f:
        groups = f.read().replace('\r', '').split('\n\n')

    answer = 1
    for grid in groups:
        print("new grid")
        grid = grid.split('\n')
        distances = []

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

        util.print_grid_spaced(maze_costs, 3)
        input()

        answer *= sum(distances)

    print(answer)
