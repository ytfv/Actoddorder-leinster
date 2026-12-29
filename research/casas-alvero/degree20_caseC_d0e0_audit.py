#!/usr/bin/env python3
"""Exact F_19^2 audit of case C with d=e=0, conditional on its Hensel expansion."""
from itertools import product
P=19
Z=(0,0); O=(1,0)
def add(a,b): return ((a[0]+b[0])%P,(a[1]+b[1])%P)
def neg(a): return ((-a[0])%P,(-a[1])%P)
def sub(a,b): return add(a,neg(b))
def scale(c,a): return (c*a[0]%P,c*a[1]%P)
def mul(a,b):
 A,B=a;C,D=b
 return ((A*C-14*B*D)%P,(A*D+B*C-6*B*D)%P)
def power(a,n):
 r=O
 while n:
  if n&1:r=mul(r,a)
  a=mul(a,a);n>>=1
 return r

def main():
 # v^2+6v+14 is irreducible over F_19: its discriminant is -1,
 # a nonsquare because 19 == 3 (mod 4).
 zeta=(18,15)
 assert power(zeta,15)==O
 for q in (1,3,5): assert power(zeta,q)!=O
 mu=[];x=O
 for _ in range(15):mu.append(x);x=mul(x,zeta)
 assert len(set(mu))==15 and x==O
 choices=[Z]+mu
 solutions=[]
 for a,b,c in product(choices,repeat=3):
  if add(add(scale(4,a),scale(17,b)),scale(18,c))==Z:
   solutions.append((a,b,c))
 assert len(solutions)==16 and (Z,Z,Z) in solutions
 nontrivial=[t for t in solutions if len({v for v in t if v!=Z})>=2]
 assert len(nontrivial)==15
 expected={(x,scale(11,x),x) for x in mu}
 assert set(nontrivial)==expected
 # For r in mu_15, P0=5+14r^15=0, P0'=210r^14=r^-1.
 # P1(r)=B+4r-(B+18)r^15+14r^16=1-r, so delta=r(r-1).
 # The second-order G obstruction is 4 delta_a+17 delta_b+18 delta_c+G_2.
 # Substituting (x,11x,x) gives 3*x^2, nonzero for every x.
 for x in mu:
  a=x;b=scale(11,x);c=x
  da=mul(a,sub(a,O));db=mul(b,sub(b,O));dc=mul(c,sub(c,O))
  G2=add(add(scale(2,mul(a,a)),scale(13,mul(a,b))),
         add(scale(7,mul(a,c)),scale(3,mul(b,c))))
  residual=add(add(scale(4,da),scale(17,db)),add(scale(18,dc),G2))
  assert residual==scale(3,mul(x,x)) and residual!=Z
 print("F_19^2 contains all 15 roots of P0=5+14X^15; all are simple.")
 print("First-order centroid equation has 16 assignments: (0,0,0) and (x,11x,x), x in mu_15.")
 print("For every nontrivial assignment the second-order residual is 3*x^2 != 0.")
 print("Case C d=e=0 residue/Hensel branch excluded, conditional on the stated expansion.")

if __name__=="__main__":main()
