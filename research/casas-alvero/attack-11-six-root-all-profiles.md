# Attack 11 — all six-root multiplicity profiles in degree 20

**Status:** the exhaustive reduction and witness-system enumerator are implemented and regression-tested. The modular Gröbner exclusions have **not** yet been run for all profiles. This is a finite attack framework, not an exclusion theorem for six roots and not a proof of degree 20.

## 1. Why the four high Hasse orders work without a global multiplicity bound

Suppose a degree-20 polynomial has exactly six distinct roots
\(\alpha_0,\ldots,\alpha_5\), with positive multiplicities
\(m_0,\ldots,m_5\) summing to 20. Automatically,
\[
m_j\le 20-5=15
\]
for every \(j\). No external \(M\le6\) hypothesis is used.

The order-19 Hasse derivative is linear. Its unique root is the weighted centroid, and the Casas–Alvero condition forces that centroid to be one of the six roots. Translate it to \(0\). Choose a nonzero root of minimum \(p\)-adic valuation and scale it to \(1\). Write the six roots as
\[
(0,1,x,y,z,w).
\]
For a certification prime \(p>20\), the weighted-centroid relation gives
\[
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
All normalized root coordinates are \(p\)-integral, and \(m_5\) is invertible modulo \(p\).

## 2. Root-difference equations

For each root \(\alpha_j\), let \(\Delta_j\) be the multiset containing
\(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\).
Expanding at that root gives
\[
f(\alpha_j+T)
=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
Consequently, for every \(k\ge m_j\),
\[
H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j).
\]
Since \(m_j\le15\), this identity applies to all four orders
\(k=18,17,16,15\), at every one of the six roots.

A Casas–Alvero polynomial therefore supplies a witness index
\(j_k\in\{0,\ldots,5\}\) for each of these four orders, and its normalized
root coordinates solve
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
These are four exact polynomial equations in \(\mathbb Q[x,y,z]\) after
eliminating \(w\). If their ideal contains \(1\) modulo a prime \(p>20\),
the corresponding characteristic-zero witness assignment is impossible.

## 3. Completeness of charts and assignments

The 90 unordered partitions of 20 into six positive parts are enumerated.
For each partition, the script considers every ordered choice of:
- the multiplicity at the centroid root;
- the multiplicity at the normalized minimum-valuation nonzero root.

The remaining four multiplicities are sorted, since their root labels are
interchangeable. This gives 1,038 distinct charted profiles.

For each chart, all \(6^4\) maps assigning the four Hasse orders to six
roots are quotiented by permutations of the remaining four root labels.
The order-15 witness cannot be a root of multiplicity 15: at such a root
\[
H^{[15]}f(\alpha_j)=
\prod_{\ell\ne j}(\alpha_j-\alpha_\ell)^{m_\ell}\ne0.
\]
Removing only this impossible assignment gives 745,427 canonical systems
across all charts.

The sweep driver reuses the exact root-difference construction and modular
unit-ideal check from degree20_six_root_profile15.py. It supports one
unordered profile at a time, an explicit all-profile run, and a fast
summary-only mode. The complete scan is deliberately opt-in because it
contains 745,427 Gröbner systems.

## 4. Fixed-prime quantifier for a valid exclusion

The prime in the valuation argument must be selected before the unknown
polynomial's valuation-minimal nonzero root is selected. Consequently, a
profile-level exclusion needs one prime that works for **all** centroid /
minimum-valuation charts and all valid witness assignments belonging to that
fixed multiplicity profile. A list of separate successful primes, one per
chart/assignment, is not enough: the chart selected by the polynomial may
change with the prime.

The prime may depend on the multiplicity profile. This is sufficient because
a hypothetical polynomial has one fixed profile; it is not necessary to use
one prime for all 90 profiles. The original `audit_profile` runner inherited
from the `(15,1,1,1,1,1)` calculation searches primes separately for each
assignment and should be treated as a diagnostic unless a common-prime
condition is checked externally. The fixed-prime runner and its proof boundary
are recorded in [Attack 12](attack-12-common-prime-per-profile.md).


## 5. Reproduction

Count the exact frontier without Gröbner computations:
~~~sh
python research/casas-alvero/degree20_six_root_profile_sweep.py --summary-only
~~~

Audit one profile (example: \(14+2+1+1+1+1\)):
~~~sh
python research/casas-alvero/degree20_six_root_profile_sweep.py \
  --partition 1,1,1,1,2,14 --output profile_14_2_1_1_1_1.json
~~~

Run every six-root profile (large computation):
~~~sh
python research/casas-alvero/degree20_six_root_profile_sweep.py \
  --all --output all_six_root_profiles.json
~~~

Fast enumeration regression:
~~~sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_profile_sweep.py" -v
~~~

## 6. Mathematical boundary

A modular unit-ideal certificate is a rigorous exclusion for that chart and
witness assignment: valuation normalization ensures any characteristic-zero
solution would give a point over the algebraic closure of the certification
field. A failure to find a prime is **not** evidence that a characteristic-zero
solution exists; it may be a bad prime or a positive-dimensional modular fibre.

The current verified profile-specific work remains separate. The existing
\(15+1+1+1+1+1\) attack covers 522 systems. The new driver generalizes the
outer enumeration, but it does not claim the other 89 profiles have been
excluded. Cases with seven or more distinct roots remain outside this
six-root attack, as does the unrestricted Casas–Alvero conjecture.
