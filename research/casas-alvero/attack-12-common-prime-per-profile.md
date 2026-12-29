# Attack 12 — fixed-prime descent profile by profile

**Purpose:** repair a proof-critical quantifier in the six-root modular strategy and provide a runner that enforces it. This is a transfer/verification improvement, not a new exclusion theorem by itself.

## 1. The quantifier that matters

Fix an unordered degree-20 multiplicity profile
\[
m=(m_0,\ldots,m_5),\qquad \sum m_i=20,\quad m_i\ge1.
\]
For six distinct roots, every \(m_i\le15\). The order-19 Hasse derivative is linear; in characteristic zero its unique root is the weighted centroid. For a prime \(p>15\), the coefficient \(20\) and every multiplicity \(m_i\) are units modulo \(p\).

A small algebraic-point step is needed before applying a valuation. Do not assume that the roots of a hypothetical complex solution are algebraic over \(\mathbb Q\). Fix a centroid choice, a nonzero root used for affine normalization, and the four high-order witness labels. The corresponding root-difference equations have rational coefficients; the conditions that the six roots be distinct are open conditions, expressible by adjoining an inverse for the product of their pairwise differences. If a complex solution exists, at least one of these finite-type \(\mathbb Q\)-schemes is nonempty. A nonempty finite-type scheme over \(\mathbb Q\) has a closed point with residue field finite over \(\mathbb Q\), by Zariski's lemma. Thus a hypothetical complex solution yields an algebraic number-field realization with the same multiplicity profile and witness conditions.

Now fix one prime \(p>15\) and extend a place above \(p\) to that number field. The order-19 condition makes the centroid one of the roots; translate it to \(0\). Among the other five root differences choose one of minimum valuation and scale it to \(1\). The remaining four normalized root coordinates are \(p\)-integral, and the weighted-centroid relation eliminates the last coordinate. This produces one of the finite charts enumerated for the fixed profile \(m\).

The four necessary Hasse conditions of orders \(18,17,16,15\) then select one of the enumerated witness assignments. Thus, for this fixed profile, a proof by reduction requires **one prime \(p_m\) that works for every centroid/minimum-valuation chart and every valid witness assignment of that profile**.

A different prime for each witness assignment is not enough. The valuation-minimal root is selected only after the prime has been fixed. If the prime changes with the assignment, the selected chart need not be the chart belonging to the hypothetical polynomial at its chosen valuation.

There is an important quantifier economy: the prime may depend on the unordered multiplicity profile. A hypothetical polynomial has one fixed profile, so it is enough to find \(p_m\) for each profile separately. Requiring one prime to work simultaneously for all 90 profiles is sufficient, but unnecessarily strong.

## 2. Exact reduction used by the runner

For a root \(\alpha_j\), let \(\Delta_j\) contain \(m_\ell\) copies of \(\alpha_j-\alpha_\ell\) for every \(\ell\ne j\). The shifted factorization gives
\[
H^{[k]}f(\alpha_j)=e_{20-k}(\Delta_j)\quad(k\ge m_j).
\]
Since \(m_j\le15\), the four conditions are
\[
e_2(\Delta_{j_{18}})=e_3(\Delta_{j_{17}})
=e_4(\Delta_{j_{16}})=e_5(\Delta_{j_{15}})=0.
\]
After setting the centroid root to \(0\), the valuation-minimal root to \(1\), and eliminating the sixth root with the centroid equation, each assignment gives four exact polynomials in \(\mathbb Q[x,y,z]\).

The new script reduces these rational equations directly to \(\mathbb F_p\). It clears rational denominators only when they are units modulo \(p\), and deliberately does **not** divide out integer coefficient content: content divisible by \(p\) would change a zero reduction into a nonzero equation. A successful Gröbner computation gives the unit ideal for every chart and assignment at the same prime.

The admissible prime condition is \(p>15\). This ensures all multiplicity denominators are invertible; it also ensures \(20\) is invertible, as required by the order-19 centroid equation.

## 3. Implementation and positive control

The runner is the file
research/casas-alvero/degree20_six_root_common_prime.py.

For one profile it tries candidate primes one at a time. At each candidate, it tests all charts and all valid witness assignments at that same prime, stopping that candidate at the first non-unit ideal. It reports a profile exclusion only after one candidate prime certifies the complete family.

The regression test includes the known profile \((10,2,2,2,2,2)\). It checks the three charts and all 673 witness systems at the single prime \(19\), reproducing the fixed-prime calculation already recorded in Attack 10. It also tests that prime and profile validation are not silently weakened.

Reproduce:
~~~sh
python -m unittest discover -s research/casas-alvero -p "test_degree20_six_root_common_prime.py" -v
python research/casas-alvero/degree20_six_root_common_prime.py --partition 2,2,2,2,2,10 --primes 19
~~~

Try a new profile:
~~~sh
python research/casas-alvero/degree20_six_root_common_prime.py --partition 1,1,1,1,3,13
~~~

Attempt all 90 profiles with a potentially long computation:
~~~sh
python research/casas-alvero/degree20_six_root_common_prime.py --all
~~~

## 4. What a result would and would not prove

If the runner reports a common prime for a profile, then the complete finite family of four-equation ideals for that profile has been excluded by a fixed-prime descent, subject to the stated p-adic valuation-extension and root-difference identities. Different reported primes for different profiles are compatible with the proof because the profile is fixed before choosing its prime.

If no candidate prime is found, the profile is unresolved. This is not evidence of a characteristic-zero counterexample: a candidate prime may be bad, or the search list may be too short. The per-assignment-prime output in the older diagnostic sweep must not be aggregated into a profile exclusion.

The computation is still a computer-assisted Gröbner proof, not a Lean-checked Buchberger certificate. A successful profile result should be independently audited and its valuation-transfer lemmas formalized before being treated as a machine-checked theorem. Profiles with seven or more distinct roots remain outside this attack.
