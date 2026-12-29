# Attack 15 — exclude the six-root profile \((6,4,4,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate. All eight valuation charts and all 4,353 symmetry-reduced witness systems produce the unit ideal over the single prime \(\mathbb F_{19}\). The computation uses the full multiplicity-preserving stabilizer, including charts with two distinct equal-multiplicity classes. It does not rely on the unverified global multiplicity-six claim. CI remains the repository reproduction gate.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{6,4,4,2,2,2\}.
\]

This excludes one of the 90 six-part multiplicity profiles, not the full six-root case.

## Hasse-witness equations

Let the roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\) a permutation of \((6,4,4,2,2,2)\). The nineteenth Hasse derivative is linear and its unique zero is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition for order 19 forces this centroid to be a root. Translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The Taylor expansion at \(\alpha_j\) gives
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j).
\]
All multiplicities are at most 6, so these identities apply at every root for \(d=18,17,16,15\). The witnesses for these orders are independent, and all \(6^4\) labelled choices are enumerated before symmetry reduction.

## Exhaustive valuation charts

Extend a 19-adic valuation to the number field of a hypothetical algebraic solution. Translate the centroid to zero, choose a nonzero root difference of minimum valuation, and scale it to one. Every other normalized coordinate is integral. The chosen root may have any multiplicity, not merely a maximal one.

Write the roots as \((0,1,x,y,z,w)\) and eliminate the final coordinate using
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
For all eight charts \(m_5=2\), which is a unit modulo 19.

| Multiplicities on \((0,1,x,y,z,w)\) | Equal-multiplicity permutations | Group size | Witness orbits |
|---|---|---:|---:|
| \((2,2,6,4,4,2)\) | \(3,4\) | 2 | 776 |
| \((2,4,6,4,2,2)\) | \(4,5\) | 2 | 776 |
| \((2,6,4,4,2,2)\) | \(2,3\) and \(4,5\) | 4 | 456 |
| \((4,2,6,4,2,2)\) | \(4,5\) | 2 | 776 |
| \((4,4,6,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((4,6,4,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((6,2,4,4,2,2)\) | \(2,3\) and \(4,5\) | 4 | 456 |
| \((6,4,4,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| **Total** |  |  | **4,353** |

Two charts have two different symmetry classes: in \((2,6,4,4,2,2)\) and \((6,2,4,4,2,2)\), the equal multiplicity-4 pair and equal multiplicity-2 pair must be permuted separately. The code uses the full subgroup of \(S_4\) that preserves each root multiplicity; it does not exchange roots between those classes.

## Exact fixed-prime calculation

For every chart, substitute the centroid expression for \(w\) into all 24 elementary-symmetric equations \(E_{j,q}=e_q(\Delta_j)\), with \(j=0,\ldots,5\) and \(q=2,3,4,5\). Reduce coefficients exactly modulo 19. For each witness orbit, compute the Gröbner basis of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq\mathbb F_{19}[x,y,z]
\]
using graded reverse lexicographic order.

| Chart | Systems | Unit ideals |
|---|---:|---:|
| \((2,2,6,4,4,2)\) | 776 | 776 |
| \((2,4,6,4,2,2)\) | 776 | 776 |
| \((2,6,4,4,2,2)\) | 456 | 456 |
| \((4,2,6,4,2,2)\) | 776 | 776 |
| \((4,4,6,2,2,2)\) | 371 | 371 |
| \((4,6,4,2,2,2)\) | 371 | 371 |
| \((6,2,4,4,2,2)\) | 456 | 456 |
| \((6,4,4,2,2,2)\) | 371 | 371 |
| **Total** | **4,353** | **4,353** |

Every ideal is the whole polynomial ring, so the same conclusion holds over the algebraic closure of \(\mathbb F_{19}\). This is an ideal-membership computation, not a finite-field point search.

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

Fix the four witness labels in a hypothetical characteristic-zero solution. The equations define a finite-type scheme over \(\mathbb Q\); a nonempty such scheme has a closed point over a finite extension of \(\mathbb Q\). Choose a place above 19 in that number field. The minimum-valuation normalization gives integral root coordinates and one normalized coordinate equal to 1, placing the point in one of the eight charts.

The centroid equation remains eliminable after reduction because \(19\nmid m_5=2\). The four Hasse equations have integral coefficients in the normalized coordinates and so reduce to a common zero over the algebraic closure of \(\mathbb F_{19}\). This contradicts the unit ideal for the relevant chart and witness orbit. Distinct roots may merge on reduction; the unit ideal excludes every affine common zero, including those with repeated coordinates. Thus the profile is excluded in characteristic zero.

## Reproduction and scope

The generic exact-algebra engine is degree20_six_root_fixed_prime.py. The profile runner and regression test are attack_degree20_six_root_6_4_4_2_2_2.py and test_attack_degree20_six_root_6_4_4_2_2_2.py. Run the test with unittest discovery under research/casas-alvero.

The regression verifies all eight charts, the multiplicity-preserving symmetry groups, all raw witness assignments, all 192 Hasse equations against direct Taylor expansion and the earlier equation builder, and the 4,353 exact unit-ideal calculations.

This is one multiplicity-profile exclusion only. It is not formalized in Lean or independently reproduced by a second computer algebra system. The remaining six-root profiles, the seven-or-more-root cases, and the full conjecture remain open.
