# Attack 14 — exclude the six-root multiplicity profile (4,4,3,3,3,3)

**Status:** exact computer-assisted characteristic-zero exclusion using 1,349 Gröbner unit-ideal certificates over \(\mathbb F_{19}\). The valuation and root-difference reduction are exact; this result is not yet formalized in Lean.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,3,3,3,3\}.
\]

This excludes one of the 90 six-part multiplicity profiles. It does not settle the remaining six-root profiles, degree 20, or the unrestricted Casas–Alvero conjecture.

## Root-difference equations

Let the six distinct roots have multiplicities \(m_0,\ldots,m_5\), a permutation of \((4,4,3,3,3,3)\). The nineteenth Hasse derivative is linear; its unique root is the weighted centroid
\[
c=\frac{1}{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition at order 19 forces this centroid to be one of the six roots. Translate it to \(0\).

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). Expanding
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}
\]
gives
\[
H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)
\]
for \(k\ge m_j\). Here every \(m_j\le4\), so this identity applies to all four orders \(18,17,16,15\), producing the four necessary equations
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Minimum-valuation charts

For a hypothetical configuration, fix the four witness indices. The root coordinates then satisfy polynomial equations over Q, together with the open conditions that the six roots are distinct and that the required witness equations hold. A complex solution gives a nonempty finite-type locally closed scheme over Q; such a scheme has a closed point, whose residue field is a finite extension of Q by Zariski's lemma. Thus it suffices to exclude algebraic configurations over number fields. Extend the 19-adic valuation to that number field, translate the centroid root to zero, and choose a nonzero root of minimum valuation among the other five roots. Scale it to one. The six roots now have coordinates
\[
(0,1,x,y,z,w).
\]
The weighted-centroid identity eliminates the final root:
\[
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]

For this profile the four possible ordered pairs (centroid multiplicity, normalized-root multiplicity) give exactly these charts:

| Chart multiplicities on roots \((0,1,x,y,z,w)\) | Canonical witness assignments |
|---|---:|
| \((3,3,3,3,4,4)\) | 456 |
| \((3,4,3,3,3,4)\) | 371 |
| \((4,3,3,3,3,4)\) | 371 |
| \((4,4,3,3,3,3)\) | 151 |
| **Total** | **1,349** |

The denominator \(m_5\) is always 3 or 4, hence a 19-adic unit. After minimum-valuation normalization all root coordinates are integral, so the four Hasse-witness equations reduce to equations over the residue field. No distinctness assumptions are imposed after reduction; the calculation excludes even colliding reductions.

The only symmetry quotient fixes the centroid and normalized roots and permutes remaining roots with equal multiplicities. The regression test verifies that the canonical representatives cover all \(6^4=1296\) labelled witness assignments in every chart.

## Exact finite-field certificates

For each canonical assignment of witnesses to orders \(18,17,16,15\), the program constructs the four polynomials in \(\mathbb Q[x,y,z]\), clears denominators and content, reduces them modulo 19, and computes a Gröbner basis over \(\mathbb F_{19}\) using graded reverse lexicographic order.

Every ideal is the unit ideal. The chart totals are:

| Chart | Unit ideals | Survivors |
|---|---:|---:|
| \((3,3,3,3,4,4)\) | 456 | 0 |
| \((3,4,3,3,3,4)\) | 371 | 0 |
| \((4,3,3,3,3,4)\) | 371 | 0 |
| \((4,4,3,3,3,3)\) | 151 | 0 |
| **Total** | **1,349** | **0** |

A unit ideal over \(\mathbb F_{19}\) has no common zero over its algebraic closure, so every witness assignment is impossible. The computation uses only the automatic multiplicity profile and does not assume the unverified global \(M\le6\) preprint.

## Reproduction

Run the complete exact audit:

~~~sh
python research/casas-alvero/degree20_six_root_4_4_3_3_3_3.py --output degree20_profile_443333_certificates.json
python -m unittest discover -s research/casas-alvero -p 'test_degree20_six_root_4_4_3_3_3_3.py' -v
~~~

The regression suite independently checks the four chart counts, completeness of the equal-multiplicity witness quotient, and the Hasse/root-difference identity. GitHub Actions runs the full 1,349-system Gröbner scan and uploads its per-chart certificate summary.

This is a finite computer-assisted exclusion, not a Lean formalization. The other six-root multiplicity profiles, all degree-20 cases with seven or more distinct roots, and the unrestricted conjecture remain unresolved.
