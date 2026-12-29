# Attack 04 — exclude four distinct roots in degree 20

**Status:** exact finite algebraic rederivation, conditional on the degree-20 multiplicity bound \(M\leq6\) claimed in Jandhyala's December 2026 preprint. **This is not a new theorem:** Castryck–Laterveer–Ounaïes (2014), Theorem 13, already prove unconditionally that every complex Casas–Alvero polynomial has at least five distinct roots. The calculation below is therefore a redundant degree-20 certificate, not a new restriction. The Jandhyala source page also labels the work primarily AI-generated and says no part has been checked and understood by a human; treat its multiplicity bound as unverified until independently audited. The 22 polynomial coprimality checks themselves are exact and have modular certificates over \(\mathbb F_{19}\).

## 1. Proposition

Assume a monic degree-20 Casas–Alvero polynomial has every root multiplicity at most 6. Then it cannot have exactly four distinct roots.

Consequently, assuming the unverified Jandhyala multiplicity bound, this calculation also yields at least five distinct roots in degree 20. This conclusion is already subsumed by the unconditional 2014 theorem cited above.

## 2. Root-difference formula

Let the distinct roots be \(\alpha_1,\ldots,\alpha_r\), with multiplicities \(m_1,\ldots,m_r\), summing to 20. For each root index \(j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\).

From
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\]
the order-\(k\) Hasse derivative satisfies
\[
H_kf(\alpha_j)=e_{20-k}(\Delta_j)
\qquad(k\geq m_j).
\]
Since \(m_j\leq6\), this applies to \(k=17,18,19\).

The order-19 Hasse derivative is linear. Its unique root is the weighted centroid
\[
\frac1{20}\sum_{\ell=1}^r m_\ell\alpha_\ell.
\]
The CA property forces that centroid to be one of the roots. Translate that root to 0 and scale a second distinct root to 1.

## 3. Four-root reduction

Suppose \(r=4\), and let the ordered multiplicities at roots \(0,1,x,y\) be \((m_1,m_2,m_3,m_4)\). The centroid condition gives
\[
m_2+m_3x+m_4y=0,\qquad
y=-\frac{m_2+m_3x}{m_4}.
\]
For \(j=1,\ldots,4\), define
\[
E_{j,s}(x)=e_s(\Delta_j),\qquad
P_s(x)=\prod_{j=1}^4 E_{j,s}(x).
\]
For order 18, some root must witness the derivative, so \(P_2(x)=0\). For order 17, some root must witness it, so \(P_3(x)=0\). Thus a four-root CA polynomial would give a common root of \(P_2,P_3\).

The multiplicity bound leaves exactly five unordered four-part profiles:
\[
(6,6,6,2),\ (6,6,5,3),\ (6,6,4,4),\
(6,5,5,4),\ (5,5,5,5).
\]
The centroid root and the normalized root are ordered, but the remaining two roots can be swapped. Therefore it is enough to check 22 ordered multiplicity tuples, with \(m_3\leq m_4\).

## 4. Exact coprimality certificate

For each of the 22 tuples, the code constructs \(P_2,P_3\) exactly in \(\mathbb Q[x]\), clears denominators and integer content, then reduces the primitive integer polynomials modulo 19. Both degrees are preserved, and the reductions have gcd 1 in \(\mathbb F_{19}[x]\). Hence their resultant is nonzero modulo 19, so the original polynomials are coprime over \(\mathbb Q[x]\) and have no common root over \(\overline{\mathbb Q}\).

A second implementation constructs the same elementary-symmetric products directly in \(\mathbb F_{19}[x]\), without using SymPy's rational polynomial expansion. The two constructions are checked to agree up to nonzero scalar, and a separately implemented Euclidean algorithm verifies gcd 1.

| Multiplicities \((m_1,m_2,m_3,m_4)\) | \(\deg P_2\) | \(\deg P_3\) | \(\operatorname{lc}(P_2)\bmod19\) | \(\operatorname{lc}(P_3)\bmod19\) | \(\operatorname{Res}(P_2,P_3)\bmod19\) |
|---|---:|---:|---:|---:|---:|
| (2,6,6,6) | 8 | 10 | 8 | 17 | 11 |
| (6,2,6,6) | 8 | 10 | 18 | 3 | 9 |
| (6,6,2,6) | 8 | 12 | 10 | 11 | 9 |
| (3,5,6,6) | 8 | 10 | 8 | 3 | 9 |
| (3,6,5,6) | 8 | 12 | 10 | 5 | 6 |
| (5,3,6,6) | 8 | 10 | 12 | 6 | 1 |
| (5,6,3,6) | 8 | 12 | 2 | 5 | 11 |
| (6,3,5,6) | 8 | 12 | 10 | 5 | 9 |
| (6,5,3,6) | 8 | 12 | 14 | 9 | 9 |
| (6,6,3,5) | 8 | 12 | 1 | 14 | 1 |
| (4,4,6,6) | 8 | 10 | 18 | 7 | 1 |
| (4,6,4,6) | 8 | 12 | 13 | 10 | 1 |
| (6,4,4,6) | 8 | 12 | 13 | 10 | 7 |
| (6,6,4,4) | 8 | 10 | 4 | 11 | 9 |
| (4,5,5,6) | 8 | 12 | 14 | 8 | 1 |
| (4,6,5,5) | 8 | 10 | 16 | 17 | 9 |
| (5,4,5,6) | 8 | 12 | 14 | 8 | 1 |
| (5,5,4,6) | 8 | 12 | 14 | 4 | 1 |
| (5,6,4,5) | 8 | 12 | 14 | 15 | 16 |
| (6,4,5,5) | 8 | 10 | 16 | 11 | 7 |
| (6,5,4,5) | 8 | 12 | 4 | 15 | 6 |
| (5,5,5,5) | 8 | 10 | 1 | 17 | 1 |

In every row the modular gcd has degree zero, and the displayed resultant residue is nonzero. The nonzero leading coefficients certify that the exact degrees survive reduction; the nonzero resultant residues are the compact certificates that the exact rational polynomials are coprime.

## 5. Reproduction

From this directory:
\`\`\`sh
python3 degree20_four_root_exclusion.py
python3 -m unittest -v test_degree20_four_root_exclusion.py
\`\`\`

The script uses SymPy for the exact \(\mathbb Q[x]\) construction and an independent, small pure-Python polynomial implementation over \(\mathbb F_{19}\) for the modular gcd. The test suite checks all 22 cases and the degree profile.

## 6. What remains

This excludes only four-distinct-root profiles, conditional on the multiplicity-six input. Since the at-least-five-distinct-roots conclusion is already known unconditionally, this calculation adds no new theorem. The residual degree-20 problem is still governed by the unresolved higher-root configurations; the multiplicity-at-most-6 input remains unverified. The next target is the 18 five-root multiplicity profiles; after centroid and affine normalization, these lead to two-variable systems. No degree-20 solution is claimed.
