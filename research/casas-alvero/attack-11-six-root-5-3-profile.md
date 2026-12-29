# Attack 11 — exclude the six-root multiplicity profile \((5,3,3,3,3,3)\)

**Status:** exact computer-assisted characteristic-zero exclusion via 673 Gröbner-basis unit-ideal checks over \(\mathbb F_{19}\), together with a \(19\)-adic minimum-valuation descent. The finite computation is regression-tested but is not yet formalized in Lean or independently reimplemented.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{5,3,3,3,3,3\}.
\]
This excludes one of the 90 six-part multiplicity profiles. It does not settle all six-root cases, the degree-20 case, or the unrestricted conjecture.

## Four necessary Hasse-witness equations

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\), a permutation of \((5,3,3,3,3,3)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear. Its unique root is the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces \(c\) to be one of the six roots. Translate that root to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The local factorization
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
H_kf(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\geq m_j).
\]
Every multiplicity is at most \(5\), so the Hasse conditions at orders \(18,17,16,15\) apply at every root. Their independent witnesses provide four necessary equations
\[
E_{j_{18},2}=E_{j_{17},3}
=E_{j_{16},4}=E_{j_{15},5}=0,
\qquad j_{18},j_{17},j_{16},j_{15}\in\{0,\ldots,5\}.
\]
No assumption is made that the four witnesses coincide.

## Minimum-valuation normalization

The root normalized to \(1\) is selected by valuation, not by its role as a derivative witness. First pass to a number field: for any fixed multiplicity chart and witness tuple, the normalized root-difference equations are polynomial equations over \(\mathbb Q\), together with the open conditions that the six roots be distinct. A hypothetical complex configuration gives a complex point on a nonempty finite-type locally closed scheme over \(\mathbb Q\). Such a scheme has a closed point; by Zariski's lemma its residue field is a finite extension of \(\mathbb Q\). Thus a hypothetical configuration yields an algebraic one to which a place above \(19\) can be extended.

Extend the \(19\)-adic valuation to that number field. Among the five nonzero differences \(\alpha_j-c\), choose one of minimum valuation, translate \(c\) to zero, and scale that difference to \(1\). Every other normalized root coordinate then has nonnegative valuation. Write the roots as
\[
(0,1,x,y,z,w).
\]
The centroid equation eliminates the final root:
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,
\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
In all three charts \(m_5=3\), which is a \(19\)-adic unit. The remaining coordinates and the eliminated coordinate therefore lie in the valuation ring.

## Three charts and exact finite-field computation

There are exactly three placements of the unique multiplicity-\(5\) root relative to the centroid root and the minimum-valuation root:

| Chart | Multiplicities on roots \((0,1,2,3,4,5)\) | Permutable roots | Witness orbits |
|---|---|---|---:|
| A | \((3,3,5,3,3,3)\) | \(3,4,5\) | 371 |
| B | \((3,5,3,3,3,3)\) | \(2,3,4,5\) | 151 |
| C | \((5,3,3,3,3,3)\) | \(2,3,4,5\) | 151 |
| **Total** | | | **673** |

The centroid and minimum-valuation roots (indices 0 and 1) are fixed. The only quotient is by permutations of roots with equal multiplicity among indices \(2,\ldots,5\); these are invertible affine changes of the three free coordinates and preserve all four witness equations.

For each orbit representative, the code forms the four root-difference polynomials
\[
E_{j_{18},2},\ E_{j_{17},3},\ E_{j_{16},4},\ E_{j_{15},5}
\]
after eliminating \(w\), and computes a Gröbner basis over \(\mathbb F_{19}[x,y,z]\). Every one of the 673 ideals is the unit ideal. The orbit tests verify that the representatives cover all \(6^4=1296\) labelled witness assignments in each chart. A direct shifted-polynomial expansion also checks the Hasse/root-difference identity.

## Why the finite-field obstruction rules out characteristic zero

The four witness equations have coefficients integral at a place above \(19\): the only denominator introduced by centroid elimination is \(3\). After the minimum-valuation normalization, all root coordinates are integral, so a characteristic-zero solution would reduce to a common zero of the four equations over the residue field, possibly an extension of \(\mathbb F_{19}\).

The equal-multiplicity orbit reductions remain valid after fixing both normalized roots. But each representative ideal is already the unit ideal over \(\mathbb F_{19}\). Its Bézout identity remains valid over every extension field, so none of the reduced systems has a common zero. This contradicts the reduction of a hypothetical characteristic-zero solution.

The unit-ideal computation covers the whole affine coordinate space, including reductions where distinct characteristic-zero roots collide modulo the chosen place.

## Reproduction and audit boundary

Run from the repository root:

~~~sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_5_3_profile.py" -v
python research/casas-alvero/degree20_six_root_5_3_profile.py
~~~

The regression suite checks:
- complete orbit coverage for all raw \(6^4\) witness assignments in each chart;
- the direct Hasse/root-difference coefficient identity on a representative chart;
- all 673 exact finite-field unit-ideal computations.

This is a computer-assisted exclusion of one six-root multiplicity stratum, not a Lean formalisation. An independent implementation and formal verification of the valuation and algebraic steps remain open. The other six-root profiles and the cases with seven or more distinct roots remain unresolved.
