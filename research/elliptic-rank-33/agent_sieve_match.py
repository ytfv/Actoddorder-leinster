import json,subprocess,sympy as sp
from fractions import Fraction
from x1152_sieve import coeffs
def inv(a):
    l,m,k,d,e=a
    b=l*l+4*m
    c=l*k+2*d
    return b*b-24*c,-b**3+36*b*c-216*(k*k+4*e)
C=json.loads(subprocess.check_output(['curl','-fsSL','https://elliptic-rank.icarm.cloud/database.json']))['curves']
X=sp.Symbol('X')
families={f:inv(coeffs(X,1,f)) for f in ['4239','3897','3900','848']}
for z in json.load(open('new_k3_fibrations.json'))['families']:
    families[z['id']]=[sp.Poly.from_list(list(map(int,z[k])),X).as_expr() for k in ['c4','c6']]
out={}
for f,(A,B) in families.items():
    a,b=sp.Poly(A,X),sp.Poly(B,X)
    assert a.degree()==8 and b.degree()==12
    pool={r['id']:inv(map(int,r['ainvs'])) for r in C if r['id']<=9207 and 28<=r['rank_lower_bound']<=32 and not r['torsion'] and r['conductor']}
    for p in sp.primerange(53,211):
        pairs=[(int(a.eval(i))%p,int(b.eval(i))%p) for i in range(p)]+[(int(a.LC())%p,int(b.LC())%p)]
        if (0,0) in pairs: continue
        image={u**3*pow(v,-2,p)%p for u,v in pairs if v}
        pool={k:(u,v) for k,(u,v) in pool.items() if not v%p or u**3*pow(v,-2,p)%p in image}
    for k,(u,v) in pool.items():
        eq=a**3*v**2-b**2*u**3
        ts=list(eq.ground_roots())+([None] if eq.degree()<24 else [])
        for t in ts:
            m,n=(0,1) if t is None else (t,0)
            U,V=(a.LC(),b.LC()) if n else (a.eval(m),b.eval(m))
            if U and V and U**3*v**2==V**2*u**3 and sp.sqrt(V*u/(U*v)).is_Rational:
                out.setdefault(f,{})[k]=str(t)
                break
print(json.dumps(out))
