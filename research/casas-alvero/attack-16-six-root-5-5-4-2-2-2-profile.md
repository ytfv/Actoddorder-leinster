# Attack 16 — exclude the six-root profile \((5,5,4,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate. All eight valuation charts and all 4,353 symmetry-reduced witness systems generate the unit ideal over the common prime \(\mathbb F_{19}\). The full multiplicity-preserving stabilizer is used in every chart. No unverified global bound on root multiplicities is assumed. CI remains the repository reproduction gate.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{5,5,4,2,2,2\}.
\]

This excludes one of the 90 six-part multiplicity profiles; it does not settle the six-root case.

## Hasse-witness equations

Let the six roots be \(\alpha_0,\ldots,\alpha_5\) with multiplicities \(m_0,\ldots,m_5\), a permutation of \((5,5,4,2,2,2)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear, with unique root the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition makes \(c\) a root; translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Then
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j).
\]
Here the maximum multiplicity is 5, so Hasse orders 18,17,16,15 are above every root multiplicity. For arbitrary, independently selected witness roots \(j_{18},j_{17},j_{16},j_{15}\), a hypothetical solution must satisfy
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Valuation normalization and eight charts

Choose a place above 19 on the number field of a hypothetical algebraic solution. Translate the centroid to zero, choose a nonzero root difference of minimum 19-adic valuation, and scale it to one. All normalized coordinates are integral. The normalized root is not assumed to have maximal multiplicity; both its multiplicity and the centroid-root multiplicity vary over the full profile.

Write the roots as \((0,1,x,y,z,w)\). The centroid equation gives
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
The final multiplicity \(m_5\) equals 2 in all eight charts and is therefore invertible modulo 19.

| Multiplicities on \((0,1,x,y,z,w)\) | Permutable labels | Group size | Witness orbits |
|---|---|---:|---:|
| \((2,2,5,5,4,2)\) | \(2,3\) | 2 | 776 |
| \((2,4,5,5,2,2)\) | \(2,3\) and \(4,5\) | 4 | 456 |
| \((2,5,5,4,2,2)\) | \(4,5\) | 2 | 776 |
| \((4,2,5,5,2,2)\) | \(2,3\) and \(4,5\) | 4 | 456 |
| \((4,5,5,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((5,2,5,4,2,2)\) | \(2,3\) | 2 | 776 |
| \((5,4,5,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((5,5,4,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| **Total** |  |  | **4,353** |

Two charts have two separate equal-multiplicity classes among positions 2 through 5. Their symmetries are \(S_2\times S_2\); the two transpositions are applied independently. The implementation never swaps roots of different multiplicities.

## Exact calculation over one common prime

After eliminating \(w\), form all 24 root-difference polynomials \(E_{j,q}=e_q(\Delta_j)\) for \(j=0,\ldots,5\) and \(q=2,3,4,5\). Reduce their rational coefficients exactly modulo 19. For each symmetry orbit of witness assignments, compute the Gröbner basis of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq\mathbb F_{19}[x,y,z]
\]
in graded reverse lexicographic order.

| Chart | Systems | Unit ideals |
|---|---:|---:|
| \((2,2,5,5,4,2)\) | 776 | 776 |
| \((2,4,5,5,2,2)\) | 456 | 456 |
| \((2,5,5,4,2,2)\) | 776 | 776 |
| \((4,2,5,5,2,2)\) | 456 | 456 |
| \((4,5,5,2,2,2)\) | 371 | 371 |
| \((5,2,5,4,2,2)\) | 776 | 776 |
| \((5,4,5,2,2,2)\) | 371 | 371 |
| \((5,5,4,2,2,2)\) | 371 | 371 |
| **Total** | **4,353** | **4,353** |

Every ideal is the unit ideal over \(\mathbb F_{19}\), hence remains the unit ideal over its algebraic closure. This excludes common zeros over all residue-field extensions, not only \(\mathbb F_{19}\)-rational points.

## Characteristic-zero transfer

### Algebraic point with distinct roots

The number-field step must retain the open condition that the six roots are distinct. Relabel the centroid root as \(\alpha_0\) and translate so that \(\alpha_0=0\). For a fixed four-tuple of Hasse-witness labels, use variables \(\alpha_1,\ldots,\alpha_5,u\) and impose the centroid relation
\[
\sum_{i=1}^{5}m_i\alpha_i=0,
\]
the four root-difference Hasse equations for the selected witnesses, and
\[
u\prod_{0\le i<j\le5}(\alpha_i-\alpha_j)-1=0.
\]
The last equation is the inverse-Vandermonde condition; it makes pairwise distinctness an affine equation rather than silently passing from an open set to its closure. A hypothetical solution over any characteristic-zero extension gives a point of this \(\mathbb Q\)-scheme, so its defining ideal is proper. After extension to \(\overline{\mathbb Q}\) it remains proper, and the weak Nullstellensatz supplies an algebraic point with the same nonvanishing Vandermonde product. Its coordinates lie in a finite number field \(L\).

Only after this step do we choose a place of \(L\) above the fixed prime and normalize a nonzero root difference of minimum valuation to \(1\). The chosen root may depend on the place; the complete centroid/minimum-root chart list covers every possibility. The inverse-Vandermonde condition guarantees that the characteristic-zero roots are still distinct when the minimum is chosen. Reduction may subsequently make roots coincide, which is allowed because a unit ideal excludes all affine common zeros, including such residue-field degenerations.

Fix the four witness labels of a hypothetical solution. Their equations define a finite-type scheme over \(\mathbb Q\); if nonempty it has a closed point over a finite extension of \(\mathbb Q\). Extend a place above 19 to this number field. The minimum-valuation normalization places all five nonzero root coordinates in the valuation ring and one equals 1, so the point lies in one of the eight charts.

The centroid equation remains eliminable because \(19\nmid m_5=2\). The four witness equations are integral in the normalized coordinates and reduce to a common zero over the algebraic closure of \(\mathbb F_{19}\). This contradicts the corresponding unit ideal. Distinct roots may merge after reduction; the unit ideal excludes all affine common zeros, including these degenerations. Therefore this multiplicity profile is excluded in characteristic zero.

## Reproduction and scope

Use the generic engine degree20_six_root_fixed_prime.py, profile runner attack_degree20_six_root_5_5_4_2_2_2.py, and test file test_attack_degree20_six_root_5_5_4_2_2_2.py. Run the tests by unittest discovery under research/casas-alvero.

The regression checks all eight charts, full symmetry-group sizes and orbit coverage, all 192 Hasse equations against direct Taylor expansion and the previous profile builder, and all 4,353 exact unit-ideal computations.

This is one additional six-root multiplicity-profile exclusion. It is not formalized in Lean or independently reproduced by a second computer algebra system. The other six-root profiles, cases with seven or more distinct roots, and the full conjecture remain open.
