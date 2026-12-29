#!/usr/bin/env python3
"""
Exact F_19 certificate for the nonzero-active branch of degree-20 M=5,
r=6, p=19 centroid mask J=467.

Scope: assumes the three active witnesses y_8,y_10,y_18 have the
same nonzero outer phase. It does NOT treat the c_0=0 all-zero-active
branch (where a deeper root may occur).
Requires SymPy.
"""
from math import comb
import sympy as sp

p = 19
x, u, v, w, t, G = sp.symbols("x u v w t G")
vars5 = (x, u, v, w, t)
J = {5, 6, 9, 11, 12, 13}
F = {7, 8, 10, 14, 15, 16, 17, 18}
alpha = {7:x, 8:sp.Integer(1), 10:sp.Integer(1),
         14:u, 15:v, 16:w, 17:t, 18:sp.Integer(1)}

def red(expr, gens):
    return sp.Poly(expr, *gens, modulus=p).as_expr()

def binom(n,k):
    return comb(n,k) if 0 <= k <= n else 0

z = sp.symbols("z")
H0 = z + 13 - 14*z**14
Hp = sp.diff(H0, z)
PH = sp.Poly(H0, z, modulus=p)
PD = sp.Poly(Hp, z, modulus=p)
assert sp.gcd(PH, PD).degree() == 0
assert int(PH.eval(0)) % p == 13
assert int(PH.eval(1)) % p == 0
assert PD.eval(1) % p == 14

# Exact F_19^15 root representatives from the existing r=6 phase census.
# Algebra: F_19[U,V]/(h3(U),h5(V)), with h3=U^3-U^2+8U+7
# and h5=V^5+2V^3+7V^2-V-2.
h3 = [7,8,18]
h5 = [17,18,7,2,0]
assert sp.Poly(z**3-z**2+8*z+7, z, modulus=p).is_irreducible
assert sp.Poly(z**5+2*z**3+7*z**2-z-2, z, modulus=p).is_irreducible
root_vectors = [
    [1,0,0,0,0,0,0],
    [0,1,0,0,0,0,0],
    [9,10,10,0,0,0,0],
    [11,8,9,0,0,0,0],
    [0,0,0,1,0,0,0],
    [10,0,0,16,18,18,8],
    [7,0,0,13,0,11,10],
    [12,0,0,6,1,18,11],
    [9,0,0,2,0,10,9],
    [6,0,0,5,18,1,13],
    [4,0,0,7,9,5,2],
    [13,0,0,2,4,1,7],
    [5,0,0,6,9,13,14],
    [8,0,0,18,17,18,2],
]
def embed(r):
    a = [0]*15
    a[0], a[5], a[10] = r[0], r[1], r[2]
    for j in range(1,5):
        a[j] = r[j+2]
    return tuple(a)
zero15 = (0,)*15
one15 = embed([1,0,0,0,0,0,0])
def add15(a,b):
    return tuple((a[i]+b[i]) % p for i in range(15))
def scale15(a,c):
    return tuple((c*v) % p for v in a)
def mul15(a,b):
    table = [[0]*9 for _ in range(5)]
    for i in range(3):
        for j in range(5):
            for k in range(3):
                for ell in range(5):
                    table[i+k][j+ell] = (
                        table[i+k][j+ell] + a[5*i+j]*b[5*k+ell]
                    ) % p
    for i in range(4,2,-1):
        for j in range(9):
            c = table[i][j]
            for k in range(3):
                table[i-3+k][j] = (table[i-3+k][j]-c*h3[k]) % p
    for i in range(3):
        for j in range(8,4,-1):
            c = table[i][j]
            for k in range(5):
                table[i][j-5+k] = (table[i][j-5+k]-c*h5[k]) % p
    return tuple(table[i][j] for i in range(3) for j in range(5))
def pow15(a,n):
    r = one15
    while n:
        if n & 1:
            r = mul15(r,a)
        a = mul15(a,a)
        n >>= 1
    return r
phase_roots = [embed(r) for r in root_vectors]
def H0_eval(a):
    return add15(add15(a,embed([13,0,0,0,0,0,0])),
                 scale15(pow15(a,14),-14))
assert len(set(phase_roots)) == 14
assert all(H0_eval(a) == zero15 for a in phase_roots)
phase_solutions = [
    (a,b,c) for a in phase_roots for b in phase_roots for c in phase_roots
    if add15(add15(scale15(a,2),scale15(b,4)),scale15(c,13)) == zero15
]
assert len(phase_solutions) == 14
assert all(a == b == c for a,b,c in phase_solutions)

# H_1(Z)=G(1-Z^14)+14 Z^14(Z-1), since lambda=0.
# For alpha in H0^{-1}(0), a(alpha)=-H1(alpha)/H0'(alpha).
# Interpolate a(0)=0 as well, since zero phase means exact root 0.
invHp = sp.invert(PD, PH)
invZ = sp.invert(sp.Poly(z, z, modulus=p), PH)
qG = sp.rem(-sp.Poly(1-z**14, z, modulus=p)*invHp*invZ, PH)
qC = sp.rem(-sp.Poly(14*z**14*(z-1), z, modulus=p)*invHp*invZ, PH)
a_digit = {}
for i in (7, 14, 15, 16, 17):
    ai = alpha[i]
    a_digit[i] = red(ai*(G*qG.as_expr().subs(z,ai) +
                         qC.as_expr().subs(z,ai)), (*vars5,G))
