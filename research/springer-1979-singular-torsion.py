"""Exact trace-polynomial elimination for a torsion-coupled three-generator test.

All lifts A,B,C have trace one and determinant one. Word codes use
0=A,1=A^-1,2=B,3=B^-1,4=C,5=C^-1.
The three coupled word traces are constrained to +/-1.
This classifies the indicated trace-coordinate system, not arbitrary subgroups.
"""
import itertools
from functools import cache
import sympy as s

x,y,z,t=s.symbols("x y z t")
F=t**2-(x+y+z-1)*t+x*x+y*y+z*z+x*y*z-x-y-z-1
w1=-x*y*y+x*y+x-y*z+y+z-t-1
w2=-x*x-x*y*y*z+x*y*z-x*y*t+x*t+x-y**3+y*y*t+y*y-y*z*z+y*z+z*z-z*t-z
w3=y*y-y*t-1
wU=-x*x*y+x*x+x*y**3-x*y*y*z-x*y*y*t-x*y*y+x*y*z+2*x*y*t-x*y-y**3+y*y*z+y*y-y*z*z+y+z*z-2*z-1


# Independently recover each word trace from the universal two-by-two
# identities A^2=A-I and BA=-AB+A+B+(tr(AB)-1)I (and the other pairs).
# Each reduction either decreases word length or decreases inversions.
PAIR={(0,1):x,(0,2):y,(1,2):z}

def merge(out, src, scalar=1):
    for w,c in src.items():
        out[w]=s.expand(out.get(w,0)+scalar*c)
    return {w:c for w,c in out.items() if c!=0}

@cache
def normal(w):
    for i in range(len(w)-1):
        a,b=w[i:i+2]; L,R=w[:i],w[i+2:]
        if a==b:
            out=merge({},normal(L+(a,)+R))
            return merge(out,normal(L+R),-1)
        if a>b:
            out=merge({},normal(L+(b,a)+R),-1)
            out=merge(out,normal(L+(a,)+R))
            out=merge(out,normal(L+(b,)+R))
            return merge(out,normal(L+R),PAIR[b,a]-1)
    return {w:s.Integer(1)}

def word_trace(code):
    terms={():s.Integer(1)}
    for ch in code:
        j,inv=divmod(int(ch),2)
        out={}
        for w,c in terms.items():
            if inv:
                out=merge(out,{w:c})
                out=merge(out,{w+(j,):-c})
            else:
                out=merge(out,{w+(j,):c})
        terms=out
    basis={}
    for w,c in terms.items():
        basis=merge(basis,normal(w),c)
    tr={():2,(0,):1,(1,):1,(2,):1,(0,1):x,(0,2):y,(1,2):z,(0,1,2):t}
    return s.expand(sum(c*tr[w] for w,c in basis.items()))

WITNESS="021414034"
def verify_trace_polynomials():
    for w,expected in (("020504",w1),("02512514",w2),("03404",w3),(WITNESS,wU)):
        assert s.expand(word_trace(w)-expected)==0
    point={x:s.Rational(-17,5),y:s.Rational(-5,2),z:s.Rational(-73,10),t:s.Rational(-17,10)}
    assert word_trace(WITNESS).subs(point)==-2
    assert word_trace(WITNESS+"0").subs(point)==s.Rational(79,2)
    print("NONCENTRAL WITNESS",WITNESS,"trace -2, trace(W A)=79/2")

def exact_matrix_check():
    b,u,v=s.symbols("b u v")
    A=s.Matrix([[s.Rational(1,2),s.Rational(-3,2)],[s.Rational(1,2),s.Rational(1,2)]])
    B=s.Matrix([[s.Rational(1,2),-3*b/2],[1/(2*b),s.Rational(1,2)]])
    C=s.Matrix([[(1+u/v)/2,-(u*u+3*v*v)/(2*v)],[1/(2*v),(1-u/v)/2]])
    gs=[A,A.inv(),B,B.inv(),C,C.inv()]
    def ev(w):
        m=s.eye(2)
        for ch in w: m=m*gs[int(ch)]
        return m.applyfunc(s.cancel)
    p={b:s.Integer(5),u:s.Rational(3,2),v:s.Rational(1,2)}
    rels=["020504","02512514","03404"]
    rows=s.Matrix([[s.diff(s.trace(ev(w)),a).subs(p) for a in (b,u,v)] for w in rels])
    assert rows.det()==s.Rational(-1305639,500)
    U=ev(WITNESS).subs(p)
    assert U==s.Matrix([[-85,81],[-81,77]])/4
    print("EXACT JACOBIAN",rows,"DET",rows.det())
    print("EXACT NEGATIVE UNIPOTENT",U,"SQUARE",U*U)

