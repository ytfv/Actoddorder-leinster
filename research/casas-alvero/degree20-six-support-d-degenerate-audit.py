#!/usr/bin/env python3
"""Exact F_19 audit of three degenerate subbranches in degree-20 support D.

This is a finite-field necessary-condition audit only. It assumes the
c=1 initial-form chart recorded in degree20_six_support_checkpoint.md and
the equations P(r)=0 and (b-1)^2 Q(b)=0. It excludes:
  (i) d=0, e!=0, b!=1;
  (ii) e=0, d!=0, b!=1;
  (iii) d=e=0, b!=1.
The b=1 and c=0 charts, and the p-adic passage to these initial forms,
remain open. No degree-20 or full conjecture theorem is claimed.
"""
import sympy as sp

p = 19
b, d, e, Avar = sp.symbols("b d e A")


def Pfun(x, A, B):
    return (-16 - A - B) * x**17 + 15*x**3 + x**2 + A*x + B


def Qfun(x, A, B):
    return 15*(10*x + 18*x**2 + 11*x**3) + (2 + 15*x + 14*x**2) + 6*A*x + 2*B


def poly(expr, var):
    return sp.Poly(sp.expand(expr), var, modulus=p)


def gcd(*polys):
    out = polys[0]
    for q in polys[1:]:
        out = sp.gcd(out, q)
    return out.monic()


def resultant_poly(f, g_expr, eliminate, remaining):
    return sp.Poly(sp.resultant(f.as_expr(), sp.expand(g_expr), eliminate),
                   remaining, modulus=p)


def assert_constant_one(q, label):
    assert q.degree() == 0 and int(q.LC()) % p == 1, (label, q)


# (i) d=0, e!=0. Q=0 determines B as a polynomial in b.
B_b = 3*(b - 7)*(b**2 + 4*b - 9)
B_e = 2*e**3 + 13*e**2
assert poly(Qfun(b, 0, B_b), b).is_zero

P_b = poly(Pfun(b, 0, B_b), b)
P_a = poly(Pfun(2*b - 1, 0, B_b), b)
G_ab = sp.gcd(P_b, P_a).monic()
factor_b1 = poly(b - 1, b)
H_b, rem = sp.div(G_ab, factor_b1)
assert rem.is_zero and H_b.degree() == 17
assert G_ab.degree() == 18

P_e = poly(Pfun(e, 0, B_e), e)
e_exception = poly(e**2*(e - 1), e)
H_e, rem = sp.div(P_e, e_exception)
assert rem.is_zero and H_e.degree() == 17

# If e!=0,1 then H_e(e)=0. Eliminate e from H_e(e)=0 and
# B_b(b)-B_e(e)=0. The resultant is coprime to H_b(b).
R_e = resultant_poly(H_e, B_b - B_e, e, b)
assert R_e.degree() == 51
assert_constant_one(sp.gcd(H_b, R_e), "d=0,e!=0,1 resultant/H_b")

# If e=1 then B=15, incompatible with H_b=0.
g_e1 = sp.gcd(H_b, poly(B_b - 15, b)).monic()
assert_constant_one(g_e1, "d=0,e=1")

# b=0 forces B=18. The zero b-coordinate is not required to be a
# root of P; instead a=-1 and c=1 are nonzero, and the other nonzero
# coordinate e would have to satisfy both P(e)=0 and B_e=18.
assert int(poly(B_b, b).eval(0)) % p == 18
P_e_B18 = poly(Pfun(e, 0, 18), e)
B_e_minus_18 = poly(B_e - 18, e)
assert_constant_one(sp.gcd(P_e_B18, B_e_minus_18), "d=0,b=0")
# a=0 means 2b-1=0, hence b=10. Then Q forces B=1; no e
# simultaneously satisfies B_e=1 and P(e;A=0,B=1)=0.
P_e_B1 = poly(Pfun(e, 0, 1), e)
B_e_minus_1 = poly(B_e - 1, e)
assert_constant_one(sp.gcd(P_e_B1, B_e_minus_1), "d=0,b=10")

# (ii) e=0, d!=0. Q=0 determines A=A_num/b for b!=0.
A_d = 2*d**2 + 15*d
A_num = (b - 7)*(b**2 + 4*b - 9)
A_of_b = A_num / b
assert sp.cancel(b * Qfun(b, A_of_b, 0)) == 0

# Eliminate d from P(d; A=2d^2+15d, B=0)=0 and A_d=A.
P_d = poly(Pfun(d, A_d, 0), d)
R_A = resultant_poly(P_d, A_d - Avar, d, Avar)
assert R_A.degree() == 19
R_A_b_expr = sp.cancel(R_A.as_expr().subs(Avar, A_of_b) * b**19)
R_A_b = poly(R_A_b_expr, b)
assert R_A_b.degree() == 57

P_b_clear = poly(Pfun(b, A_of_b, 0), b)
P_a_clear = poly(sp.cancel(b * Pfun(2*b - 1, A_of_b, 0)), b)
G_e0d = sp.gcd(P_b_clear, P_a_clear).monic()
assert G_e0d.degree() == 17
assert_constant_one(sp.gcd(G_e0d, R_A_b), "e=0,d!=0 resultant/gcd")

# b=0 is excluded directly by Q(0,A,0)=2. At b=10, the resultant
# required by existence of d is nonzero.
assert int(poly(Qfun(0, 0, 0), b).eval(0)) % p == 2
assert int(R_A_b.eval(10)) % p == 12

# (iii) d=e=0. The gcd of the two root conditions and Q is 1.
P00_b = poly(Pfun(b, 0, 0), b)
P00_a = poly(Pfun(2*b - 1, 0, 0), b)
Q00_b = poly(Qfun(b, 0, 0), b)
assert_constant_one(gcd(P00_b, P00_a, Q00_b), "d=e=0 common root")
assert int(Q00_b.eval(0)) % p == 2
assert int(P00_b.eval(10)) % p == 1

print("d=0, e!=0, b!=1: excluded by degree-51 resultant and edge checks.")
print("e=0, d!=0, b!=1: excluded by degree-19 resultant (degree-57 substitution).")
print("d=e=0, b!=1: excluded by a unit polynomial gcd in F_19[b].")
print("All calculations are exact over F_19.")
print("Still open here: b=1, the c=0 chart, and the valuation/initial-form bridge.")
