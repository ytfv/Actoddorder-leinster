# Attack 15 — two further six-root multiplicity-profile exclusions

**Status:** exact computer-assisted characteristic-zero exclusions using 2,698 Gröbner unit-ideal certificates over F_19. The root-difference reduction and all finite computations are exact; this is not yet formalized in Lean.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with either multiplicity multiset:

- (2,2,2,2,6,6);
- (2,2,4,4,4,4).

These are two additional exclusions among the 90 unordered six-part multiplicity profiles of 20. Together with Attack 14, the method now excludes three profiles of the four-equal-plus-two-equal form.

## Root-difference and valuation reduction

For a hypothetical six-root configuration, the order-19 Hasse derivative is linear. Its unique root is the weighted centroid c=(sum m_j alpha_j)/20, and the Casas–Alvero condition forces c to be one of the six roots. Translate it to zero, so sum m_j alpha_j=0.

For each root alpha_j, let Delta_j contain m_l copies of alpha_j-alpha_l for every l not equal to j. The expansion
~~~text
f(alpha_j+T) = T^(m_j) product_{l != j}(alpha_j-alpha_l+T)^(m_l)
~~~
gives H^[k]f(alpha_j)=e_(20-k)(Delta_j) for k at least m_j. In both profiles every multiplicity is at most 6, so the four necessary orders 18,17,16,15 give e_2,e_3,e_4,e_5 equations.

A fixed witness assignment gives a finite-type system over Q. If a complex configuration existed, a closed point would have number-field residue. Extend the 19-adic valuation, center at the centroid root, and normalize a nonzero root of minimum valuation to 1. All six normalized roots are integral. Eliminating the last root w by the weighted centroid gives
~~~text
w = -(m_1 + m_2*x + m_3*y + m_4*z)/m_5.
~~~
In the charts below m_5 is always 2, 4, or 6, hence a unit at 19. Thus each hypothetical characteristic-zero witness assignment would reduce to a solution of its four equations over the algebraic closure of F_19.

The only symmetry quotient fixes the centroid and normalized roots and permutes the remaining four roots having equal multiplicities. The tests verify that the canonical assignments cover all 6^4=1296 labelled witness assignments in each chart.

## Exact finite-field certificates

The four charts for each profile and their Gröbner unit-ideal counts are:

### Profile (2,2,2,2,6,6)

| Chart multiplicities on roots (0,1,x,y,z,w) | Assignments | Unit ideals |
|---|---:|---:|
| (2,2,2,2,6,6) | 456 | 456 |
| (2,6,2,2,2,6) | 371 | 371 |
| (6,2,2,2,2,6) | 371 | 371 |
| (6,6,2,2,2,2) | 151 | 151 |
| **Total** | **1,349** | **1,349** |

### Profile (2,2,4,4,4,4)

| Chart multiplicities on roots (0,1,x,y,z,w) | Assignments | Unit ideals |
|---|---:|---:|
| (2,2,4,4,4,4) | 151 | 151 |
| (2,4,2,4,4,4) | 371 | 371 |
| (4,2,2,4,4,4) | 371 | 371 |
| (4,4,2,2,4,4) | 456 | 456 |
| **Total** | **1,349** | **1,349** |

For every witness assignment, the four primitive integer polynomials are reduced modulo 19 and their ideal in F_19[x,y,z] is checked by a Gröbner basis in graded reverse lexicographic order. Every ideal is the unit ideal, so it has no common zero over the algebraic closure. This excludes all witness assignments in both profiles, including reductions where distinct characteristic-zero roots might collide.

The computation does not assume the unaudited global multiplicity bound M<=6. It uses only that the specified multiplicity profiles have all parts at most 6.

## Reproduction

~~~sh
python research/casas-alvero/degree20_six_root_four_plus_two_profiles.py --output degree20_four_plus_two_profile_certificates.json
python -m unittest discover -s research/casas-alvero -p 'test_degree20_six_root_four_plus_two_profiles.py' -v
~~~

The regression suite checks all chart counts, equal-multiplicity orbit coverage, and the Hasse/root-difference identity for both profiles. GitHub Actions runs the complete 2,698-system Gröbner computation and uploads the exact per-chart summary.

The remaining 87 unordered six-root profiles are not covered by these two exclusions (nor by Attack 14). Degree-20 cases with seven or more distinct roots and the unrestricted Casas–Alvero conjecture remain unresolved.
