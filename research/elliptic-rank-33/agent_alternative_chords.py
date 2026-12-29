from fractions import Fraction as F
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

def chord(x,y,z,w,c):
    m=(w-y)/(z-x)-c*(z+x)
    q=y+m*(r-x)+c*(r*r-x*x)
    lin=Poly(q*q-f.as_expr(),r).exquo(Poly((r-x)*(r-z),r))
    if lin.degree()!=1:return None
    h=-lin.nth(0)/lin.nth(1)
    return h,q.subs(r,h)
P={(h,k)}
for _ in range(3):
    Q=set()
    for x,y in P:
        t=paired(x,y)
        for z in [x,-130*t-x]:
            w=y*d.subs(r,z)/d.subs(r,x)
            Q.update([(z,w),(z,-w)])
    P.update(Q)
    for x,y in Q:
        for z,w in Q:
            if x>z:continue
            for c in [-234,234]:
                try:
                    R=advance(x,y,c) if x==z else chord(x,y,z,w,c)
                    if R and d.subs(r,R[0])!=0:P.add(R)
                except AssertionError:pass
    P=set(sorted(P,key=lambda p:max(abs(p[0].p),p[0].q))[:30])
params=sorted(set(paired(*p) for p in P),key=lambda x:x.denominator)[1:3]
from pathlib import Path
exec(Path('agent_alternative_sections.py').read_text().split('out=[verify')[0])
print(json.dumps([verify(str(t),2) for t in params],indent=2))
