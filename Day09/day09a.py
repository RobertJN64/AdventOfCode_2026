import util

def blocked_up(x, y, grid):
    y -= 1
    if y < 0:
        return True
    return grid[y][x] in '#-LJ'

def blocked_down(x, y, grid):
    y += 1
    if y >= len(grid):
        return True
    return grid[y][x] in '#-F7'

def blocked_left(x, y, grid):
    x -= 1
    if x < 0:
        return True
    return grid[y][x] in '#|7J'

def blocked_right(x, y, grid):
    x += 1
    if x >= len(grid[0]):
        return True
    return grid[y][x] in '#|FL'

def trace_up(x, y, grid):
    y -= 1
    if y < 0:
        return False
    return grid[y][x] in '|F7'

def trace_down(x, y, grid):
    y += 1
    if y >= len(grid):
        return False
    return grid[y][x] in '|LJ'

def trace_left(x, y, grid):
    x -= 1
    if x < 0:
        return False
    return grid[y][x] in '-FL'

def trace_right(x, y, grid):
    x += 1
    if x >= len(grid[0]):
        return False
    return grid[y][x] in '-7J'

def repair_damage(grid):
    changed = True
    while changed:
        changed = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '.':
                    if (blocked_up(x, y, grid) and blocked_right(x, y, grid)) or (trace_down(x, y, grid) and trace_left(x, y, grid)):
                        grid[y][x] = '7'
                        changed = True
                    if (blocked_up(x, y, grid) and blocked_left(x, y, grid)) or (trace_down(x, y, grid) and trace_right(x, y, grid)):
                        grid[y][x] = 'F'
                        changed = True
                    if (blocked_up(x, y, grid) and blocked_down(x, y, grid)) or (trace_left(x, y, grid) and trace_right(x, y, grid)):
                        grid[y][x] = '-'
                        changed = True
                    if (blocked_down(x, y, grid) and blocked_right(x, y, grid)) or (trace_up(x, y, grid) and trace_left(x, y, grid)):
                        grid[y][x] = 'J'
                        changed = True
                    if (blocked_down(x, y, grid) and blocked_left(x, y, grid)) or (trace_up(x, y, grid) and trace_right(x, y, grid)):
                        grid[y][x] = 'L'
                        changed = True
                    if (blocked_left(x, y, grid) and blocked_right(x, y, grid)) or (trace_up(x, y, grid) and trace_down(x, y, grid)):
                        grid[y][x] = '|'
                        changed = True



def cost(grid):
    costs = {
        '|': 2,
        '-': 3,
        'F': 5,
        '7': 7,
        'L': 11,
        'J': 13,
        '#': 0,
        '.': 0
    }

    total = 0
    for y, row in enumerate(grid):
        for x, item in enumerate(row):
            total += costs[item] * (1 + y + 1000 * x)
    return total


def main():
    with open("Day09/day09.txt") as f:
        grid = [list(line.strip()) for line in f.readlines()]

    repair_damage(grid)
    util.print_grid(grid)
    print(cost(grid))
    