def rational_roots_elementary(expr,var):
    p=s.Poly(expr,var,domain=s.QQ)
    _,p=p.clear_denoms(convert=True)
    _,p=p.primitive()
    out={}
    while p.degree()>0 and p.TC()==0:
        out[0]=out.get(0,0)+1
        p=p.exquo(s.Poly(var,var))
    if p.degree()==0:
        return out
    for a,b in itertools.product(s.divisors(abs(int(p.TC()))),s.divisors(abs(int(p.LC())))):
        for sign in (-1,1):
            r=s.Rational(sign*a,b)
            if r in out: continue
            if p.eval(r)==0:
                out[r]=1
    return set(out)

# y=0,1 are not traces of a product of two trace-one real
# elliptic matrices; y=-1,2 means their fixed points coincide,
# reducing the projective image to two torsion generators.
Y_EXCLUDE={s.Rational(q) for q in (0,1,-1,2)}
def num(expr):
    return s.factor(s.cancel(expr).as_numer_denom()[0])
def solve_signs():
    solutions=[]
    for e1,e2,e3 in itertools.product((-1,1),repeat=3):
        tv=y-(1+e3)/y
        zv=s.cancel((e1-x*(1+y-y*y)-y+tv+1)/(1-y))
        f=num(F.subs({t:tv,z:zv},simultaneous=True))
        g=num((w2-e2).subs({t:tv,z:zv},simultaneous=True))
        # remove factors supported only on excluded y values
        for v in Y_EXCLUDE:
            while s.rem(f,y-v,y)==0:
                f=s.div(f,y-v,y)[0]
            while s.rem(g,y-v,y)==0:
                g=s.div(g,y-v,y)[0]
        result=s.factor(s.resultant(f,g,x))
        print("SIGNS",e1,e2,e3)
        print("F",s.factor(f))
        print("G",s.factor(g))
        print("RESULTANT",result)
        if result == 0:
            print("NONZERO-DIMENSIONAL branch: gcd",s.factor(s.gcd(f,g)))
            continue
        ys=s.polys.polytools.ground_roots(result,y)
        assert set(ys)==set(rational_roots_elementary(result,y))
        print("RATIONAL_Y",ys)
        for yv in ys:
            if yv in Y_EXCLUDE: continue
            ff=s.factor(f.subs(y,yv))
            gg=s.factor(g.subs(y,yv))
            if ff==0 and gg==0:
                print("FREE_X",yv)
                continue
            xx=s.gcd(ff,gg)
            for xv in s.polys.polytools.ground_roots(xx,x):
                point={x:xv,y:yv,z:s.cancel(zv.subs({x:xv,y:yv})),t:s.cancel(tv.subs(y,yv))}
                assert F.subs(point)==0
                assert (w1-e1).subs(point)==0 and (w2-e2).subs(point)==0 and (w3-e3).subs(point)==0
                solutions.append((e1,e2,e3,point))
                print("POINT",point,"UNIPOTENT_WORD_TRACE",s.cancel(wU.subs(point)))
    assert solutions==[(-1,-1,1,{x:s.Rational(-17,5),y:s.Rational(-5,2),z:s.Rational(-73,10),t:s.Rational(-17,10)})]
    print('UNIQUE NONEXCEPTIONAL RATIONAL POINT: certified')
if __name__=="__main__":
    verify_trace_polynomials()
    exact_matrix_check()
    solve_signs()
