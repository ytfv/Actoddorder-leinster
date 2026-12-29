#!/usr/bin/env python3
"""Exact higher 19-adic lift audit for the S1 C=0 mixed charts.

Reconstructs G=f(1)/19 and H_2,...,H_5 from the triangular Hasse
recurrence, with total-degree-four truncation.  It checks the three
nonzero-(B,F) charts at order pi^3, and both possible lifts of the
fourth chart's zero F-residue (the exact centre and Delta) at order pi^4.

All arithmetic is exact modulo 19.  The result is conditional on the
root-cluster and valuation-two chart reductions in the S1 bridge.
"""
from __future__ import annotations
from math import comb
import sympy as sp

p = 19
support = (3, 4, 10, 12, 14, 15)
u = sp.symbols("u0:6")
t, B, F, eta, eta1, eta2, B1, F1, B2, r = sp.symbols(
    "t B F eta eta1 eta2 B1 F1 B2 r"
)
all_vars = (B, F, eta, eta1, eta2, B1, F1, B2, r)

def trunc(expr):
    poly = sp.Poly(sp.expand(expr), *u, domain=sp.ZZ)
    return sp.expand(sum(
        coefficient * sp.prod(u[i] ** exponent[i] for i in range(6))
        for exponent, coefficient in poly.terms() if sum(exponent) <= 4
    ))

