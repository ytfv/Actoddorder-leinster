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

The four necessary Hasse conditions of orders
\\[
18,17,16,15
\\]
select one witness assignment
\\[
J=(j_{18},j_{17},j_{16},j_{15}).
\\]
The assignment can be fixed before the auxiliary prime is chosen: a hypothetical Casas--Alvero polynomial already supplies a root witness for each derivative order, and one may choose one such root for each order.

A single prime for the entire multiplicity profile is a convenient sufficient condition, but it is **not necessary**. The proof may split into the finitely many cases determined by the centroid multiplicity and the orbit of \\(J\\) under permutations of equal-multiplicity non-centroid roots. For each such case \\(A\\), it is enough to find a prime \\(p_{m,A}\\) which works simultaneously for every possible valuation-minimal-root choice and every chart-adapted witness assignment induced by \\(A\\).

The prime must still be fixed across all minimum-root charts arising from the same case: the chosen valuation-minimal root depends on the prime. Thus a different prime for each individual chart or chart-assignment cannot simply be aggregated. The sufficient refined quantifier is
\\[
\\forall A\\;\\exists p_{m,A}>15\\;\\forall r\\;\\forall J'\\in\\operatorname{Charts}(A,r),
\\quad I_{r,J'}\\otimes\\mathbb F_{p_{m,A}}=(1).
\\]
The prime may depend on the fixed profile, centroid multiplicity, and witness-assignment orbit, but not on the unknown root coordinates. The previous whole-profile runner proves the stronger statement \\(\\exists p_m\\;\\forall A,r,J'\\), when it succeeds.

The finite-case split is valid because the four witness choices are made before the prime, and the prime for a case is then chosen from an exact finite computation depending only on that discrete case. Requiring one prime to work simultaneously for all witness cases is therefore an unnecessarily strong search target.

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


## 5. Witness-case-dependent primes

The whole-profile condition above is sufficient but stronger than needed. A hypothetical solution determines a centroid root and one chosen witness root for each of orders 18, 17, 16 and 15. Fix these discrete choices first. Quotient the four-witness tuple by relabelings of equal-multiplicity roots among the five non-centroid roots; call the resulting orbit A.

For each possible multiplicity of the valuation-minimal non-centroid root, transport every member of A into the corresponding normalized chart, then quotient by the residual equal-multiplicity permutations of the four remaining roots. This gives the full set of chart assignments induced by the original case. A prime p_{m,A} is sufficient if every one of these induced chart ideals is the unit ideal over the same F_{p_{m,A}}. The prime can differ between the finitely many witness cases.

This construction is implemented in degree20_six_root_assignmentwise_prime.py. Its combinatorial test checks that the case groups are disjoint and cover all valid chart/witness systems for all 90 six-root profiles: 745,427 systems in total. The positive control for (10,2,2,2,2,2) groups the 673 existing F_19 systems into 203 witness cases, with the same prime 19 certifying every case.

The number-field step can be made explicit. For a fixed case, a complex root configuration gives a point of a rational polynomial system after translating the centroid to zero and scaling any fixed non-centroid root to one. Hence the ideal is proper over Q, and the weak Nullstellensatz supplies a point over Qbar. In its number field choose a place above p_{m,A}, then choose the minimum-valuation non-centroid root and renormalize it to one. The prime is common across every chart this choice can produce, so reduction gives a common zero of one certified unit ideal, a contradiction. The other roots need not remain distinct after this algebraic specialization; distinctness is not used by the unit-ideal obstruction.

This is a quantifier refinement, not by itself a new multiplicity-profile exclusion. The finite-field ideals must still be computed at the case-dependent primes and the p-adic/Nullstellensatz transfer must be reviewed.
