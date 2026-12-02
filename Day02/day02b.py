import util

seq = "roygbv"

def main():
    pos = 0
    dist = 0

    with open("Day02/day02.txt") as f:
            program = list(f.read().strip())
    
    while program:
        max_dist_needed = 0
        best_c = ''

        for c in program:
            cseq = seq[pos+1:] + seq
            dist_needed = cseq.index(c) + 1
            
            if dist_needed >= max_dist_needed:
                best_c = c
                max_dist_needed = dist_needed
        

        pos = seq.index(best_c)
        program.remove(best_c)
        dist += max_dist_needed

    print(dist)
