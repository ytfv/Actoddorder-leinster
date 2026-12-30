"""Finite exact test of a perfect three-generator torsion presentation skeleton.

Projective generators all have order three. Require ABC and two cyclically
reduced four-syllable words containing all three generators to have order two.
The two repeated letters in each length-four word have the same sign; opposite
signs would yield a product of two torsion elements conjugated, impossible at
order two over real SL2(Q). Require full rank mod 3 exponent relations.
"""
import itertools,runpy
from pathlib import Path
import sympy as s
ns=runpy.run_path(str(Path(__file__).with_name("springer-1979-singular-torsion.py")))
x,y,z,t=map(ns.get,("x","y","z","t"))
T=(x,y,z)
F=ns["F"].subs(t,0)
trace=ns["word_trace"]
roots=ns["rational_roots_elementary"]
def canon(w):
    rev=tuple(i^1 for i in reversed(w))
    return all(w[i:]+w[:i]>=w and rev[i:]+rev[:i]>=w for i in range(len(w)))
def expvec(w):
    return [sum((1 if i%2==0 else -1) for i in w if i//2==j) for j in range(3)]
def real_pair(q):
    return q<=-1 or q>=2
def run():
    words=[]
    for w in itertools.product(range(6),repeat=4):
        js=tuple(i//2 for i in w)
        if set(js)!={0,1,2} or any(js[i]==js[(i+1)%4] for i in range(4)):continue
        j=next(i for i in range(3) if js.count(i)==2)
        if len(set(i for i in w if i//2==j))!=1 or not canon(w):continue
        pol=s.expand(trace(''.join(map(str,w))).subs(t,0))
        # A finite order-two constraint cannot be ignored; use the unique
        # pair trace variable not incident to the repeated letter.
        var=(z,y,x)[j]
        assert s.degree(pol,var)==1
        sol=s.solve(pol,var)[0]
        words.append((w,expvec(w),pol,var,sol))
    print("WORDS",len(words),[(w,e,p) for w,e,p,v,sol in words],flush=True)
    points={}
    pos=[]
    for (w,e,p,v,sol),(w2,e2,p2,v2,sol2) in itertools.combinations(words,2):
        if s.Matrix([[1,1,1],e,e2]).det()%3==0:continue
        a,b=[u for u in T if u!=v]
        f=s.factor(F.subs(v,sol));g=s.factor(p2.subs(v,sol))
        res=s.factor(s.resultant(f,g,a))
        if res==0:
            pos.append((w,w2,s.factor(s.gcd(f,g))))
            continue
        for bv in roots(res,b):
            ff=s.factor(f.subs(b,bv));gg=s.factor(g.subs(b,bv))
            if ff==0 and gg==0:
                pos.append((w,w2,("vertical",b,bv)));continue
            for av in roots(s.gcd(ff,gg),a):
                pt={a:av,b:bv,v:s.cancel(sol.subs({a:av,b:bv}))}
                if not all(real_pair(pt[u]) for u in T):continue
                if sum(int(bool(pt[u]>=2)) for u in T) not in (0,2):continue
                assert F.subs(pt)==0 and p.subs(pt)==0 and p2.subs(pt)==0
                key=tuple(pt[u] for u in T)
                points.setdefault(key,[]).append((w,w2))
    print("POSITIVE_DIMENSIONAL",pos,flush=True)
    print("REAL_RATIONAL_POINTS",len(points),flush=True)
    for key,rels in points.items():
        print("POINT",key,"relations",rels,flush=True)
if __name__=="__main__":run()
