# Attack 12 — exclude the six-root profile \((2,2,2,2,6,6)\)

**Status:** exact, computer-assisted characteristic-zero exclusion for this one multiplicity profile, by 1,349 unit-ideal checks over \(\mathbb F_{19}\). This result does not use the external global root-multiplicity bound \(M\le 6\), does not exclude every six-root profile, and does not solve degree 20.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{2,2,2,2,6,6\}.
\]

## Reduction to four high Hasse orders

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\) a permutation of \((2,2,2,2,6,6)\). The order-19 Hasse derivative of a monic degree-20 polynomial is linear. Its root is the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The Casas–Alvero condition forces this centroid to be one of the six roots. Translate that root to \(\alpha_0=0\).

For a fixed choice of witnesses for orders \(18,17,16,15\), the normalized root coordinates satisfy polynomial equations over \(\mathbb Q\). If a complex configuration existed, the corresponding nonempty quasi-affine variety over \(\mathbb Q\) would have a point over \(\overline{\mathbb Q}\) by the Nullstellensatz. We may therefore pass to a number field containing the roots and the four selected witnesses.

Choose a prime of that number field above \(19\), and choose a nonzero root of minimum valuation among the five roots other than the centroid. Scale it to \(\alpha_1=1\). All six normalized roots are then \(19\)-integral. This root is chosen by valuation, not assumed to be any of the four derivative witnesses. The weighted-centroid equation gives
\[
\alpha_5=-\frac{m_1+m_2x+m_3y+m_4z}{m_5},
\]
where \(x=\alpha_2,y=\alpha_3,z=\alpha_4\). Since \(m_5\in\{2,6\}\), the denominator is a unit at 19, so the formula survives reduction.

At any root \(\alpha_j\), write
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
Let \(\Delta_j\) be the multiset containing \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Comparing coefficients gives
\[
D^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j).
\]
All multiplicities are at most 6, so this applies to each of \(k=18,17,16,15\), yielding four necessary equations
\[
e_2(\Delta_{j_{18}})=e_3(\Delta_{j_{17}})
=e_4(\Delta_{j_{16}})=e_5(\Delta_{j_{15}})=0,
\]
where the four witness labels are independently chosen from \(\{0,\ldots,5\}\). Coincident witnesses are allowed.

## Exhaustive charts and witness assignments

The centroid root and minimum-valuation root are distinguished. Choosing their multiplicities and sorting the remaining four multiplicities gives exactly four charts:

| Chart multiplicities \((m_0,\ldots,m_5)\) | Tail symmetry | Witness orbits |
|---|---:|---:|
| \((2,2,2,2,6,6)\) | \(S_2\times S_2\) | 456 |
| \((2,6,2,2,2,6)\) | \(S_3\) | 371 |
| \((6,2,2,2,2,6)\) | \(S_3\) | 371 |
| \((6,6,2,2,2,2)\) | \(S_4\) | 151 |

In each chart, the stabilizer acts only on equal-multiplicity roots among the four unmarked tail roots. The centroid root and normalized root remain fixed. The action is applied simultaneously to all four witness labels. Thus the orbit representatives cover every one of the \(6^4=1296\) labelled witness assignments without assuming that witnesses are distinct.

After eliminating the final root with the centroid relation, the four equations are polynomials in \(\mathbb F_{19}[x,y,z]\). The exact SymPy 1.14.0 sweep computes a grevlex Gröbner basis for every representative. The results are:

| Chart | Systems | Unit ideals | Survivors |
|---|---:|---:|---:|
| \((2,2,2,2,6,6)\) | 456 | 456 | 0 |
| \((2,6,2,2,2,6)\) | 371 | 371 | 0 |
| \((6,2,2,2,2,6)\) | 371 | 371 | 0 |
| \((6,6,2,2,2,2)\) | 151 | 151 | 0 |
| **Total** | **1,349** | **1,349** | **0** |

A unit ideal has no zero over the algebraic closure of \(\mathbb F_{19}\). But the hypothetical characteristic-zero configuration would reduce to a common zero over a residue-field extension of \(\mathbb F_{19}\), a contradiction.

## Reproduction and scope

Install SymPy 1.14.0, then run:

    python research/casas-alvero/degree20_six_root_222266_profile.py --output artifacts/six-root-222266.json
    python -m unittest discover -s research/casas-alvero -p 'test_degree20_six_root_222266_profile.py' -v

The regression tests check the four-chart enumeration, orbit coverage of all labelled witness maps, and the Hasse/root-difference identity by direct expansion at the centroid root. The script performs all 1,349 exact unit-ideal checks and fails on any surviving assignment.

This is one profile-level exclusion. It does not settle the other six-root profiles or cases with seven or more distinct roots, nor the degree-20 case or the unrestricted Casas–Alvero conjecture. An independent second-CAS or independently checked Buchberger-certificate audit remains outstanding.
