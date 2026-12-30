"""Exact mod-3-full-rank torsion constraint skeletons in three order-three generators.

All mixed three-syllable and repeated same-sign four-syllable words are covered.
A zero trace is a projective involution; three independent exponent vectors mod
3 are necessary to kill abelianization using only such quadratic constraints.
This is a finite short-relator classification, not a general presentation theorem.
"""
import itertools,runpy
from pathlib import Path
import sympy as s
ns=runpy.run_path(str(Path(__file__).with_name("springer-1979-singular-torsion.py")))
x,y,z,t=map(ns.get,("x","y","z","t"))
F=ns["F"]
trace=ns["word_trace"]
roots=ns["rational_roots_elementary"]

def canon(w):
    rev=tuple(i^1 for i in reversed(w))
    return all(w[i:]+w[:i]>=w and rev[i:]+rev[:i]>=w for i in range(len(w)))
def expvec(w):
    return [sum((1 if i%2==0 else -1) for i in w if i//2==j) for j in range(3)]
def real_pair(q):
    return q<=-1 or q>=2
def norm_split(yv):
    if yv in (-1,2):return True # commuting case separate
    q=s.Rational(4*(yv-2)*(yv+1)/3)
    if q<=0:return False
    return all(p%3!=2 or not e%2 for n in (q.p,q.q) for p,e in s.factorint(n).items())
def solve0(polys,vs):
    g=s.groebner(polys,*vs,order="lex")
    if list(g)==[1]:return []
    if not g.is_zero_dimensional:return None
    v=vs[-1]
    p=next(a.as_expr() for a in g.polys if a.as_expr().free_symbols<={v} and a.degree(v)>0)
    ans=[]
    for r in roots(p,v):
        ss=[a.as_expr().subs(v,r) for a in g.polys]
        if len(vs)==1:
            if all(q==0 for q in ss):ans.append({v:r})
        else:
            pre=solve0(ss,vs[:-1])
            if pre is None:raise ValueError("specialized zero-dimensional system became positive-dimensional")
            ans.extend({**pt,v:r} for pt in pre)
    return ans

def run():
    words=[]
    for k in (3,4):
      for w in itertools.product(range(6),repeat=k):
        js=tuple(i//2 for i in w)
        if set(js)!={0,1,2} or any(js[i]==js[(i+1)%k] for i in range(k)):continue
        if not canon(w):continue
        if k==4:
            j=next(i for i in range(3) if js.count(i)==2)
            if len(set(i for i in w if i//2==j))!=1:continue
        pol=trace(''.join(map(str,w)))
        words.append((w,expvec(w),pol))
    print("WORDS",len(words),flush=True)
    points={}
    pos=[]
    tested=0
    for trip in itertools.combinations(words,3):
        if s.Matrix([u[1] for u in trip]).det()%3==0:continue
        tested+=1
        ws=[u[0] for u in trip]
        ps=[u[2] for u in trip]
        if any(len(w)==3 for w in ws):
            i=next(i for i,w in enumerate(ws) if len(w)==3)
            tv=s.solve(ps[i],t)[0]
            eqs=[F.subs(t,tv)]+[p.subs(t,tv) for j,p in enumerate(ps) if j!=i]
            sols=solve0(eqs,[x,y,z])
            if sols is not None:sols=[{**pt,t:s.cancel(tv.subs(pt))} for pt in sols]
        else:
            sols=solve0(ps,[x,y,z])
            if sols is not None:
                sols=[{**pt,t:tv} for pt in sols for tv in roots(F.subs(pt),t)]
        if sols is None:pos.append(ws);continue
        for pt in sols:
            assert F.subs(pt)==0 and all(p.subs(pt)==0 for p in ps)
            if not all(real_pair(pt[u]) for u in (x,y,z)):continue
            if sum(int(bool(pt[u]>=2)) for u in (x,y,z)) not in (0,2):continue
            if not norm_split(pt[y]):continue
            key=tuple(pt[u] for u in (x,y,z,t))
            points.setdefault(key,[]).append(ws)
    print("TESTED",tested,"POSITIVE_DIMENSIONAL",pos,flush=True)
    print("REAL_RATIONAL_POINTS",len(points),flush=True)
    for key,rels in points.items():
        print("POINT",key,"relations",rels,flush=True)
if __name__=="__main__":run()
