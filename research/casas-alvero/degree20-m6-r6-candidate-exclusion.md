# Degree 20, exact multiplicity six: the \(r=6\) branch

**Research status: candidate complete exclusion of the \(r=6\) branch; independent implementation and certificate audit still required.** This is not a proof of the degree-20 Casas–Alvero case, because roots of multiplicity at most five remain untreated.

This note records a substantially deeper attack than the first two-prime sieve. It combines the 19-adic Newton polygon, the 5-adic witness labels, and successive lowest homogeneous forms of the centroid equation. The computations below were carried out with exact integer arithmetic and exact arithmetic in \(\mathbb F_{19}\); the full staged search still needs to be consolidated into one independently auditable program.

## 1. Scope and assumptions

Assume a degree-20 CA polynomial has a root of **exact** multiplicity six. Translate that root to zero and use the binomial basis
\[
f(x)=\sum_{i=6}^{20}\binom{20}{i}b_i x^i,\qquad b_{20}=1.
\]
Use the order-19 witness as centroid and normalise it to 1. Let \(J\subseteq\{6,\ldots,18\}\) be the orders whose chosen witnesses equal this centroid exactly.

The 19-adic reduction is \(x^{19}(x-1)\). Every witness outside \(J\) reduces to zero. The 5-adic reduction is
\[
\bar f=x^{10}(x-1)^5(x+1)^5,
\]
so every 5-adic witness label is \(s_i\in\{0,1,-1\}\), and the centroid label is \(c_0\in\{0,1\}\). The exact 5-adic recursion and first divided centroid equation give the label conditions used in the accompanying sieve.

The 19-adic centroid equation is
\[
E(\mathbf y)=\frac{f(1)}{19}
=-1+\sum_{i=6}^{18}\frac1{19}\binom{20}{i}b_i(\mathbf y)=0.
\]
The \(b_i(\mathbf y)\) are obtained from the exact downward witness recursion.

## 2. First homogeneous form: 75 of 182 cases disappear

The two-prime sieve leaves 347 compatible \(J\)-sets overall. Exactly 182 have first unit index \(r=6=\min J\). For these, the scaled Newton polynomial is
\[
H(z)=A_6(1-z^{13}),\qquad
A_6=\binom{20}{6}/19\not\equiv0\pmod{19}.
\]
Hence every nonzero scaled witness residue is a 13th root of unity; zero scaled residue means the witness is exactly zero. All roots of \(zH(z)\) are simple, so equal nonzero scaled residues force exact equality of the corresponding witnesses and therefore equality of their 5-adic labels.

For each of the 182 sets, the lowest homogeneous part of \(E\) is linear, with support size at most five. Since \(\operatorname{ord}_{13}(19)=12\), \(\Phi_{13}\) is irreducible over \(\mathbb F_{19}\). For a linear form
\[
L=\sum a_i x_i,\qquad x_i\in\{0\}\cup\mu_{13},
\]
with at most five terms, a vanishing evaluation forces the coefficient sum in each equal-root class to be zero. The equal-root classes must have constant 5-adic label. Thus a compatible label can pass the linear form only if
\[
\sum_{s_i=1}a_i=0,\qquad \sum_{s_i=-1}a_i=0
\quad\text{in }\mathbb F_{19}.
\]

The exact counts are:

| quantity | count |
|---|---:|
| \(r=6=\min J\) cases | 182 |
| compatible 5-adic label/case pairs | 85,656 |
| pairs passing the linear form | 9,349 |
| cases with no passing label | **75** |
| cases remaining | 107 |

The 9,349 passing pairs split into 8,890 with every label on the linear-form support equal to zero, and 459 with a nonzero label on that support.

The 182 linear forms have support-size distribution \(11,50,80,33,8\) for sizes \(1,2,3,4,5\), respectively.

## 3. Exhausting the first-form assignments

For a fixed label, the first linear form can vanish only by assigning each nonzero scaled-root class to a block of variables with:
- one common 5-adic label;
- coefficient sum zero modulo 19.

A zero-labelled variable may either be zero or belong to such a block. This enumerates every possible first-form assignment, not merely the all-zero assignment.

The assignment counts are:
- 8,890 all-zero-support label/case pairs; 8,829 have only the all-zero assignment, 47 have 14 assignments, and 14 have 27 assignments;
- 459 nonzero-support label/case pairs, each with 13 assignments, all one common nonzero-root block up to global multiplication by a 13th root.

The remaining branches were then tested against the next nonzero homogeneous form, retaining the full 5-adic label constraints. Equal scaled roots were merged, zero scaled roots were set to exact zero, and all evaluations were performed by grouping powers of a primitive 13th root. For a polynomial evaluation \(\sum_{e=0}^{12}C_e\zeta^e\), the exact zero test is \(C_0=C_1=\cdots=C_{12}\) in \(\mathbb F_{19}\).

## 4. The two exceptional large-support quadratic forms

The all-zero first assignment produces two cases whose next quadratic form has support five or six. They were handled by exact coefficient-subset analysis rather than a large brute-force scan.

### Support five

