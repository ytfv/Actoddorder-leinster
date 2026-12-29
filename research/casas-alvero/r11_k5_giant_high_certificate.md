# Degree20 m6 r11 final giant low field: high-phase certificate

**Status:** exact computational exclusion of the final degree-13809 low field for masks1824 and3680. Whole-mask closure also uses earlier branch certificates; independent end-to-end audit remains appropriate. This is not a proof of the unrestricted Casas–Alvero conjecture.

## Field and factor chain

Use `r11_k5_giant_low_tuple_base19.txt` in this directory. Its entries f,x,y,v,u are ascending base19 coefficient strings. Modulus f is monic degree13809, squarefree, and occurs exactly once in the original degree32842 resultant (verified by fast reversed-series quotient and a second nonzero remainder). Reconstructed y=R1/R0 mod f from the exact derivative-resultant interpolation, with denominator nonzero, F(x,y)=Q(x,y)=0, Delta!=0. B9=N9/Delta, B10=N10/Delta, u=-2 B10. The gcd_v(H(v),B9+11B10 v+55v²) is monic linear; its root v is stored. All five low phases verified distinct nonzero and roots of H, top coefficient nonzero. The GitHub file was fetched back and all five strings matched the live verified tuple byte-for-byte.

The independent sequential DDF remaining checkpoint through degree4896 is byte-identical to f. The additional giant-step DDF from the consistent degree4129 snapshot independently found no factors through5408: precompute h_i=X^(19^i) mod f, block m=256, compute p_new=p_old(h_m) via exact Brent–Kung polynomial composition, then gcd of product (p_new-h_i), i=m-1..0, tests the consecutive degrees. Exact Euclidean resultant res(f,f')=6 mod19, so disc(f)=6 (n=13809≡1 mod4) and 6^9=1. For squarefree f, the Vandermonde changes by sign (-1)^(n-r) under Frobenius (r irreducible factors); its square is in GF19 and is a square iff sign +. Thus r odd. Absence of factors of degree <=floor(13809/3)=4603 implies r<=2, so r=1. This is an exact irreducibility certificate. Independent replay may directly iterate p <- p^19 mod f, starting p=X, and check gcd(f,p-X)=1 for d=1..4603, together with resultant(f,f')=6.

## Normalization and exact homogeneous equations

