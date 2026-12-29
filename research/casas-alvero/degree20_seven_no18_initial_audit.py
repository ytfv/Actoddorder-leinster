#!/usr/bin/env python3
"""Exact initial-form audit for the first two unresolved no-index-18 supports."""
from math import comb
P=19;DEGREE=1
SUPPORTS={"S1":(3,4,10,12,14,15,19),"S2":(3,5,6,10,13,16,19)}
def add(f,g,mul=1):
 out=dict(f)
 for e,v in g.items():out[e]=out.get(e,0)+mul*v
 return {e:v for e,v in out.items() if v}
def mul(f,g):
 out={}
 for e,v in f.items():
  for q,w in g.items():
   r=tuple(x+y for x,y in zip(e,q))
   if sum(r)<=DEGREE:out[r]=out.get(r,0)+v*w
 return {e:v for e,v in out.items() if v}
def power(f,n,zero):
 out={zero:1}
 for _ in range(n):out=mul(out,f)
 return out
def build(S):
 inds=tuple(m for m in S if m<19);d=len(inds);zero=(0,)*d;coeff={0:{zero:1}}
 for i,m in enumerate(inds):
  w={zero:1};u=tuple(int(j==i) for j in range(d));w[u]=1;cur={}
  for j,cj in coeff.items():cur=add(cur,mul(cj,power(w,m-j,zero)),-comb(m,j))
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
 return inds,A,G
def linear(A,zero):return {e:v%P for e,v in A.items() if sum(e)==1 and v%P}
def initial_form(A,q,dim):
 """Active terms (Z-power, coefficient polynomial) at v(t)=1/16."""
 z=(0,)*dim;candidates=[]
 if q==0:
  for k in range(2,19):
   p=A[k];c=p.get(z,0)%P;lin=linear(p,z)
   if c:h=0;lead={z:c}
   elif lin:h=1;lead=lin
   else:continue
   candidates.append((16+h+k,k,1,lead))
  candidates.extend([(19,19,1,{z:1}),(20,20,1,{z:1})])
 else:
  for k in range(q,19):
   p=A[k];c=p.get(z,0)%P;lin=linear(p,z)
   if c:h=0;lead={z:c}
   elif lin:h=1;lead=lin
   else:continue
   b=comb(k,q)
   if b%P:candidates.append((h+k-q,k-q,b%P,lead))
  for k in (19,20):
   b=comb(k,q);c=(b//P)%P if b%P==0 else b%P
   if c:candidates.append((k-q,k-q,c,{z:1}))
 w=min(x[0] for x in candidates);out=[]
 for weight,j,coef,lead in candidates:
  if weight==w:out.append((j,{e:coef*v%P for e,v in lead.items() if coef*v%P}))
 return out
def main():
 expected={
 "S1":{
  0:{2:{(1,0,0,0,0,0):10,(0,0,1,0,0,0):17,(0,0,0,1,0,0):9,(0,0,0,0,1,0):18},3:{(0,0,0,0,0,0):1},19:{(0,0,0,0,0,0):1}},
  17:{0:{(1,0,0,0,0,0):10},1:{(0,0,0,0,0,0):9}},
  16:{1:{(1,0,0,0,0,0):18},2:{(0,0,0,0,0,0):10}},
  10:{0:{(0,0,1,0,0,0):1},1:{(0,0,0,0,0,0):18}},
  8:{0:{(0,0,0,1,0,0):11},1:{(0,0,0,0,0,0):8}},
  6:{0:{(0,0,0,0,1,0):11},1:{(0,0,0,0,0,0):8}},
  5:{1:{(0,0,0,0,1,0):9},2:{(0,0,0,0,0,0):5}}},
 "S2":{
  0:{2:{(1,0,0,0,0,0):9,(0,1,0,0,0,0):15,(0,0,0,1,0,0):4,(0,0,0,0,1,0):5,(0,0,0,0,0,1):12},3:{(0,0,0,0,0,0):4},19:{(0,0,0,0,0,0):1}},
  17:{0:{(1,0,0,0,0,0):10},1:{(0,0,0,0,0,0):9}},
  15:{0:{(0,1,0,0,0,0):4},1:{(0,0,0,0,0,0):15}},
  14:{1:{(0,1,0,0,0,0):3},2:{(0,0,0,0,0,0):8}},
  10:{0:{(0,0,0,1,0,0):3},1:{(0,0,0,0,0,0):16}},
  7:{0:{(0,0,0,0,1,0):5},1:{(0,0,0,0,0,0):14}},
  4:{0:{(0,0,0,0,0,1):2},1:{(0,0,0,0,0,0):17}}}}
 for name,S in SUPPORTS.items():
  inds,A,G=build(S);zero=(0,)*len(inds)
  assert G.get(zero,0)%P==0 and A[2].get(zero,0)%P==0
  for q,expected_form in expected[name].items():
   got={j:coef for j,coef in initial_form(A,q,len(inds))}
   assert got==expected_form,(name,q,got,expected_form)
  linG=[(next(i+1 for i,x in enumerate(e) if x),v%P) for e,v in G.items() if sum(e)==1 and v%P]
  print(name,"verified; G-linear variable positions:",linG)
 print("S1: L2=17; b(18a+10b)=0; f(9e+5f)=0; G1=14a+12c+12d=0.")
 print("S2: L2=14; c(3b+8c)=0; G1=11a+8b+5d+e+13f=0.")
 print("These are first-order residue systems only; higher-order lifts are not settled here.")
if __name__=="__main__":main()
