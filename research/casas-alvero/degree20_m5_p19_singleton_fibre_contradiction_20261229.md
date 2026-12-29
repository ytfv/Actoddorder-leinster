# Degree 20, maximum multiplicity five: the p=19 singleton-fibre contradiction

**Status: the entire \(M=5\) stratum is excluded**, conditional only on the degree-20 p-adic root-fibre normalization already proved in this directory. This replaces the need to enumerate the 528 witness masks for this stratum. It does **not** settle the degree-20 conjecture: \(M=2,3,4\) remain outside this note.

## 1. Exact p-adic normalization

Work in a finite extension of \(\mathbb Q_{19}\), with valuation ring \(\mathcal O\), maximal ideal \(19\mathcal O\), and residue field \(\kappa\). The algebraic-realization step for a hypothetical counterexample is the one used in [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md).

That obstruction gives, in centered coordinates \(Z\), the reduction
\[
\bar F(Z)=Z(Z-c)^{19},\qquad c\in\kappa^\times.
\]
Thus the centroid is the unique root in the residue class \(0\), and the other nineteen root copies all reduce to \(c\). (The root \(c\) has multiplicity nineteen in the reduction, not necessarily as an exact characteristic-zero root.)

Assume for contradiction that the maximum exact root multiplicity is \(M=5\). Let \(r_0\) be a root of multiplicity five. It is not the centroid, which is simple, so \(r_0\) is a unit and \(\bar r_0=c\). Make the affine change
\[
X=1-\frac{Z}{r_0}.
\]
It sends the centroid \(Z=0\) to \(X=1\), and \(r_0\) to \(X=0\). Every other root copy lies in the same residue class as \(r_0\), so its new coordinate is in \(19\mathcal O\). Consequently the twenty roots, counted with multiplicity, have the form
\[
\underbrace{0,\ldots,0}_{5\ \text{copies}},\quad 1,\quad
\alpha_1,\ldots,\alpha_{14},
\qquad \alpha_\ell\in19\mathcal O.
\tag{1}
\]
In particular,
\[
f(X)=X^5(X-1)P(X),\qquad
P(X)=\prod_{\ell=1}^{14}(X-\alpha_\ell).
\tag{2}
\]

The centroid of the original roots is \(Z=0\). Hence the sum of the twenty new roots is exactly \(20\), so the \(X^{19}\)-coefficient is \(-20\). In the prescribed binomial normalization
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
\]
we therefore have
\[
b_{19}=-1,\qquad b_{20}=1,\qquad b_0=\cdots=b_4=0.
\tag{3}
\]
The equalities in (1)–(3) are in characteristic zero; only the \(\alpha_\ell\) are being asserted to lie in \(19\mathcal O\).

## 2. Coefficient valuations

Write
\[
P(X)=\sum_{k=0}^{14}c_kX^k.
\]
Each \(c_k\) is, up to sign, an elementary symmetric polynomial of degree \(14-k\) in the \(\alpha_\ell\). From (1),
\[
c_k\in 19^{\,14-k}\mathcal O
\quad(0\le k\le14).
\tag{4}
\]
Let \(a_i=\binom{20}{i}b_i\) denote the ordinary coefficient of \(X^i\). Equation (2) gives
\[
a_i=c_{i-6}-c_{i-5},
\tag{5}
\]
where \(c_k=0\) for \(k\notin\{0,\ldots,14\}\). By (4), for every \(5\le i\le18\),
\[
a_i\in19^{\,19-i}\mathcal O.
\tag{6}
\]
For \(5\le i\le18\), the binomial coefficient has exactly one factor of \(19\):
\[
v_{19}\binom{20}{i}=1.
\tag{7}
\]
Indeed,
\[
\binom{20}{i}=\frac{20}{i}\binom{19}{i-1},
\]
where \(19\nmid i\), and \(v_{19}\binom{19}{i-1}=1\) for \(1\le i-1\le17\).

Dividing (6) by (7) in the characteristic-zero valuation field gives
\[
b_i\in19^{\,18-i}\mathcal O
\quad(5\le i\le18).
\tag{8}
\]
In particular,
\[
b_5,\ldots,b_{17}\in19\mathcal O,\qquad b_{18}\in\mathcal O.
\tag{9}
\]
The endpoint \(i=18\) is important: (8) proves integrality of \(b_{18}\), but does not assert that \(b_{18}\) is divisible by \(19\).