# q=y_8 and the simple common phase force y_8=y_10=y_18=q exactly.
for i in (8,10,18):
    a_digit[i] = sp.Integer(0)

# Coefficient recurrence b_i(q)=b_i^[0]+q b_i^[1]+q^2 b_i^[2]+...
b0 = {20:1, 19:(-1) % p}
for i in range(18,4,-1):
    yi = 1 if i in J else 0
    b0[i] = (-sum(binom(20-i,j-i)*b0[j]*(yi**(j-i))
                  for j in range(i+1,21))) % p

b1 = {20:0, 19:0}
for i in range(18,4,-1):
    if i in J:
        b1[i] = red(-sum(binom(20-i,j-i)*b1[j]
                         for j in range(i+1,21)), (*vars5,G))
    else:
        b1[i] = red(-(20-i)*b0[i+1]*alpha[i], (*vars5,G))

b2 = {20:0, 19:0}
for i in range(18,4,-1):
    if i in J:
        b2[i] = red(-sum(binom(20-i,j-i)*b2[j]
                         for j in range(i+1,21)), (*vars5,G))
    else:
        b2[i] = red(
            -(20-i)*(b0[i+1]*a_digit[i] + b1[i+1]*alpha[i])
            - binom(20-i,2)*b0[i+2]*alpha[i]**2,
            (*vars5,G)
        )

A = {i:(binom(20,i)//19) % p for i in range(5,19)}
assert all(binom(20,i) % 19 == 0 for i in range(5,19))

# The q^0 constant coefficient of P is c0=13. Its q^1 coefficient
# gamma equals A5*b5^[2]/(A6*b6^[0])-c0*b6^[1]/b6^[0].
c0 = 13
den_inv = pow((A[6]*b0[6]) % p, -1, p)
assert (A[5]*b1[5]*den_inv) % p == c0
assert b0[7] % p == 0  # lambda=A7*b7^[0]/(A6*b6^[0])=0
gamma_from_recurrence = red(
    (A[5]*b2[5] - c0*A[6]*b1[6])*den_inv, (*vars5,G)
)
K = sp.Poly(z*H0, z, modulus=p).as_expr()
groebner = sp.groebner([K.subs(z,s) for s in vars5],
                       *vars5, G, modulus=p, order="lex")
gamma = red(gamma_from_recurrence.subs(G,0), vars5)
assert red(gamma_from_recurrence-gamma, (*vars5,G)) == 0
assert red(gamma - (14*x + 12*x**2 + 7 + 10*t + 14*t**2), vars5) == 0

b2_forced = {i:red(sp.sympify(expr).subs(G,gamma), vars5)
             for i,expr in b2.items()}
E2 = red(sum(A[i]*b2_forced[i] for i in range(5,19)), vars5)
E2_reduced = red(groebner.reduce(E2)[1], vars5)
expected = 7*x**2 + 5*x + 18*t**2 + 2*t + 8
assert E2_reduced == red(expected, vars5)

# Eliminate t from E2=0 and K(t)=0; compare the resultant with K(x).
y = sp.symbols("y")
R = 7*x**2 + 5*x + 18*y**2 + 2*y + 8
Kx = sp.Poly(K.subs(z,x), x, modulus=p)
Ky = sp.Poly(K.subs(z,y), y, modulus=p)
Res = sp.Poly(sp.resultant(Ky.as_expr(), R, y), x, modulus=p)
gcd_poly = sp.gcd(Kx, Res)
res_coeffs_desc = [int(c) % p for c in Res.all_coeffs()]
assert Res.degree() == 30
assert gcd_poly.degree() == 0
assert res_coeffs_desc == [
    6,10,9,18,2,10,1,8,1,1,10,0,10,10,13,0,
    16,18,7,1,16,13,0,12,11,18,9,2,11,14,16
]

print("mask=467; J={5,6,9,11,12,13}; F={7,8,10,14,15,16,17,18}")
print("H0 factorization:", sp.factor(H0, modulus=p))
print("F_19^15 phase roots checked:", len(phase_roots),
      "; E1 active triples:", len(phase_solutions),
      "; all diagonal:", all(a == b == c for a,b,c in phase_solutions))
print("gamma =", gamma)
print("E2 mod <K(x),K(u),K(v),K(w),K(t)> =", E2_reduced)
print("Res_t(K(t), R(x,t)) coefficient vector, descending =", res_coeffs_desc)
print("gcd(K(x), Res_t(K(t),R(x,t))) =", gcd_poly.as_expr())
print("CERTIFIED: no solution in this nonzero-active branch.")
print("NOT CERTIFIED: the c0=0 all-zero-active/deeper-root branch.")
