#!/usr/bin/env python3
"""Exact factor-field audit of degree-20 case C with e=0,d!=0.

Conditional on the initial-form reduction in degree20_m6_lifting_checkpoint.md.
The field-degree argument handles mixed factor types; each single factor
field is exhaustively checked.
"""
from itertools import product
P=19
FACTORS={
 4:(9,4,6,6,1),
 5:(2,11,18,18,6,1),
 6:(5,2,11,18,16,8,1),
}
LINEAR=(18,1)  # z-1

def ptrim(a):
 while a and a[-1]%P==0:a.pop()
 return [x%P for x in a]
def padd(a,b):
 return ptrim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def psub(a,b):
 return ptrim([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def pmul(a,b):
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return ptrim(c)
def prem(a,b):
 a,b=ptrim(a[:]),ptrim(b[:]);iv=pow(b[-1],P-2,P)
 while len(a)>=len(b):
  sh=len(a)-len(b);t=a[-1]*iv%P
  for j,v in enumerate(b):a[j+sh]=(a[j+sh]-t*v)%P
  a=ptrim(a)
 return a
def pgcd(a,b):
 a,b=ptrim(a),ptrim(b)
 while b:a,b=b,prem(a,b)
 if not a:return []
 iv=pow(a[-1],P-2,P);return [x*iv%P for x in a]
def ppowmod(a,n,m):
 r=[1]
 while n:
  if n&1:r=prem(pmul(r,a),m)
  a=prem(pmul(a,a),m);n>>=1
 return r
def verify_irreducible(f,d):
 x=[0,1]
 assert ppowmod(x,P**d,list(f))==x
 primes=[q for q in range(2,d+1) if d%q==0 and all(q%r for r in range(2,q))]
 for q in primes:
  assert len(pgcd(psub(ppowmod(x,P**(d//q),list(f)),x),list(f)))==1

def field(d,modulus):
 Z=(0,)*d;O=(1,)+(0,)*(d-1)
 def add(a,b):return tuple((x+y)%P for x,y in zip(a,b))
 def neg(a):return tuple((-x)%P for x in a)
 def sub(a,b):return add(a,neg(b))
 def scale(a,k):return tuple(k*x%P for x in a)
 def mul(a,b):
  c=[0]*(2*d-1)
  for i,x in enumerate(a):
   if x:
    for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
  for k in range(2*d-2,d-1,-1):
   q=c[k]
   if q:
    for j in range(d):c[k-d+j]=(c[k-d+j]-q*modulus[j])%P
  return tuple(c[:d])
 def power(a,n):
  r=O
  while n:
   if n&1:r=mul(r,a)
   a=mul(a,a);n>>=1
  return r
 return Z,O,add,neg,sub,scale,mul,power

def verify_factorization():
 prod=[1]
 for f in (LINEAR,FACTORS[4],FACTORS[5],FACTORS[6]):prod=pmul(prod,list(f))
 prod=[15*x%P for x in prod]
 target=[18,5]+[0]*14+[15]  # 15*z^16+5*z-1
 assert ptrim(prod)==ptrim(target)

def enumerate_factor(d,f):
 verify_irreducible(f,d)
 Z,O,add,neg,sub,scale,mul,power=field(d,f)
 alpha=(0,1)+(0,)*(d-2)
 roots=[];x=alpha
 for _ in range(d):
  roots.append(x);x=power(x,P)
 assert len(set(roots))==d
 for z in roots:
  assert sub(add(scale(power(z,16),15),scale(z,5)),O)==Z
 choices=[Z,O]+roots
 solutions=[]
 for a,b,c in product(choices,repeat=3):
  if sub(sub(scale(a,4),scale(b,2)),c)==O:solutions.append((a,b,c))
 assert solutions==[(O,O,O)],(d,len(solutions))
 return len(roots),len(choices)**3,solutions

def main():
 verify_factorization()
 for d,f in FACTORS.items():
  roots,total,solutions=enumerate_factor(d,f)
  print(f"degree-{d}: {roots} roots; {total} assignments; only solution (1,1,1)")
 print("Mixed-degree triples are impossible: for each d in {4,5,6},")
 print("gcd(d,lcm(other two degrees)) is a proper divisor of d.")
 print("Thus globally a=b=c=1. With d=1,e=0, all five deviations lie in")
 print("{0,1}, excluded by size6_two_value.py.")

if __name__=="__main__":main()
