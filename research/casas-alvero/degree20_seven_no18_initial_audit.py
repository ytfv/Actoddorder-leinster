#!/usr/bin/env python3
"""Exact Taylor-data audit for two unresolved degree-20 seven-support masks."""
from math import comb
P=19;DEGREE=3
SUPPORTS={
 "S1":(3,4,10,12,14,15,19),
 "S2":(3,5,6,10,13,16,19),
}
def add(f,g,mul=1):
 out=dict(f)
 for e,v in g.items():out[e]=out.get(e,0)+mul*v
 return {e:v for e,v in out.items() if v}
def product(f,g):
 out={}
 for e,v in f.items():
  for q,w in g.items():
   r=tuple(x+y for x,y in zip(e,q))
   if sum(r)<=DEGREE:out[r]=out.get(r,0)+v*w
 return {e:v for e,v in out.items() if v}
def power(f,n,zero):
 out={zero:1}
 for _ in range(n):out=product(out,f)
 return out
def build(S):
 inds=tuple(m for m in S if m<19);d=len(inds);zero=(0,)*d
 coeff={0:{zero:1}}
 for i,m in enumerate(inds):
  w={zero:1};unit=tuple(int(j==i) for j in range(d));w[unit]=1;cur={}
  for j,cj in coeff.items():cur=add(cur,product(cj,power(w,m-j,zero)),-comb(m,j))
  coeff[m]=cur
 A={}
 for k in range(2,19):
  out={};factor=comb(20,k)//19
  for m,cm in coeff.items():
   if m<=20-k:out=add(out,cm,factor*comb(20-k,m))
  A[k]=out
 G={zero:-1}
 for m,cm in coeff.items():
  if m:G=add(G,cm,(comb(20,m)-20*comb(19,m))//19)
 return inds,G,A
def homogeneous(poly,degree):
 return {e:v%P for e,v in poly.items() if sum(e)==degree and v%P}
def const(poly,zero):return poly.get(zero,0)%P
def main():
 expected={
  "S1":{"G1":(14,0,12,12,0,0),"A2":(10,0,17,9,18,0),"A3":1,"A4":11},
  "S2":{"G1":(11,8,0,5,1,13),"A2":(9,15,0,4,5,12),"A3":4,"A4":0},
 }
 for name,S in SUPPORTS.items():
  inds,G,A=build(S);zero=(0,)*len(inds)
  assert const(G,zero)==0 and const(A[2],zero)==0
  g1=tuple(homogeneous(G,1).get(tuple(int(i==j) for i in range(6)),0)%P for j in range(6))
  a2=tuple(homogeneous(A[2],1).get(tuple(int(i==j) for i in range(6)),0)%P for j in range(6))
  assert g1==expected[name]["G1"],(name,g1)
  assert a2==expected[name]["A2"],(name,a2)
  assert const(A[3],zero)==expected[name]["A3"]
  assert const(A[4],zero)==expected[name]["A4"]
  print(name,"support order",inds)
  print("  G=f(1)/19: constant",const(G,zero),"linear",g1)
  print("  H_2(1)/19: constant",const(A[2],zero),"linear",a2)
  print("  H_3(1)/19 constant",const(A[3],zero),"H_4(1)/19 constant",const(A[4],zero))
  print("  G quadratic:",homogeneous(G,2))
  print("  H_2 quadratic:",homogeneous(A[2],2))
  print("  H_3 linear:",homogeneous(A[3],1))
 print("Exact recurrence data verified; this is not a higher-order exclusion.")
if __name__=="__main__":main()
