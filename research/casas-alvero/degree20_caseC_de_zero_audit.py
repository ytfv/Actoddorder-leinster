#!/usr/bin/env python3
"""Exact bulk-residue and second-order audit for case C with d=e=0.

Uses GF(19^2)=GF(19)[w]/(w^2+6w+14) to enumerate mu_15. Conditional on
both exceptional shifts being exactly zero and on the displayed P0/P1/G
Taylor reductions in degree20_six_support_checkpoint.md.
"""
from itertools import product
P=19

def add(a,b):return ((a[0]+b[0])%P,(a[1]+b[1])%P)
def neg(a):return ((-a[0])%P,(-a[1])%P)
def sub(a,b):return add(a,neg(b))
def scale(a,k):return ((a[0]*k)%P,(a[1]*k)%P)
def mul(a,b):
    # w^2+6w+14=0.
    return ((a[0]*b[0]-14*a[1]*b[1])%P,
            (a[0]*b[1]+a[1]*b[0]-6*a[1]*b[1])%P)
def power(a,n):
    out=(1,0)
    while n:
        if n&1:out=mul(out,a)
        a=mul(a,a);n//=2
    return out

ZERO=(0,0);ONE=(1,0)
omega=(18,15)
assert power(omega,15)==ONE
assert all(power(omega,k)!=ONE for k in (1,3,5))
mu15=[(a,b) for a in range(19) for b in range(19) if power((a,b),15)==ONE]
assert len(mu15)==15 and omega in mu15

# After scaling the common root of X^15=14 to 1, the bulk residues lie in
# {0} union mu_15 and satisfy 4a-2b-c=0.
options=[ZERO]+mu15
solutions=[]
for a,b,c in product(options,repeat=3):
    if sub(sub(scale(a,4),scale(b,2)),c)==ZERO:
        solutions.append((a,b,c))
expected=[(ZERO,ZERO,ZERO)]
expected += [(z,scale(z,11),z) for z in mu15]
assert set(solutions)==set(expected) and len(solutions)==16
assert all(a==c for a,b,c in solutions)

# P0=5+14X^15 has derivative 210X^14 = X^14 in F_19; all nonzero
# residue roots are simple, so the equal residues a=c lift to the same root.
assert 210%P==1

# Normalize zeta=1. Then (a,b,c)=(1,11,1), B=6a+4b+12c=5.
B=(6+4*11+12)%P
assert B==5
# P1(X)=B+4X-(B+4+14)X^15+14X^16.
def P1(x):return (B+4*x-(B+4+14)*pow(x,15,P)+14*pow(x,16,P))%P
def P0prime(x):return (210*pow(x,14,P))%P
assert P1(1)==0 and P1(11)==9
assert P0prime(1)==1 and P0prime(11)==7
delta1=(-P1(1)*pow(P0prime(1),-1,P))%P
delta11=(-P1(11)*pow(P0prime(11),-1,P))%P
assert (delta1,delta11)==(0,15)

# G quadratic = 2a^2+13ab+7ac+3bc = 14 at (1,11,1).
G2=(2+13*11+7+3*11)%P
assert G2==14
# E=(4,17,18); a and c share delta1, b has delta11.
second_order=(4*delta1+17*delta11+18*delta1+G2)%P
assert second_order==3 and second_order!=0

print("mu_15 residue enumeration: 16 triples (zero plus (zeta,11*zeta,zeta)).")
print("The nonzero branches force a=c and hence the corresponding actual witnesses coincide.")
print("Second-order G residual is 3 mod 19, so the remaining normalized pattern is impossible.")
print("Conditional d=e=0 bulk branch audit passed; exceptional-shift exclusion is separate.")
