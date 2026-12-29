# Degree 20: terminal-zero H3-unit branches, independent exact audit

**Result:** the terminal-zero residue calculations for the two degree-20 six-support H3-unit candidates are independently reproduced. The checker reconstructs the Taylor data from the normalized coefficient recurrence, certifies the required \(\mathbb F_{19^4}\) field, enumerates every admissible \(\mu_{16}\) tuple, applies the simple-root Hensel correction, and finds no second-order centroid survivors.

This closes the finite-arithmetic gap in the terminal-zero branch. It does **not** independently prove the Newton-polygon lemma that forces the terminal witness shift to be exactly zero, nor does it settle the two higher-degeneracy six-support cases or degree 20 as a whole.

## Supports and Taylor data

The two supports are
\[
A=(2,4,10,12,18,19),\qquad
B=(3,4,10,13,18,19).
\]
Write \(X_m=\theta_m-1\) for the five free witness deviations (in increasing support order, excluding 19). The normalized binomial-basis recurrence is
\[
b_0=1,\qquad
b_m=-\sum_{j<m}\binom mj b_j(1+X_m)^{m-j},
\]
and the order-one witness is normalized to \(\theta_{19}=1\). Define
\[
G=\frac{f(1)}{19},\qquad A_k=\frac{H_k f(1)}{19}\quad (2\le k\le4).
\]
The attached checker reconstructs these polynomials through total degree two directly from that recurrence.

For support A it verifies
\[
\nabla G=(9,11,17,17,3),\quad
A_2=16X_5+O(X^2),\quad
A_3(0)=1,\quad
\nabla A_3=(7,15,4,1,0),\quad A_4(0)=7.
\]
For support B it verifies
\[
\nabla G=(9,0,3,9,17),\quad
A_2=2X_5+O(X^2),\quad
A_3(0)=12,\quad
\nabla A_3=(14,0,5,2,0),\quad A_4(0)=3.
\]
In both cases every monomial of \(A_2\) contains \(X_5\). This divisibility is exact, not merely a Taylor observation: the recurrence at the terminal index \(18\), with \(X_5=0\), gives
\[
b_{18}=-\sum_{j<18}\binom{18}{j}b_j,
\]
so the sum defining \(A_2\) vanishes identically after setting \(X_5=0\). Its quotient by \(X_5\) has unit constant coefficient 16 in A and 2 in B.

## The terminal-zero valuation branch

Assume the Newton-polygon analysis has selected the branch in which the terminal shift has residue zero at the first scale \(v(t)=1/16\), so \(v(X_5)>1/16\) unless \(X_5=0\).

For \(X_5\ne0\), the common-root equation \(f(1+X_5)=0\) gives
\[
0=\frac{f(1+X_5)}{19X_5^3}
=\frac{A_2}{X_5}+A_3+A_4X_5+\cdots.
\]
The reduction of the right side is the sum of the unit constant of \(A_2/X_5\) and \(A_3(0)\): it is \(16+1=17\) in A, and \(2+12=14\) in B. Both are nonzero in \(\mathbb F_{19}\). Hence \(X_5=0\). Then \(A_2=0\) exactly, and the local root polynomial for the other four nonzero shifts has initial form
\[
P_0(Z)=g+LZ^{16}=g(1-Z^{16}),
\]
with \((g,L)=(1,18)\) in A and \((12,7)\) in B. Thus the nonzero scaled witness residues lie in \(\mu_{16}\); zero residue is an exact zero because \(P_0(0)=g\ne0\). Every root in \(\mu_{16}\) is simple, since
\[
P_0'(Z)=16LZ^{15}\ne0.
\]
Consequently two witness shifts with the same nonzero residue have the same actual Hensel lift.

The independent exact two-value restriction in size6_two_value.py says that the five support-index witnesses cannot all take values in \(\{1,x\}\). Since the terminal witness is exactly 1 and simple-root uniqueness identifies equal nonzero residues with equal lifts, the first four nonzero residue slots must contain at least two distinct elements of \(\mu_{16}\). Scaling \(t\) by a unit fixes the first nonzero residue to 1.

The centroid equation contributes the first-order constraint
\[
E\cdot r=0,
\]
where \(E=(9,11,17,17)\) in A and \(E=(9,0,3,9)\) in B, and \(r\in(\{0\}\cup\mu_{16})^4\) is the normalized four-tuple.

## Corrected second-order test

The recurrence-derived root-polynomial correction is
\[
P_1(Z)=B+h_4Z-(B+h_4+L)Z^{16}+LZ^{17},
\qquad B=\nabla A_3\cdot r,
\]
with \(h_4=A_4(0)\). The quadratic part of \(A_2\) vanishes on \(X_5=0\), so for every \(z\in\mu_{16}\),
\[
P_1(z)=(h_4+L)(z-1).
\]
The first correction to a simple root is therefore
\[
\delta(z)=-\frac{P_1(z)}{P_0'(z)}
=-\frac{h_4+L}{16L}\,z(z-1).
\]
For a zero coordinate the actual shift is exactly zero and its correction is zero.

The coefficient of \(t^2\) in \(G=0\) must consequently satisfy
\[
G_2(r)+\sum_{i=1}^{4}E_i\delta(r_i)=0,
\]
where \(G_2\) is the quadratic homogeneous part reconstructed from the recurrence. It is important to include the correction term: testing \(G_2(r)\) alone is not the correct second-order condition.

## Exact enumeration

The checker constructs
\[
K=\mathbb F_{19}[z]/(z^4+13z^2+18).
\]
A Rabin irreducibility check certifies that this is \(\mathbb F_{19^4}\). The power
\[
\zeta=z^{(19^4-1)/16}
\]
has exact order 16 (the script checks \(\zeta^{16}=1\) and \(\zeta^8=-1\)), so \(1,\zeta,\ldots,\zeta^{15}\) are all of \(\mu_{16}\).

It enumerates all \(17^4\) choices \(r_i\in\{0\}\cup\mu_{16}\), retaining only tuples whose first nonzero entry is 1, which have at least two distinct nonzero entries, and which satisfy \(E\cdot r=0\). The resulting counts are:

| Support | Admissible normalized tuples | Second-order survivors |
|---|---:|---:|
| A: (2,4,10,12,18,19) | 3 | 0 |
| B: (3,4,10,13,18,19) | 51 | 0 |

All arithmetic is exact in \(\mathbb F_{19^4}\). No floating-point computation or external package is used.

## Scope

Together with degree20-six-support-hensel-audit.py, this independently checks the finite-field and second-order calculations in both terminal regimes for the two H3-unit six-support cases. Their complete characteristic-zero exclusion still depends on the Newton-polygon, normalization, and Hensel-expansion lemmas that connect a hypothetical Casas–Alvero polynomial to these residue systems. The two higher-degeneracy supports
\[
(2,4,10,17,18,19),\qquad(4,10,16,17,18,19)
\]
remain separate open cases in the six-support attack. No degree-20 or full Casas–Alvero theorem is claimed.

Reproduce with:
~~~sh
python3 research/casas-alvero/degree20_six_support_terminal_zero_audit.py
~~~
