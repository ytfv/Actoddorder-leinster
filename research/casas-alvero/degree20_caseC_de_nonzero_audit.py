#!/usr/bin/env python3
"""Exact GF(19^17) audit of case C with d,e both nonzero and d/e of degree 17.

This verifies the finite-field factorization, four K-roots, degree-13
irreducible residual factor, and K-root tuple enumeration. The sparse
Frobenius argument excluding degree-13 roots is documented in the checkpoint;
this script verifies its hypotheses. Conditional on the p-adic initial-form
reduction to Pnorm and the displayed centroid equation.
"""
from itertools import product
P=19
N=17
# Monic normalization of the degree-17 factor h; the checkpoint's h is 17*h.
H=(4,15)+(17,)*15+(1,)
ZERO=(0,)*N
ONE=(1,)+(0,)*(N-1)

def add(a,b):return tuple((x+y)%P for x,y in zip(a,b))
def neg(a):return tuple((-x)%P for x in a)
def sub(a,b):return add(a,neg(b))
def scale(a,c):return tuple((x*c)%P for x in a)
def mul(a,b):
    c=[0]*(2*N-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
    for k in range(2*N-2,N-1,-1):
        t=c[k]
        if t:
            for j in range(N):c[k-N+j]=(c[k-N+j]-t*H[j])%P
    return tuple(c[:N])
def power(a,n):
    out=ONE
    while n:
        if n&1:out=mul(out,a)
        a=mul(a,a);n//=2
    return out
def inverse(a):
    assert a!=ZERO
    return power(a,19**17-2)

def trim(f):
    while f and f[-1]==ZERO:f.pop()
    return f
def padd(a,b):return trim([add(a[i] if i<len(a) else ZERO,b[i] if i<len(b) else ZERO) for i in range(max(len(a),len(b)))])
def pneg(a):return trim([neg(x) for x in a])
def psub(a,b):return padd(a,pneg(b))
def pmul(a,b):
    if not a or not b:return []
    out=[ZERO]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]=add(out[i+j],mul(x,y))
    return trim(out)
def pdivrem(a,b):
    a,b=trim(a[:]),trim(b[:])
    assert b
    q=[ZERO]*max(0,len(a)-len(b)+1); inv=inverse(b[-1])
    while len(a)>=len(b):
        k=len(a)-len(b);t=mul(a[-1],inv);q[k]=t
        for j,v in enumerate(b):a[k+j]=sub(a[k+j],mul(t,v))
        a=trim(a)
    return trim(q),a
def pgcd(a,b):
    a,b=trim(a[:]),trim(b[:])
    while b:a,b=b,pdivrem(a,b)[1]
    if not a:return []
    inv=inverse(a[-1]);return trim([mul(x,inv) for x in a])
def ppowmod(a,n,m):
    out=[ONE]
    while n:
        if n&1:out=pdivrem(pmul(out,a),m)[1]
        a=pdivrem(pmul(a,a),m)[1];n//=2
    return trim(out)
def evaluate(f,z):
    out=ZERO
    for c in reversed(f):out=add(mul(out,z),c)
    return out

def ftrim(a):
    while a and a[-1]%P==0:a.pop()
    return [x%P for x in a]
def fmul(a,b):
    if not a or not b:return []
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]=(z[i+j]+x*y)%P
    return ftrim(z)
def fprem(a,b):
    a,b=ftrim(a[:]),ftrim(b[:]);iv=pow(b[-1],-1,P)
    while len(a)>=len(b):
        k=len(a)-len(b);t=a[-1]*iv%P
        for j,c0 in enumerate(b):a[j+k]=(a[j+k]-t*c0)%P
        a=ftrim(a)
    return a
def fgcd(a,b):
    a,b=ftrim(a),ftrim(b)
    while b:a,b=b,fprem(a,b)
    return [x*pow(a[-1],-1,P)%P for x in a] if a else []

def main():
    r=(0,1)+(0,)*(N-2)
    # Rabin irreducibility check for H.
    X=[ZERO,ONE]
    Hpoly=[tuple([c]+[0]*(N-1)) for c in H]
    X19=ppowmod(X,19,Hpoly)
    assert len(pgcd(Hpoly,psub(X19,X)))==1
    assert ppowmod(X,19**17,Hpoly)==X

    # R(d)=(6-2d)d^17+4d^2+3d+8 = -2(d-1)h(d).
    hF=[4,15]+[17]*15+[1]
    factor=[0]
    for i,ci in enumerate([P-1,1]):
        for j,hj in enumerate(hF):
            if len(factor)<=i+j:factor.extend([0]*(i+j+1-len(factor)))
            factor[i+j]=(factor[i+j]+ci*hj)%P
    factor=[(-2*x)%P for x in factor]
    expected=[8,3,4]+[0]*14+[6,P-2]
    assert ftrim(factor)==ftrim(expected)

    lam=sub((6,)+(0,)*(N-1),scale(r,2))
    Pnorm=[add((8,)+(0,)*(N-1),scale(r,3)),neg(r),(5,)+(0,)*(N-1)] + [ZERO]*14 + [lam]
    assert len(Pnorm)==18 and lam!=ZERO
    u=(10,10,13,18,12,14,3,17,7,11,5,1,8,2,9,14,4)
    v=(7,13,13,0,12,5,5,0,4,14,5,13,13,9,10,7,16)
    assert all(evaluate(Pnorm,z)==ZERO for z in (ONE,r,u,v))
    derivative=trim([scale(Pnorm[i],i) for i in range(1,len(Pnorm))])
    assert len(pgcd(Pnorm,derivative))==1

    # Divide monic Pnorm by its four displayed K-linear roots.
    Pmon=[mul(c,inverse(lam)) for c in Pnorm]
    f4=[ONE]
    for root in (ONE,r,u,v):f4=pmul(f4,[neg(root),ONE])
    Q,rem=pdivrem(Pmon,f4)
    assert rem==[] and len(Q)==14  # degree 13

    # Rabin criterion for the degree-13 factor over K=GF(19^17).
    q=19**17
    Xq=ppowmod(X,q,Q)
    assert len(pgcd(Q,psub(Xq,X)))==1
    assert ppowmod(X,q**13,Q)==X

    # Every assignment using only the four K-roots (or zero).
    options=(ZERO,ONE,r,u,v)
    tuples=[]
    for a,b,c in product(options,repeat=3):
        if sub(sub(scale(a,4),scale(b,2)),c)==r:
            tuples.append((a,b,c))
    assert tuples==[(r,r,r)]

    # Sparse Frobenius obstruction: ord_13(19^17)=12, so Phi_13 is
    # irreducible over K. No nonempty subset of weights 4,-2,-1 sums to 0.
    qmod=pow(19,17,13)
    x=1;order=None
    for n in range(1,13):
        x=x*qmod%13
        if x==1:order=n;break
    assert order==12
    weights=(4,-2,-1)
    assert all(sum(weights[i] for i in range(3) if mask>>i&1)%19
               for mask in range(1,8))

    # The remaining quadratic G obstruction cannot vanish at r of degree 17.
    assert len(fgcd(hF,[11,16,11]))==1

    print("R(d) factorization and degree-17 field irreducibility: PASS")
    print("Pnorm squarefree; four K-roots 1,r,u,v verified; residual factor degree 13 irreducible.")
    print("K-root centroid enumeration: only (a,b,c)=(r,r,r).")
    print("Sparse Frobenius obstruction hypotheses and final quadratic gcd: PASS")
    print("Degree-17 ratio branch excluded conditionally on the initial-form reduction.")

if __name__=="__main__":main()
