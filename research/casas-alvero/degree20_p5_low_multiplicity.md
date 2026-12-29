# Degree-20: the characteristic-five reduction when the chosen root has multiplicity at most five

**Result:** An exact finite-field classification of the degree-four reduction. It narrows the (p=5) branch to three explicit polynomials; it does not exclude any of them and does not solve degree 20.

## 1. Transfer to degree four

Take a hypothetical characteristic-zero degree-20 CA polynomial, translate a chosen root to (0), and scale by a nonzero root of least (5)-adic valuation so that all roots are integral and one root reduces to (1). The transfer lemma in Jandhyala, arXiv:2612.04894v1, Lemma 2.2, gives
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
The Hasse-CA property is equivalent to the three resultants (R_j=\operatorname{Res}_T(U,H_j)=0) for (j=1,2,3), because (U) and all (H_j) have fixed nonzero leading coefficients.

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
so the classification is exact, not merely a list of necessary candidates.

The computation is independently reproducible with [degree20_p5_low_multiplicity.py](degree20_p5_low_multiplicity.py), using exact arithmetic over (mathbb F_5).

## 3. Consequence for the remaining multiplicity cases

If the chosen characteristic-zero root has multiplicity at least six, its coefficients of (X^0,ldots,X^5) vanish exactly. Since only exponents divisible by five survive modulo five, (U) is divisible by (T^2), forcing (U=U_3). This is the (p=5) shape used in the existing multiplicity-six lifting checkpoint.

For multiplicity at most five, the reduction need only be divisible by (T). The two additional branches (U_1,U_2) are therefore possible and must be included in any complete low-multiplicity attack. The existing multiplicity-six label alphabet ({0,1,-1}) does not cover these branches: their nonzero residue roots include (2) or (3).

This identifies a concrete first step for the (M\le5) cases: enumerate witness assignments over the three exact residue polynomials above, with all original nonvanishing and centroid conditions retained, then combine the resulting necessary conditions with the independent (17)- and (19)-adic equations. A modular assignment is not a characteristic-zero example, and no exclusion of (M\le5) is claimed here.


## 4. Companion characteristic-two reduction

The same transfer lemma at (p=2), with (20=5\cdot4), gives
[
\bar f(X)=V(X^4),
]
where (V\in\overline{\mathbb F}_2[T]) is monic of degree five, Hasse-CA, and has roots (0,1). Write
[
V(T)=T^5+AT^4+BT^3+CT^2+DT,\qquad D=1+A+B+C.
]
Its Hasse derivatives are
[
H_1=T^4+BT^2+D,\
H_2=BT+C,\
H_3=B,\
H_4=T+A.
]
Since (H_3) is a constant and must share a root with (V), (B=0). Then (H_2=C) forces (C=0). The unique root of (H_4) is (T=A), and
[
V(A)=A^5+A\cdot A^4+(1+A)A=A(A+1),
]
so (A=0) or (A=1). Both cases satisfy the (H_1) condition:
[
V_0=T^5+T=T(T+1)^4,\
V_1=T^5+T^4=T^4(T+1).
]
The exhaustive eight-coefficient check is in [degree20_p2_low_multiplicity.py](degree20_p2_low_multiplicity.py).

Consequently the two possible reductions of (f) modulo two have root multiplicities
[
(4,16)\quad\text{or}\quad(16,4)
]
at the residue roots (0,1), respectively. If the chosen characteristic-zero root at zero has multiplicity (m\ge5), the first option is impossible because (\bar f) must be divisible by (X^m); only (V_1) remains. For (m\le4), both options remain.

## 5. Joint residue-fibre constraint

The (p=2) and (p=5) reductions give independent residue partitions of the same twenty roots (after choosing the corresponding prime ideals and normalizations in a common splitting field). For (p=2), the row sums are ((4,16)) or ((16,4)). For (p=5), the column sums are one of ((5,10,5)), ((5,5,10)), or ((10,5,5)). The joint counts therefore form a nonnegative (2\times3) integer matrix with those row and column sums. The cell corresponding to residue zero at both primes contains at least the chosen root's multiplicity (m).

This is a necessary compatibility condition on the joint residue fibres. It does not yet determine which actual root witnesses each derivative, and it does not by itself eliminate any of the low-multiplicity cases. A future combined sieve must retain root identities across the two prime ideals rather than merely intersecting the separate marginal counts.


There is one immediate consequence of the joint matrix. It has three positive column sums, so it has at least three nonzero cells. If it had exactly three, each column would have exactly one nonzero cell, and the first row sum would be a sum of whole column sums, hence divisible by five. But the first row sum is either four or sixteen, a contradiction. Thus at least four joint residue fibres are nonempty, giving at least four distinct characteristic-zero roots. This independently recovers the (r\ge4) consequence of Jandhyala's multiplicity bound (M\le6); it is not a stronger degree-20 exclusion.


## 6. The four-root case is forced to multiplicities (4,5,5,6)

The joint residue-fibre matrix from Section 5 gives a sharper consequence when the original polynomial has exactly four distinct roots. There are at least four nonempty cells, so exactly four cells are nonempty and each contains exactly one original root. Its positive entry is therefore that root's multiplicity.

Up to swapping the two rows and permuting the two columns of sum five, the row sums are (4,16) and the column sums are (5,10,5). Four positive cells across three nonempty columns means exactly one column is split between the two rows.

- If a column of sum five is split, the row of sum four must receive four from that column and the other row receives one; the whole columns of sums five and ten must both lie in the row of sum sixteen. This gives cell entries (4,1,5,10), which is impossible under Jandhyala's maximum-multiplicity bound M≤6.
- Therefore the column of sum ten must be split. The two whole columns of sum five lie in the row of sum sixteen, and the split column contributes four to the row of sum four and six to the row of sum sixteen. The four cell entries are exactly (4,6,5,5).

Thus a degree-20 CA counterexample with exactly four distinct roots, if one exists under the known M≤6 bound, must have root multiplicity multiset
\[
\boxed{\{4,5,5,6\}.}
\]
In particular the M≤5 branch cannot have exactly four roots, recovering the elementary Hasse-derivative argument in [degree20_frontier_audit.md](degree20_frontier_audit.md). The pattern above is only the conditional output of the joint-fibre count before using the independent degree-20 $p=19$ obstruction. By [the all-support prime-plus-one proposition](degree20-linear-coefficient-obstruction.md), the coefficient of $X$ in a centered degree-20 CA polynomial is nonzero. The centroid is a root (it is the unique root of the derivative of order 19), so this coefficient makes the centroid root simple. The multiset $(4,5,5,6)$ has no simple root and is therefore impossible. Hence the four-distinct-root case is excluded altogether.
