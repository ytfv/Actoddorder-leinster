# Attack 09 — six-root degree-20 frontier: the partition 15+1+1+1+1+1

**Status:** exact modular exclusion of the degree-20 six-root multiplicity partition \(15+1+1+1+1+1\), conditional only on the stated exact Gröbner computations. All 522 normalized witness systems have unit ideal over the same field \(\mathbb F_{103}\); the full scan is rerun by the test suite. This remains a computer-assisted finite stratum exclusion, not a degree-20 proof.

## 1. Why this is the next multiplicity stratum

The five-distinct-root computation in [Attack 05B](attack-05-five-root-exclusion.md) is independent of the proposed global multiplicity-six bound: for five positive multiplicities summing to 20, every multiplicity is automatically at most 16, so the Hasse orders 16, 17 and 18 can be used at every root. Its exact rational Gröbner audit checks 84 profiles, 885 ordered tuples and 28,320 normalized witness ideals. If reproduced, it rules out exactly five distinct roots. Together with the known lower bound of five distinct roots, the next root-count case is six.

For six distinct roots with multiplicities \(m_0,\ldots,m_5\), each \(m_j\le15\). Thus the four Hasse orders
\[
18,\quad17,\quad16,\quad15
\]
are available at every root. This creates four simultaneous root-witness equations in three normalized root variables. The first sparse multiplicity partition to target is \(15+1+1+1+1+1\), because it is the extreme case not ruled out by the elementary \(m_j\le15\) bound.

## 2. Exact root-difference equations

Let the distinct roots be \(r_0,\ldots,r_5\), with multiplicities \(m_0,\ldots,m_5\). At root \(r_j\),
\[
f(r_j+T)=T^{m_j}\prod_{\ell\ne j}(r_j-r_\ell+T)^{m_\ell}.
\]
Writing \(\Delta_j\) for the multiset containing \(m_\ell\) copies of \(r_j-r_\ell\), comparison of the coefficient of \(T^k\) gives
\[
H^{[k]}f(r_j)=e_{20-k}(\Delta_j)\qquad(k\ge m_j).
\]
Here \(H^{[k]}\) denotes the \(k\)-th Hasse derivative and \(e_s\) the elementary symmetric polynomial of degree \(s\).

The nineteenth Hasse derivative is linear. Its unique root is the weighted centroid, and the Casas–Alvero condition makes that centroid one of the roots. Translate it to \(r_0=0\). Choose a nonzero root of minimum valuation at a prime above a rational prime \(p>20\), and scale it to \(r_1=1\). The other four roots are \(x,y,z,w\), with
\[
m_1+m_2x+m_3y+m_4z+m_5w=0,
\qquad
w=-\frac{m_1+m_2x+m_3y+m_4z}{m_5}.
\]
The denominator is a unit at every \(p>20\), since \(1\le m_5\le15\).

For an assignment \((j_{18},j_{17},j_{16},j_{15})\in\{0,\ldots,5\}^4\), the necessary system is
\[
e_2(\Delta_{j_{18}})=
e_3(\Delta_{j_{17}})=
e_4(\Delta_{j_{16}})=
e_5(\Delta_{j_{15}})=0.
\]
The equations are exact polynomials in \(\mathbb Q[x,y,z]\). If \(m_j=15\), the order-15 Hasse derivative cannot vanish at \(r_j\): its value there is the nonzero product of the five differences to the other roots. Assignments with \(j_{15}=j\) and \(m_j=15\) are therefore discarded as impossible.

## 3. Chart completeness

The unordered multiplicity partition \(15+1+1+1+1+1\) has three normalized chart types:
\[
(1,1,1,1,1,15),\quad
(1,15,1,1,1,1),\quad
(15,1,1,1,1,1).
\]
The first coordinate is the multiplicity at the centroid root; the second is the multiplicity at the valuation-minimal nonzero root scaled to 1; the remaining four multiplicities are sorted.

Each of the four derivative orders chooses one of six witness roots, giving \(6^4=1296\) raw assignments. The remaining four root labels are interchangeable, so the script canonicalizes each assignment by sorting their pairs (multiplicity, witness-mask). This gives 371, 151 and 151 canonical assignments in the three charts. Removing the impossible order-15 witness at the multiplicity-15 root leaves 294, 114 and 114 systems: 522 in total.

This normalization does not assume that a derivative witness is the valuation-minimal root. The root of minimum valuation is chosen among all five nonzero roots. That distinction is essential: it makes all normalized root coordinates \(p\)-integral even when some roots are not derivative witnesses.

## 4. Modular certificate principle

Suppose a complex six-root solution existed in this multiplicity stratum. The four witness equations and the nonvanishing of the root discriminant define a nonempty finite-type scheme over \(\mathbb Q\); hence it has a closed point over a number field. Fix \(p>20\), choose a prime of that number field above \(p\), and select a nonzero root of minimum valuation. After scaling it to 1, all other root coordinates are integral at that prime. The centroid formula preserves integrality because \(p\nmid m_5\).

Therefore each genuine characteristic-zero solution would give a common zero of one of the normalized systems over \(\overline{\mathbb F}_p\). If the four equations generate the unit ideal over \(\mathbb F_p\), that assignment is impossible in characteristic zero. A separate good prime may be used for each assignment.

The implementation clears rational denominators, takes primitive integer equations, and computes Gröbner bases over the *same fixed field* \(\mathbb F_{103}\) for all 522 canonical assignments. A common prime is essential: allowing a different prime for each assignment would not control which valuation-minimal root chart a hypothetical solution selects. The direct expansion test independently checks the identity between Hasse derivative values and the elementary symmetric root-difference equations.

## 5. Reproduction and limits

Run:
\`\`\`sh
python -m unittest -v research/casas-alvero/test_degree20_six_root_profile15.py
python research/casas-alvero/degree20_six_root_profile15.py --output six_root_profile15_certificates.json
\`\`\`

The test suite checks the profile and assignment counts, verifies the root-difference identity by direct expansion, checks representative modular certificates, and reruns all 522 systems over the common prime 103. The full audit fails if even one assignment is not certified. Graded reverse lexicographic order is used to keep the exhaustive exact computation tractable; the unit ideal is independent of the chosen monomial order.

**No general degree-20 conclusion follows from this partition alone.** This excludes only the single unordered six-part multiplicity profile \(15+1^5\). The other 89 six-part profiles and all cases with seven or more distinct roots remain. The global multiplicity-six claim from the December 2026 preprint is not used in this attack.
