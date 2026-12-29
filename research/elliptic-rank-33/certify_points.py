"""Exact lower bound from mod-2 Kummer characters at good odd primes.
Input JSON with a_invariants (5 integers), and x_coordinates (rational strings).
For each x verify rational y exists. Its sign choice does not change E/2E.
No numerical ranks or heights. A partial F2 rank is a certified lower bound
when torsion is trivial; failure to reach claimed rank is inconclusive.
"""
import json, sys
from fractions import Fraction
from math import isqrt, gcd
from sympy import primerange

def square_root(q):
    if q<0: return None
    n,d=isqrt(q.numerator),isqrt(q.denominator)
    return Fraction(n,d) if n*n==q.numerator and d*d==q.denominator else None

def data(a):
    a1,a2,a3,a4,a6=a
    b2=a1*a1+4*a2; b4=a1*a3+2*a4; b6=a3*a3+4*a6
    b8=a1*a1*a6+4*a2*a6-a1*a3*a4+a2*a3*a3-a4*a4
    delta=-b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6
    return b2,b4,b6,delta

def leg(x,p):
    return 0 if x%p==0 else 1 if pow(x%p,(p-1)//2,p)==1 else -1

def certificate(a,xs,bound=5000):
    b2,b4,b6,delta=data(a)
    assert delta!=0
    ys=[]
    for x in xs:
        d=4*x**3+b2*x*x+2*b4*x+b6
        z=square_root(d)
        if z is None: raise ValueError(f'not a rational point: {x}')
        ys.append((z-a[0]*x-a[2])/2)
    pivots={}
    witness=[]; torsion_gcd=0; orders=[]
    for p in primerange(5,bound+1):
        if delta%p==0: continue
        # Monic f for completed-square equation v^2=f(x).
        c2=b2*pow(4,-1,p)%p; c1=b4*pow(2,-1,p)%p; c0=b6*pow(4,-1,p)%p
        vals=[((x+c2)*x+c1)*x+c0 for x in range(p)]
        order=1+p+sum(leg(v,p) for v in vals)
        old=torsion_gcd
        torsion_gcd=gcd(torsion_gcd,order)
        if old!=torsion_gcd: orders.append([p,order])
        for r,v in enumerate(vals):
            if v%p: continue
            row=0
            for i,x in enumerate(xs):
                if x.denominator%p==0:
                    # With integral Weierstrass coefficients this reduces to O.
                    continue
                z=x.numerator*pow(x.denominator,-1,p)%p
                g=(z-r)%p if z!=r else (3*r*r+2*c2*r+c1)%p
                assert g
                if leg(g,p)==-1: row|=1<<i
            raw=row
            while row:
                k=row.bit_length()-1
                if k in pivots: row^=pivots[k]
                else:
                    pivots[k]=row; witness.append({'prime':p,'root':r,'row_hex':hex(raw)})
                    break
        if len(pivots)==len(xs) and torsion_gcd==1: break
    # General rank lower bound subtracting at most 2 if torsion not eliminated.
    rank=max(0,len(pivots)-(0 if torsion_gcd==1 else 2))
    return {'rational_points_checked':len(xs),'torsion_bound':torsion_gcd,'torsion_reduction_orders':orders,'F2_rank':len(pivots),'rank_lower_bound':rank,'independent_character_rows':witness,'points':[[str(x),str(y)] for x,y in zip(xs,ys)]}

if __name__=='__main__':
    obj=json.load(open(sys.argv[1]))
    out=certificate(list(map(int,obj['a_invariants'])),list(map(Fraction,obj['x_coordinates'])),int(sys.argv[2]) if len(sys.argv)>2 else 5000)
    print(json.dumps(out,indent=2))
