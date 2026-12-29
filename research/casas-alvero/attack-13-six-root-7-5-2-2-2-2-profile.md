# Attack 13 — exclude the six-root profile \((7,5,2,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate using the common fixed prime \(19\). All seven valuation charts and all 2,562 symmetry-reduced witness systems produce the unit ideal over \(\mathbb F_{19}\). No global multiplicity bound \(M\le6\) is used. CI remains the repository-level reproduction gate.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{7,5,2,2,2,2\}.
\]

This removes one of the 90 six-part multiplicity profiles; it is not a degree-20 solution.

## Necessary witness equations

Let \(\alpha_0,\ldots,\alpha_5\) be the six distinct roots with multiplicities \(m_0,\ldots,m_5\), a permutation of \((7,5,2,2,2,2)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear, with unique root the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces this centroid to be a root. Translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Expanding at \(\alpha_j\) gives
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j).
\]
All multiplicities are at most 7, so orders 18,17,16,15 are valid at every root. There is no common-witness assumption: the four witness labels are independently chosen from the six roots. For each tuple \((j_{18},j_{17},j_{16},j_{15})\), the necessary equations are
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Valuation normalization and the seven charts

Choose a place above 19 on the number field of a hypothetical algebraic solution. Translate the centroid to zero, choose a nonzero root difference of minimum 19-adic valuation, and scale that difference to one. All normalized root coordinates are integral. The chosen root need not have maximal multiplicity, so both its multiplicity and the centroid-root multiplicity are allowed to vary.

Write the normalized roots as \((0,1,x,y,z,w)\). The centroid equation gives
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Here each eliminated multiplicity \(m_5=2\), so it remains invertible modulo 19.

| Multiplicities on \((0,1,x,y,z,w)\) | Permutable labels | Witness orbits |
|---|---:|---:|
| \((2,2,7,5,2,2)\) | \(4,5\) | 776 |
| \((2,5,7,2,2,2)\) | \(3,4,5\) | 371 |
| \((2,7,5,2,2,2)\) | \(3,4,5\) | 371 |
| \((5,2,7,2,2,2)\) | \(3,4,5\) | 371 |
| \((5,7,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| \((7,2,5,2,2,2)\) | \(3,4,5\) | 371 |
| \((7,5,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| **Total** |  | **2,562** |

The permutations fix labels 0 and 1 and permute only the equal-multiplicity roots among labels 2 through 5. Thus they preserve the centroid and the valuation normalization.

## Fixed-prime unit-ideal calculation

Substitute the centroid expression for \(w\) into all \(E_{j,q}=e_q(\Delta_j)\), with \(j=0,\ldots,5\) and \(q=2,3,4,5\). Reduce coefficients exactly modulo 19. For every symmetry-reduced witness tuple, compute the Gröbner basis of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq\mathbb F_{19}[x,y,z]
\]
in graded reverse lexicographic order.

| Chart | Systems | Unit ideals |
|---|---:|---:|
| \((2,2,7,5,2,2)\) | 776 | 776 |
| \((2,5,7,2,2,2)\) | 371 | 371 |
| \((2,7,5,2,2,2)\) | 371 | 371 |
| \((5,2,7,2,2,2)\) | 371 | 371 |
| \((5,7,2,2,2,2)\) | 151 | 151 |
| \((7,2,5,2,2,2)\) | 371 | 371 |
| \((7,5,2,2,2,2)\) | 151 | 151 |
| **Total** | **2,562** | **2,562** |

A unit ideal over \(\mathbb F_{19}\) remains a unit ideal over its algebraic closure. Thus this is an algebraic-closure exclusion, not merely a finite-field point search.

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

Fix the four witness labels of a hypothetical solution. This gives a finite-type system over \(\mathbb Q\); if it has a characteristic-zero point, it has an algebraic point over a finite extension of \(\mathbb Q\). Extend the 19-adic valuation to that number field. The minimum-valuation root normalization places all coordinates in the valuation ring and one equals 1. The resulting chart is among the seven listed above.

The centroid equation still eliminates \(w\) after reduction because 19 divides none of the multiplicities. The four Hasse equations are integral polynomial equations in the normalized root coordinates; a characteristic-zero common zero would reduce to a common zero over the algebraic closure of \(\mathbb F_{19}\). This contradicts the unit ideal for that chart and witness orbit. Reduced roots are allowed to coincide: the unit-ideal calculation excludes every affine common zero, including such degenerations. Therefore the profile is excluded in characteristic zero.

## Reproduction and scope

The reusable implementation is degree20_six_root_fixed_prime.py. The profile runner is attack_degree20_six_root_7_5_2_2_2_2.py and the regression file is test_attack_degree20_six_root_7_5_2_2_2_2.py. Run the test file with unittest discovery under research/casas-alvero.

The regression checks the seven-chart and orbit counts, all raw witness assignments, the Hasse equations against direct Taylor expansion and the earlier profile equation builder, and all 2,562 exact Gröbner unit-ideal calculations. This is one additional six-root profile exclusion only. It is not formalized in Lean or independently reproduced by a second computer algebra system; the other six-root profiles, cases with seven or more roots, and the full conjecture remain open.
