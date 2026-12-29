# Degree 20: exact first-term sieve for the 43 H2-unit seven-support masks

**Status:** the finite support, witness-type, and first-homogeneous-term calculations for all 43 H2-unit seven-support masks have independent exact checks. The two executable inputs are:

- size7_h2_unit_independent.js: support census, the F19^8 root field, all 12,376 six-column rank checks, and the 599-pattern / 85,760-assignment Taylor sieve;
- degree20_seven_h2_unit_two_value_audit.py: the all-one obstruction and all 2,709 nonempty {1,x}-witness assignments.

The local Hensel argument below explains why the group-diagonal Taylor restriction is valid. This closes the H2-unit seven-support class conditional on the already established algebraic-realization/normalization bridge and the exact support-sieve hypotheses. It does **not** close the 25 H2-degenerate seven-support masks or the full degree-20 problem.

## 1. Exact support census

The 31,824 seven-element subsets of {2,...,19} are filtered by the existing modular support conditions at the primes 2,3,5,7,11,13,17,19. The exact counts are:
\[
31,824\longrightarrow1,381\longrightarrow68.
\]
The last 68 masks satisfy the normalized order-one condition and contain 19. The all-one recurrence splits them into
\[
43\quad\text{with}\quad A_2(0)=H_2f(1)/19\ne0,
\qquad
25\quad\text{with}\quad A_2(0)=0.
\]
The 43 masks are the explicit tuple in degree20_seven_h2_unit_two_value_audit.py; the sieve script independently checks the census sizes and reports 43 and 25.

## 2. The common root polynomial and group-diagonal lifts

Let the six free witness shifts be \(U_i=\theta_i-1\), with the order-one witness normalized to \(\theta_{19}=1\). The normalized coefficient recurrence gives integral polynomials \(A_k(U)\) such that
\[
f(1+U)=19\sum_{k=2}^{18}A_k(U)U^k+20U^{19}+U^{20},
\qquad A_2(0)\in\mathcal O^\times.
\tag{1}
\]
Here \(\mathcal O\) is the valuation ring of a finite extension of \(\mathbb Q_{19}\); the integrality follows because \(\binom{20}{k}\) is divisible by 19 for \(1\leq k\leq18\).

