# Independent audit: degree-20 five-distinct-root exclusion

**Audit date:** 2026-12-29  
**Status:** The finite Gröbner-basis calculation in `degree20_five_root_CA_exclusion.py` was independently re-executed. This verifies that calculation; it is not a proof of the degree-20 case or of the unrestricted conjecture.

## Scope and hypotheses

The degree-20 five-root stratum is reduced to the three sorted multiplicity profiles
[
(1,3,5,5,6),qquad (1,4,4,5,6),qquad (1,4,5,5,5).
]
This reduction uses the joint residue-fibre constraints at (2,5,19), the simple centroid root, and the imported bound that every root multiplicity is at most six. The audit below assumes those preceding results.

For a fixed profile ((m_0,m_1,m_2,m_3,m_4)), translate the centroid root to (0), and scale a root of multiplicity (m_1) to (1). The remaining three roots can be written
[
0,quad 1,quad x,quad y,quad
z=-rac{m_1+m_2x+m_3y}{m_4},
]
because the weighted root sum is zero.

For a root (a_i) of multiplicity (m_i), the order-(k) Hasse derivative at that root is exactly
[
f^{[k]}(a_i)
=[T^k]left(T^{m_i}prod_{j
e i}(a_i-a_j+T)^{m_j}ight).
]
Thus each choice of one common-root witness among the five roots for each of the three derivative orders (k=6,12,18) gives three exact polynomials in (mathbb Q[x,y]). These are necessary conditions for a Casas–Alvero polynomial with that root profile.

## Exhaustive check

For each of the three profiles, I recreated the coefficient-extraction calculation in a separate SymPy 1.14.0 session and checked all (5^3=125) assignments of the witness roots to orders (6,12,18). In every assignment, the lexicographic Gröbner basis of the three equations in (mathbb Q[x,y]) was the unit basis ([1]).

| Multiplicity profile | Witness assignments checked | Unit ideals |
|---|---:|---:|
| ((1,3,5,5,6)) | 125 | 125 |
| ((1,4,4,5,6)) | 125 | 125 |
| ((1,4,5,5,5)) | 125 | 125 |
| **Total** | **375** | **375** |

Since the ideal is the whole ring, the three equations have no common point over the algebraic closure of (mathbb Q). Any degree-20 CA polynomial in one of these five-root strata would have to supply one of the 125 witness assignments, so all three strata are excluded.

The independent run completed in approximately 50 seconds. The repository implementation is `degree20_five_root_CA_exclusion.py`; the profile enumeration is in `degree20_five_root_profiles.py`.

## What this does and does not establish

This closes the *five-distinct-root* stratum, conditional on the multiplicity bound and the joint residue-fibre profile classification. Combined with the separately checked four-root exclusion, it rules out degree-20 counterexamples with four or five distinct roots.

It does **not** exclude six or more distinct roots, establish the full degree-20 case, verify every p-adic/Newton-polygon bridge used elsewhere in the research branch, or prove the unrestricted Casas–Alvero conjecture. The Gröbner calculations are exact rational computations, but they remain computer certificates that should be retained in CI and subjected to independent review.

