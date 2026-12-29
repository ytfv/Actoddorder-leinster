# Degree five: an exact elimination proof

**Status:** a characteristic-zero proof in the centred monic normal form, using explicit resultant identities and a short Bézout certificate. This argument is not yet formalised in Lean. It is a low-degree checkpoint only; it does not advance the unrestricted degree-20 or general-degree conclusion.

## 1. Normal form and resultant equations

After dividing by the leading coefficient and translating the common root of the fourth Hasse derivative to (0), a degree-five Casas–Alvero polynomial has the form
[
P(x)=x^5+a_3x^3+a_2x^2+a_1x.
]
The relevant Hasse derivatives are
[
D^{[1]}P=5x^4+3a_3x^2+2a_2x+a_1,quad
D^{[2]}P=10x^3+3a_3x+a_2,quad
D^{[3]}P=10x^2+a_3.
]
A common root for each order implies that each corresponding resultant vanishes. Direct determinant expansion gives
[
R_1=a_1^2F_1,qquad R_2=a_2F_2,qquad R_3=a_3F_3,
]
where
[
egin{aligned}
F_1={}&256a_1^3-128a_1^2a_3^2+144a_1a_2^2a_3+16a_1a_3^4
       -27a_2^4-4a_2^2a_3^3,\
F_2={}&10000a_1^3-4200a_1^2a_3^2+4320a_1a_2^2a_3+441a_1a_3^4
       -729a_2^4-98a_2^2a_3^3,\
F_3={}&10000a_1^2-1800a_1a_3^2+1000a_2^2a_3+81a_3^4.
end{aligned}
]
We prove that (R_1=R_2=R_3=0) forces (a_1=a_2=a_3=0) over every characteristic-zero field.

## 2. Coordinate-zero cases

If at least two of (a_1,a_2,a_3) vanish, the remaining resultant is respectively
[
R_3=81a_3^5,qquad R_2=-729a_2^5,qquad R_1=256a_1^5,
]
so the remaining coordinate vanishes as well.

Suppose exactly one coordinate vanishes.

* If (a_1=0) and (a_2a_3
e0), the equations (R_2=R_3=0), after dividing by nonzero factors, give
  [
  729a_2^2+98a_3^3=0,qquad 1000a_2^2+81a_3^3=0.
  ]
  The determinant (729cdot81-98cdot1000=-38951) is nonzero, a contradiction.

* If (a_2=0) and (a_1a_3
e0), put (u=a_1/a_3^2). The equations (R_1=R_3=0) give
  [
  16u^2-8u+1=(4u-1)^2=0,qquad
  10000u^2-1800u+81=0.
  ]
  The first gives (u=1/4); the left side of the second is then (256), a contradiction.

* If (a_3=0) and (a_1a_2
e0), the equations (R_1=R_2=0) give
  [
  256a_1^3-27a_2^4=0,qquad
  10000a_1^3-729a_2^4=0.
  ]
  Their coefficient determinant is
  (256(-729)-(-27)10000=83376
e0), again a contradiction.

Thus a nonzero solution, if it existed, would have all three coordinates nonzero.

## 3. The all-nonzero case

Assume (a_1a_2a_3
e0), and set
[
u=rac{a_1}{a_3^2},qquad v=rac{a_2^2}{a_3^3}.
]
Dividing (F_1,F_2,F_3) by the appropriate nonzero powers of (a_3), we obtain
[
egin{aligned}
A(u,v)&=256u^3-128u^2+144uv+16u-27v^2-4v=0,\
B(u,v)&=10000u^3-4200u^2+4320uv+441u-729v^2-98v=0,\
C(u,v)&=10000u^2-1800u+1000v+81=0.
end{aligned}
]
Subtracting (27A) from (B) eliminates (v^2):
[
3088u^3-744u^2+432uv+9u+10v=0.
]
The equation (C=0) gives
[
v=-10u^2+rac95u-rac{81}{1000}.
]
Substitution into the preceding equation and into (A=0), respectively, yields
[
C_0(u):=616000u^3+33200u^2+3996u+405=0
]
and
[
(100u+7)^2Q(u)=0,qquad
Q(u):=270000u^2-16600u-2997.
]
If (100u+7=0), then (C_0(u)=9584/125
e0), impossible. If (Q(u)=0), use the following exact Bézout identity:
[
egin{aligned}
&125(4675711500u-654651661)C_0(u)\
&quad -(1333443650000u^2-32847446600u+11369542617)Q(u)\
&=932778885024.
end{aligned}
]
The right-hand side is a nonzero integer, hence nonzero in characteristic zero. It cannot equal the left-hand side if both (C_0(u)) and (Q(u)) vanish. This excludes the all-nonzero case.

Therefore the only common zero of the three resultants is ((a_1,a_2,a_3)=(0,0,0)), and the centred polynomial is (x^5).

## 4. Return to the Casas–Alvero statement

For a monic degree-five polynomial, the fourth Hasse derivative is linear. Its common root with the polynomial can be translated to (0); the translated polynomial is therefore in the centred form above. The common-root conditions for derivative orders (1,2,3) force (R_1=R_2=R_3=0), so the centred polynomial is (x^5). Undoing the translation and the initial scalar normalization gives (P(x)=c(x-a)^5).

The computation is entirely in characteristic zero. The resultant factorisations can be checked by expanding the Sylvester determinants, and the final elimination step is certified by the displayed Bézout identity. A next formalisation step is to encode the resultant identities and this Bézout certificate in Lean, then replace this standalone proof note with a checked theorem.
