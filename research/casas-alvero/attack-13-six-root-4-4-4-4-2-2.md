# Attack 13 — exclude the six-root multiplicity profile \((4,4,4,4,2,2)\)

**Status:** exact computer-assisted characteristic-zero exclusion of this one degree-20 multiplicity profile, using a minimum-19-adic-valuation normalization and 1,349 Gröbner-basis unit-ideal checks over \(\mathbb F_{19}\). No global \(M\leq6\) hypothesis is used. This is not a proof of degree 20.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,4,4,2,2\}.
\]

## Centroid and Hasse equations

For six distinct roots \(\alpha_0,\ldots,\alpha_5\) with positive multiplicities \(m_0,\ldots,m_5\) summing to 20, the nineteenth Hasse derivative is
\[
f^{[19]}(X)=20X-\sum_{j=0}^5m_j\alpha_j.
\]
Its unique root is the weighted centroid \(c=\frac1{20}\sum_jm_j\alpha_j\), which must be one of the roots by the Casas–Alvero condition. Translate this root to zero.

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). Expanding
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
f^{[k]}(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\geq m_j).
\]
All multiplicities in this profile are at most four, so the conditions at orders 18, 17, 16 and 15 apply at every root. The four witnesses \(j_{18},j_{17},j_{16},j_{15}\) are independent and yield
\[
e_2(\Delta_{j_{18}})=e_3(\Delta_{j_{17}})
=e_4(\Delta_{j_{16}})=e_5(\Delta_{j_{15}})=0.
\]
No assumption that these witnesses coincide or are unique is made.

## Minimum-valuation normalization

For each fixed chart and witness assignment, the polynomial equations together with the inequalities asserting six distinct roots define a locally closed scheme of finite type over \(\mathbb Q\). A hypothetical complex configuration makes it nonempty; a closed point then has residue field a finite extension of \(\mathbb Q\) by Zariski's lemma.

Extend the 19-adic valuation to that number field. Translate the centroid to zero and choose a nonzero root of minimum valuation among the other five roots; scale it to one. This root is chosen by valuation, not as a derivative witness. All normalized coordinates are integral. Write the roots as \((0,1,x,y,z,w)\). The centroid equation gives
\[
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
In every chart below, \(m_5=4\), which is a 19-adic unit; 20 is also a 19-adic unit. Thus a hypothetical characteristic-zero configuration would reduce to a common zero of the four equations over the residue field, possibly an extension of \(\mathbb F_{19}\). Root collisions after reduction are harmless because the equations remain necessary and the unit-ideal computation covers the full affine chart.

## Complete charts and symmetry reduction

Fix the centroid root at index 0 and the minimum-valuation root at index 1. The other four root labels can only be permuted among equal-multiplicity roots. All possible centroid/minimum-root placements give four charts:

| Chart | Multiplicities on \((0,1,x,y,z,w)\) | Free symmetry | Witness orbits |
|---|---|---|---:|
| A | \((2,2,4,4,4,4)\) | \(S_4\) | 151 |
| B | \((2,4,2,4,4,4)\) | \(S_3\) | 371 |
| C | \((4,2,2,4,4,4)\) | \(S_3\) | 371 |
| D | \((4,4,2,2,4,4)\) | \(S_2\times S_2\) | 456 |
| **Total** | | | **1,349** |

For each chart, the code takes orbit representatives of all \(6^4\) independent witness assignments under these equal-multiplicity permutations, without moving the centroid or valuation-normalized root. Each representative gives four polynomials in \(\mathbb F_{19}[x,y,z]\). The orbit tests check coverage of every labelled assignment.

## Exact computation and reproduction

**degree20_six_root_4_4_4_4_2_2.py** constructs the Hasse equations using exact rational arithmetic and reduces coefficients into \(\mathbb F_{19}\). It computes a grevlex Gröbner basis for each of the 1,349 systems. Every ideal is the unit ideal, and hence remains so over any residue-field extension.

**test_degree20_six_root_4_4_4_4_2_2.py** checks all four charts, complete symmetry-orbit coverage, the Hasse/root-difference identity against direct Taylor expansion, and all 1,349 unit-ideal calculations.

Run from the repository root:
~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_4_4_4_4_2_2.py" -v
python research/casas-alvero/degree20_six_root_4_4_4_4_2_2.py
~~~

## Scope and audit boundary

This excludes exactly one of the 90 unordered six-root multiplicity profiles. It does not rely on the unverified December 2026 \(M\leq6\) preprint claim. Many other six-root profiles and all cases with seven or more distinct roots remain. This is a finite-field computer-assisted exclusion linked to characteristic zero by the stated valuation argument; it is not a Lean formalisation, and an independent second-CAS audit of these 1,349 systems remains desirable. It does not solve degree 20 or the unrestricted Casas–Alvero conjecture.
