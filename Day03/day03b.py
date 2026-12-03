import itertools
import util

def main():
    with open("Day03/day03.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    all_squares = set()
    coords = []

    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[y][x] == '#':
                coords.append((x, y))

    
    for perm in itertools.permutations(coords, 2):
        a, b = perm
        a_b_over = b[0] - a[0]
        a_b_up = b[1] - a[1]
        
        if a_b_over < 0:
            continue
        if a_b_up < 0:
            continue

        c = (b[0] - a_b_up, b[1] + a_b_over)
        d = (c[0] - a_b_over, c[1] - a_b_up)

        if c in coords and d in coords:
            all_squares.add(tuple(sorted([a, b, c, d])))
            #print(a, b, c, d)

    print(len(all_squares))


