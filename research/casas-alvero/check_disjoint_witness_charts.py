"""Disjoint normalized witness charts. Tested locally: all charts n=2..5
excluded over QQ; degree 6 did not finish within the 15-second total budget.
No new degree exclusion claimed.
"""
from math import comb
import sympy as s
import argparse

def check(n):
    w=s.symbols('w:'+str(n-1))+(0,)
    a=[0]*n+[1]
    for k in reversed(range(n)):
        a[k]=s.expand(-sum(comb(j,k)*a[j]*w[k]**(j-k)
                           for j in range(k+1,n+1)))
    eq=[s.expand(sum(a[j]*t**j for j in range(n+1))) for t in w]
    # First nonzero witness can always be scaled to one.
    for i,t in enumerate(w[:-1]):
        sub={u:0 for u in w[:i]}
        sub[t]=1
        v=w[i+1:-1]
        e=[p.subs(sub) for p in eq]
        ok=list(s.groebner(e,*v,domain=s.QQ))==[1] if v else any(p!=0 for p in e)
        print(n,i,ok,flush=True)
        if not ok:
            return False
    return True

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--max-degree',type=int,default=5)
    for n in range(2,p.parse_args().max_degree+1):
        check(n)
