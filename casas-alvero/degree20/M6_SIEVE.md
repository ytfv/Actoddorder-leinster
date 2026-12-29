# Multiplicity six: independent p-adic sieve

**Date:** 2026-12-29  
**Status:** exact necessary-condition computation; 329 centroid patterns remain.

## 1. Reproduction of the published sieve

The implementation in sieve_m6.py reconstructs the published degree-20 label/centroid sieve for multiplicities \(m=7,8,9,10\). It matches the paper's label counts, 19-adic set counts, kept-set counts, and first-unit-index distributions:

| \(m\) | 5-adic labels | labels used | sets at 19 | compatible sets | distribution by first unit index \(r\) |
|---:|---:|---:|---:|---:|---|
| 10 | 2,268 | 2,268 | 12 | 7 | \(10:6,\ 11:1\) |
| 9 | 5,427 | 3,159 | 50 | 14 | \(9:5,\ 10:5,\ 11:3,\ 12:1\) |
| 8 | 15,471 | 15,471 | 119 | 72 | \(8:42,\ 9:12,\ 10:11,\ 11:4,\ 12:2,\ 14:1\) |
| 7 | 47,319 | 47,319 | 226 | 153 | \(7:74,\ 8:46,\ 9:13,\ 10:11,\ 11:4,\ 12:3,\ 13:1,\ 14:1\) |

These matches are an important cross-check of the independent implementation.

## 2. New multiplicity-six output

For \(m=6\), the same exact recursion and congruences give:

| Stage | Count |
|---|---:|
| 5-adic labels | 137,522 |
| Labels with at least one of \(s_6,s_7,s_8,s_9\) nonzero | 135,254 |
| Sets satisfying the 19-adic centroid congruence | 494 |
| Compatible centroid sets before the low-witness restriction | 347 |
| Compatible centroid sets after the low-witness restriction | 340 |

The 340 sets have first-unit-index distribution
\[
6:175,\quad 7:80,\quad 8:49,\quad 9:16,\quad
10:11,\quad 11:4,\quad 12:3,\quad 13:1,\quad 14:1.
\]

The low-witness restriction removes seven sets, all with first unit index \(6\):
\[
\begin{aligned}
&\{6,7,8,9,11,13,15,16\},\\
&\{6,8,9,12,13,14,15,16\},\\
&\{6,8,9,11,12,13,14,15,16\},\\
&\{6,7,9,13,14,15,17\},\\
&\{6,7,9,12,13,14,15,17\},\\
&\{6,7,8,9,11,15,16,18\},\\
&\{6,7,8,9,11,14,15,16,18\}.
\end{aligned}
\]

## 3. An additional 17-adic filter

We can impose one more necessary condition on the 82 surviving sets \(J\) containing both \(17\) and \(18\).

Let \(c\) be the centroid, so \(y_{19}=c\), and suppose \(17,18\in J\), hence \(y_{17}=y_{18}=c\). From the normalized derivative equations,
\[
b_{19}=-c,\qquad b_{18}=c^2,\qquad b_{17}=-c^3.
\]
At the prime \(17\), since \(\binom{20}{i}\equiv0\pmod {17}\) for \(4\le i\le16\), the reduction is
\[
\bar f(X)=X^{17}(X-\bar c)^3.
\]

The centroid can be normalized to \(c=1\) at this prime. To justify this, first scale a nonzero root of minimum 17-adic valuation to \(1\); all roots are then integral. If \(c\) reduced to \(0\), the displayed reduction would be \(X^{20}\), contradicting the unit root \(1\). Thus \(c\) is a unit, and a further unit scaling makes \(c=1\).

Consequently every witness reduces to \(0\) or \(1\), and \(b_{19}=-1,b_{18}=1,b_{17}=-1\). Since \(17\in J\), both \(f(1)=0\) and \(N_{17}(1)=0\) hold exactly. Subtracting and dividing by \(17\) gives
\[
E_{17}:=
\sum_{i=6}^{20}
\frac{\binom{20}{i}-\binom{3}{i-17}}{17}\,b_i=0,
\]
where \(\binom{3}{j}=0\) outside \(0\le j\le3\).

For every binary assignment \(s_6,\ldots,s_{16}\in\{0,1\}\), set \(s_{17}=s_{18}=1\), recursively compute the \(b_i\) modulo \(17\), and retain the assignment precisely when \(E_{17}=0\pmod {17}\). There are 129 passing assignments, with 129 distinct masks of positions labelled \(1\). A centroid set \(J\) containing \(17,18\) is compatible only if it is contained in one of these masks.

