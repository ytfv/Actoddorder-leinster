# Independent Hensel correction audit for the nine degree-20 H2-unit supports

**Result:** all nine supports with \(H_2(1)/19\ne0\) in the degree-20 support-size-six census are excluded by a corrected \(19\)-adic Hensel calculation. This closes the earlier raw-Taylor gap for these nine cases. It does not resolve the four remaining hard supports, the full degree-20 case, or the unrestricted Casas–Alvero conjecture.

The exact checker is [degree20_six_support_h2unit_hensel_audit.py](degree20_six_support_h2unit_hensel_audit.py). It uses only Python's standard library and verifies the defining degree-eight finite field, all projective \(\mu_{17}\)-residue assignments, the corrected quadratic equations, and the exceptional cubic equations.

## 1. Local setup

Let \(S\) be one of the nine supports listed below, and write \(U=S\setminus\{19\}=(m_1,\ldots,m_5)\) in increasing order. With \(X_i=w_{m_i}-1\), use normalized coefficients \(c_m=a_m/\binom{20}{m}\). The derivative-witness recurrence and the derivative-one normalization \(w_{19}=1\) give
\[
c_0=1,\qquad
c_m=-\sum_{\substack{j<m\\j\in S\cup\{0\}}}
\binom mj c_j(1+X_m)^{m-j},
\qquad
c_{19}=-1-\sum_{m\in U}\binom{19}{m}c_m.
\]
Consequently
\[
G(X)=\frac{f(1)}{19}
=-1+\sum_{m\in U}
\frac{\binom{20}{m}-20\binom{19}{m}}{19}\,c_m
\]
is an exact polynomial with integer coefficients. Put
\[
A_k(X)=\frac{f^{[k]}(1)}{19}\quad (2\le k\le18),
\]
where \(f^{[k]}\) denotes the \(k\)-th Hasse derivative. The checker reconstructs \(G\) through total degree three and \(A_2,A_3\) through the degrees needed below.

