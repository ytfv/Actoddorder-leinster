# Attack 19 — exclude the six-root profile \((4,4,4,4,3,1)\)

**Status:** exact mixed certificate. One common prime \(p=31\) gives unit ideals for 2,471 witness systems across all seven valuation charts; the remaining 91 witness ideals are unit over \(\mathbb Q\). There are no unresolved systems. This argument does not assume the unverified global multiplicity-six bound.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{4,4,4,4,3,1\}.
\]

This excludes one of the 90 six-part multiplicity profiles, not the entire degree-20 case.

## Hasse-witness equations

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities a permutation of \((4,4,4,4,3,1)\). The nineteenth Hasse derivative is linear and vanishes at the weighted centroid
\[
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces \(c\) to be a root; translate it to \(\alpha_0=0\).

For each \(j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). Then
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell},
\qquad
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j).
\]
Every multiplicity is at most 4. Thus the Hasse orders 18,17,16,15 are valid at each root, and every tuple of four independent witness labels must satisfy
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]

## Seven exhaustive valuation charts

Fix the prime 31 and extend its valuation to the number field of a closed point of any hypothetical witness system. Translate the weighted centroid to zero, choose a nonzero root difference of minimum valuation, and scale it to one. This places every other normalized root coordinate in the valuation ring.

Write the roots as \((0,1,x,y,z,w)\). The centroid equation is
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Across all seven charts \(m_5\in\{1,3,4\}\), so it is a unit modulo 31.

| Multiplicities on \((0,1,x,y,z,w)\) | Free-root stabilizer | Group size | Witness orbits |
|---|---|---:|---:|
| \((1,3,4,4,4,4)\) | \(S_4\) | 24 | 151 |
| \((1,4,4,4,4,3)\) | \(S_3\) | 6 | 371 |
| \((3,1,4,4,4,4)\) | \(S_4\) | 24 | 151 |
| \((3,4,4,4,4,1)\) | \(S_3\) | 6 | 371 |
| \((4,1,4,4,4,3)\) | \(S_3\) | 6 | 371 |
| \((4,3,4,4,4,1)\) | \(S_3\) | 6 | 371 |
| \((4,4,4,4,3,1)\) | \(S_2\) | 2 | 776 |
| **Total** |  |  | **2,562** |

Only roots among positions 2 through 5 having equal multiplicities are permuted. The centroid root and normalized minimum-valuation root remain fixed.

## Exact mixed unit-ideal computation

For each chart and witness orbit, form the four root-difference Hasse equations
\[
E_{j,q}=e_q(\Delta_j),\qquad q\in\{2,3,4,5\},
\]
after eliminating \(w\). First compute their Gröbner basis over \(\mathbb F_{31}\). When the ideal is not the unit ideal there, compute the original rational ideal over \(\mathbb Q\).

| Chart | Systems | Unit over \(\mathbb F_{31}\) | Unit over \(\mathbb Q\) | Unresolved |
|---|---:|---:|---:|---:|
| \((1,3,4,4,4,4)\) | 151 | 149 | 2 | 0 |
| \((1,4,4,4,4,3)\) | 371 | 368 | 3 | 0 |
| \((3,1,4,4,4,4)\) | 151 | 143 | 8 | 0 |
| \((3,4,4,4,4,1)\) | 371 | 348 | 23 | 0 |
| \((4,1,4,4,4,3)\) | 371 | 357 | 14 | 0 |
| \((4,3,4,4,4,1)\) | 371 | 357 | 14 | 0 |
| \((4,4,4,4,3,1)\) | 776 | 749 | 27 | 0 |
| **Total** | **2,562** | **2,471** | **91** | **0** |

The modular column uses the same prime 31 throughout. It is a single common-prime certificate for every system that requires valuation descent, not a prime selected separately for each assignment. The residual 91 systems are directly unit over \(\mathbb Q\), excluding them in every characteristic-zero extension.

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

Assume a characteristic-zero Casas–Alvero polynomial with this exact profile exists, and fix its four witness labels. If its rational ideal is one of the 91 unit ideals, this is immediately impossible.

Otherwise its ideal is among the 2,471 systems certified unit over \(\mathbb F_{31}\). The fixed prime 31 can be extended to a place on the number field of a closed point of this witness system. The centroid/minimum-valuation normalization gives integral coordinates with one nonzero root equal to one. Since \(31\nmid m_5\), elimination of \(w\) remains valid after reduction. The four integral Hasse equations would reduce to a common zero over the algebraic closure of \(\mathbb F_{31}\), contradicting the unit ideal.

Reduction is allowed to merge distinct roots: the unit-ideal certificate excludes every affine common zero, including such degenerations. Thus all witness assignments are excluded, and the multiplicity profile cannot occur in characteristic zero.

## Reproduction and scope

The reusable exact-algebra engine is degree20_six_root_fixed_prime.py. The mixed-certification runner and regression suite are attack_degree20_six_root_4_4_4_4_3_1.py and test_attack_degree20_six_root_4_4_4_4_3_1.py.

The tests verify all seven charts and stabilizers, all labelled witness orbits, the rational-to-\(\mathbb F_{31}\) reduction, all 168 Hasse equations against direct Taylor expansion, and the complete 2,471 + 91 = 2,562 unit-ideal census.

This excludes one multiplicity profile only. It is not Lean-formalized or independently reproduced by a second computer algebra system. Other six-root profiles, all cases with seven or more roots, and the unrestricted Casas–Alvero conjecture remain open.
