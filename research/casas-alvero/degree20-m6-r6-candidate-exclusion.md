# Degree 20, exact multiplicity six: the \(r=6\) branch

**Research status: the first homogeneous-form exclusion is independently reproduced; the higher-order staged exclusion is currently under re-audit.** This is not a proof of the degree-20 Casas–Alvero case.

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

The experimental higher-order branch search is encoded in degree20_m6_r6_staged_audit.py. It is intended to propagate the exact 5-adic label classes compatible with each assignment, merge equal nonzero roots, set zero roots to exact zero, and evaluate homogeneous forms using the 13 cyclotomic coefficient buckets. The two large-support quadratic cases are handled by explicit special-case code; completeness of those classifications still requires an independent audit.

**The old six-stage table is withdrawn and must not be used.** During the independent audit we found that a variable already fixed to exact zero was being reintroduced as a fresh variable in a later stage. The polynomial evaluator still held it at zero, but the child-assignment step could overwrite it, creating spurious states and invalidating the old stage counts. The code now excludes every variable already present in the assignment, including fixed-zero variables. A complete run of this corrected version, with new stage counts and branch-coverage output, is required before any higher-order exclusion can be claimed.

Here a state is a fixed witness pattern \(J\) together with the exact zero/equality classes already imposed on its free witnesses. A label pattern records the restrictions of all compatible 5-adic labels to the assigned variables and the current lowest-form support. A child assignment is retained only if it is compatible with the representative label of that pattern; the child carries precisely the labels in that pattern.

The first-form filter separately eliminates 75 of the 182 \(r=6\) sets. The independently checked first-order census is recorded in Section 7. The prior staged-search output began from 15,832 first-form assignments, but its downstream counts are superseded by the correction above.

For a constant-term contradiction, the audit checks the exact integer
\[
\frac{E(0)}{19}
=\frac{1}{19^2}\sum_{i=6}^{20}\binom{20}{i}B_i
\]
and requires it to be nonzero modulo 19. This gives valuation exactly one; every remaining nonconstant term has strictly larger valuation.

## 6. Current conclusion and audit boundary



At present, only the first-order statement is independently checked: 75 of 182 (r=6) witness patterns are excluded, and 107 remain after that test. The corrected higher-order search has **not** yet been rerun to completion, so no complete (r=6) exclusion is claimed. The external claim that root multiplicities at least seven are impossible comes from Jandhyala's December 2026 not-yet-peer-reviewed AI-assisted preprint; its complete proof has not been independently audited here. The multiplicity-five and lower cases also remain open in this repository.

**Do not cite this note as a theorem excluding multiplicity six.** The next steps are to rerun and independently audit the corrected higher-order search, prove the local lifting/valuation lemmas, and then attack the remaining multiplicity-five and lower strata. The unrestricted Casas–Alvero conjecture remains open.


## 7. Independent audit of the first homogeneous form

A second implementation, `degree20_m6_independent_linear_audit.py`, now computes the constant and linear coefficients of the centroid polynomial directly from the triangular witness recurrence. It does not construct the full sparse multivariate polynomial. For a free witness (x_k), the only degree-one contribution to (b_k) is
[
-(20-k)b_{k+1}(0)x_k;
]
for a centroid witness fixed at (1), the full truncated coefficient vectors propagate.

The implementation compares its linear form against the degree-one part of the separate full sparse expansion for **all 182** (r=6=min J) charts. The two implementations agree chart by chart. It independently reproduces the support-size distribution (11,50,80,33,8), the 85,656 compatible label/chart pairs, the 9,349 pairs passing the linear obstruction, and the 75 excluded / 107 surviving charts. The regression is included in the research CI test discovery.

This audit independently checks the first homogeneous-form census only. It does **not** independently verify the subsequent six-stage lifting/valuation search, nor does it remove the need to prove the p-adic transfer and Newton-polygon hypotheses.