The existing \(p=19\) root-fibre argument gives
\[
\bar f(X)=X(X-1)^{19}.
\]
The derivative-one witness has been scaled to \(1\), so \(f(1)=f'(1)=0\) exactly. For each of the nine supports, \(h=A_2(0)\) is a nonzero residue modulo \(19\). Also \(f^{[19]}(1)=20\) and \(f^{[20]}(1)=1\). Thus
\[
f(1+T)=T^2\bigl(
19A_2+19A_3T+\cdots+19A_{18}T^{16}
+20T^{17}+T^{18}
\bigr).
\]
The Newton polygon of the parenthesized polynomial has a segment of horizontal length \(17\) and slope \(-1/17\). It follows that the seventeen non-double roots reducing to \(1\) have shifts of valuation \(1/17\); the remaining root in that residue fibre is the exact double root \(T=0\). The first-order polynomial after scaling a bulk shift is \(h(1-z^{17})\), whose seventeen roots are simple. Hence each witness shift has residue either \(0\) (the exact root \(1\)) or an element of \(\mu_{17}\), and equal nonzero residues represent the same lifted root.

The independent exact certificate [size6_two_value.py](size6_two_value.py) excludes every assignment in which the five support-index witnesses take values in \(\{1,x\}\). Therefore at least two distinct nonzero \(\mu_{17}\)-residues must occur. Since simultaneous multiplication by an element of \(\mu_{17}\) preserves the equations, the checker normalizes the first nonzero residue to \(1\).

## 2. The missing Hensel correction

Set \(R(T)=f(1+T)/T^2\), choose one bulk root shift \(t\), and put
\[
\kappa(t)=\frac{t^{17}}{19},\qquad
\kappa_0=-\frac{h}{20}\pmod{19}.
\]
Write the five shifts as
\[
X_i=t r_i+t^2\delta(r_i)+O(t^3),
\qquad r_i\in\{0\}\cup\mu_{17}.
\]
For the normalized pivot \(r_i=1\), expand \(R(tz)/19\) to first order in \(t\). If \(L=\nabla A_2(0)\cdot r\) and \(a=A_3(0)\), the leading polynomial and its next coefficient are
\[
P_0(z)=h+20\kappa_0z^{17}=h(1-z^{17}),
\]
\[
P_1(z)=L+az+20\kappa_1z^{17}+\kappa_0z^{18}.
\]
The pivot is an exact root at \(z=1\), so \(P_1(1)=0\) and
\(20\kappa_1=-L-a-\kappa_0\). For \(z\in\mu_{17}\) this simplifies to
\[
P_1(z)=(a+\kappa_0)(z-1).
\]
Since \(P_0'(z)=-17hz^{16}\), the simple-root correction is
\[
\boxed{\displaystyle
\delta(z)=-\frac{P_1(z)}{P_0'(z)}
=\gamma z(z-1),\qquad
\gamma=\frac{a+\kappa_0}{17h}\pmod{19}.}
\]
This is the term omitted by the older exploratory raw-Taylor script.

Write
\[
G(X)=E\cdot X+Q_G(X)+C_G(X)+O(X^4),
\]
with \(Q_G\) and \(C_G\) homogeneous of degrees two and three. The coefficient of \(t\) gives \(E\cdot r=0\), the already established first-order filter. The coefficient of \(t^2\) is
\[
Q_G(r)+E\cdot\delta(r)=0.
\]
Using \(\delta(r_i)=\gamma r_i(r_i-1)\) and \(E\cdot r=0\), the corrected second-order condition is
\[
\boxed{\displaystyle
Q_G(r)+\gamma\sum_{i=1}^{5}E_i r_i^2=0.}
\]
The checker enumerates all projective \(r\in(\{0\}\cup\mu_{17})^5\) with at least two distinct nonzero entries and \(E\cdot r=0\). Its exact counts are:

| Support \(S\) | \(h=A_2(0)\) | \(a=A_3(0)\) | \(\gamma\) | First-order patterns | Corrected quadratic survivors |
|---|---:|---:|---:|---:|---:|
| \((2,3,4,10,12,19)\) | 4 | 13 | 6 | 336 | 16 |
| \((3,4,5,10,13,19)\) | 4 | 1 | 17 | 16 | 0 |
| \((3,4,10,12,15,19)\) | 1 | 4 | 8 | 16 | 0 |
| \((3,6,10,16,17,19)\) | 14 | 0 | 10 | 16 | 0 |
| \((3,7,9,10,16,19)\) | 18 | 6 | 13 | 336 | 0 |
| \((6,10,15,16,17,19)\) | 18 | 0 | 10 | 336 | 16 |
| \((7,8,10,16,17,19)\) | 11 | 0 | 10 | 336 | 0 |
| \((9,10,15,16,17,19)\) | 16 | 0 | 10 | 336 | 0 |
| \((10,12,13,16,17,19)\) | 1 | 0 | 10 | 336 | 0 |

Thus seven supports are excluded at corrected second order.

## 3. The two cubic leftovers

For \(S_1=(2,3,4,10,12,19)\), the sixteen corrected-quadratic patterns are exactly
\[
r=(0,1,z,0,0),\qquad z\in\mu_{17}\setminus\{1\}.
\]
The gradient \(E\) is supported on coordinates \(1,4,5\), all of which are exact zero shifts in these patterns. The quadratic polynomial \(Q_G\) depends only on those same coordinates. Consequently both the term \(E\cdot\epsilon\) from the next root correction and the directional term \(DQ_G(r)\cdot\delta(r)\) vanish in the coefficient of \(t^3\). The remaining cubic restriction is
\[
C_G(0,1,z,0,0)=z^3+16z=z(z^2-3)\ne0.
\]
Indeed \(z^2\in\mu_{17}\cap\mathbb F_{19}^{\times}=\{1\}\) would be necessary if \(z^2=3\), which is impossible.

For \(S_{11}=(6,10,15,16,17,19)\), the sixteen patterns are exactly
\[
r=(0,0,0,1,z),\qquad z\in\mu_{17}\setminus\{1\}.
\]
Here \(E\) is supported on the first two coordinates and \(Q_G\) depends only on the first three; all those coordinates are exact zero shifts. The cubic restriction is simply
\[
C_G(0,0,0,1,z)=14\ne0.
\]
Thus the cubic equation also fails in every one of these patterns.

The exact script asserts the two pattern descriptions, the vanishing of all potentially omitted correction terms, and every nonzero cubic residue. It constructs \(\mathbb F_{19^8}\) from an explicitly tested irreducible polynomial and uses exact finite-field arithmetic throughout.

## 4. Scope

This replaces the exploratory raw-Taylor calculation in [size6_h2_unit_exclusion.py](size6_h2_unit_exclusion.py); that older file remains non-proof exploratory data and is deliberately not used by this certificate. The new audit proves the nine \(H_2\)-unit local exclusions subject to the previously documented \(p=19\) root-fibre normalization and the exact two-value lemma.

Together with the separate \(p=13\) triple reduction, the fourteen-support sieve is thereby reduced past these nine cases to the four named hard supports \(A\)–\(D\) in [degree20_six_support_checkpoint.md](degree20_six_support_checkpoint.md). The H3-unit and higher-degeneracy cases still have their own proof and applicability obligations. This is not a proof of the degree-20 case, and it does not solve the unrestricted Casas–Alvero conjecture.
