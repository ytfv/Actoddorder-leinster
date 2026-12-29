# Attack 16 — exclude the six-root multiplicity profile (2,2,2,2,4,8)

**Status:** exact computer-assisted characteristic-zero exclusion using 2,562 Gröbner unit-ideal certificates over `F_19`. The root-difference equations and finite-field calculations are exact. This is not yet formalized in Lean.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
[
{2,2,2,2,4,8}.
]

This excludes one of the 90 unordered six-part multiplicity profiles of 20. It does not settle the other six-root profiles, degree 20, or the unrestricted Casas–Alvero conjecture.

## Hasse root-difference equations

Let the six distinct roots be (alpha_0,ldots,alpha_5) with multiplicities (m_0,ldots,m_5), a permutation of ((2,2,2,2,4,8)). The order-19 Hasse derivative is linear, and its unique root is the weighted centroid
[
c=rac{1}{20}sum_{j=0}^5m_jalpha_j.
]
The Casas–Alvero condition at order 19 forces this centroid to be one of the six roots. Translate that root to zero.

For each root (alpha_j), let (Delta_j) be the multiset containing (m_ell) copies of (alpha_j-alpha_ell) for every (ell
e j). Expanding
[
f(alpha_j+T)=T^{m_j}prod_{ell
e j}(alpha_j-alpha_ell+T)^{m_ell}
]
gives
[
H^{[k]}f(alpha_j)=e_{20-k}(Delta_j)
]
for (kge m_j). Every multiplicity in this profile is at most 8, so the four orders (18,17,16,15) yield four necessary equations:
[
e_2(Delta_{j_{18}})=
e_3(Delta_{j_{17}})=
e_4(Delta_{j_{16}})=
e_5(Delta_{j_{15}})=0.
]
The witnesses are independent; no assumption that they are distinct is made.

## Minimum-valuation normalization and charts

For a fixed witness assignment, a hypothetical complex configuration lies on a finite-type locally closed scheme over (mathbb Q), with the nonzero/disjointness conditions encoded by adjoining inverses. A closed point exists, so by Zariski's lemma the configuration can be taken over a number field.

Extend the 19-adic valuation to that field. Translate the centroid root to zero, choose a nonzero root of minimum valuation among the other five roots, and scale it to one. The six roots have coordinates
[
(0,1,x,y,z,w).
]
The weighted-centroid identity eliminates the final coordinate:
[
w=-rac{m_1+m_2x+m_3y+m_4z}{m_5}.
]
For every chart below, (m_5in{2,4,8}), hence it is a 19-adic unit. Minimum-valuation normalization makes all normalized coordinates integral. Therefore a characteristic-zero witness configuration would reduce to a common zero of the four equations over the algebraic closure of (mathbb F_{19}).

The chart enumeration considers every ordered choice of centroid root and valuation-minimal root. The remaining four roots are quotiented only by permutations among equal-multiplicity roots. The regression test verifies that each chart's representatives cover all (6^4=1296) labelled witness assignments.

## Exact (mathbb F_{19}) Gröbner certificates

The seven chart multiplicity lists on roots ((0,1,x,y,z,w)) are:

| Chart | Multiplicities | Canonical witness assignments | Unit ideals | Survivors |
|---:|---|---:|---:|---:|
| 1 | ((2,2,2,2,4,8)) | 776 | 776 | 0 |
| 2 | ((2,4,2,2,2,8)) | 371 | 371 | 0 |
| 3 | ((2,8,2,2,2,4)) | 371 | 371 | 0 |
| 4 | ((4,2,2,2,2,8)) | 371 | 371 | 0 |
| 5 | ((4,8,2,2,2,2)) | 151 | 151 | 0 |
| 6 | ((8,2,2,2,2,4)) | 371 | 371 | 0 |
| 7 | ((8,4,2,2,2,2)) | 151 | 151 | 0 |
| **Total** | | **2,562** | **2,562** | **0** |

For each canonical assignment, the four primitive integer polynomials are reduced modulo 19 and their ideal in (mathbb F_{19}[x,y,z]) is computed with a Gröbner basis. Every ideal is the unit ideal. Thus no assignment has a solution over the algebraic closure of (mathbb F_{19}), excluding the original characteristic-zero configuration. The computation also excludes reductions in which distinct characteristic-zero roots collide.

No global multiplicity bound (Mle6) is used. Only the multiplicities in the specific profile are used.

## Reproduction

```sh
python research/casas-alvero/degree20_six_root_2_2_2_2_4_8.py --output degree20_profile_222248_certificates.json
python -m unittest discover -s research/casas-alvero -p 'test_degree20_six_root_2_2_2_2_4_8.py' -v
```

The script asserts all seven chart counts, all 2,562 unit ideals, and zero survivors. The regression tests independently check chart enumeration, equal-multiplicity orbit coverage, and the Hasse/root-difference identity. A dedicated GitHub Actions job reruns the full Gröbner calculation and uploads the per-chart certificate summary.

This is a finite computer-assisted exclusion, not a Lean formalization. The other six-root multiplicity profiles, all degree-20 cases with seven or more distinct roots, and the unrestricted Casas–Alvero conjecture remain unresolved.
