# Attack 18 — exclude the six-root profile \((8,8,1,1,1,1)\)

**Status:** exact mixed certificate. A single common prime \(p=31\) gives unit ideals for 1,319 of the 1,349 symmetry-reduced witness systems. The remaining 30 systems are already unit ideals over \(\mathbb Q\). No witness case requires a different valuation prime. The computation does not use the unverified global multiplicity bound.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{8,8,1,1,1,1\}.
\]

This excludes one of the 90 six-part multiplicity profiles; it does not settle degree 20 or the unrestricted conjecture.

## Hasse-witness equations

Let the six roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\) a permutation of \((8,8,1,1,1,1)\). The nineteenth Hasse derivative is linear, with unique root the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces \(c\) to be a root. Translate it to \(\alpha_0=0\).

For each root \(\alpha_j\), let \(\Delta_j\) consist of \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Then
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j).
\]
The largest multiplicity is 8, so all four Hasse orders 18,17,16,15 are valid at every root. The four witness roots are independent; every labelled tuple in \(\{0,\ldots,5\}^4\) is considered modulo the exact stabilizer of the chart.

## Four valuation charts

Fix the prime \(31\) before choosing a hypothetical solution. Extend its valuation to the number field of a closed point of the witness system. Translate the weighted centroid to zero, choose a nonzero root difference of minimum 31-adic valuation, and scale it to one. All other normalized root coordinates are integral.

Write the roots as \((0,1,x,y,z,w)\). The centroid equation eliminates \(w\):
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Here \(m_5=1\) in every chart, so the elimination remains valid after reduction modulo 31.

| Multiplicities on \((0,1,x,y,z,w)\) | Free-root stabilizer | Group size | Witness orbits |
|---|---|---:|---:|
| \((1,1,8,8,1,1)\) | \(S_2\times S_2\) | 4 | 456 |
| \((1,8,8,1,1,1)\) | \(S_3\) | 6 | 371 |
| \((8,1,8,1,1,1)\) | \(S_3\) | 6 | 371 |
| \((8,8,1,1,1,1)\) | \(S_4\) | 24 | 151 |
| **Total** |  |  | **1,349** |

Only permutations among roots with equal multiplicity in positions 2 through 5 are used. The centroid root and the normalized minimum-valuation root remain fixed.

## Exact mixed ideal calculation

For every chart and witness orbit, form the ideal
\[
I=(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4},E_{j_{15},5})
\subseteq \mathbb Q[x,y,z],
\quad E_{j,q}=e_q(\Delta_j).
\]
First reduce its generators coefficientwise modulo 31 and compute the exact Gröbner basis over \(\mathbb F_{31}\). If that ideal is the unit ideal, record an \(F_{31}\) certificate. If not, compute the original rational ideal over \(\mathbb Q\). In this profile every residual rational ideal is also the unit ideal.

| Chart | Total | \(F_{31}\) unit ideals | \(\mathbb Q\) unit ideals | Unresolved |
|---|---:|---:|---:|---:|
| \((1,1,8,8,1,1)\) | 456 | 444 | 12 | 0 |
| \((1,8,8,1,1,1)\) | 371 | 359 | 12 | 0 |
| \((8,1,8,1,1,1)\) | 371 | 367 | 4 | 0 |
| \((8,8,1,1,1,1)\) | 151 | 149 | 2 | 0 |
| **Total** | **1,349** | **1,319** | **30** | **0** |

The modular certificate uses the same prime 31 across every chart and every assignment it handles. It is not an assignment-dependent-prime argument. A unit ideal over \(\mathbb F_{31}\) stays unit over its algebraic closure. Each of the 30 exceptional systems has a direct unit-ideal certificate over \(\mathbb Q\), which excludes it in characteristic zero without a valuation argument.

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

Assume a characteristic-zero CA polynomial with this exact profile exists. It supplies four witness labels. Fix that assignment. If the rational ideal is one of the 30 unit ideals, there is no common zero over any characteristic-zero extension, a contradiction.

Otherwise the corresponding ideal is among the 1,319 ideals that are unit over \(\mathbb F_{31}\). A nonempty finite-type scheme over \(\mathbb Q\) has a closed point over a finite extension of \(\mathbb Q\). Extend a place above 31 to that number field. The minimum-valuation normalization places every coordinate in the valuation ring, with the normalized root equal to one. The centroid relation remains eliminable because \(31\nmid m_5=1\). The four integral Hasse equations reduce to a common zero over the algebraic closure of \(\mathbb F_{31}\), contradicting the unit ideal.

The residue roots are allowed to coincide: the unit-ideal certificate excludes every affine common zero, including such degenerations. Thus every witness assignment is impossible and the profile is excluded.

## Reproduction and scope

The runner is attack_degree20_six_root_8_8_1_1_1_1.py, the regression suite is test_attack_degree20_six_root_8_8_1_1_1_1.py, and both use the reusable engine degree20_six_root_fixed_prime.py.

The tests verify the four charts, their full stabilizers, all raw witness assignments, the rational-to-\(F_{31}\) reduction, all 96 Hasse equations against direct Taylor expansion, and the complete \(1,319+30=1,349\) mixed unit-ideal census.

This is one six-root profile exclusion only. It is not formalized in Lean or independently reproduced by a second computer algebra system. Other six-root profiles, cases with seven or more distinct roots, and the full Casas–Alvero conjecture remain open.
