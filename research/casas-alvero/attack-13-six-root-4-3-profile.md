# Attack 13 — exclude the six-root profile \((4,4,3,3,3,3)\)

**Status:** exact computer-assisted characteristic-zero exclusion. Three valuation charts have unit-ideal certificates over \(\mathbb F_{19}\). In the fourth chart, 770 systems are unit over \(\mathbb F_{29}\); the six residual systems are unit ideals over \(\mathbb Q\). The computation is reproducible but not yet Lean-formalized.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,3,3,3,3\}.
\]
This excludes one of the 90 six-part multiplicity profiles. It does not settle all six-root cases, degree 20, or the unrestricted conjecture.

## Four necessary Hasse-witness equations

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\), a permutation of \((4,4,3,3,3,3)\). The nineteenth Hasse derivative of a monic degree-20 polynomial is linear. Its root is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces this centroid to be one of the roots. Translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). From
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
we get
\[
H_kf(\alpha_j)=e_{20-k}(\Delta_j)\qquad(k\ge m_j).
\]
All multiplicities are at most \(4\), so the Hasse conditions at orders \(18,17,16,15\) apply at every root. Their witnesses are independent, and give
\[
E_{j_{18},2}=E_{j_{17},3}=E_{j_{16},4}=E_{j_{15},5}=0.
\]

## Minimum-valuation charts

A hypothetical complex configuration can be placed in a number field: fixing a multiplicity chart and four witness indices gives a finite-type locally closed scheme over \(\mathbb Q\), with the distinct-root conditions open. A complex point makes it nonempty, so it has a closed point with residue field finite over \(\mathbb Q\), by Zariski's lemma.

Extend a place above a chosen prime to this number field. Translate the centroid root to zero, choose a non-centroid root of minimum valuation among the five remaining roots, and scale it to one. This root is selected by valuation, not by its role as a derivative witness. Every other normalized root coordinate is integral at that place. Write the roots as
\[
(0,1,x,y,z,w)
\]
and eliminate \(w\) using
\[
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Here \(m_5=3\) in every chart, so the only denominator is a unit at both primes used below.

For fixed multiplicities of the centroid root and minimum-valuation root, the remaining four roots can be freely relabelled. Choose the eliminated root to have minimum multiplicity among those four. This gives exactly four charts:

| Chart | Multiplicities on roots \((0,1,2,3,4,5)\) | Permuted equal-multiplicity free roots | Orbit representatives | Prime |
|---|---|---|---:|---:|
| A | \((4,4,3,3,3,3)\) | \(2,3,4\) | 371 | 19 |
| B | \((4,3,4,3,3,3)\) | \(3,4\) | 776 | 19 |
| C | \((3,4,4,3,3,3)\) | \(3,4\) | 776 | 19 |
| D | \((3,3,4,4,3,3)\) | \(2,3\) | 776 | 29 |

The orbit action fixes roots 0 and 1 and only permutes equal-multiplicity roots among 2,3,4. Its representatives cover all \(6^4\) labelled witness assignments in each chart.

## Exact algebra certificates

For each representative, the script forms the four root-difference polynomials \(E_{j_{18},2}, E_{j_{17},3}, E_{j_{16},4}, E_{j_{15},5}\) after centroid elimination.

In charts A–C, every one of the 371, 776 and 776 ideals is the unit ideal over \(\mathbb F_{19}[x,y,z]\). In chart D, a complete calculation over \(\mathbb F_{29}\) gives 770 unit ideals and exactly six non-unit reductions. For those six residual witness tuples,
\[
(1,1,2,2),\ (2,3,1,0),\ (2,3,4,0),\
(2,3,5,0),\ (4,4,2,2),\ (5,5,2,2),
\]
an exact Gröbner-basis calculation over \(\mathbb Q[x,y,z]\) gives the unit ideal in every case. These rational unit identities rule out solutions over any characteristic-zero extension, while the modular unit ideals rule out the corresponding valuation-integral reductions. No incompatible-prime valuation arguments are combined.

The total is 1,923 modular unit ideals over \(\mathbb F_{19}\), 770 modular unit ideals over \(\mathbb F_{29}\), and six exact rational unit ideals.

## Characteristic-zero conclusion and limits

A hypothetical CA polynomial gives, at the selected valuation, a common zero in the residue-field extension of one of the four normalized charts. The relevant modular unit ideals exclude all such residue-field points except the six chart-D residual systems; the corresponding exact unit ideals over \(\mathbb Q\) exclude those globally. This contradiction proves the stated multiplicity-profile exclusion.

The computation covers one six-root multiplicity profile only. Other six-root profiles and all cases with seven or more distinct roots remain open. The result is not yet a Lean formalization; an independent implementation and formal verification of the valuation and algebraic lemmas remain worthwhile.
