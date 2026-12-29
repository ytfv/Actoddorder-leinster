# Degree 20, multiplicity six: cyclotomic lowest-form obstruction

**Status:** exact elimination of 75 of the 182 first-unit-index-six witness patterns at the first nonzero homogeneous order. 107 patterns remain. This is not yet a proof that multiplicity six is impossible.

## 1. The \(r=6\) scaled equation

Take one of the 182 sets from the m-6 two-prime sieve (degree20-m6-sieve.md) with first unit index \(r=6=\min J\). At \(p=19\), the Newton-polygon slope is
\[
t=\frac1{19-r}=\frac1{13}.
\]
The scaled polynomial from the local test has
\[
h(z)=A_6,\qquad D=A_6,\qquad
H(z)=A_6(1-z^{13}),\qquad A_6=\binom{20}{6}/19\not\equiv0\pmod{19}.
\]
Thus every nonzero scaled witness residue is a 13th root of unity, and zero scaled residue means the witness is exactly zero because \(H(0)\ne0\). All roots of \(zH(z)\) are simple.

The free witness slots are precisely \(i\notin J\). If two such slots have the same nonzero scaled residue, the simple-root divided-difference argument forces the corresponding witnesses to be exactly equal. Their reductions modulo 5 must therefore have the same label \(s_i\in\{0,1,-1\}\).

## 2. Cyclotomic lemma

Since \(19\) has multiplicative order 12 modulo 13, the cyclotomic polynomial
\[
\Phi_{13}(T)=1+T+\cdots+T^{12}
\]
is irreducible over \(\mathbb F_{19}\). Let \(\zeta\) be a primitive 13th root of unity. Suppose
\[
L(x)=\sum_{i\in S}a_i x_i=0,\qquad |S|\le5,\qquad
x_i\in\{0,1,\zeta,\ldots,\zeta^{12}\}.
\]
Group the nonzero terms by exponent: \(C_e=\sum_{i:x_i=\zeta^e}a_i\). Then
\[
\sum_{e=0}^{12}C_e\zeta^e=0.
\]
The polynomial \(\sum C_eT^e\) has degree at most 12, so it is a scalar multiple of \(\Phi_{13}\). But at most five exponent classes occur, leaving at least eight zero coefficients; the scalar must be zero. Therefore every group sum \(C_e\) is zero.

Now impose the 5-adic labels. A nonzero scaled root cannot be shared by slots with different 5-adic labels. Every slot with label \(+1\) or \(-1\) must have a nonzero scaled root. Consequently a necessary condition for \(L=0\) is
\[
\boxed{\sum_{i\in S:\ s_i=1}a_i=0,\qquad
       \sum_{i\in S:\ s_i=-1}a_i=0\quad\text{in }\mathbb F_{19}.}
\]
It is also sufficient for the linear form alone: put all \(+1\)-labelled variables at one 13th root, all \(-1\)-labelled variables at a different 13th root, and all zero-labelled variables at zero. This uses only two of the thirteen nonzero roots.

This turns a finite-field extension calculation into two small coefficient sums.

## 3. Exact computation

For each of the 182 sets \(J\), the script degree20_m6_linear_test.py constructs the full centroid polynomial
\[
E(\mathbf y)=-1+\sum_{i=6}^{18}\frac1{19}\binom{20}{i}b_i(\mathbf y)
\quad\text{over }\mathbb F_{19}
\]
using the exact downward witness recursion, and extracts its lowest homogeneous part. Every one of the 182 lowest parts is linear, with support size at most five.

The exact counts are:

| lowest-form support size | number of cases |
|---:|---:|
| 1 | 11 |
| 2 | 50 |
| 3 | 80 |
| 4 | 33 |
| 5 | 8 |
| **total** | **182** |

Across the cases there are 85,656 compatible (case, 5-adic-label) pairs. Exactly 9,349 pass the two cyclotomic coefficient-sum conditions. Therefore:

**75 cases eliminated.**

- 75 of the 182 \(r=6\) patterns have no compatible 5-adic label for which the first homogeneous form can vanish.
- 107 patterns survive this first-order test.
- No claim is made about the 107 survivors; they require higher-order centroid terms and/or another prime.

## 4. Reproduction and verification

\`\`\`sh
python3 research/casas-alvero/degree20_multiplicity_sieve.py --m 6
python3 research/casas-alvero/degree20_m6_linear_test.py --json m6_linear_audit.json
\`\`\`

The first script reproduces the m=7 and m=8 counts reported in Jandhyala's not-yet-peer-reviewed, AI-assisted Hexagon preprint. The author reports two independent implementations and mutation testing; matching the counts is a regression check, not an independent validation of the source proof. The second checks \(\operatorname{ord}_{13}(19)=12\), recomputes the 182 cases, asserts linearity and support size at most five, and writes every surviving case and its exact linear form when the --json option is supplied.

The sparse polynomial construction was cross-checked against direct symbolic expansion for representative cases. A full independent implementation and higher-order lifts are still required before this can be treated as a proof certificate.
