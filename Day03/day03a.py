import util

def main():
    with open("Day03/day03.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    squares = 0
    for top_y in range(len(lines)):
        for left_x in range(len(lines[top_y])):
            if lines[top_y][left_x] == '#':
                for right_x in range(left_x + 1, len(lines[top_y])):
                    bottom_y = top_y + (right_x - left_x)
                    if bottom_y < len(lines):
                        if (lines[top_y][right_x] == '#' and
                            lines[bottom_y][left_x] == '#' and
                            lines[bottom_y][right_x] == '#'):
                            squares += 1

    print(squares)
