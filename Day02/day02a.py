import util

seq = "roygbv"

def main():
    pos = 0
    dist = 0

    with open("Day02/day02.txt") as f:
            program = f.read().strip()
    
    for c in program:
        cseq = seq[pos + 1:] + seq
        dist_needed = cseq.index(c) + 1
        pos = seq.index(c)
        dist += dist_needed

    print(dist)
