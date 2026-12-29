"""Run python agent_alternative_triple.py from this directory."""
from pathlib import Path
# Reuse exact section definitions without launching the archive loop.
src=Path('agent_alternative_sections.py').read_text()
exec(src.split('L=list(map(line,V))')[0]+src[src.index('def split('):src.index('for i in range(2):')])
from math import gcd
from sympy import factorint
V=[[-4,-1,2,0,-6,7,-6,0,4,-1,-8,-3,-6,2,2,3,-5],[-3,0,1,0,-3,2,-4,0,1,0,-4,-1,-3,1,1,1,-4],[-2,1,1,-1,-1,1,-3,-1,1,1,-3,-2,-3,1,0,1,-3]]
L=list(map(line,V))
def quadratic(i):
    def value(t):
        s,h,d=split(i,t)
        return h/d**2
    c,u,w=map(value,range(3))
    a=(w-2*u+c)/2
    b=u-a-c
    den=lcm(a.denominator,b.denominator,c.denominator)
    raw=[int(x*den) for x in (a,b,c)]
    g=gcd(*raw)
    scale=1
    for p,e in factorint(g*den,limit=10000).items():
        scale*=int(p)**(int(e)//2)
    q=[x*den//scale**2 for x in raw]
    for t in range(25):
        assert value(t)==ev(q,t)*F(scale,den)**2
    return q
C=list(map(quadratic,range(3)))
t=F(-45,7)
u=t.denominator
xs=[ev(r,t)*u**4 for r in X]
ai=[0,0,0,int(ev(A,t)*u**8),int(ev(B,t)*u**12)]
for i in range(3):
    root(ev(C[i],t))
    s,h,d=split(i,t)
    xs.append((s+root(h))*u**4/2)
cert=certificate(ai,xs,500)
assert cert['rank_lower_bound']==20
print(json.dumps(dict(t=str(t),a_invariants=list(map(str,ai)),quadratics=C,traces=V,certificate=cert),indent=2))