def reconstruct():
    b = {0: sp.Integer(1)}
    for i, m in enumerate(support):
        b[m] = trunc(sum(
            -comb(m, j) * b[j] * (1 + u[i]) ** (m-j)
            for j in b if j < m
        ))
    G = -1 + sum(
        ((comb(20,m)-20*comb(19,m))//19) * b[m] for m in support
    )
    H = {}
    for k in range(2,6):
        H[k] = trunc((comb(20,k)//19) * sum(
            comb(20-k,m) * bm for m,bm in b.items() if m <= 20-k
        ))
    return trunc(G), H

def mod_expr(expr, variables=all_vars):
    poly = sp.Poly(sp.expand(expr), *variables, domain=sp.ZZ)
    out = 0
    for monomial, coefficient in poly.terms():
        c = int(coefficient) % p
        if c:
            out += c * sp.prod(v**e for v,e in zip(variables,monomial))
    return sp.expand(out)

def coeff(expr, degree):
    return mod_expr(sp.expand(expr).coeff(t, degree))

def reduce_power16(expr, selected):
    variables = tuple(sorted(sp.expand(expr).free_symbols, key=str))
    if not variables:
        return int(expr) % p
    poly = sp.Poly(sp.expand(expr), *variables, domain=sp.ZZ)
    indices = {variables.index(v) for v in selected if v in variables}
    out = 0
    for monomial, coefficient in poly.terms():
        reduced = list(monomial)
        sign = 1
        for i in indices:
            sign *= -1 if (reduced[i] // 16) % 2 else 1
            reduced[i] %= 16
        c = int(coefficient) * sign % p
        if c:
            out += c * sp.prod(v**e for v,e in zip(variables,reduced))
    return sp.expand(out)

def rational_mod(q):
    q = sp.Rational(q)
    return int(q.p) * pow(int(q.q), -1, p) % p

def reduce_r(expr, r2):
    poly = sp.Poly(sp.expand(expr), r, domain=sp.QQ)
    out = 0
    for (n,), coefficient in poly.terms():
        c = rational_mod(coefficient)
        if n & 1:
            out += c * (r2 ** ((n-1)//2)) * r
        else:
            out += c * (r2 ** (n//2))
    return sp.Poly(out, r, modulus=p).as_expr()

def mixed_expressions(G, H, eps, f_lift):
    high = t**2*eta + t**3*eta1 + t**4*eta2
    u15 = 0 if f_lift == "centre" else (
        high if f_lift == "Delta" else t*F + t**2*F1
    )
    sub = {
        u[0]: eps[0]*high,
        u[1]: t*B + t**2*B1 + t**3*B2,
        u[2]: eps[1]*high,
        u[3]: eps[2]*high,
        u[4]: eps[3]*high,
        u[5]: u15,
    }
    Gt = sp.expand(G.subs(sub, simultaneous=True))
    Ht = {k:sp.expand(v.subs(sub, simultaneous=True)) for k,v in H.items()}
    H2,H3,H4,H5 = (Ht[k] for k in (2,3,4,5))
    C2 = H4-H3+H2
    C3 = H5-H4+H3-H2
    ZB = B+t*B1+t**2*B2
    ZF = F+t*F1
    ZD = t*eta+t**2*eta1+t**3*eta2
    def phi(Z, cubic):
        q = Z**17+(H3-H2)*Z+H2/t+t*C2*Z**2
        return sp.expand(q+(t**2*C3*Z**3 if cubic else 0))
    return Gt,phi(ZB,True),phi(ZF,True),phi(ZD,False)

def check_leading_chart(eps, r2, eta_ratio):
    alpha = (10*eps[0]+17*eps[1]+9*eps[2]+18*eps[3]) % p
    beta = (14*eps[0]+12*eps[1]+12*eps[2]) % p
    assert ((1+alpha)*eta_ratio+15+7*r2) % p == 0
    assert (beta*eta_ratio+8+r2) % p == 0

def verify_nonzero_chart(name, eps, r2, eta_ratio, kappa):
    check_leading_chart(eps,r2,eta_ratio)
    Gt,PhiB,PhiF,PhiD = mixed_expressions(G,H,eps,"bulk")
    pb1 = reduce_power16(coeff(PhiB,1),(B,F))
    pf1 = reduce_power16(coeff(PhiF,1),(B,F))
    kappa %= p
    assert pb1 == 3*B1+6*B**2+7*F**2+kappa*eta
    assert pf1 == 3*F1+15*B**2+17*F**2+kappa*eta

    inv3 = pow(3,-1,p)
    b1 = -inv3*(6+7*r2+kappa*eta_ratio) % p
    f1 = -inv3*(15+17*r2+kappa*eta_ratio) % p
    sub = {F:r*B,eta:eta_ratio*B**2,B1:b1*B**2,F1:f1*B**2}
    d2 = coeff(PhiD,2).subs(sub,simultaneous=True)
    sol = sp.solve(sp.Eq(d2,0),eta1)
    assert len(sol)==1
    eta1_over_b3 = reduce_r(sp.cancel(sol[0]/B**3),r2)
    g3 = coeff(Gt,3).subs(sub,simultaneous=True)
    g3 = g3.subs(eta1,eta1_over_b3*B**3,simultaneous=True)
    obstruction = reduce_r(sp.cancel(g3/B**3),r2)

    expected = {
        "chart1":(15,15,8-7*r,8*r+3),
        "chart2":(10,10,4-8*r,8-r),
        "chart3":(9,3,4-7*r,-3*r-3),
    }[name]
    assert (b1,f1,eta1_over_b3,obstruction)==expected
    if r2==1:
        vals=(int(obstruction.subs(r,1))%p,int(obstruction.subs(r,-1))%p)
        assert vals in ((11,14),(7,9)) and all(vals)
        return {"B1/B^2":b1,"F1/B^2":f1,"eta1/B^3":str(eta1_over_b3),
                "G3/B^3":str(obstruction),"values_for_r=±1":vals}
    forced = (-3*pow(3,-1,p))%p
    assert forced==18 and forced**2%p==1 and r2==18
    return {"B1/B^2":b1,"F1/B^2":f1,"eta1/B^3":str(eta1_over_b3),
            "G3/B^3":str(obstruction),"forced_r_if_zero":forced,
            "forced_r_squared":forced**2%p}

def verify_fourth_chart(f_lift):
    eps=(0,1,1,1)
    check_leading_chart(eps,0,6)
    Gt,PhiB,_,PhiD=mixed_expressions(G,H,eps,f_lift)
    g2,g3,g4=(coeff(Gt,k) for k in (2,3,4))
    d1,d2,d3=(coeff(PhiD,k) for k in (1,2,3))
    b1eq=reduce_power16(coeff(PhiB,1),(B,))
    assert reduce_power16(mod_expr(d1.subs(eta,6*B**2)),(B,))==0
    assert mod_expr(g2.subs(eta,6*B**2))==0
    assert b1eq==3*B1+6*B**2+6*eta
    b1=5
    d2eq=reduce_power16(mod_expr(d2.subs(
        {B1:b1*B**2,eta:6*B**2},simultaneous=True)),(B,))
    assert d2eq==7*eta1+8*B**3
    eta1ratio=7
    b2eq=reduce_power16(mod_expr(coeff(PhiB,2).subs(
        {B1:b1*B**2,eta:6*B**2,eta1:eta1ratio*B**3},
        simultaneous=True)),(B,F,eta,eta1,eta2,B1,F1,B2,r)),(B,))
    assert b2eq==3*B2+3*B**3
    b2=18
    d3eq=reduce_power16(mod_expr(d3.subs(
        {B1:b1*B**2,B2:b2*B**3,eta:6*B**2,eta1:eta1ratio*B**3},
        simultaneous=True)),(B,F,eta,eta1,eta2,B1,F1,B2,r)),(B,))
    d3constant=3 if f_lift=="Delta" else 8
    assert d3eq==7*eta2+d3constant*B**4
    eta2ratio=5 if f_lift=="Delta" else 7
    g3eq=mod_expr(g3.subs(
        {B1:b1*B**2,eta:6*B**2,eta1:eta1ratio*B**3},
        simultaneous=True))
    assert g3eq==0
    g4eq=reduce_power16(mod_expr(g4.subs(
        {B1:b1*B**2,B2:b2*B**3,eta:6*B**2,
         eta1:eta1ratio*B**3,eta2:eta2ratio*B**4},
        simultaneous=True)),(B,))
    expected=12 if f_lift=="Delta" else 1
    assert g4eq==expected*B**4
    return {"U15_lift":f_lift,"eta/B^2":6,"B1/B^2":b1,
            "eta1/B^3":eta1ratio,"B2/B^3":b2,
            "eta2/B^4":eta2ratio,"G2":0,"G3":0,"G4/B^4":expected}

def main():
    global G,H
    G,H=reconstruct()
    results={
        "chart1":verify_nonzero_chart("chart1",(1,0,0,0),1,17,-9),
        "chart2":verify_nonzero_chart("chart2",(0,1,1,0),1,2,7),
        "chart3":verify_nonzero_chart("chart3",(1,1,0,1),18,18,7),
        "chart4_exact_centre":verify_fourth_chart("centre"),
        "chart4_exceptional_root":verify_fourth_chart("Delta"),
    }
    print("S1 C=0 valuation-two mixed charts: EXCLUDED")
    print("Charts 1--3: G's corrected pi^3 coefficients are nonzero.")
    print("Chart 4: both U15=0 and U15=Delta are included; G's pi^4 coefficients are B^4 and 12 B^4.")
    print(results)

if __name__=="__main__":
    main()
