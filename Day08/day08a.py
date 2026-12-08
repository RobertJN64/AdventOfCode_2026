import util

def main():
    with open("Day08/day08.txt") as f:
        lines = [line.strip() for line in f.readlines()]
    seed = lines[0].split(': ')[1]
    start = int(lines[1].split(': ')[1])
    length = int(lines[2].split(': ')[1])

    step = 1
    while len(seed) < start + length:
        seed = seed + seed[step - 1:step * 2 - 1][::-1]
        print(f"After step {step}: {seed}")
        step += 1

    print(seed[start-1:start+length-1])