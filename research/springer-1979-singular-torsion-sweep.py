"""Exact search of additional short torsion relations on the fixed two-word locus.

This is a finite search. It makes no claim to classify arbitrary relators.
"""
import itertools, runpy
from pathlib import Path
import sympy as s

ns=runpy.run_path(str(Path(__file__).with_name("springer-1979-singular-torsion.py")))
x,y,z,t=map(ns.get,("x","y","z","t"))
F,w1=map(ns.get,("F","w1"))
word_trace=ns["word_trace"]
roots=ns["rational_roots_elementary"]
num=ns["num"]
BAD=ns["Y_EXCLUDE"]

def canonical(w):
    if w[-1]//2==w[0]//2: return False
    if set(i//2 for i in w)!={0,1,2}: return False
    rev=tuple(i^1 for i in reversed(w))
    for i in range(len(w)):
        if w[i:]+w[:i]<w or rev[i:]+rev[:i]<w: return False
    for k in range(1,len(w)):
        if len(w)%k==0 and w==w[:k]*(len(w)//k): return False
    return True

def words(maxlen):
    def rec(w):
        if len(w)>=3 and canonical(w): yield ''.join(map(str,w))
        if len(w)<maxlen:
            for j in range(6):
                if j//2!=w[-1]//2:
                    yield from rec(w+(j,))
    for a in (0,1):
        yield from rec((a,))

def real_pair(a):
    return a<=-1 or a>=2

def norm_split(yv):
    # Quaternion algebra of trace-one pair A,C is
    # (-3,4(y-2)(y+1)/3). Q(sqrt(-3)) has class number one.
    q=s.Rational(4*(yv-2)*(yv+1)/3)
    if q<=0:return False
    for k in (q.p,q.q):
        if any(p%3==2 and v%2 for p,v in s.factorint(k).items()):
            return False
    return True

def solve(maxlen=6):
    pols={}
    for w in words(maxlen):
        p=s.Poly(word_trace(w),x,y,z,t)
        # Degree cap keeps the exact sweep bounded.
        if p.total_degree()<=4 and p.as_expr() not in pols:
            pols[p.as_expr()]=w
    print("DISTINCT WORD POLYNOMIALS",len(pols),flush=True)
    points={}
    cases=0
    for e1,e3 in itertools.product((-1,1),repeat=2):
        tv=y-(1+e3)/y
        zv=s.cancel((e1-x*(1+y-y*y)-y+tv+1)/(1-y))
        sub={t:tv,z:zv}
        f=num(F.subs(sub,simultaneous=True))
        for q in BAD:
            while s.rem(f,y-q,y)==0:f=s.div(f,y-q,y)[0]
        for pol,w in pols.items():
            base=num(pol.subs(sub,simultaneous=True))
            # target values for finite projective order: 0,+/-1
            for e in (-1,0,1):
                g=num((pol-e).subs(sub,simultaneous=True))
                if g==0: continue
                for q in BAD:
                    while s.rem(g,y-q,y)==0:g=s.div(g,y-q,y)[0]
                res=s.resultant(f,g,x)
                cases+=1
                if res==0:continue
                ys=roots(res,y)
                for yv in ys:
                    if yv in BAD or not real_pair(yv):continue
                    if not norm_split(yv):continue
                    ff=s.factor(f.subs(y,yv));gg=s.factor(g.subs(y,yv))
                    if ff==0 and gg==0:continue
                    xx=s.gcd(ff,gg)
                    for xv in roots(xx,x):
                        pt={x:xv,y:yv,z:s.cancel(zv.subs({x:xv,y:yv})),t:s.cancel(tv.subs(y,yv))}
                        if not real_pair(xv) or not real_pair(pt[z]):continue
                        # three orientations give either zero or two positive pair traces
                        if sum(int(bool(v>=2)) for v in (xv,yv,pt[z])) not in (0,2):continue
                        assert F.subs(pt)==0
                        assert (pol-e).subs(pt)==0
                        key=tuple(pt[k] for k in (x,y,z,t))
                        if key not in points:
                            points[key]=(e1,e3,w,e)
                            print("POINT",key,"RELATIONS",points[key],flush=True)
        print("DONE",e1,e3,"cases",cases,"points",len(points),flush=True)
    print("TOTAL",len(points),flush=True)
    for key,rels in points.items():
        pt=dict(zip((x,y,z,t),key))
        print("SURVIVOR",key,rels,flush=True)

if __name__=="__main__":
    solve()
