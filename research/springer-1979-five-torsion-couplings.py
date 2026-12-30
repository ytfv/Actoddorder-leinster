"""Exact arithmetic for five short quadratic torsion constraints on four generators.
The four odd-star elimination cases are rational-root checks, not numerical tests.
"""
import itertools,runpy
from pathlib import Path
import sympy as s
ns=runpy.run_path(str(Path(__file__).with_name("springer-1979-singular-torsion.py")))
roots=ns["rational_roots_elementary"]
def rank3(rows):
    M=[list(r) for r in rows]; k=0
    for j in range(4):
        i=next((i for i in range(k,len(M)) if M[i][j]%3),None)
        if i is None:continue
        M[k],M[i]=M[i],M[k]
        if M[k][j]%3==2:M[k]=[(x*2)%3 for x in M[k]]
        for i in range(k+1,len(M)):
            a=M[i][j]
            M[i]=[(u-a*v)%3 for u,v in zip(M[i],M[k])]
        k+=1
    return k
def codes():
    counts={}
    for C in itertools.combinations(range(16),5):
        if any((x^y).bit_count()<2 for x,y in itertools.combinations(C,2)):continue
        had=any(all(v.bit_count()==2 for v in d) and
                (d[0]|d[1]|d[2]).bit_count()==3
                for Q in itertools.combinations(C,4) for a in Q
                for d in [[a^b for b in Q if a!=b]])
        odd=any(all(a==b or (a^b).bit_count()==3 for b in C) for a in C)
        typ="hadamard-triangle" if had else "odd-star-five" if odd else "other"
        rk=rank3([[(-1 if a>>i&1 else 1) for i in range(4)] for a in C])
        counts[typ,rk]=counts.get((typ,rk),0)+1
    assert counts=={("hadamard-triangle",4):64,("odd-star-five",4):16,("other",3):48}
    print("CODES",counts)
def odd_elimination():
    x,z,y,w,t=s.symbols("x z y w t")
    R=lambda q:(q+1)*t*t-q*(q+1)*t+2*q*q-q-2
    F=lambda k:t*t-(x+z+k-1)*t+x*x+z*z+k*k+x*z*k-x-z-k-1
    q=s.expand(4*F(y).subs({z:x,y:(3*t+2-4*x)/2}))
    L=s.factor((x+1)*q-7*R(x))
    assert s.degree(L,t)==1
    assert s.expand(s.diff(L,t)-(x+1)*(6*x*x-17*x+6))==0
    pt=s.factor(s.resultant(R(x),q,t))
    assert set(roots(pt,x))=={-1}
    print("CASE I",pt,"rational roots",roots(pt,x))
    p=s.factor(4*R(x).subs(t,(4*x-x*x-1)/2))
    assert not roots(p,x)
    print("CASE II",p,"rational roots",roots(p,x))
    S=(t*t-t-1)/(t-2)
    P=(t*t-2)/(2-t)
    Y=(3*t+2-2*S)/2
    f=s.factor(4*(t-2)**2*(t*t-(S+Y-1)*t+S*S-2*P+Y*Y+P*Y-S-Y-1))
    assert s.expand(f-t*t*(t*t+2*t-4))==0
    assert set(roots(f,t))=={0}
    assert s.simplify((S*S-4*P).subs(t,0))==s.Rational(17,4)
    print("CASE III",f,"at t=0 discr",s.Rational(17,4))
    f=s.factor((t-2)*(2*S+t+1-P-3*t-2))
    assert set(roots(s.cancel(f).as_numer_denom()[0],t))=={-2,1}
    print("CASE IV",f,"discriminants",[s.simplify((S*S-4*P).subs(t,q)) for q in (-2,1)])
if __name__=="__main__":
    codes()
    odd_elimination()
