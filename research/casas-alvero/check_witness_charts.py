"""Exact rational Groebner test for unrestricted CA witness charts.
Tested degrees 2 through 5. These degrees are already known.
Higher degrees may be computationally prohibitive.
"""
import argparse
from math import comb
import sympy as s

def check(n):
    w = s.symbols('w:'+str(n-1)) + (0,)
    a = [0]*n + [1]
    for k in reversed(range(n)):
        a[k] = s.expand(-sum(comb(j,k)*a[j]*w[k]**(j-k)
                             for j in range(k+1,n+1)))
    eq = [s.expand(sum(a[j]*t**j for j in range(n+1))) for t in w]
    for t in w[:-1]:
        v = [u for u in w[:-1] if u != t]
        e = [p.subs(t,1) for p in eq]
        excluded = list(s.groebner(e,*v,domain=s.QQ)) == [1] if v else any(p != 0 for p in e)
        if not excluded:
            print(n,t,'unresolved',flush=True)
            return False
    print(n,'all charts excluded',flush=True)
    return True

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-degree',type=int,default=5)
    args = parser.parse_args()
    for n in range(2,args.max_degree+1):
        check(n)
