import util
import math

def eval_group(x, base_len):
    return int(1/2 * x ** 2 - 0.5 * x + base_len)

def get_letter_by_idx(idx, base_len):
    #input(f"Getting idx {idx} {base_len}")
    if idx < base_len:
        return idx

    # converge to step to generate letter
    guess = math.ceil(math.sqrt(idx - base_len + 1))
    while eval_group(guess, base_len) < idx + 1:
        guess += 1
    guess -= 1

    group_num = guess
    group_end = eval_group(group_num + 1, base_len) - 1
    dist_from_end = group_end - idx
    matches = group_num + dist_from_end - 1

    #input(f"Getting idx {matches} {base_len} (for group #{group_num}) (for dist {dist_from_end})")
    return get_letter_by_idx(matches, base_len)

def main():
    with open("Day08/day08.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    seed = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])

    start += 100000000000000

    for i in range(start - 1, start + length - 1):
        print(seed[get_letter_by_idx(i, len(seed))], end='', flush=True)
    print()
    