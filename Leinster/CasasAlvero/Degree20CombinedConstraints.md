# Degree-20 combined root and coefficient constraints

**Status:** rigorous consequences of published/preprint results, assembled here as a reduction target. This is not a degree-20 proof.

## 1. Three independent constraints on a hypothetical counterexample

Assume a characteristic-zero Casas–Alvero counterexample of degree 20 exists.

1. **Coefficient support.** After translating the root of the (d-1)-st Hasse derivative to zero, write
   \[
   f(x)=x^{20}+\sum_{j=1}^{18}a_jx^j.
   \]
   Marashdeh's support reduction says that the condition at order i is automatic when a_i=0. His two-element-support theorem, together with the one-recycled-root obstruction, implies that a counterexample has at least three nonzero lower coefficients. Thus the support S={j:a_j≠0} has |S|≥3. This is exactly why a support-three stratum is the first unresolved coefficient stratum; it is not an arbitrary truncation.

2. **Number of distinct roots.** The classical structural results recalled by Marashdeh imply that a counterexample has at least five distinct roots. This is stronger than merely having two distinct roots.

3. **Root multiplicities in degree 20.** Jandhyala's December 2026 preprint proves, by a computer-assisted argument with two independent implementations, that every root of a hypothetical degree-20 counterexample has multiplicity at most six. Combining this with (2), the multiplicity partition of 20 has at least five parts and every part is at most six.

There is also a separate witness-count constraint. Marashdeh gives a general lower bound of three recycled roots, and Massri proves that a degree-20 counterexample cannot have exactly three recycled roots. Thus a degree-20 counterexample would require at least four recycled roots. This is distinct from the total number of distinct roots, which is at least five.

## 2. What the existing support-stratum program actually tests

For a fixed support S⊆{1,…,18}, set
\[
f_S(x)=x^{20}+\sum_{j\in S}a_jx^j.
\]
For each i∈S, impose
\[
Q_i=\operatorname{Res}_x(f_S,D^{[i]}f_S)/a_i^{e_i}=0,
\qquad e_1=2,\quad e_i=1\ (i>1),
\]
and impose
\[
z\prod_{j\in S}a_j-1=0.
\]
The last equation restricts to the torus where all supported coefficients are nonzero. If the resulting ideal is the unit ideal over Q, this particular support stratum has no point over C.

Only indices in S need equations: if i∉S, then a_i=0, so D^{[i]}f_S(0)=a_i=0=f_S(0); the order-i condition is automatic at the origin.

The division factors are also forced by the origin: for i>1, the resultant is divisible by a_i; for i=1, the origin is a common root with the additional multiplicity reflected by a_1^2. These factors must be checked symbolically when changing the normalisation or derivative convention.

The current experiment log records six support-three unit-ideal computations and one timeout. It does not classify all 816 support-three strata, and a timeout is not evidence either way.

## 3. Combined finite-state reduction to pursue

The two viewpoints should be coupled rather than run as independent filters.

- Enumerate the partitions 20=m_1+⋯+m_r with r≥5 and 1≤m_i≤6. These are the only possible root-multiplicity profiles under the cited bounds.
- For each profile, encode the 19 derivative orders by a witness-root label. Retain only assignments using at least four distinct recycled roots.
- For each assignment, write the Hasse equations D^[i]f(α_{w_i})=0, together with the root multiplicity equations at the distinct roots. Keep repeated witnesses and coincident algebraic constraints; do not impose injectivity of the witness map.
- Eliminate root locations and coefficients only after fixing translation and scale. Compare the resulting elimination ideal with the support-stratum resultant ideal. The two descriptions must be shown equivalent on each stratum before using either as a certificate.
- Use exact rational arithmetic and retain explicit ideal-membership certificates (or a checkable Gröbner basis), not just a software unit-ideal flag.

A useful first target is not all of degree 20 at once: determine whether the support-three strata can be excluded uniformly using the root-multiplicity partition and recycled-root constraints. If this succeeds, move to support sizes four and above. The support-size range is finite (3 through 18), but the polynomial systems and witness assignments still require an actual uniform argument or independently checkable finite certificates.

## 4. References and status

- M. F. Marashdeh, A descent-set obstruction for the Casas–Alvero conjecture, arXiv:2608.14726 (2026), especially the support stratification, the one-recycled-root reduction, the two-element-support theorem, and the recalled root-count constraint: https://arxiv.org/abs/2608.14726
- C. Massri, The Casas-Alvero conjecture for three recycled roots in degree 20, arXiv:1806.09561 (2018): https://arxiv.org/abs/1806.09561
- V. Jandhyala, Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a, arXiv:2612.04894 (December 2026): https://arxiv.org/abs/2612.04894

Both references give constraints, not an unconditional resolution of the conjecture. The degree-20 multiplicity result is explicitly computer-assisted; this repository must not silently treat it as a Lean theorem.


## 5. Additional characteristic-five filter from the degree-20 root multiplicity

The exact reduction recorded in [degree20_p5_low_multiplicity.md](../../research/casas-alvero/degree20_p5_low_multiplicity.md) sharpens the degree-20 search state when a chosen root is moved to zero. In characteristic five, the transfer has the form \(\bar f(X)=U(X^5)\), where \(U\) is a monic quartic with roots 0 and 1 and is Hasse-CA.

