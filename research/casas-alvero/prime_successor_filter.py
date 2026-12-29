"""Exact first-order necessary filter, not a CA proof.
Survivors for p=3,5,7,11,13,17,19: 0,0,2,48,154,1852,6680.
The earlier note's modular example arithmetic is incorrect: use exact
binomial division below. The general divided equations remain valid.
"""
from math import comb

def survivors(p):
    for mask in range(1 << (p-2)):
        d = [0]*p
        for i in range(p-1,1,-1):
            if mask >> (i-2) & 1:
                d[i] = (-(comb(p+1,i)//p) -
                        sum(comb(j,i)*d[j] for j in range(i+1,p))) % p
        if (1+sum((i-1)*d[i] for i in range(2,p))) % p == 0:
            yield [i for i in range(2,p) if mask >> (i-2) & 1], d

if __name__ == "__main__":
    for p in (3,5,7,11,13,17,19):
        s=list(survivors(p))
        print(p,len(s),s[0][0] if s else None)
