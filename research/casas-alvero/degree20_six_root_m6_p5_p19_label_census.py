#!/usr/bin/env python3
"""m=6 p=5/p=19 witness-label census with cross-prime forced positions."""
from itertools import product
from math import comb

M=6
K=tuple(range(M,19))
P5=5
P19=19
FREE_P5=(6,7,8,9,11,12,13,14)

# Cross-prime witness sieve forces the centroid to witness order 18 and
# excludes it as witness at orders 10 and 11. Its p=5 residues also force
# s_16=s_17=s_18=0. The m<10 p=5 analysis gives s_15=0 and s_10!=0.
FORCED_IN={18}
FORCED_OUT={10,11}

def p5_label_valid(s):
    b=[0]*21
    b[20]=1
    b[19]=0                 # c_0=0: centroid lies in the weight-10 block
    for k in range(18,M-1,-1):
        acc=sum(comb(20-k,i-k)*b[i]*pow(s[k],i-k,P5)
                for i in range(k+1,21))
        b[k]=(-acc)%P5
    lhs=(1+3*b[16]+b[17]+b[18])%P5
    for i in range(M,10):
        lhs-=(comb(20,i)//P5)*b[i]*pow(s[10],10-i,P5)
    return lhs%P5==0

def p19_E0(J):
    b=[0]*21
    b[20]=1
    b[19]=(-1)%P19
    for k in range(18,M-1,-1):
        y=1 if k in J else 0
        acc=sum(comb(20-k,i-k)*b[i]*pow(y,i-k,P19)
                for i in range(k+1,21))
        b[k]=(-acc)%P19
    return (-1+sum((comb(20,i)//P19)*b[i] for i in range(M,19)))%P19

def main():
    valid_labels=0
    zero_masks=set()
    for vals in product((0,1,4),repeat=len(FREE_P5)):
        s={k:0 for k in K}
        for k,v in zip(FREE_P5,vals):s[k]=v
        s[15]=s[16]=s[17]=s[18]=0
        for s10 in (1,4):
            s[10]=s10
            if p5_label_valid(s):
                valid_labels+=1
                mask=sum(1<<(k-M) for k in K if s[k]==0)
                zero_masks.add(mask)
    e0_masks=[]
    for mask in range(1<<len(K)):
        J={k for k in K if mask>>(k-M)&1}
        if not FORCED_IN.issubset(J) or FORCED_OUT.intersection(J):
            continue
        if p19_E0(J)==0:e0_masks.append(mask)
    compatible=set()
    for zmask in zero_masks:
        sub=zmask
        while True:
            compatible.add(sub)
            if sub==0:break
            sub=(sub-1)&zmask
    survivors=[m for m in e0_masks if m in compatible]
    with17=[m for m in survivors if m&(1<<(17-M))]
    assert valid_labels==2368
    assert len(zero_masks)==144
    assert len(e0_masks)==53
    assert len(survivors)==40
    assert len(with17)==22
    print("valid p=5 labels:",valid_labels)
    print("distinct p=5 zero masks:",len(zero_masks))
    print("p=19 E0=0 masks after 18 in, 10/11 out:",len(e0_masks))
    print("compatible J sets:",len(survivors))
    print("compatible J sets with 17 in J:",len(with17))
    print("surviving J sets:")
    for mask in survivors:
        print(" ",tuple(k for k in K if mask>>(k-M)&1))

if __name__=="__main__":main()