Of the 82 candidate sets containing \(17,18\), this excludes 11 and leaves 71. The 11 excluded sets are:
\[
\begin{aligned}
&\{6,7,8,9,11,12,13,17,18\},\\
&\{6,7,8,9,10,11,14,17,18\},\\
&\{6,7,8,9,11,12,14,17,18\},\\
&\{6,7,8,10,11,12,14,17,18\},\\
&\{6,8,9,10,11,13,14,17,18\},\\
&\{7,8,9,11,12,14,15,17,18\},\\
&\{6,7,8,10,11,13,16,17,18\},\\
&\{6,7,9,11,12,13,16,17,18\},\\
&\{6,8,10,12,14,16,17,18\},\\
&\{6,8,9,11,12,14,16,17,18\},\\
&\{6,8,9,11,12,14,15,16,17,18\}.
\end{aligned}
\]

Thus 329 of the 340 sets remain after this additional filter. Their first-unit-index distribution is
\[
6:166,\quad 7:78,\quad 8:49,\quad 9:16,\quad
10:11,\quad 11:4,\quad 12:3,\quad 13:1,\quad 14:1.
\]

## 4. Interpretation and next step

This does **not** exclude multiplicity six. The 258 sets not containing both \(17\) and \(18\) are untouched by the companion-equation filter, and 71 sets containing both survive it.

The next task is to attack the remaining patterns using the local root-lifting equations at \(17\) and \(19\), and to derive analogous restrictions for sets not containing both \(17\) and \(18\). The finite-field sieve is only the front end of the valuation argument; it is not a substitute for the higher-digit contradictions.


## 4. Extending the p=17 analysis to every set containing 17

The companion equation is available whenever \(17\in J\), not only when \(18\in J\). We can therefore classify the possible \(p=17\) residue branches for all 168 candidate sets containing 17.

First, \(y_{17}=c\) gives \(N_{17}(c)=0\). The centroid \(c\) must be a 17-adic unit. Indeed, if \(c\equiv0\), then \(b_{17}\equiv b_{19}\equiv0\) and
\[
\bar f(X)=X^{18}(X^2+3b_{18}),\qquad
\bar N_{18}(X)=X^2+b_{18}.
\]
These have no common root unless \(b_{18}=0\), in which case \(\bar f=X^{20}\), contradicting the unit root obtained by scaling a nonzero root of minimum valuation to 1. Thus normalize \(c=1\).

Now \(b_{19}=-1\) and \(N_{17}(1)=0\) gives
\[
b_{17}=2-3b_{18}\pmod {17},\qquad
\bar f(X)=X^{17}(X-1)(X^2-2X+3b_{18}-2).
\]
The order-18 witness must be a common root of this polynomial and
\[
\bar N_{18}(X)=X^2-2X+b_{18}.
\]
A direct subtraction shows that the only possibilities are:

- \(b_{18}=1\), \(y_{18}\equiv1\), with root set \(\{0,1\}\);
- \(b_{18}=0\), \(y_{18}\equiv0\), with root set \(\{0,1,1+\sqrt3,1-\sqrt3\}\) in \(\mathbb F_{17^2}\).

For \(b_{18}=1\), the binary enumeration already recorded above gives 129 passing assignments and 129 masks. For \(b_{18}=0\), the C implementation p17_m6_b18zero.c enumerates all \(4^{11}\) assignments for \(y_6,\ldots,y_{16}\) over \(\mathbb F_{17^2}=\mathbb F_{17}[s]/(s^2-3)\), with \(y_{17}=1,y_{18}=0\), and imposes the same exact companion equation modulo 17. It finds 14,776 passing assignments and 1,041 distinct masks.

The combined compatibility check is in check_p17_m6_extension.py. Its output is:

| Class of candidate \(J\) containing 17 | Count |
|---|---:|
| Compatible with both \(b_{18}=0\) and \(b_{18}=1\) branches | 71 |
| Compatible only with \(b_{18}=0\) | 15 |
| Compatible only with \(b_{18}=1\) | 71 |
| Incompatible with both branches | 11 |

The 71 sets compatible only with \(b_{18}=1\) are exactly the surviving sets containing both 17 and 18. All 86 sets containing 17 but not 18 survive at this first p-adic level (71 in both branches and 15 only in the \(b_{18}=0\) branch). Thus the full p=17 analysis still leaves 329 of the 340 sets; it introduces no further exclusions beyond the original 11, but it closes the residue-branch classification for all sets containing 17.



## 5. A 19-adic cyclotomic/type obstruction when \(r=6\)

After the p=17 analysis, 166 candidate sets have first unit index \(r=6\). In every such case \(6\in J\), so the centroid is the order-6 witness and every free witness \(y_k\), \(k\notin J\), reduces to 0 modulo 19.

