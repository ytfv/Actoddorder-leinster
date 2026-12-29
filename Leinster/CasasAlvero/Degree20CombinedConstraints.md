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

There is also a separate witness-count constraint. A general characteristic-zero result requires at least three recycled roots; Massri's degree-20 theorem excludes counterexamples with three recycled roots, so a degree-20 counterexample would require at least four. This is a different invariant from the total number of distinct roots, which is at least five. See [Massri, *The Casas-Alvero conjecture for three recycled roots in degree 20*](https://arxiv.org/abs/1806.09561).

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
- V. Jandhyala, Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a, Hexagon preprint 2612.04894v1 (20 December 2026): https://hexagonmath.org/2612.04894v1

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

## 7. A sharp witness-label reduction when the coefficient support has size three

This section combines the support normal form with the degree-20 four-recycled-root theorem. It is a necessary condition that should be used before attempting Gröbner elimination on a support-three stratum.

Suppose
\[
f(X)=X^{20}+\sum_{j\in S}a_jX^j,\qquad |S|=3,
\]
with every \(a_j\ne0\), and let \(c=0\) be the centroid. The order-19 Hasse derivative is \(20X\), so every recycling set contains \(0\).

For each \(i\in S\), choose one common root \(\alpha_i\) of \(f\) and \(D^{[i]}f\), as guaranteed by the Casas–Alvero property. For every \(i\notin S\), the coefficient \(a_i\) is zero, and
\[
D^{[i]}f(0)=a_i=0=f(0).
\]
Consequently
\[
R=\{0\}\cup\{\alpha_i:i\in S\}
\]
is itself a recycling set: it covers all derivative orders, with \(0\) covering every order outside \(S\).

The general lower bound and Massri's degree-20 exclusion of three-root recycling sets imply \(|R|\ge4\). But the construction gives \(|R|\le4\). Therefore \(|R|=4\), and the three selected witnesses \(\alpha_i\) are necessarily **nonzero and pairwise distinct**.

This conclusion is independent of which common root is selected for each supported order: every choice of one witness per supported order must produce four distinct roots after adjoining the centroid.

### Algebraic incidence system for a support triple

For each \(S=\{i_1,i_2,i_3\}\subseteq\{1,\ldots,18\}\), the strengthened system should use coefficient variables \(a_{i_1},a_{i_2},a_{i_3}\) and witness variables \(\alpha_{i_1},\alpha_{i_2},\alpha_{i_3}\), imposing
\[
\begin{aligned}
f(\alpha_{i_t})&=0,\\
D^{[i_t]}f(\alpha_{i_t})&=0
\qquad(t=1,2,3),
\end{aligned}
\]
together with the saturation condition
\[
z\left(\prod_{i\in S}a_i\right)
 \left(\prod_{i\in S}\alpha_i\right)
 \left(\prod_{i<j,\ i,j\in S}(\alpha_i-\alpha_j)\right)-1=0.
\]
The saturation encodes that all supported coefficients are nonzero and that the three witnesses are nonzero and pairwise distinct.

The existing support_stratum.py tests the weaker resultant system, which asks separately for a common root for each supported derivative but does not retain the root labels or enforce their distinctness. A unit-ideal result for that weaker system still excludes the entire stratum. A non-unit result, however, must not be treated as a candidate polynomial until the labelled incidence system and the remaining root-count/multiplicity conditions have also been checked.

This reduces the support-three search from arbitrary assignments of all 19 derivative orders to a fixed three-witness incidence pattern. It does **not** yet eliminate the 816 support triples; no exhaustive certificate is claimed here.
