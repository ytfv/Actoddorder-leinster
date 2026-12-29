# Attack 11 — exclude the six-root profile \((9,3,2,2,2,2)\)

**Status:** exact computer-assisted exclusion candidate. The calculation uses one fixed prime, \(19\), and checks 2,562 symmetry-reduced witness systems over \(\mathbb F_{19}\). Every computed ideal is the unit ideal. The reduction does not rely on the unverified global multiplicity-six claim. The automated CI run is the required reproducibility check.

## Proposition

A degree-20 Casas–Alvero polynomial over a characteristic-zero field cannot have exactly six distinct roots with multiplicity multiset
\[
\{9,3,2,2,2,2\}.
\]

This excludes one of the 90 six-part multiplicity profiles. It does not exclude all six-root profiles, settle degree 20, or solve the unrestricted conjecture.

## Four necessary Hasse-witness equations

Let the six distinct roots be \(\alpha_0,\ldots,\alpha_5\), with multiplicities \(m_0,\ldots,m_5\), a permutation of \((9,3,2,2,2,2)\). For a monic degree-20 polynomial, the nineteenth Hasse derivative is linear:
\[
D^{[19]}f(X)=20(X-c),\qquad
c=\frac1{20}\sum_{j=0}^5m_j\alpha_j.
\]
The order-19 Casas–Alvero condition forces \(c\) to be a root. Translate this root to \(\alpha_0=0\).

For a root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for each \(\ell\ne j\). Then
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell},
\]
and therefore
\[
D^{[d]}f(\alpha_j)=e_{20-d}(\Delta_j)\quad(d\ge m_j),
\]
where \(e_q\) is the \(q\)-th elementary symmetric function. Here every \(m_j\le9\), so this identity applies at all six roots for each of the four orders \(d=18,17,16,15\).

A hypothetical polynomial supplies a witness root for each of those orders. Write the witness labels as
\[
(j_{18},j_{17},j_{16},j_{15})\in\{0,\ldots,5\}^4.
\]
The corresponding necessary equations are
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
No common-witness assumption is made; all \(6^4=1296\) labelled assignments are considered in each chart before quotienting by exact root-label symmetries.

## Exhaustive valuation-normalized charts

Translate the centroid to zero. Extend the \(19\)-adic valuation to the number field of the normalized root coordinates. Among the five nonzero differences \(\alpha_j-c\), choose one of minimum valuation, and scale it to \(1\). The resulting coordinates are integral at the chosen place. The normalized root need not have maximal multiplicity, so every possible ordered pair
\[
(\text{centroid multiplicity},\text{minimum-valuation-root multiplicity})
\]
must be allowed. The remaining four multiplicities are sorted because their root labels are still free.

This gives exactly seven charts:

| Root multiplicities on \((0,1,x,y,z,w)\) | Permutable labels among \(2,3,4,5\) | Witness orbits |
|---|---:|---:|
| \((2,2,9,3,2,2)\) | \(4,5\) | 776 |
| \((2,3,9,2,2,2)\) | \(3,4,5\) | 371 |
| \((2,9,3,2,2,2)\) | \(3,4,5\) | 371 |
| \((3,2,9,2,2,2)\) | \(3,4,5\) | 371 |
| \((3,9,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| \((9,2,3,2,2,2)\) | \(3,4,5\) | 371 |
| \((9,3,2,2,2,2)\) | \(2,3,4,5\) | 151 |
| **Total** |  | **2,562** |

The permutations fix the centroid root \(0\) and the normalized root \(1\), and permute only roots of equal multiplicity among positions \(2,\ldots,5\). Thus the quotient does not identify different multiplicity labels or change the valuation normalization.

The weighted-centroid identity is
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,
\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
Every possible \(m_5\) in these seven charts belongs to \(\{2,3,9\}\), hence is invertible modulo \(19\).

## Exact fixed-prime computation

For each chart, substitute the displayed formula for \(w\) into all 24 polynomials
\[
E_{j,q}=e_q(\Delta_j),\qquad 0\le j\le5,\quad 2\le q\le5.
\]
Reduce their rational coefficients exactly modulo \(19\). For every symmetry-reduced witness tuple, form the four generators
\[
E_{j_{18},2},\quad E_{j_{17},3},\quad
E_{j_{16},4},\quad E_{j_{15},5}.
\]
Compute their Gröbner basis over \(\mathbb F_{19}[x,y,z]\) with graded reverse lexicographic order. Each basis contains a nonzero constant, so each ideal is the whole polynomial ring.

| Chart | Systems checked | Unit ideals |
|---|---:|---:|
| \((2,2,9,3,2,2)\) | 776 | 776 |
| \((2,3,9,2,2,2)\) | 371 | 371 |
| \((2,9,3,2,2,2)\) | 371 | 371 |
| \((3,2,9,2,2,2)\) | 371 | 371 |
| \((3,9,2,2,2,2)\) | 151 | 151 |
| \((9,2,3,2,2,2)\) | 371 | 371 |
| \((9,3,2,2,2,2)\) | 151 | 151 |
| **Total** | **2,562** | **2,562** |

This is an ideal-membership computation, not a search for points in the finite field. A unit ideal over \(\mathbb F_{19}\) remains a unit ideal over its algebraic closure.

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

Suppose a characteristic-zero polynomial with this multiplicity profile existed. Fix its four witness labels; this selects one of the finite systems above. The equations and centroid normalization are defined over \(\mathbb Q\). A nonempty finite-type scheme over \(\mathbb Q\) has a closed point over a finite extension of \(\mathbb Q\), so we may take the normalized root coordinates to be algebraic.

Choose a place of that number field above \(19\). Translate the centroid root to zero, choose a nonzero root difference of minimum valuation, and divide all five differences by it. All five normalized coordinates lie in the valuation ring and one equals \(1\). This is one of the seven charts, after permuting roots with equal multiplicity.

The centroid equation still eliminates \(w\) after reduction because \(19\nmid m_5\). The four Hasse-witness equations have integral coefficients in the normalized coordinates, so their common zero reduces to a common zero over the algebraic closure of \(\mathbb F_{19}\). This contradicts the unit-ideal computation for that chart and witness orbit.

The reduction may cause distinct roots to merge in the residue field. That is harmless: the equations are polynomial identities and the unit-ideal certificate excludes every affine common zero, including points where coordinates coincide. Thus the profile is excluded in characteristic zero.

## Reproduction and audit boundary

From the repository root, run:
```sh
python -m pip install "sympy==1.14.0"
python -m unittest discover -s research/casas-alvero -p "test_attack_degree20_six_root_9_3_2_2_2_2.py" -v
python research/casas-alvero/attack_degree20_six_root_9_3_2_2_2_2.py
```

The regression suite checks:
- the exact seven-chart enumeration and all 2,562 symmetry orbits;
- coverage of all 1,296 raw witness assignments in each chart;
- all \(7\cdot6\cdot4=168\) Hasse equations against direct Taylor-shift expansion;
- the 2,562 exact unit-ideal calculations over the same fixed prime.

This is a computer-assisted exclusion of one six-root multiplicity profile. It has not yet been formalized in Lean or independently reproduced by a second computer algebra system. The other six-root profiles and all cases with seven or more distinct roots remain open in this research track.