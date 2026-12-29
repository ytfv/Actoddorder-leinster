#!/usr/bin/env python3
"""Cross-prime witness-label sieve for the last degree-20 six-root profile."""
from math import comb

MULT={"C":1,"A":1,"B":2,"D":5,"E":5,"F":6}

def pmul(a,b,p):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=(out[i+j]+x*y)%p
    return out

def factor(root,weight,p):
    return [comb(weight,j)*pow(-root,weight-j,p)%p for j in range(weight+1)]

def reduced_polynomial(blocks,p):
    out=[1]
    for root,labels in blocks:
        weight=sum(MULT[x] for x in labels)
        out=pmul(out,factor(root,weight,p),p)
    return out

def hasse_value(poly,k,root,p):
    return sum(comb(j,k)*poly[j]*pow(root,j-k,p)
               for j in range(k,len(poly)))%p

def witness_labels(p,blocks):
    poly=reduced_polynomial(blocks,p)
    out={}
    for k in range(1,20):
        labels=set()
        for root,block in blocks:
            if hasse_value(poly,k,root,p)==0:labels.update(block)
        out[k]=labels
    return out

# p=2,5,19 block partitions are fixed by the existing three-prime census
# and the unique grouping of (1,1,2,5,5,6).
P2=[(0,["D","E","F"]),(1,["C","A","B"])]
P5=[(0,["C","A","B","F"]),(1,["D"]),(4,["E"])]
P19=[(0,["A","B","D","E","F"]),(1,["C"])]
# The raw centroid-linear partition census also has the two-block (11,9)
# pattern below; it is excluded because H^[11] is nonzero at both roots.
P3_REJECTED=[(0,["C","D","E"]),(1,["A","B","F"])]              # weights 11,9
# The two centroid-compatible p=3 patterns left by the p=3 block sieve.
P3_A=[(0,["C","A"]),(1,["B","D","E","F"])]                 # weights 2,18
P3_B=[(0,["C","B","F"]),(1,["A"]),(2,["D","E"])]          # weights 9,1,10
# A formal possibility with large block 18 is ruled out by the p=17
# large-block lemma (and directly fails H^[18] at all three roots).
P17_REJECTED=[(0,["C"]),(1,["A"]),(16,["B","D","E","F"])]   # weights 1,1,18; centroid at C
# The two p=17 patterns possible for this profile.
P17_A=[(0,["C","B"]),(1,["A","D","E","F"])]                # weights 3,17
P17_B=[(0,["C","D","E","F"]),(1,["B"]),(15,["A"])]        # weights 17,2,1

def missing_orders(p,blocks):
    labels=witness_labels(p,blocks)
    return [k for k,roots in labels.items() if not roots]

def intersections(p3,p17,p5=P5):
    data=[witness_labels(p,blocks) for p,blocks in
          ((2,P2),(5,p5),(19,P19),(3,p3),(17,p17))]
    return {k:set.intersection(*(d[k] for d in data)) for k in range(1,20)}

def main():
    # The two centroid-linear p=3/p=17 configurations not carried into
    # the cross-prime combinations are excluded explicitly, not silently.
    assert missing_orders(3,P3_REJECTED)==[11]
    assert witness_labels(17,P17_REJECTED)[19] == {"C"}
    assert missing_orders(17,P17_REJECTED)==[18]

    # Sanity check: each individual reduction is Hasse-CA.
    for p,blocks in ((2,P2),(5,P5),(19,P19),(3,P3_A),(3,P3_B),
                     (17,P17_A),(17,P17_B)):
        assert all(witness_labels(p,blocks)[k] for k in range(1,20))
    configs={}
    for n3,p3 in (("(2,18)",P3_A),("(9,1,10)",P3_B)):
        for n17,p17 in (("(3,17)",P17_A),("(17,2,1)",P17_B)):
            inter=intersections(p3,p17)
            empty=[k for k,v in inter.items() if not v]
            configs[(n3,n17)]=(inter,empty)
    assert configs[("(2,18)","(3,17)")][1]==[]
    assert configs[("(2,18)","(17,2,1)")][1]==[18]
    assert configs[("(9,1,10)","(3,17)")][1]==[10,18]
    assert configs[("(9,1,10)","(17,2,1)")][1]==[10,18]
    # Swapping the two p=5 quintuple roots changes labels D/E only.
    p5swap=[(0,["C","A","B","F"]),(1,["E"]),(4,["D"])]
    for p3 in (P3_A,P3_B):
        for p17 in (P17_A,P17_B):
            a=intersections(p3,p17,P5);b=intersections(p3,p17,p5swap)
            assert [k for k,v in a.items() if not v]==[k for k,v in b.items() if not v]
    inter=configs[("(2,18)","(3,17)")][0]
    assert inter[18]=={"C"} and inter[19]=={"C"}
    assert inter[10]=={"D","E"} and inter[11]=={"B","D","E","F"}
    print("Only compatible residue-partition pair:")
    print("  p=3: centroid block {C,A}, weight 2; other block {B,D,E,F}, weight 18.")
    print("  p=17: centroid block {C,B}, weight 3; other block {A,D,E,F}, weight 17.")
    print("Incompatible alternatives:")
    for key,(_,empty) in configs.items():
        if empty:print(" ",key,"has empty witness-label intersection at derivative orders",empty)
    print("Witness-label intersections in the surviving combination:")
    for k in range(1,20):
        print(f"  k={k:2d}: {''.join(sorted(inter[k]))}")
    print("Therefore the p=19 centroid-witness set J contains 18 and excludes 10,11.")

if __name__=="__main__":main()
