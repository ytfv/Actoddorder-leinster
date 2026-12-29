#!/usr/bin/env python3
"""p=3 centroid-fibre sieve for the seven p=17 six-root survivors."""
from math import comb
from degree20_six_root_p17_centroid_sieve import EXPECTED_SURVIVORS

P=3
PROFILES=set(EXPECTED_SURVIVORS)
ALLOWED={w for w in range(1,21) if comb(20,w)%P}
EXPECTED={
 (1,1,2,5,5,6):{((2,18),2),((1,9,10),9),((9,11),11)},
 (1,2,2,4,5,6):{((9,11),11)},
 (1,2,2,5,5,5):{((9,11),11)},
 (1,2,3,3,5,6):{((9,11),11)},
 (1,2,3,4,4,6):{((9,11),11)},
 (1,2,3,4,5,5):{((9,11),11)},
 (1,2,4,4,4,5):{((9,11),11)},
}

def set_partitions(n):
    parts=[[]]
    for x in range(n):
        nxt=[]
        for part in parts:
            for j in range(len(part)):
                q=[b[:] for b in part]
                q[j].append(x)
                nxt.append(q)
            nxt.append([b[:] for b in part]+[[x]])
        parts=nxt
    return parts

def centroid_linear_feasible(block_weights,centroid_block):
    """Feasibility of sum_{j != c} w_j alpha_j=0 with distinct roots."""
    coeffs=[w%P for j,w in enumerate(block_weights) if j!=centroid_block]
    nonzero=[c for c in coeffs if c]
    if len(nonzero)==0:return True
    if len(nonzero)==1:return False
    if len(nonzero)==2:return nonzero[0]==nonzero[1]
    # With at least three nonzero coefficients, the hyperplane is not
    # contained in any diagonal; the algebraic closure is infinite.
    return True

def compatible_centroid_patterns(profile):
    patterns=set()
    for part in set_partitions(len(profile)):
        weights=[sum(profile[i] for i in block) for block in part]
        if len(weights)<2 or any(w not in ALLOWED for w in weights):continue
        centroid_block=next(j for j,b in enumerate(part) if 0 in b)
        if centroid_linear_feasible(weights,centroid_block):
            patterns.add((tuple(sorted(weights)),weights[centroid_block]))
    return patterns

def two_block_is_CA(a,b):
    """Exact two-block Hasse-CA criterion from modular_root_profile_sieve.md."""
    return all(not (comb(a,k)%P and comb(b,k)%P) for k in range(1,a+b))

def poly_mul_mod(a,b,mod):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]=(out[i+j]+x*y)%mod
    return out

def power_linear_factor(root,multiplicity,mod):
    return [comb(multiplicity,j)*pow(-root,multiplicity-j,mod)%mod
            for j in range(multiplicity+1)]

def hasse_value(poly,order,root,mod):
    return sum(comb(j,order)*poly[j]*pow(root,j-order,mod)
               for j in range(order,len(poly)))%mod

def three_block_is_CA():
    """Check X^9 (X-1) (X+1)^10 at every proper Hasse order over F_3."""
    poly=[1]
    for root,multiplicity in ((0,9),(1,1),(2,10)):
        poly=poly_mul_mod(poly,power_linear_factor(root,multiplicity,P),P)
    return all(
        any(hasse_value(poly,k,root,P)==0 for root in (0,1,2))
        for k in range(1,20)
    )

def main():
    assert ALLOWED=={1,2,9,10,11,18,19,20}
    assert len(PROFILES)==7
    patterns={p:compatible_centroid_patterns(p) for p in PROFILES}
    assert patterns==EXPECTED,(patterns,EXPECTED)
    excluded={p for p,pat in patterns.items() if p!=(1,1,2,5,5,6)}
    assert len(excluded)==6
    for p in excluded:
        assert patterns[p]=={((9,11),11)}
    # For F=X^11(X-1)^9, k=9 gives H_11 values 2 and 1 at its two roots.
    assert comb(9,9)%P==1 and comb(11,9)%P==1
    assert not two_block_is_CA(11,9)
    # The remaining profile can realize a centroid block of weight 2 and
    # another block of weight 18; the two-block reduction is Hasse-CA.
    assert two_block_is_CA(2,18)
    # The second surviving configuration has block weights (9,1,10)
    # at roots (0,1,-1), giving X^9(X-1)(X+1)^10.
    assert three_block_is_CA()
    print("p=3 Lucas-allowed block weights:",sorted(ALLOWED))
    print("Centroid-compatible block patterns:")
    for p in sorted(PROFILES):
        print(" ",p,"->",sorted(patterns[p]))
    print("Six profiles force X^11(X-1)^9, which fails Hasse-CA at order 11:")
    print("  H_11(0)=(-1)^9=2 mod 3; H_11(1)=binom(11,2)=1 mod 3.")
    print("The remaining profile (1,1,2,5,5,6) has two surviving p=3 patterns:")
    print("  (2,18): X^2(X-1)^18 is Hasse-CA by the disjoint base-3 digit criterion.")
    print("  (9,1,10): X^9(X-1)(X+1)^10 passes all 19 Hasse-order checks.")
    print("The p=3 sieve reduces the seven p=17 survivors to one necessary profile.")

if __name__=="__main__":main()
