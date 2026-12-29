"""Run python agent_candidate_paired.py from the research directory.
Generate simultaneous-cover fibers by intersecting the quartic with
quadratics tangent at a known point and matching its leading coefficient.
Recover quartic section x-values from five saved specializations via
homogeneous interpolation. Exact point tests independent of interpolation.
Only the Kummer certificate supplies a lower bound. No upper bound.
"""
import json
from fractions import Fraction as F
from math import gcd,isqrt
from certify_points import certificate
C=json.load(open('rank18_section_certificates.json'))['certificates']
def interpolate(values,d):
    ts=[F(c['t']) for c in C[:d+1]]
    def eval_at(a,b):
        ans=0
        for i,t in enumerate(ts):
            term=F(values[i],t.denominator**d)
            for u in ts:
                if t!=u: term*=(a-b*u)/(t-u)
            ans+=term
        return ans
    return eval_at
X=[interpolate([int(c['verified_points'][i][0]) for c in C[:5]],4) for i in range(17)]
def model(a,b):
    xs=[x(a,b) for x in X]
    assert all(x.denominator==1 for x in xs)
    return list(map(int,xs))
import re
src=open('rank18_basechange.js').read()
S,T=[list(map(int,re.findall(r'(\d+)n',re.search('const '+v+r'=\[(.*?)\]',src)[1]))) for v in 'ST']
def hom(poly,a,b):
    r=0
    for i,c in enumerate(poly): r=r*a+c*b**i
    return r
def curve(a,b):
    A,B=-432*hom(S,a,b),432*hom(T,a,b)
    u=1
    for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        while A%p**4==B%p**6==0:
            A//=p**4;B//=p**6;u*=p
    return A,B,u
from sympy import symbols,Poly
r=symbols('r')
n,d=289444-r*r,130*r-38636
f=Poly(54756*n*n-3269604*n*d+22473889*d*d,r)
def advance(h,k,c):
    assert k*k==f.eval(h)
    slope=f.diff().eval(h)/(2*k)
    q=k+slope*(r-h)+c*(r-h)**2
    line=Poly(q*q-f.as_expr(),r).exquo(Poly((r-h)**2,r))
    assert line.degree()==1
    z=-line.nth(0)/line.nth(1)
    return z,-q.subs(r,z)
def paired(h,k):
    t=F(n.subs(r,h),d.subs(r,h))
    v=F(k,d.subs(r,h))
    assert (65*t+h)**2==4225*t*t+38636*t+289444
    assert v*v==54756*t*t-3269604*t+22473889
    return t
h,k=map(lambda x:Poly(x,r).nth(0),[158,d.subs(r,158)*117689/13])
seen=set()
queue=[(h,k)]
for h,k in queue:
    t=paired(h,k)
    if t in seen: continue
    seen.add(t)
    if len(seen)==5:break
    for z in [h,-130*t-h]:
        w=k*d.subs(r,z)/d.subs(r,h)
        for c in [-234,234]:queue.append(advance(z,w,c))
def nearby(A,B):
    # Sieve integer offsets before taking large integer square roots.
    from sympy import primerange
    for p in primerange(3,101):
        squares={i*i%p for i in range(p)}
        allowed={i for i in range(p) if (i**3+A*i+B)%p in squares}
        yield p,allowed

def recover(A,B,xs):
    found=set()
    filters=list(nearby(A,B))
    for x in xs:
        if x.denominator!=1:continue
        x=int(x)
        pool=range(x-50000,x+50001)
        for p,allowed in filters:
            pool=[z for z in pool if z%p in allowed]
        for z in pool:
            v=z**3+A*z+B
            if v>=0 and isqrt(v)**2==v:found.add(F(z))
    return sorted(found-set(xs))

out=[]
for t in sorted(seen,key=lambda t:t.denominator)[1:3]:
    a,b=t.numerator,t.denominator
    A,B,u=curve(a,b)
    xs=[F(x,u*u) for x in model(a,b)]
    extra=recover(A,B,xs)
    ai=[0,0,0,A,B]
    cert=certificate(ai,xs+extra,500)
    out.append(dict(t=str(t),a_invariants=list(map(str,ai)),scale=u,
                    integral_centers=sum(x.denominator==1 for x in xs),
                    extra=list(map(str,extra)),certificate=cert))
print(json.dumps(out,indent=2))
