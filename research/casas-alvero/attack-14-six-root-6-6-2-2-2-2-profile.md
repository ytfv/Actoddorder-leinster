# Attack 14 — exclude the six-root profile \((6,6,2,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate. The four valuation charts and all 1,349 symmetry-reduced witness systems have unit ideal over the same prime \(\mathbb F_{19}\). The computation uses the full multiplicity-preserving symmetry group, including two distinct equal-multiplicity classes in one chart. It does not rely on the unverified multiplicity-six bound.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{6,6,2,2,2,2\}.
\]

This excludes one of the 90 six-part multiplicity profiles; it does not settle degree 20 or the unrestricted conjecture.

## Hasse-witness equations

Let the roots be \(\alpha_0,\ldots,\alpha_5\) with multiplicities \(m_0,\ldots,m_5\), a permutation of \((6,6,2,2,2,2)\). The nineteenth Hasse derivative is linear with unique root
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 CA condition makes this centroid a root; translate it to \(\alpha_0=0\).

At a root \(\alpha_j\), define \(\Delta_j\) to contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Then
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)
\]
for \(d\ge m_j\). Since every multiplicity is at most 6, all four orders \(18,17,16,15\) are above every root multiplicity. For arbitrary, independent witnesses \(j_{18},j_{17},j_{16},j_{15}\), the necessary equations are
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Valuation normalization and charts

Choose a place above 19 on the number field of a hypothetical algebraic solution. Among the five nonzero root differences from the centroid, choose one of minimum valuation and scale it to 1. All normalized root coordinates then lie in the valuation ring. This root is not required to have maximal multiplicity.

Writing the roots as \((0,1,x,y,z,w)\), the weighted-centroid equation eliminates the last coordinate:
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Here \(m_5=2\) in all four charts, hence is invertible modulo 19.

The exhaustive chart list is:

| Multiplicities on \((0,1,x,y,z,w)\) | Permutable labels | Group size | Witness orbits |
|---|---:|---:|---:|
| \((2,2,6,6,2,2)\) | \(2,3\) and \(4,5\) | 4 | 456 |
| \((2,6,6,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((6,2,6,2,2,2)\) | \(3,4,5\) | 6 | 371 |
| \((6,6,2,2,2,2)\) | \(2,3,4,5\) | 24 | 151 |
| **Total** |  |  | **1,349** |

In the first chart the remaining multiplicities are \((6,6,2,2)\). There are two separate transposition symmetries, one swapping the two multiplicity-6 roots and one swapping the two multiplicity-2 roots. It is not valid to treat all four labels as one interchangeable class. The implementation computes the full stabilizer by preserving each multiplicity individually.

## Exact unit-ideal calculation

For each chart, form all 24 root-difference polynomials \(E_{j,q}=e_q(\Delta_j)\), for \(j=0,\ldots,5\), \(q=2,3,4,5\), and reduce their rational coefficients modulo 19. For each witness orbit compute the Gröbner basis of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq\mathbb F_{19}[x,y,z]
\]
in graded reverse lexicographic order.

| Chart | Systems | Unit ideals |
|---|---:|---:|
| \((2,2,6,6,2,2)\) | 456 | 456 |
| \((2,6,6,2,2,2)\) | 371 | 371 |
| \((6,2,6,2,2,2)\) | 371 | 371 |
| \((6,6,2,2,2,2)\) | 151 | 151 |
| **Total** | **1,349** | **1,349** |

Every ideal is the whole polynomial ring, so it remains the unit ideal over the algebraic closure of \(\mathbb F_{19}\). This is an algebraic-closure certificate, not a finite-field point search.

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

Fix the four witness labels of a hypothetical characteristic-zero solution. The resulting system is defined over \(\mathbb Q\); a nonempty finite-type scheme over \(\mathbb Q\) has a closed point over a finite extension of \(\mathbb Q\). Extend a place above 19 to that number field. Translate the centroid to zero and normalize a root difference of minimum valuation to one. This gives one of the four charts above.

All normalized coordinates are integral. Since 19 divides none of the multiplicities, the centroid equation remains valid after reduction. The four Hasse-witness polynomials are integral and vanish at the normalized characteristic-zero point, so reduction gives a common zero over the algebraic closure of \(\mathbb F_{19}\). This contradicts the corresponding unit ideal. Roots may merge after reduction; the unit ideal excludes all affine common zeros, whether or not the reduced coordinates are distinct.

Thus the profile is excluded in characteristic zero.

## Reproduction and scope

The reusable implementation is degree20_six_root_fixed_prime.py. The runner and regression test are attack_degree20_six_root_6_6_2_2_2_2.py and test_attack_degree20_six_root_6_6_2_2_2_2.py. Use unittest discovery under research/casas-alvero to run the test.

The regression checks the four charts, the full stabilizer including the two separate transpositions, all raw witness assignments, the Hasse equations against direct Taylor expansion and the earlier equation builder, and all 1,349 unit-ideal calculations.

This is a computer-assisted exclusion of one multiplicity profile only. It is not formalized in Lean or independently reproduced by a second computer algebra system. The other six-root profiles and cases with seven or more roots remain open.