For \(J=(6,7,10,12,13,16)\), the quadratic form is
\[
3y_8y_9+8y_8^2+15y_{11}^2+11y_{14}^2+10y_{17}^2.
\]
The only nonempty subset of its five coefficients summing to zero modulo 19 is \(\{8,11\}\), corresponding to the terms \(8y_8^2\) and \(11y_{14}^2\). Thus a vanishing evaluation requires either:
- \(y_8=y_{11}=y_{14}=y_{17}=0\); or
- \(y_9=y_{11}=y_{17}=0\), with \(y_8=y_{14}\ne0\).

None of the 39 compatible 5-adic label patterns permits either alternative. This case is eliminated at the quadratic form.

### Support six

For \(J=(6,7,10,13,16)\), the quadratic form is
\[
3y_8y_9+8y_8^2+15y_{11}^2
+13y_{17}y_{18}+3y_{17}^2+14y_{14}^2.
\]
The only nonempty coefficient subsets that can form zero-sum root classes are
\[
\{3,13,3\},\qquad
\{3,8,13,14\},\qquad
\{8,13,3,14\}.
\]
Among the 140 compatible label patterns, 138 are eliminated at this quadratic form. The two survivors are:

1. \( (s_8,s_9,s_{11},s_{14},s_{17},s_{18})=(-1,0,0,0,1,1)\). The root relations force \(y_{17}=y_{18}\), \(y_8y_9=y_{17}^2\). The next form evaluates to \(8\zeta^{2a}\ne0\).
2. \( (s_8,s_9,s_{11},s_{14},s_{17},s_{18})=(-1,0,0,-1,-1,-1)\). The four nonzero variables have the same scaled root, and the next form is \(12y_8^3\ne0\).

Thus the support-six case is also eliminated.

## 5. Consolidated staged search

The full branch search is now encoded in degree20_m6_r6_staged_audit.py. It propagates only the exact 5-adic label classes compatible with each assignment, merges equal nonzero roots, sets zero roots to exact zero, and evaluates each homogeneous form using the 13 cyclotomic coefficient buckets. The support-five and support-six quadratics are handled by their complete zero-sum coefficient partitions, not by a truncated numerical search.

The deterministic run gives:

| stage | input states | label patterns | eliminated | survive | child assignments | constant contradictions |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 121 | 1,134 | 1,059 | 75 | 635 | 1 |
| 2 | 83 | 242 | 192 | 50 | 74 | 3 |
| 3 | 38 | 145 | 121 | 24 | 140 | 3 |
| 4 | 24 | 166 | 131 | 35 | 81 | 3 |
| 5 | 30 | 184 | 108 | 76 | 76 | 1 |
| 6 | 26 | 50 | 50 | 0 | 0 | 13 |

Here a state is a fixed witness pattern \(J\) together with the exact zero/equality classes already imposed on its free witnesses. A label pattern records the restrictions of all compatible 5-adic labels to the assigned variables and the current lowest-form support. A child assignment is retained only if it is compatible with the representative label of that pattern; the child carries precisely the labels in that pattern.

The first-form filter separately eliminates 75 of the 182 \(r=6\) sets before this table begins. The staged audit starts from all 15,832 first-form assignments arising from the 9,349 passing label/case pairs. It reaches zero states and reports zero unresolved or stalled branches.

For a constant-term contradiction, the audit checks the exact integer
\[
\frac{E(0)}{19}
=\frac{1}{19^2}\sum_{i=6}^{20}\binom{20}{i}B_i
\]
and requires it to be nonzero modulo 19. This gives valuation exactly one; every remaining nonconstant term has strictly larger valuation.

## 6. Current conclusion and audit boundary



The staged calculation eliminates every enumerated branch with exact root multiplicity six and first unit index \(r=6\). The separate claim that multiplicities at least seven are impossible comes from Jandhyala's not-yet-peer-reviewed AI-assisted Hexagon v1 preprint. Its author reports two independent implementations and mutation testing, but we have not independently audited the complete proof. Thus the conclusion that only multiplicities at most five remain is conditional on that external claim and on completing the independent audit of this staged computation.

**Do not yet cite this as a theorem.** The first-order calculation is reproducible in degree20_m6_linear_test.py, and the complete staged branch search is now reproducible in degree20_m6_r6_staged_audit.py. The next audit is an independent implementation of the same finite-field and p-adic reductions, followed by formal verification of the algebraic lemmas. The next repository task is precisely that audit, followed by the multiplicity-five case. The unrestricted Casas–Alvero conjecture remains open.


## 7. Independent audit of the first homogeneous form

A second implementation, `degree20_m6_independent_linear_audit.py`, now computes the constant and linear coefficients of the centroid polynomial directly from the triangular witness recurrence. It does not construct the full sparse multivariate polynomial. For a free witness (x_k), the only degree-one contribution to (b_k) is
[
-(20-k)b_{k+1}(0)x_k;
]
for a centroid witness fixed at (1), the full truncated coefficient vectors propagate.

The implementation compares its linear form against the degree-one part of the separate full sparse expansion for **all 182** (r=6=min J) charts. The two implementations agree chart by chart. It independently reproduces the support-size distribution (11,50,80,33,8), the 85,656 compatible label/chart pairs, the 9,349 pairs passing the linear obstruction, and the 75 excluded / 107 surviving charts. The regression is included in the research CI test discovery.

This audit independently checks the first homogeneous-form census only. It does **not** independently verify the subsequent six-stage lifting/valuation search, nor does it remove the need to prove the p-adic transfer and Newton-polygon hypotheses.
