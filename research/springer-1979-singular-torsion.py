"""Exact trace-polynomial elimination for a torsion-coupled three-generator test.

All lifts A,B,C have trace one and determinant one. Word codes use
0=A,1=A^-1,2=B,3=B^-1,4=C,5=C^-1.
The three coupled word traces are constrained to +/-1.
This classifies the indicated trace-coordinate system, not arbitrary subgroups.
"""
import itertools
import sympy as s

x,y,z,t=s.symbols("x y z t")
F=t**2-(x+y+z-1)*t+x*x+y*y+z*z+x*y*z-x-y-z-1
w1=-x*y*y+x*y+x-y*z+y+z-t-1
w2=-x*x-x*y*y*z+x*y*z-x*y*t+x*t+x-y**3+y*y*t+y*y-y*z*z+y*z+z*z-z*t-z
w3=y*y-y*t-1
wU=-x*x*y+x*x+x*y**3-x*y*y*z-x*y*y*t-x*y*y+x*y*z+2*x*y*t-x*y-y**3+y*y*z+y*y-y*z*z+y+z*z-2*z-1

# y=0,1 are not traces of a product of two trace-one real
# elliptic matrices; y=-1,2 means their fixed points coincide,
# reducing the projective image to two torsion generators.
Y_EXCLUDE={s.Rational(q) for q in (0,1,-1,2)}
def num(expr):
    return s.factor(s.cancel(expr).as_numer_denom()[0])
def solve_signs():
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
                print("POINT",point,"UNIPOTENT_WORD_TRACE",s.cancel(wU.subs(point)))
if __name__=="__main__":
    solve_signs()