For clarity, the lower bounds in (6) and (8) are respectively
\[
\begin{array}{c|rrrrrrrrrrrrrr}
i&5&6&7&8&9&10&11&12&13&14&15&16&17&18\\ \hline
v_{19}(a_i)\ge&14&13&12&11&10&9&8&7&6&5&4&3&2&1\\
v_{19}(b_i)\ge&13&12&11&10&9&8&7&6&5&4&3&2&1&0
\end{array}
\]

## 3. The centroid equation forces \(b_{18}=2\)

Because the centroid is the root \(X=1\), equation (3) gives
\[
0=f(1)
=\sum_{i=5}^{18}\binom{20}{i}b_i-20+1.
\]
Thus the exact characteristic-zero equation is
\[
-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i=0.
\tag{10}
\]
All terms in (10) are integral by (7)–(9). Reduce (10) modulo \(19\). The terms for \(5\le i\le17\) vanish by (9), while
\[
\frac1{19}\binom{20}{18}=\frac{190}{19}=10.
\]
Therefore
\[
10\bar b_{18}=1\quad\text{in }\kappa.
\]
Since \(10^{-1}=2\) in characteristic \(19\),
\[
\boxed{\bar b_{18}=2.}
\tag{11}
\]

## 4. The order-18 CA witness forces \(b_{18}\in\{0,1\}\)

The CA property for Hasse derivative order \(18\) supplies a root \(y_{18}\) of \(f\) such that
\[
f^{[18]}(y_{18})=0.
\]
Using the binomial normalization and the identity
\[
\binom{j}{18}\binom{20}{j}
=\binom{20}{18}\binom{2}{j-18},
\]
we obtain the exact equation
\[
0=f^{[18]}(y_{18})
=\binom{20}{18}
\left(b_{18}+2b_{19}y_{18}+b_{20}y_{18}^2\right).
\]
The factor \(\binom{20}{18}\) is nonzero in characteristic zero. Substituting (3),
\[
b_{18}=2y_{18}-y_{18}^2.
\tag{12}
\]

By the complete root list (1), the residue of any root witness is either \(0\) or \(1\):
- if \(y_{18}\) is the root \(0\) or one of the \(\alpha_\ell\), then \(\bar y_{18}=0\), and (12) gives \(\bar b_{18}=0\);
- if \(y_{18}\) is in the centroid residue class, then \(\bar y_{18}=1\), and (12) gives \(\bar b_{18}=2-1=1\).

These are all possibilities: the p-adic root fibre has no third residue class. Thus
\[
\bar b_{18}\in\{0,1\},
\tag{13}
\]
contradicting (11).

This exhausts the witness branches, including the case where the order-18 witness is the maximum root itself and the case where it is any of the fourteen other roots reducing to zero.

## 5. Conclusion and scope

There is no degree-20 characteristic-zero CA polynomial whose maximum root multiplicity is exactly five. The contradiction uses only:
1. the established \(p=19\) singleton-centroid root fibre;
2. exact root factorization at the multiplicity-five root;
3. the centroid equation \(f(1)=0\);
4. the order-18 Hasse-derivative witness.

No proportionality assumption at \(p=17\) is used. No cross-prime witness identity is silently substituted: the sole derivative witness used is the actual order-18 CA witness, and its only needed information is its forced \(p=19\) residue. The argument covers every mask \(J\), including all 528 initial masks and every later necessary-condition survivor.

This closes \(M=5\) only. It makes no claim about \(M=2,3,4\), and hence is not a proof of the full degree-20 conjecture.

## 6. Reproducibility

Run:
\`\`\`sh
python degree20_m5_p19_singleton_fibre_certificate_20261229.py
\`\`\`
The standard-library verifier checks the complete finite table of binomial valuations, the order-18 Hasse identity, \(10^{-1}=2\pmod{19}\), and both witness-residue branches. The mathematical implications (1)–(13) are proved above; the script is an arithmetic audit, not a numerical search or a substitute for those arguments.

## Dependency audit

The p-adic root-fibre input is the existing [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md): in centered coordinates its residue polynomial is \(Z(Z-c)^{19}\), with \(c\ne0\), and its unique simple residue root is the centroid. The coordinate change in §1 explicitly transports that statement to the user's convention (maximum root \(0\), centroid \(1\)). If that root-fibre theorem is weakened or changed, §1 is the only external dependency of this \(M=5\) exclusion; the remaining valuation and witness contradiction is self-contained.
