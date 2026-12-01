import util

def main():
    with open("Day01/day01.txt") as f:
        lines = [int(line.strip()) for line in f.readlines()]

    counts = {}
    for line in lines:
        if line not in counts:
            counts[line] = 1
        else:
            counts[line] += 1

    m = list(counts.values())
    m.sort(reverse=False)
    m = m[0:3]

    common = []
    for item in counts:
        if counts[item] in m:
            common.append(item)
            print(item)

    print(common[0] * common[1] * common[2])