The root \(U=0\) has multiplicity exactly two: \(f(1)=f'(1)=0\) and \(H_2f(1)=19A_2(0)\ne0\). After dividing by \(U^2\), the Newton polygon of (1) has its degree-17 lower edge from the constant coefficient \(19A_2(0)\) to the coefficient \(20U^{17}\); the \(U^{18}\) coefficient is a unit and lies on the final horizontal edge. Thus the other 17 roots reducing to \(U=0\) all have valuation \(1/17\). Choose one nonzero witness shift of that valuation as \(\pi\), and rescale the valuation so that
\[
v(\pi)=1,\qquad v(19)=17.
\]
Every nonzero witness shift has valuation at least that of \(\pi\), so write \(U_i=\pi Z_i\) with \(Z_i\in\mathcal O\), and at least one \(Z_i=1\).

Substituting \(U=\pi Z\) in (1) and dividing by \(\pi^{19}\) gives the common root polynomial with reduction
\[
\overline P_0(Z)=\bar\epsilon A_2(0)Z^2+20Z^{19}.
\]
Since the chosen actual witness has \(Z=1\), its root equation forces
\[
\bar\epsilon A_2(0)=-20,\qquad
\overline P_0(Z)=20Z^2(Z^{17}-1).
\tag{2}
\]
Every nonzero residue root is therefore in \(\mu_{17}\subset\mathbb F_{19^8}\), and it is simple:
\[
\overline P_0'(\zeta)=20\cdot17\,\zeta^{18}\ne0
\qquad(\zeta\in\mu_{17}).
\]
If \(Z_i\equiv0\pmod\pi\) but \(U_i\ne0\), then \(v(U_i)>1\). In (1), the term \(19A_2(U_i)U_i^2\) has strictly smaller valuation than every \(19A_k(U_i)U_i^k\) with \(k\ge3\), and also smaller valuation than \(20U_i^{19}\) and \(U_i^{20}\). It cannot cancel, contradicting \(f(1+U_i)=0\). Hence zero residue means \(U_i=0\) exactly.

Finally, if two shifts have the same nonzero residue \(\zeta\in\mu_{17}\), they are roots of the same polynomial \(f(1+\pi Z)/\pi^{19}\) in the same simple Hensel residue class. Hensel uniqueness makes their actual shifts equal. Thus every actual six-tuple lies in the group-diagonal subspace indexed by:
- group 0: the exact shift \(U_i=0\), i.e. witness value 1;
- groups 1 through \(t\): distinct nonzero roots in \(\mu_{17}\), with all coordinates in one group equal as actual characteristic-zero shifts.

This is the degree-seven version of the group-diagonal Hensel argument; its proof uses only degree 20 and \(A_2(0)\ne0\), not the number of support indices.

## 3. The witness-type restriction for all 43 masks

For a fixed support, assign each of the six free witnesses either the value 1 or one common indeterminate \(x\). The triangular recurrence determines \(f\) over \(\mathbb Z[x]\). A solution of that witness pattern would force
\[
F(x)=f(1)=0,\qquad J(x)=f(x)=0.
\]
For every nonempty subset assigned \(x\), the audit finds a prime \(p\) for which:
1. the leading coefficient of both \(F\) and \(J\) remains nonzero modulo \(p\);
2. \(\gcd_{\mathbb F_p[x]}(F,J)=1\).

The all-one pattern is excluded by its exact nonzero centroid obstruction. The 43 supports therefore have no witness assignment using only \(\{1,x\}\), so each actual solution would have at least two distinct non-1 witness values. Since zero-residue shifts are exactly zero and equal nonzero \(\mu_{17}\) residues have equal lifts, the partition of the six witnesses has at least two nonzero groups. This is precisely the restriction top >= 2 in the finite Taylor enumeration.

The exact count is
\[
43\cdot(2^6-1)=2,709
\]
nonempty assignments. All are certified:
\[
2,685\text{ certificates modulo }1009,\qquad
24\text{ certificates modulo }1013.
\]

## 4. The first nonzero restricted centroid term

Set
\[
G(U_1,\ldots,U_6)=f(1)/19\in\mathbb Z_{19}[U_1,\ldots,U_6].
\]
The script reconstructs \(G\) through total degree six from the full triangular recurrence, not from an interpolated sample.

A group pattern is a restricted-growth string assigning each of the six witness coordinates either to group 0 or to one of the nonzero groups \(1,\ldots,t\). The first nonzero group is normalized to residue 1, and the remaining group residues are distinct elements of \(\mu_{17}\). The first-order centroid equation is imposed by requiring the sum of the six independent gradient coefficients in each nonzero group to be zero.

For each admissible pattern, let \(G_d\) be the first nonzero homogeneous component of the restricted polynomial \(G\), after the constant and linear components have vanished by normalization and the group-sum condition. The verifier enumerates all injective assignments
\[
1,\zeta_2,\ldots,\zeta_t\in\mu_{17}
\]
and evaluates \(G_d\) exactly in \(\mathbb F_{19^8}\). The leading term is nonzero for every assignment.

The residue field is represented as
\[
\mathbb F_{19}[z]/(z^8+7z^7+9z^6+10z^5+15z^4+10z^3+9z^2+7z+1).
\]
The updated JavaScript verifier now checks Rabin irreducibility:
\[
z^{19^8}=z,\qquad
\gcd(h,z^{19^4}-z)=1,
\]
and checks that \(1,z,\ldots,z^{16}\) give 17 distinct roots of \(z^{17}-1\). It also verifies that every six-element subset of these 17 vectors is linearly independent; there are \(\binom{17}{6}=12,376\) such subsets.

The exact Taylor-sieve output is:
| Quantity | Exact count |
|---|---:|
| H2-unit support masks | 43 |
| first-order-compatible group patterns | 599 |
| injective residue assignments inspected | 85,760 |
| assignments where the first nonzero restricted centroid term vanishes | 0 |

Because the actual p-adic witness vector remains in the same group-diagonal subspace through all Hensel corrections, a nonzero first restricted homogeneous term cannot be cancelled by higher corrections: every later term has strictly larger \(\pi\)-valuation. This contradicts \(G=0\) for each of the 43 H2-unit masks.

## 5. Reproduction and scope

Run:
~~~sh
node research/casas-alvero/size7_h2_unit_independent.js
python3 research/casas-alvero/degree20_seven_h2_unit_two_value_audit.py
~~~

The two commands are wired into the Casas-Alvero Actions workflow on the accompanying branch. At the time this note was added, the corresponding GitHub Actions run was pending; the mathematical counts above are independently reproduced in the local arithmetic audit, but CI should be allowed to complete before merging.

This treats only the 43 H2-unit seven-support masks. The 25 H2-degenerate masks remain unresolved as a class; some individual masks have separate support-specific arguments, including the S1 work in PR #134. No complete seven-support, degree-20, or full Casas-Alvero theorem is claimed.
