import util

def merge(b1, b2):
    b2 += (len(b1) - len(b2)) * "?"

    output = ""
    for c1, c2 in zip(b1, b2):
        if c1 == '?':
            output += c2
        elif c2 == '?':
            output += c1
        elif c1 == c2:
            output += c1
        else:
            output += '.'
    return output

def decode(barcode: str):
    i = 1
    while True:
        seqs = []
        for start in range(0, len(barcode), i):
            seqs.append(barcode[start:start + i])

        req_seq = "?" * i
        #print(i, seqs)
        for opt_seq in seqs:
            req_seq = merge(req_seq, opt_seq)
        #input(req_seq)

        if '.' not in req_seq:
            print(f"Solved {barcode} in {i}")
            return i
        i += 1


def main():
    with open("Day04/day04.txt") as f:
        lines = [line.strip() for line in f.readlines()]


    answer = 0
    for line in lines:
        answer += decode(line)
    print(answer)
