import util

def eff_merge(list_of_ranges: list[tuple[int, int]]):
    list_of_ranges.sort()

    final = [list_of_ranges.pop(0)]
    for r in list_of_ranges:
        f = final[-1]
        if r[0] == f[1] + 1: # add merge
            final[-1] = (f[0], r[1])
        elif r[0] > f[1]:
            final.append(r)
        else:
            final[-1] = (f[0], r[1])
        
    return final


def main():
    with open("Day11/day11.txt") as f:
        lines = [line.strip() for line in f.readlines()]

    acc = [(2026, 2026)] # find the ranges that gives [2026, 2026]

    for idx, line in enumerate(lines[::-1]):
        print(idx, len(acc))
        line = line.removeprefix('acc = ')

        if 'if' in line:
            line, cond = line.split(' if ')
        else:
            cond = None
        
        prevs: list[tuple[int, int]] = []
        if 'acc + ' in line:
            value = int(line.split(' + ')[1])
            for acc_v in acc:
                prevs.append((acc_v[0] - value, acc_v[1] - value))
        if ' + acc' in line:
            value = int(line.split(' + ')[0])
            for acc_v in acc:
                prevs.append((acc_v[0] - value, acc_v[1] - value))
        if 'acc - ' in line:
            value = int(line.split(' - ')[1])
            for acc_v in acc:
                prevs.append((acc_v[0] + value, acc_v[1] + value))
        if ' - acc' in line:
            value = int(line.split(' - ')[0])
            for acc_v in acc:
                prevs.append((value - acc_v[1], value - acc_v[0]))

        final_prev = []
        if cond is None:
            final_prev = prevs
        else:
            if '>' in cond:
                thresh = int(cond.split(' > ')[1])
                for acc_v in acc:
                    if acc_v[1] <= thresh:
                        final_prev.append(acc_v)
                    elif acc_v[0] > thresh:
                        pass
                    else:
                        final_prev.append((acc_v[0], thresh))

                for prev_v in prevs:
                    if prev_v[0] > thresh:
                        final_prev.append(prev_v)
                    elif prev_v[1] <= thresh:
                        pass
                    else:
                        final_prev.append((thresh + 1, prev_v[1]))

            if '<' in cond:
                thresh = int(cond.split(' < ')[1])
                for acc_v in acc:
                    if acc_v[0] >= thresh:
                        final_prev.append(acc_v)
                    elif acc_v[1] < thresh:
                        pass
                    else:
                        final_prev.append((thresh, acc_v[1]))

                for prev_v in prevs:
                    if prev_v[1] < thresh:
                        final_prev.append(prev_v)
                    elif prev_v[0] >= thresh:
                        pass
                    else:
                        final_prev.append((prev_v[0], thresh - 1))

        # print(f'{sorted(final_prev)} will produce {acc} after line {{{line, cond}}}')
        # input()

        acc = eff_merge(final_prev)

    total = 0
    for r in acc:
        total += r[1] - r[0] + 1
    print(total)

