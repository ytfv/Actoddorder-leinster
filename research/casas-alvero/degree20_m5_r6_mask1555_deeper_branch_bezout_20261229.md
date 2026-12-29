# Degree 20 M=5, r=6, mask 1555: all-free-witnesses in the zero outer phase

**Scope.** This note excludes the subbranch of the \(c_0=0\) case in which *every* free derivative witness has outer phase zero. It does not exclude mixed assignments in which one or more free witnesses have one of the thirteen nonzero phases of \(Z(1-Z^{13})\). Together with the companion nonzero-active note, this is still not a complete exclusion of mask \(J=1555\).

The standard-library verifier is \`degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.py\`. On execution it generates the 511 explicit modular Bézout rows in \`degree20_m5_r6_mask1555_deeper_branch_bezout_20261229.json\`; it verifies each row directly.

## 1. The exact root assignment in this subbranch

For \(J=1555\), the marked and free indices are
\[
J_0=\{5,6,9,14,15\},\qquad
F=\{7,8,10,11,12,13,16,17,18\}.
\]
In the all-zero-active branch the outer residual polynomial is
\[
H_0(Z)=Z(1-Z^{13}) .
\]
All fourteen roots of \(H_0\) are simple in characteristic 19: \(H'_0(0)=1\), and for \(\zeta^{13}=1\),
\[
H'_0(\zeta)=1-14\zeta^{13}=-13\ne0.
\]
Thus Hensel uniqueness gives exactly one root of the original residual factor in the phase-zero residue disk. Denote that root by \(t\). It is nonzero, because the root at zero has multiplicity exactly five, so after factoring \(X^5\) the residual factor does not vanish at zero.

Now impose the subbranch condition that every free witness has zero outer phase. Each such witness is a root of \(f\) in the phase-zero disk, so it is either the exact root \(0\), or the unique deeper root \(t\). There is therefore a subset \(S\subseteq F\) such that
\[
y_i=1\quad(i\in J_0),\qquad
y_i=t\quad(i\in S),\qquad
y_i=0\quad(i\in F\setminus S).
\tag{1}
\]
This is an exhaustive parametrisation of this subbranch. No zero phase is silently identified with the exact zero root.

## 2. The exact one-variable equations

For every subset \(S\subseteq F\), specialize the descending recurrence
\[
b_{20}=1,\quad b_{19}=-1,\qquad
b_i=-\sum_{j=i+1}^{20}\binom{20-i}{j-i}b_jy_i^{\,j-i}
\quad(i=18,\ldots,5)
\tag{2}
\]
using (1). The resulting \(b_i(t)\) are integer polynomials. Define
\[
E_S(t)=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i(t),
\qquad
F_S(t)=\frac{f(t)}{t^5}
=\sum_{i=5}^{20}\binom{20}{i}b_i(t)t^{i-5}.
\tag{3}
\]
The centroid root \(1\) gives \(E_S(t)=f(1)/19=0\). If \(S\ne\varnothing\), at least one derivative witness is \(t\), hence the CA condition \(f(y_i)=0\) gives \(F_S(t)=0\) (and \(t\ne0\)).

If \(S=\varnothing\), exact descent gives
\[
E_\varnothing(t)=17\,665\,471\,255\ne0,
\]
so the empty assignment is directly impossible.

## 3. All 511 nonempty assignments have explicit modular Bézout certificates

For each of the \(2^9-1=511\) nonempty subsets \(S\subseteq F\), the verifier constructs \(E_S,F_S\) over \(\mathbb Z[t]\). It searches the primes
\[
2,3,5,7,11,13,17,19,23,29,31,\ldots,199
\]
for a prime \(p_S\) such that both degrees are preserved and
\[
\gcd_{\mathbb F_{p_S}[t]}(\overline E_S,\overline F_S)=1.
\]
It then records the extended-Euclidean coefficients \(U_S,V_S\) and checks coefficient-by-coefficient that
\[
U_S\overline E_S+V_S\overline F_S=1
\quad\text{in }\mathbb F_{p_S}[t].
\tag{4}
\]
The degree-preservation check is important: if \(E_S,F_S\) had a nonconstant common factor over \(\mathbb Q[t]\), its primitive integral representative would remain nonconstant modulo any selected prime at which both polynomial degrees are preserved. Equation (4) rules this out.

The selected-prime distribution is:

| Prime | Number of subsets |
|---:|---:|
| 7 | 226 |
| 11 | 154 |
| 13 | 69 |
| 23 | 54 |
| 29 | 8 |
| **Total** | **511** |

The largest degree of either Bézout coefficient is 14. The generated JSON file contains, for every subset, its bit mask, the exact set \(S\), the selected prime, both polynomial degrees, and the coefficient lists of \(U_S,V_S\). On every run, the verifier reconstructs the integer recurrences and rechecks all 511 identities; it does not trust the stored certificate rows.

Consequently no \(t\) can satisfy the required pair \(E_S(t)=F_S(t)=0\), for any nonempty \(S\). Along with the empty-set calculation, this excludes the entire all-free-witnesses-zero-outer-phase subbranch.

## 4. Exact computations retained for the mixed-phase continuation

The same verifier also recomputes the homogeneous terms \(E_1,\ldots,E_5\) of
\[
E=-1+\sum_{i=5}^{18}\frac{\binom{20}{i}}{19}b_i
\]
from (2), with \(y_i=qz_i\) for \(i\in F\), and checks their reductions modulo 19. In particular, after setting the variables indicated to zero, it verifies the restricted identities
\[
\begin{aligned}
E_3\big|_{z_7=z_8=z_{13}=z_{17}=z_{18}=0}
   &=z_{12}^3+11z_{16}^3,\\
E_4\big|_{z_7=z_8=z_{12}=z_{13}=z_{16}=z_{17}=z_{18}=0}
   &=11z_{11}^4,\\
E_5\big|_{z_7=z_8=z_{11}=z_{12}=z_{13}=z_{16}=z_{17}=z_{18}=0}
   &=3z_{10}^5.
\end{aligned}
\tag{5}
\]
These are exact finite-field coefficient identities, not assertions that the mixed-phase branch has already been eliminated. For the phase set \(0\cup\mu_{13}\), the cyclotomic polynomial \(\Phi_{13}\) is irreducible over \(\mathbb F_{19}\), since \(\operatorname{ord}_{13}(19)=12\); this is the relevant algebraic field structure for any further mixed-phase enumeration.

## 5. Precise remaining gap

The unresolved part of \(J=1555\) is now restricted to the mixed \(c_0=0\) branches: at least one free witness has a nonzero outer phase \(\zeta\) with \(\zeta^{13}=1\), while \(\alpha_8=\alpha_{18}=0\) as forced by the pair \(E_1=0,c_0=0\). The present certificate does not exclude these assignments or their interactions with the deeper root \(t\).

The separate note \`degree20_m5_r6_mask1555_nonzero_phase_E2_20261229.md\` excludes the \(c_0=13\) branch. No complete exclusion of mask \(1555\), all of \(M=5\), or degree 20 is claimed here.