- If the chosen characteristic-zero root has multiplicity at least six, then the reduced quartic is divisible by \(T^2\), and the Hasse-CA conditions force \(U=T^2(T-1)(T+1)\).
- If its multiplicity is at most five, exact elimination over \(\mathbb F_5\) leaves three possibilities:
  \[
  U=T(T-1)^2(T-2),\quad T(T-1)(T-3)^2,\quad T^2(T-1)(T+1).
  \]
  All three really are Hasse-CA over \(\mathbb F_5\), so none can be discarded using this residue calculation alone.

Because the degree-20 multiplicity bound is at most six, this means the maximal-multiplicity case six has a single (p=5) residue shape, while a counterexample whose root multiplicities are all at most five must be treated across all three shapes. The accompanying script verifies the Groebner basis and the three Hasse-CA gcd checks exactly. These are necessary reductions only; lifting/excluding the remaining branches in characteristic zero is still required.


## 6. The p=19 simple centroid and marked p=5 profiles

The order-19 derivative witness is the centroid
\[
c=-b_{19}
\]
in the binomial normal form
\[
f(X)=\sum_{i=0}^{20}\binom{20}{i}b_iX^i.
\]
If all roots are simple, the centroid is already a simple root. Otherwise translate a root of multiplicity at least two to zero, apply Jandhyala's p-adic normalisation at 19, and reduce. Integrality gives \(b_0=b_1=0\) and
\[
\bar f(X)=X^{20}+\bar b_{19}X^{19}.
\]
The normalized root \(1\) forces \(\bar b_{19}=-1\), so
\[
\bar f(X)=X^{19}(X-1).
\]
The centroid reduces to \(1\), the unique simple residue root; hence the centroid itself is simple. The complete argument and its hypotheses are recorded in [degree20_p19_simple_root.md](../../research/casas-alvero/degree20_p19_simple_root.md), using Jandhyala's Lemma 2.1.

Choose that simple centroid as the root moved to zero for the p=5 transfer. The quartic classification then yields three residue-root patterns with cluster masses \(5,10,5\), and the selected centroid lies in the residue-zero cluster. The exact witness gcds further give:

| Quartic | Order 5 and 15 witnesses | Order 10 witnesses |
|---|---|---|
| \(U_1=T(T-1)^2(T-2)\) | residue \(1\), mass \(10\) | residues \(0\) or \(2\), each mass \(5\) |
| \(U_2=T(T-1)(T-3)^2\) | residue \(3\), mass \(10\) | residues \(0\) or \(1\), each mass \(5\) |
| \(U_3=T^2(T-1)(T+1)\) | residue \(0\), mass \(10\) | residues \(1\) or \(4\), each mass \(5\) |

Using the external multiplicity cap \(6\), the five-distinct-roots theorem, and the simple-centroid condition, the pure-Python enumerator leaves \(1,225\), \(1,225\), and \(1,274\) unordered residue-cluster profile types for \(U_1,U_2,U_3\), respectively: \(3,724\) total. The exact counts and assumptions are documented in [degree20_p5_multiplicity_profiles.md](../../research/casas-alvero/degree20_p5_multiplicity_profiles.md) and tested in [degree20_p5_multiplicity_profiles.py](../../research/casas-alvero/degree20_p5_multiplicity_profiles.py).

This is a stronger finite necessary-condition filter, not an exclusion. The witnesses for distinct derivative orders may reduce to the same residue without being the same characteristic-zero root. The remaining task is to retain the full witness-label incidence data and derive the local equations at 17 and 19 for the simple-centroid normalisation.



## 7. Support-size and witness-pattern certificates in PR #66

The current draft [PR #66](https://github.com/ytfv/Actoddorder-leinster/pull/66) adds exact finite exclusions in the centred support formulation:

- For support size three in degree 20, all witness counts are covered: one nonzero witness by Marashdeh's published obstruction, two by univariate rational-polynomial gcd certificates, and three by quotient-field gcd certificates for all 816 supports.
- For support size four with exactly two distinct nonzero witnesses, the standard-library scanner checks all 3,060 supports and seven onto witness assignments per support. All 21,420 cases have modular coprimality certificates; the largest prime used is 37.
- These conclusions concern the stated support/witness strata only. Support size four with three or four distinct nonzero witnesses, and support sizes five through eighteen, remain open.

The p=19 simple-centroid result and the p=5 marked residue-profile enumeration are independent necessary filters. The 3,724 residue-cluster profiles are not characteristic-zero solutions and have not yet been combined with the full derivative-witness incidence data.

PR #66 remains under CI and mathematical review; these finite computations are not a proof of degree 20 or of the general conjecture.

## 8. Degree-20 recycled-root floor

After centring at a root, the origin witnesses every derivative condition whose corresponding coefficient is zero. If the supported derivative conditions use t distinct nonzero witness roots, adjoining the origin gives a recycling set of size at most t+1. Marashdeh's general lower bound and Massri's degree-20 theorem therefore force t≥3 in degree 20. In particular, a support of size three must use three distinct nonzero witnesses; a support of size four can only use three or four. The exact two-nonzero-witness scans in this PR are independent certificate checks for a stratum already excluded in degree 20 by Massri's theorem; their all-degree support-three computations remain a separate finite result.
