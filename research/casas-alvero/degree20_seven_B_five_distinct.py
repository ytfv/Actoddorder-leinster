#!/usr/bin/env python3
"""Exact GF(19) check for the five distinct nonzero active residues in mask B.
This only checks the final branch of [3,5,6,10,13,16,19].
The normalized residue polynomial and preceding case reductions are separate.
"""
import sympy as s

z,w,v=s.symbols('z w v')
V=(z,w,v)
E=[11,8,5,1,13]
F=[9,15,4,5,12]
pm=lambda x:s.Poly(x,*V,modulus=19).as_expr()
r=[1,z,w,v,pm(-(11+8*z+5*w+v)*pow(13,-1,19))]
q=pm(sum(x*y for x,y in zip(r,F)))
L=pm(-4-q)
def step(r,q):
    return [pm(-(4*x**3+q*x*x)) for x in r]
T=step(r,q)
TT=step(T,pm(sum(x*y for x,y in zip(T,F))))
cub=pm(sum(x*y for x,y in zip(E,T)))
non=pm(sum(x*y for x,y in zip(E,TT)))
polys=[cub,non]+[pm(L*x**17+4*x+q) for x in r[1:]]
g=s.groebner(polys,*V,modulus=19,order='grevlex')
assert [x.total_degree() for x in g.polys]==[18,1,1]
bad=q*L
for i in range(1,5):
    bad*=r[i]
    for j in range(i):
        bad*=r[i]-r[j]
assert g.reduce(pm(bad))[1]==0
print("B five-distinct branch: saturation factor belongs to ideal")
