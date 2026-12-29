# Attack 12 — exclude the six-root profile \((8,4,2,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate. One fixed prime, \(19\), is used for all seven valuation charts and all 2,562 symmetry-reduced witness systems. Every computed ideal is the unit ideal. This profile-specific calculation does not use the unverified global multiplicity-six claim. CI is the required repository reproduction check.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{8,4,2,2,2,2\}.
\]

This excludes one of the 90 six-part multiplicity profiles. It does not exclude all six-root profiles, settle degree 20, or solve the unrestricted conjecture.

## The four Hasse-witness equations

Let \(\alpha_0,\ldots,\alpha_5\) be the six distinct roots, with multiplicities \(m_0,\ldots,m_5\) a permutation of \((8,4,2,2,2,2)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear:
\[
D^{[19]}f(X)=20(X-c),\qquad
c=\frac1{20}\sum_{j=0}^{5}m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces \(c\) to be one of the roots. Translate it to \(\alpha_0=0\).

For each \(j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The expansion
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad\text{for }d\ge m_j.
\]
Every multiplicity is at most \(8\), so all four derivative orders \(18,17,16,15\) are valid at every root. The four witnesses may be different. For each labelled tuple
\[
(j_{18},j_{17},j_{16},j_{15})\in\{0,\ldots,5\}^4
\]
the necessary system is
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Seven exhaustive valuation charts

Choose a place above \(19\) on the number field of a hypothetical algebraic solution. Translate the centroid to zero, choose a nonzero root difference of minimum \(19\)-adic valuation, and scale that difference to \(1\). Every other normalized root coordinate then lies in the valuation ring. The chosen normalized root need not have maximal multiplicity; all choices of centroid-root multiplicity and normalized-root multiplicity are included.

Write the roots as \((0,1,x,y,z,w)\). The weighted-centroid equation gives
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Each possible \(m_5\) belongs to \(\{2,4,8\}\), so it is invertible modulo \(19\).

| Multiplicities on \((0,1,x,y,z,w)\) | Permutable equal-multiplicity labels | Witness orbits |
|---|---:|---:|
| \((2,2,8,4,2,2)\) | \(4,5\) | 776 |
| \((2,4,8,2,2,2)\) | \(3,4,5\) | 371 |
| \((2,8,4,2,2,2)\) | \(3,4,5\) | 371 |
| \((4,2,8,2,2,2)\) | \(3,4,5\) | 371 |
| \((4,8,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| \((8,2,4,2,2,2)\) | \(3,4,5\) | 371 |
| \((8,4,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| **Total** |  | **2,562** |

Only labels \(2,3,4,5\) with equal multiplicities are permuted. The centroid root and the valuation-normalized root remain fixed. The orbit counts are obtained from the full \(6^4\) assignment set in each chart.

## Exact calculation over one common prime

For every chart, substitute the centroid formula for \(w\) into all 24 polynomials \(E_{j,q}=e_q(\Delta_j)\), where \(0\le j\le5\) and \(q\in\{2,3,4,5\}\). Reduce the rational coefficients exactly modulo \(19\). For each witness orbit, compute the Gröbner basis of
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq\mathbb F_{19}[x,y,z]
\]
using graded reverse lexicographic order.

All 2,562 ideals are the unit ideal:

| Chart | Systems | Unit ideals |
|---|---:|---:|
| \((2,2,8,4,2,2)\) | 776 | 776 |
| \((2,4,8,2,2,2)\) | 371 | 371 |
| \((2,8,4,2,2,2)\) | 371 | 371 |
| \((4,2,8,2,2,2)\) | 371 | 371 |
| \((4,8,2,2,2,2)\) | 151 | 151 |
| \((8,2,4,2,2,2)\) | 371 | 371 |
| \((8,4,2,2,2,2)\) | 151 | 151 |
| **Total** | **2,562** | **2,562** |

A unit ideal over \(\mathbb F_{19}\) remains a unit ideal over its algebraic closure; this is stronger than checking only points with coordinates in \(\mathbb F_{19}\).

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

Assume a characteristic-zero solution with this exact multiplicity profile exists. Fix its four witness labels. This gives a nonempty finite-type scheme over \(\mathbb Q\), hence a closed point over a finite extension of \(\mathbb Q\). Choose a place of that number field above \(19\).

The centroid and minimum-valuation normalization put all five nonzero root coordinates in the valuation ring, with one equal to \(1\). The normalized configuration belongs to one of the seven charts. Since \(19\) divides none of \(2,4,8\), the centroid equation still eliminates \(w\) after reduction. The four Hasse-witness equations are integral polynomial equations in the normalized coordinates, so their common zero reduces to a common zero over the algebraic closure of \(\mathbb F_{19}\).

This contradicts the fixed-prime unit-ideal calculation for the corresponding chart and witness orbit. Distinct roots are permitted to merge in the residue field: the unit ideals exclude all affine common zeros, including those with coincident coordinates. Thus the profile is excluded in characteristic zero.

## Reproduction and scope

Run:
```sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_attack_degree20_six_root_8_4_2_2_2_2.py" -v
python research/casas-alvero/attack_degree20_six_root_8_4_2_2_2_2.py
```

The reusable exact-algebra engine is degree20_six_root_fixed_prime.py. Its tests check all chart/orbit counts, the coverage of all raw witness assignments, and all 168 Hasse equations by direct Taylor expansion; the final regression recomputes all 2,562 Gröbner unit-ideal checks.

This is a computer-assisted exclusion of one six-root multiplicity profile. It has not yet been formalized in Lean or independently reproduced by a second computer algebra system. The remaining six-root profiles and all cases with seven or more distinct roots remain open.