The reduction is \(\bar f(X)=X^{19}(X-1)\). Since 1 is a simple root, Hensel uniqueness shows that a witness not equal to the centroid cannot reduce to 1; hence every free witness reduces to 0. The Newton polygon at 19 then gives valuation \(1/13\) for every nonzero root reducing to 0. With a uniformizer \(q\) of valuation \(1/13\), the scaled root polynomial is
\[
P(Z)=A_6 Z(1-Z^{13}),\qquad
A_6=\binom{20}{6}/19\equiv7\pmod {19}.
\]
Thus every scaled free witness \(x_k=y_k/q\) is either 0 or a 13th root of unity, and these roots are simple.

All roots of the scaled polynomial are simple, so Hensel uniqueness implies that equal scaled labels correspond to equal actual free witnesses. Write the exact centroid equation as \(E_J=-1+\sum_{i=6}^{18}(\binom{20}{i}/19)b_i=0\). Its first nonzero homogeneous part modulo 19 is a linear form
\[
\Lambda_J=\sum_{k\notin J}\lambda_k x_k=0
\quad\text{over }\mathbb F_{19}.
\]
For these 166 patterns it is nonzero. Also
\[
\operatorname{ord}_{13}(19)=12,
\]
so \(\Phi_{13}(Z)=1+Z+\cdots+Z^{12}\) is irreducible over \(\mathbb F_{19}\). Any linear relation involving at most six distinct 13th roots must therefore cancel separately within each group of equal roots: for every nonzero label \(\rho\), the sum of the coefficients \(\lambda_k\) assigned to \(\rho\) is zero.

Let \(g(J)\) be the maximum number of pairwise disjoint nonempty zero-sum subsets of the coefficient multiset \(\{\lambda_k\}\), and let \(e(J)\) be the number of free indices outside the support of \(\Lambda_J\). Then at most \(g(J)+e(J)\) distinct nonzero free-witness roots can occur. The chosen witnesses, together with the multiple root 0 and the centroid \(c\), form a recycling set. The degree-20 bound \(\operatorname{type}(f)\ge3\) (see [Niedbala Giraudin](https://hexagonmath.org/pdf/2611.00040v1)) requires every recycling set to contain at least four roots. The selected set has size at most
\[
2+g(J)+e(J).
\]
The degree-20 type bound \(\operatorname{type}(f)\ge3\) requires every recycling set to contain at least four roots. Hence \(g(J)+e(J)\ge2\) is necessary.

Exactly nine of the 166 \(r=6\) patterns violate this condition. Their linear forms and counts are:

| \(J\) | \(\Lambda_J\) | \(e(J)\) | \(g(J)\) |
|---|---|---:|---:|
| \(\{6,7,8,9,11,12,13,14,16\}\) | \(14x_{10}+18x_{15}+10x_{18}\) | 1 | 0 |
| \(\{6,7,8,10,11,14,16,17\}\) | \(2x_9+2x_{13}+x_{15}+5x_{18}\) | 1 | 0 |
| \(\{6,8,9,12,14,16,17\}\) | \(11x_7+7x_{11}+18x_{13}+14x_{15}+3x_{18}\) | 1 | 0 |
| \(\{6,7,8,9,10,12,13,14,16,17\}\) | \(13x_{11}+18x_{15}+2x_{18}\) | 0 | 0 |
| \(\{6,8,9,10,11,12,14,16,18\}\) | \(4x_7+17x_{13}+10x_{15}+6x_{17}\) | 0 | 0 |
| \(\{6,8,9,11,13,14,16,18\}\) | \(11x_7+6x_{10}+2x_{12}+11x_{15}+5x_{17}\) | 0 | 1 |
| \(\{6,7,8,10,11,13,14,16,18\}\) | \(7x_9+10x_{12}+5x_{15}+3x_{17}\) | 0 | 0 |
| \(\{6,7,9,10,11,13,14,16,18\}\) | \(18x_{12}+3x_{15}+4x_{17}\) | 1 | 0 |
| \(\{6,7,8,9,10,11,13,14,16,18\}\) | \(8x_{12}+5x_{15}+12x_{17}\) | 0 | 0 |

In each row \(e(J)+g(J)\le1\), so the selected witness set has at most three roots, contradicting the type bound. This removes nine more patterns.

The resulting total is **320 candidate centroid sets**, with distribution
\[
6:157,\quad 7:78,\quad 8:49,\quad 9:16,\quad
10:11,\quad 11:4,\quad 12:3,\quad 13:1,\quad 14:1.
\]
The computation is implemented in lowest_form_m6.py. It is a rigorous exclusion of these nine witness patterns, not a proof of the degree-20 case.
