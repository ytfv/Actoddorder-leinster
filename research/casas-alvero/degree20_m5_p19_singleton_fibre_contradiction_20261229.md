# Degree 20, maximum multiplicity five: p=19 singleton-fibre valuation audit

**Status: \(M=5\) is still open.** This file records a useful coefficient-valuation reduction and, crucially, the ramification gap that prevents it from being promoted to an exclusion. It supersedes the initial over-strong version of this note.

## 1. What the p=19 root-fibre theorem actually gives

Work in a finite extension of \(\mathbb Q_{19}\), with valuation ring \(\mathcal O\), maximal ideal \(\mathfrak m\), and valuation normalized by \(v(19)=1\). The existing [degree20-linear-coefficient-obstruction.md](degree20-linear-coefficient-obstruction.md) gives, in centered coordinates \(Z\), the residue polynomial
\[
\bar F(Z)=Z(Z-c)^{19},\qquad c\ne0.
\]
The centroid is the unique root in residue class \(0\); all other nineteen root copies reduce to \(c\).

Assume the exact maximum root multiplicity is five, and let \(r_0\) be a root of multiplicity five. It lies in the nonzero residue class and is a unit. The coordinate change
\[
X=1-\frac{Z}{r_0}
\]
sends the centroid to \(1\), \(r_0\) to \(0\), and all other roots into the *maximal ideal* \(\mathfrak m\). Thus the normalized roots have the form
\[
0^{(5)},\quad 1,\quad \alpha_1,\ldots,\alpha_{14},
\qquad \alpha_\ell\in\mathfrak m.
\tag{1}
\]
Here \(0^{(5)}\) means five copies counted with multiplicity. It does **not** follow from the residue statement that \(\alpha_\ell\in19\mathcal O\).

The transformed root sum is \(20\), so for
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i,\qquad b_{20}=1,
\]
we have
\[
b_{19}=-1,\qquad b_0=\cdots=b_4=0,
\tag{2}
\]
and \(f(1)=0\). The order-18 CA witness \(y_{18}\) is an actual root, so
\[
\bar y_{18}\in\{0,1\}.
\tag{3}
\]

## 2. The coefficient-valuation calculation with the missing parameter

Put
\[
P(X)=\prod_{\ell=1}^{14}(X-\alpha_\ell)=\sum_{k=0}^{14}c_kX^k,
\qquad
t=\min_\ell v(\alpha_\ell)>0.
\]
Every monomial in \(c_k\) contains \(14-k\) of the \(\alpha_\ell\), hence
\[
v(c_k)\ge(14-k)t.
\tag{4}
\]
Writing \(a_i=\binom{20}{i}b_i\), the factorization
\[
f=X^5(X-1)P
\]
gives \(a_i=c_{i-6}-c_{i-5}\), with out-of-range \(c_k=0\). Therefore
\[
v(a_i)\ge(19-i)t\qquad(5\le i\le18).
\tag{5}
\]
For all these indices \(v_{19}\binom{20}{i}=1\), so
\[
\boxed{v(b_i)\ge(19-i)t-1\qquad(5\le i\le18).}
\tag{6}
\]
This is the correct bound supplied by the root-fibre information alone.

To conclude \(b_i\in19\mathcal O\) for every \(5\le i\le17\), the strongest case is \(i=17\), where (6) only says
\[
v(b_{17})\ge2t-1.
\]
It forces \(v(b_{17})\ge1\) only when \(t\ge1\). The residue-fibre theorem gives \(t>0\), not \(t\ge1\). In a ramified extension, \(\mathfrak m\) is not \(19\mathcal O\), and \(t\) may be fractional.

This distinction is decisive. Replacing \(\alpha_\ell\in\mathfrak m\) by \(\alpha_\ell\in19\mathcal O\) silently assumes a depth-one cluster that has not been proved.

## 3. Why the tempting final contradiction is only conditional

If one adds the extra hypothesis
\[
\alpha_\ell\in19\mathcal O\quad\text{for all }\ell
\quad\text{(equivalently, }t\ge1\text{)},
\tag{7}
\]
then (6) gives \(b_5,\ldots,b_{17}\equiv0\pmod{19}\), and \(b_{18}\in\mathcal O\). Since \(f(1)=0\), \(b_{19}=-1\), and \(b_{20}=1\),
\[
-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i=0.
\tag{8}
\]
Modulo \(19\), only the \(i=18\) term remains. Since \(\binom{20}{18}/19=10\),
\[
\bar b_{18}=10^{-1}=2.
\tag{9}
\]
On the other hand, the Hasse-derivative identity
\[
f^{[18]}(y)=\binom{20}{18}
\left(b_{18}+2b_{19}y+b_{20}y^2\right)
\]
and the actual CA witness \(y_{18}\) imply
\[
b_{18}=2y_{18}-y_{18}^2.
\]
By (3), this gives \(\bar b_{18}=0\) or \(1\), a contradiction to (9).

Thus the advertised contradiction is rigorous **under (7)**. The missing implication is exactly
\[
\alpha_\ell\in\mathfrak m\quad\Longrightarrow\quad
\alpha_\ell\in19\mathcal O,
\]
which is false for a general ramified extension and is not part of the current p=19 root-fibre theorem.

## 4. Exact diagnostic from an unresolved mask

The p=19 first-residue recurrence for mask \(J=15566\) (an \(r=6\) entry in the census and present in the later \(r=6\) phase checkpoint) gives
\[
\begin{array}{c|rrrrrrrrrrrrrr}
i&5&6&7&8&9&10&11&12&13&14&15&16&17&18\\ \hline
b_i\bmod19&0&16&9&4&0&0&0&2&0&0&18&1&18&1.
\end{array}
\]
Substitution in the necessary equation gives
\[
-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i=0
\quad\text{in }\mathbb F_{19}.
\]
In particular \(b_{17}\equiv18\), not zero. This is a necessary first-residue mask, not an exact lifted CA polynomial; it shows why the extra vanishing cannot simply be read off from the existing first-order census.

## 5. Precise remaining gap

To close this \(M=5\) route by the above argument, one must prove at least one of the following, with exact algebraic justification:

1. a uniform depth-one bound \(v(\alpha_\ell)\ge1\) for the fourteen non-centroid roots; or
2. a sharper ramified-lift argument showing that the lower terms \(i=5,\ldots,17\) in (8) cannot balance the order-18 witness equation, retaining their actual fractional valuations and the witness identities.

The p=19 residue fibre alone proves only \(t>0\). No \(M=5\) exclusion or counterexample is claimed here. The p=17, p=5, and p=2 intersections still need to be used with actual witness labels if the ramified branches are attacked by cross-prime lifting.

## 6. Reproducibility

Run:
\`\`\`sh
python degree20_m5_p19_singleton_fibre_certificate_20261229.py
\`\`\`
The standard-library verifier checks the exact binomial valuations, coefficient-factor counts, Hasse order-18 identity, and the \(J=15566\) first-residue recurrence. It also checks the threshold \(t\ge1\) needed for the conditional contradiction. It does not assert that this threshold follows from the existing root-fibre theorem.
