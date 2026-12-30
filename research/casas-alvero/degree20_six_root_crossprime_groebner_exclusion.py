#!/usr/bin/env python3
"""Compact exact Groebner exclusion of the final six-root profile.

The cross-prime witness sieve restricts orders 18,17,16,15 to C;
{B,C}; {A,B,C}; {A,B,C,F}, respectively. The centroid and order-18
conditions eliminate two root parameters. For each of the 24 remaining
witness assignments, a homogeneous QQ Groebner basis has pure powers
a^3, b^5, s^10 in its initial ideal, so the only solution is the
all-roots-equal origin.
"""
from itertools import product
from math import comb

import sympy as sp

from degree20_six_root_crossprime_witness_sieve import (
    P3_A,
    P17_A,
    intersections,
)

X,a,b,s,p=sp.symbols("X a b s p")
VARIABLES=(a,b,s)
MULT={"C":1,"A":1,"B":2,"D":5,"E":5,"F":6}
ROOT_CHOICES={
    18:("C",),
    17:("C","B"),
    16:("C","A","B"),
    15:("C","A","B","F"),
}

def primitive_homogeneous_numerator(expr):
    numerator=sp.together(expr).as_numer_denom()[0]
    poly=sp.Poly(numerator,*VARIABLES,domain=sp.QQ)
    content,primitive=poly.primitive()
    assert content!=0 and not primitive.is_zero
    degrees={sum(monomial) for monomial,_ in primitive.terms()}
    assert len(degrees)==1
    return primitive.as_expr(),next(iter(degrees))

def main():
    # Recompute the allowed witness labels from the exact modular reductions.
    witness=intersections(P3_A,P17_A)
    for order,labels in ROOT_CHOICES.items():
        assert witness[order]==set(labels),(order,witness[order],labels)

    # C=0; A=a; B=b; D,E are the roots of X^2-sX+p; F=froot.
    froot=-(a+2*b+5*s)/6
    roots={"C":sp.Integer(0),"A":a,"B":b,"F":froot}
    polynomial=sp.Poly(
        sp.expand(X*(X-a)*(X-b)**2*(X**2-s*X+p)**5*(X-froot)**6),
        X,
        domain="EX",
    )

    def hasse_evaluation(order,label):
        root=roots[label]
        h=sp.expand(sum(
            coefficient*comb(power[0],order)*X**(power[0]-order)
            for power,coefficient in polynomial.terms()
            if power[0]>=order
        ))
        return sp.cancel(h.subs(X,root))

    # The centroid condition is already built into froot. The forced
    # order-18 witness C gives a linear equation for p.
    h18c=sp.factor(hasse_evaluation(18,"C"))
    p_solutions=sp.solve(h18c,p)
    assert len(p_solutions)==1
    p_expr=sp.factor(p_solutions[0])

    evaluations={
        order:{label:hasse_evaluation(order,label) for label in labels}
        for order,labels in ROOT_CHOICES.items()
        if order!=18
    }
    checked=0
    for w17,w16,w15 in product(
        ROOT_CHOICES[17],ROOT_CHOICES[16],ROOT_CHOICES[15]
    ):
        equations=[]
        for order,label in ((17,w17),(16,w16),(15,w15)):
            expr=sp.factor(evaluations[order][label].subs(p,p_expr))
            primitive,degree=primitive_homogeneous_numerator(expr)
            assert degree==20-order,(order,label,degree)
            equations.append(primitive)

        basis=sp.groebner(
            equations,*VARIABLES,order="grevlex",domain=sp.QQ,method="f5b"
        )
        leading_monomials=[
            polynomial.LM(order=basis.order).exponents
            for polynomial in basis.polys
        ]
        assert basis.is_zero_dimensional,(w17,w16,w15)
        assert (3,0,0) in leading_monomials,(w17,w16,w15,leading_monomials)
        assert (0,5,0) in leading_monomials,(w17,w16,w15,leading_monomials)
        assert (0,0,10) in leading_monomials,(w17,w16,w15,leading_monomials)
        checked+=1

    assert checked==24
    print("PASS: all 24 witness assignments have homogeneous zero-dimensional")
    print("QQ Groebner ideals; each initial ideal contains a^3, b^5, s^10.")
    print("The only solution is a=b=s=0, hence p=froot=0 and all six roots coincide.")

if __name__=="__main__":main()