q is actual nonzero Hasse-6 witness, v19(q)=1/8. Low phases Y=(y6,...,y10)/q=(1,x,y,v,u); t=u,b=y,c=v. Over K=GF(19)[X]/f, set B11=1,
B_i=-sum_{j>i}^{11} binom(20-i,j-i) B_j Y_i^(j-i), i=10,...,6.
A_i=binom(20,i)/19 mod19, A6..11=(7,14,18,5,15,5).
P(z)=sum A_i B_i z^(i-6), H=P-P(1)z^13, H0=zH.
For the stored tuple P(1)!=0, H(0)!=0, gcd(H,H')=1. Zero phase thus means exact root0; witnesses sharing a nonzero phase are same actual root, by simple residual root.

For mask1824, J={11,14,15,16}, free indices6..10,12,13,17,18. From exact integer recurrence b20=1,b19=-1,b_i=-sum binom(20-i,j-i)b_j y_i^(j-i), E=-1+sum A_i b_i, y_i=1 on J and q times other normalized phases, expansion mod19 gives (independently recomputed):
E1=y10+2y13-3y18.
E2=-6y10*y13-3y10*y18+9y10*y9-9y12²-y12*y13-4y13²-4y13*y18-2y17²+4y17*y18-8y18²+5y9².
Names on these right-hand sides denote normalized phases. Let p=y13/q,r=y18/q. E1 gives r=13t+7p mod19. Exact monic gcd(H0(z),H0(13t+7z))=z-t (degree1); hence actual y13=y18=y10. Put X=y12/q,W=y17/q. E2 becomes C-9X²-tX-2W²+4tW, C=-6t²+9tc+5c². Let ell=2t, rr=(C-9X²-tX)/2. W²=ell W+rr. Horner reduce H0(W) in that monic quadratic: start A=B=0, for each descending coefficient h set (A,B)=(B rr+h,A+ell B). Norm N=A²+ell A B-rr B². Exact gcd(H0(X),N(X))=1 (degree0), contradiction.

For mask3680 J={11,12,15,16,17}, free6..10,13,14,18. Independent expansion E1=9y10+3y14+7y18. Thus if p=y14/q,r=y18/q, r=15t+5p. Exact monic gcd(H0(z),H0(15t+5z))=z-t. Actual y14=y18=y10. With X=y13/q, E2=(c-X)(5t+7(c+X)); H0(2t-c)!=0 exactly, hence actual y13=y9. E3=-7t³+2t²c-8tc²-6tb²-7tbc-8c³+2b³-6bc² evaluates nonzero. Contradiction.

## Compact Sage replay for both giant high filters

```python
from sage.all import *
F=GF(19); R=PolynomialRing(F,'X'); X=R.gen()
rows={}
for line in open('r11_k5_giant_low_tuple_base19.txt'):
    if line.startswith('#') or not line.strip(): continue
    k,s=line.split(); rows[k]=[int(a,19) for a in s]
f=R(rows['f'])
assert f.is_monic() and f.degree()==13809
assert gcd(f,f.derivative())==1 and f.resultant(f.derivative())==F(6)
# Optional independent irreducibility replay (expensive):
# p=X
# for d in range(1,4604):
#     p=power_mod(p,19,f)
#     assert gcd(f,p-X)==1
K=GF(19**13809,name='x',modulus=f); x=K.gen()
def rd(k): return K(R(rows[k])(x))
y,v,u=map(rd,['y','v','u']); Y=[K(1),x,y,v,u]
assert all(Y) and len(set(Y))==5
B={11:K(1)}
for i in range(10,5,-1):
    B[i]=-sum(K(binomial(20-i,j-i))*B[j]*Y[i-6]**(j-i) for j in range(i+1,12))
S=PolynomialRing(K,'z'); z=S.gen()
P=sum(K(binomial(20,i)//19)*B[i]*z**(i-6) for i in range(6,12))
H=P-P(1)*z**13; H0=z*H
assert P(1)!=0 and H(0)!=0 and gcd(H,H.derivative())==1
assert all(H(a)==0 for a in Y)
t,b,c=u,y,v
assert gcd(H0,H0(13*t+7*z)).monic()==z-t
C=-6*t*t+9*t*c+5*c*c; ell=2*t; rr=(C-9*z*z-t*z)/2
AA=BB=S(0)
for h in reversed(H0.list()):
    AA,BB=BB*rr+h,AA+ell*BB
N=AA**2+ell*AA*BB-rr*BB**2
assert gcd(H0,N).degree()==0
assert gcd(H0,H0(15*t+5*z)).monic()==z-t
assert H0(2*t-c)!=0
E3=-7*t**3+2*t*t*c-8*t*c*c-6*t*b*b-7*t*b*c-8*c**3+2*b**3-6*b*c*c
assert E3!=0
print('Giant field excluded for masks 1824 and 3680')
```

## Whole-mask basis (prior checkpoints required)

For each mask, all-low-inner and minimum outer low witness index10,9,8,7 were separately excluded. Outer-y6 stratum restricts low phase equality partitions (zero allowed): counts16,65,55,14,1 for one through five distinct nonzero phases. Tiers k<=4 were exhausted, including non-simple/zero phases via divided differences and fractional lifts. k4 low census113 representative field records across14 partitions, all high excluded. Final k5 generic determinant resultant valid earlier low fields d3,112,350,446,692,926,1275 all high excluded; this checkpoint excludes final irreducible d13809. Singular determinant branches separately treated. These together constitute provisional two-mask closure, not unrestricted CA.
