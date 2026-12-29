# Degree-20: the characteristic-five reduction when the chosen root has multiplicity at most five

**Result:** An exact finite-field classification of the degree-four reduction. It narrows the (p=5) branch to three explicit polynomials; it does not exclude any of them and does not solve degree 20.

## 1. Transfer to degree four

Take a hypothetical characteristic-zero degree-20 CA polynomial, translate a chosen root to (0), and scale by a nonzero root of least (5)-adic valuation so that all roots are integral and one root reduces to (1). The transfer lemma in Jandhyala, Hexagon preprint 2612.04894v1, Lemma 2.2 (20 December 2026), gives
[
\bar f(X)=U(X^5),
]
where (U\in\overline{\mathbb F}_5[T]) is monic of degree four, is Hasse-CA, and has the distinct roots (0) and (1).

Since (U(0)=U(1)=0), write
[
U(T)=T^4+AT^3+BT^2+CT,\qquad C=-1-A-B.
]
The Hasse derivatives (ordinary derivatives divided by (j!), valid for (j=1,2,3) in characteristic five) are
[
H_1=4T^3+3AT^2+2BT+C,\
H_2=T^2+3AT+B,\
H_3=4T+A.
]
The Hasse-CA property is equivalent to the three resultants
[
R_j=\operatorname{Res}_T(U,H_j)=0\quad(j=1,2,3),
]
because (U) and all (H_j) have fixed nonzero leading coefficients.

## 2. Exact elimination

Reducing the resultants modulo five gives
[
\begin{aligned}
R_1={}&-A^6+2A^5B+2A^5-2A^4B^2+A^4B+A^3B^3+A^3\
&+A^2B^4-A^2B^3+A^2B^2+2A^2B-2A^2-AB^4\
&+2AB^2-2AB+2A+B^5-2B^3-2B^2+2B-2,\\
R_2={}&-2A^4B-2A^3B^2-2A^3B-A^2B^3+A^2B^2+A^2B\
&+AB^3-2AB^2+2AB+B^3+2B^2+B,\\
R_3={}&2A^4+A^2B-A^2-AB-A.
\end{aligned}
]
A lexicographic Gröbner basis of ((R_1,R_2,R_3)\subset\mathbb F_5[A,B]), with (A>B), is
[
\begin{aligned}
G_1={}&A^3+AB^2-2AB+2A-2B^3-2B^2+2B+2,\\
G_2={}&A^2B^2-2B^4+B^3-2B^2,\\
G_3={}&AB^3+AB^2-B^4-2B^3-B^2,\\
G_4={}&B^5-2B^4-2B^3+B^2
       =B^2(B+1)^3.
\end{aligned}
]
Thus (B=0) or (B=-1).

- If (B=0), (G_1=A^3+2A+2=(A-1)^2(A-3)), so (A=1) or (A=3).
- If (B=-1), (G_2=A^2), so (A=0).

Substituting (C=-1-A-B) gives exactly three possibilities:
[
\boxed{
U_1=T(T-1)^2(T-2),\quad
U_2=T(T-1)(T-3)^2,\quad
U_3=T^2(T-1)(T+1).
}
]
Each really is Hasse-CA over (mathbb F_5). The gcds with (H_1,H_2,H_3), respectively, are
[
\begin{array}{c|ccc}
& H_1&H_2&H_3\\\hline
U_1&T-1&T(T-2)&T-1\\
U_2&T+2&T(T-1)&T+2\\
U_3&T&T^2-1&T
\end{array}
]
and so the classification is exact, not merely a list of necessary candidates.

Equivalently, the possible residue witnesses for the three nontrivial Hasse orders are:

| Residue polynomial | (H_1)-witness | (H_2)-witness | (H_3)-witness |
|---|---:|---:|---:|
| (U_1) | (1) | (0) or (2) | (1) |
| (U_2) | (3) | (0) or (1) | (3) |
| (U_3) | (0) | (1) or (-1) | (0) |

These choices are exactly the roots of the monic gcds in the table above. The verifier now checks equality with each listed gcd, not just that its degree is positive. This is the residue-level witness data to retain when building the later (17)- and (19)-adic constraints.

The computation is independently reproducible with [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py), using exact arithmetic over (mathbb F_5).

## 3. Consequence for the remaining multiplicity cases

If the chosen characteristic-zero root has multiplicity at least six, its coefficients of (X^0,ldots,X^5) vanish exactly. Since only exponents divisible by five survive modulo five, (U) is divisible by (T^2), forcing (U=U_3). This is the (p=5) shape used in the existing multiplicity-six lifting checkpoint.

For multiplicity at most five, the reduction need only be divisible by (T). The two additional branches (U_1,U_2) are therefore possible and must be included in any complete low-multiplicity attack. The existing multiplicity-six label alphabet ({0,1,-1}) does not cover these branches: their nonzero residue roots include (2) or (3).

This identifies a concrete first step for the (M\le5) cases: enumerate witness assignments over the three exact residue polynomials above, with all original nonvanishing and centroid conditions retained, then combine the resulting necessary conditions with the independent (17)- and (19)-adic equations. A modular assignment is not a characteristic-zero example, and no exclusion of (M\le5) is claimed here.
