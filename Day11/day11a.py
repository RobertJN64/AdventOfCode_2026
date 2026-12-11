import util

def main():
    with open("Day11/day11.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    acc = 2026
    for line in lines:
        line = line.removeprefix('acc = ')
        should_execute = True
        if 'if' in line:
            line, cond = line.split(' if ')

            should_execute = False
            if '>' in cond:
                thresh = int(cond.split(' > ')[1])
                if acc > thresh:
                    should_execute = True
            elif '<' in cond:
                thresh = int(cond.split(' < ')[1])
                if acc < thresh:
                    should_execute = True
            else:
                raise Exception(f"Invalid cond {cond}")

        if should_execute:
            if ' - ' in line:
                left, right = line.split(' - ')
            elif ' + ' in line:
                left, right = line.split(' + ')
            else:
                raise Exception(f"Invalid line {line}")
            
            if left == 'acc':
                left = acc
            else:
                left = int(left)
            if right == 'acc':
                right = acc
            else:
                right = int(right)

            if ' - ' in line:
                acc = left - right
            elif ' + ' in line:
                acc = left + right
            else:
                raise Exception(f"Invalid line {line}")

    print(acc)

