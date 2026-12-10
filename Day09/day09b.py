import util
import copy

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

def merge(a: str, b: str):
    out = ''
    for x in a:
        if x in b:
            out += x
    return out

def get_possibilties(x, y, grid):
    opts = '-|F7LJ'
    if blocked_up(x, y, grid):
        opts = merge(opts, 'F-7')
    if blocked_down(x, y, grid):
        opts = merge(opts, 'L-J')
    if blocked_left(x, y, grid):
        opts = merge(opts, 'FL|')
    if blocked_right(x, y, grid):
        opts = merge(opts, 'J7|')

    if trace_up(x, y, grid):
        opts = merge(opts, 'L|J')
    if trace_down(x, y, grid):
        opts = merge(opts, 'F|7')
    if trace_left(x, y, grid):
        opts = merge(opts, 'J7-')
    if trace_right(x, y, grid):
        opts = merge(opts, 'FL-')
    return opts


def repair_damage(grid):
    changed = True
    while changed:
        changed = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '.':
                    opts = get_possibilties(x, y, grid)
                    if len(opts) == 1:
                        grid[y][x] = opts
                        changed = True

def check_loops(grid):
    loops = []
    for row in grid:
        loops.append([0] * len(row))

    loop_id = 0
    for start_y in range(len(grid)):
        for start_x in range(len(grid[0])):
            # check if not assigned and part of a loop
            if loops[start_y][start_x] == 0 and grid[start_y][start_x] not in '.#':
                size = 0
                closed = True
                loop_id += 1

                q = [(start_x, start_y)]
                while q:
                    x, y = q.pop()
                    if loops[y][x] != 0:
                        continue
                    if grid[y][x] == '.':
                        closed = False
                        continue

                    loops[y][x] = loop_id
                    size += 1

                    if grid[y][x] in '-7J':
                        q.append((x - 1, y))
                    if grid[y][x] in '-FL':
                        q.append((x + 1, y))
                    if grid[y][x] in '|LJ':
                        q.append((x, y - 1))
                    if grid[y][x] in '|F7':
                        q.append((x, y + 1))

                if closed and size < (0.75 * len(grid) * len(grid[0])):
                    return False

    return True



def speculative_repair(grid):
    count = 0
    for row in grid:
        for v in row:
            if v == '.':
                count += 1

    changed = True
    while changed:
        changed = False
        for y in range(len(grid)):
            for x in range(len(grid[0])):
                if grid[y][x] == '.':
                    opts = list(get_possibilties(x, y, grid))
                    not_allowed = []

                    if len(opts) == 2:
                        for opt in opts:
                            spec_grid = copy.deepcopy(grid)
                            spec_grid[y][x] = opt
                            repair_damage(spec_grid)
                            if not check_loops(spec_grid):
                                not_allowed.append(opt)

                        for opt in not_allowed:
                            opts.remove(opt)

                        if len(opts) == 1:
                            grid[y][x] = opts[0]
                            repair_damage(grid)

                            count = 0
                            for row in grid:
                                for v in row:
                                    if v == '.':
                                        count += 1
                            print(f"Placed a trace, {count} more needed.")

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
    speculative_repair(grid)

    util.print_grid(grid)

    for row in grid:
        if '.' in row:
            print('Repair incomplete')

    print(cost(grid))
    
