# Attack 12 — exclude the six-root multiplicity profile \((4,4,4,4,2,2)\)

**Status:** exact computer-assisted characteristic-zero exclusion by 1,889 Gröbner-basis unit-ideal checks over \(\mathbb F_{19}\), together with a minimum-valuation descent. The calculations are reproducible in the repository; this is not yet a Lean formalisation or an independent second implementation.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,4,4,2,2\}.
\]
This excludes one of the 90 six-part multiplicity profiles. It does not settle the remaining six-root profiles, degree 20, or the unrestricted conjecture.

## Four necessary Hasse-witness equations

Let \(\alpha_0,\ldots,\alpha_5\) be the distinct roots, with positive multiplicities \(m_0,\ldots,m_5\), a permutation of \((4,4,4,4,2,2)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear, with unique root the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces this centroid to be a root. Translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). The identity
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
H_kf(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\ge m_j).
\]
All multiplicities are at most \(4\), so the Hasse conditions at orders \(18,17,16,15\) apply at every root. Their witness roots may differ, producing four necessary equations
\[
E_{j_{18},2}=E_{j_{17},3}
=E_{j_{16},4}=E_{j_{15},5}=0.
\]

## Correct minimum-valuation charts

As in the other profile reductions, the normalized root is chosen by valuation and is not assumed to be a derivative witness. If a complex configuration existed, fix its multiplicity ordering and four witness indices. The normalized equations and the conditions that the roots be distinct define a nonempty locally closed scheme of finite type over \(\mathbb Q\). It has a closed point with residue field finite over \(\mathbb Q\), by Zariski's lemma. We may therefore work with an algebraic configuration and extend a place above \(19\) to its number field.

Translate the centroid root to zero. Among the five nonzero root differences, choose one of minimum \(19\)-adic valuation and scale it to \(1\). Every other normalized coordinate has nonnegative valuation. Write the roots as
\[
(0,1,x,y,z,w).
\]
The centroid relation eliminates the final root:
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
The denominator \(m_5\) is either \(2\) or \(4\), hence a unit at \(19\).

For fixed multiplicities at the centroid and minimum-valuation roots, the four remaining roots may be relabelled freely. Choose the eliminated root among them to have minimum multiplicity. There are exactly four charts:

| Chart | Multiplicities on roots \((0,1,2,3,4,5)\) | Equal roots permuted among free indices | Witness orbits |
|---|---|---|---:|
| A | \((4,4,4,4,2,2)\) | \(2,3\) | 776 |
| B | \((4,2,4,4,4,2)\) | \(2,3,4\) | 371 |
| C | \((2,4,4,4,4,2)\) | \(2,3,4\) | 371 |
| D | \((2,2,4,4,4,4)\) | \(2,3,4\) | 371 |
| **Total** | | | **1,889** |

These charts cover all cases: the centroid multiplicity and the minimum-valuation-root multiplicity are each either \(4\) or \(2\). In each case, relabel the other four roots so that the last root has the smallest remaining multiplicity. The listed permutations fix roots \(0,1,5\) and only permute roots of equal multiplicity among \(2,3,4\). We do not quotient by any additional possible symmetry involving the eliminated root, so the enumeration is conservative.

## Exact computation over \(\mathbb F_{19}\)

For each chart, the script constructs the four polynomials
\[
E_{j_{18},2},\quad E_{j_{17},3},\quad
E_{j_{16},4},\quad E_{j_{15},5}
\]
in \(\mathbb F_{19}[x,y,z]\), then computes their Gröbner basis. Every one of the 1,889 representative ideals is the unit ideal:
\[
776+371+371+371=1,889.
\]
The orbit-coverage test verifies that every one of the \(6^4=1296\) labelled witness assignments in each chart is represented. The direct shifted-polynomial test checks the Hasse/root-difference coefficient identity. The unit ideals remain unit after any extension of \(\mathbb F_{19}\).

## Descent to characteristic zero

The only denominator introduced by eliminating \(w\) is \(m_5\in\{2,4\}\), so all four equations are integral at the chosen place above \(19\). The minimum-valuation normalization puts every coordinate in the valuation ring. A hypothetical characteristic-zero solution would therefore reduce to a common zero of one of the four-chart witness systems over the residue field, which may be an extension of \(\mathbb F_{19}\).

The equal-multiplicity orbit reductions preserve the systems while fixing both the centroid root and the minimum-valuation root. But the Gröbner basis of every representative ideal contains a nonzero constant over \(\mathbb F_{19}\). That unit identity persists over every residue-field extension, ruling out the reduced common zero and hence the original characteristic-zero configuration. The computation imposes no distinctness condition after reduction, so it also covers possible root collisions in the residue field.

## Reproduction and limits

Run from the repository root:

~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_4_2_profile.py" -v
python research/casas-alvero/degree20_six_root_4_2_profile.py
~~~

This is a computer-assisted exclusion of one six-root multiplicity stratum. The other six-root profiles and all cases with seven or more distinct roots remain open in this research track. The result is not yet formalised in Lean, and the valuation step plus finite computation still merit an independent audit.
