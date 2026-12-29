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


## 7. Marked witness-incidence refinement

The companion research note [degree20_witness_incidence.md](../../research/casas-alvero/degree20_witness_incidence.md) and its standard-library verifier [degree20_witness_incidence.py](../../research/casas-alvero/degree20_witness_incidence.py) now enumerate the partial witness assignments for derivative orders 5, 10, 15, and 19. The first three use the exact p=5 residue-witness classes; order 19 uses the simple centroid.

Across the three quartic reductions, the program checks 3,724 admissible residue-cluster profiles and 690,438 ordered partial witness assignments. Of these, 19,530 use exactly two distinct marked roots, 223,020 use exactly three, and 447,888 use four. Since a degree-20 counterexample would require at least four distinct recycled witness roots, the other fifteen derivative orders must add at least two, one, or zero new witness roots in these three cases, respectively.

The calculation retains characteristic-zero root identities within residue classes and permits repeated witnesses across derivative orders. It is only an incidence count: it neither encodes the other fifteen Hasse equations nor excludes a profile. In particular, it is not a proof of the degree-20 case. The script is checked by the research-branch Python workflow; the Lean library itself is unchanged by this combinatorial addition.


## 8. Centroid-centred p=19 residue cluster

The extension to [degree20_p19_simple_root.md](../../research/casas-alvero/degree20_p19_simple_root.md) re-applies the valuation lemma with the now-known simple centroid at 0. In the resulting p=19 normalisation the reduction is exactly
\[
\bar f(X)=X(X-1)^{19}.
\]
Thus the centroid is the only root reducing to 0; all other 19 roots counted with multiplicity reduce to 1. Every derivative witness of orders 1 through 18 is therefore either the centroid (residue 0) or a non-centroid root (residue 1), and the order-1 witness must be non-centroid.

Writing the non-centroid roots as \(1+19u_j\) gives the exact first-moment condition
\[
\sum_{j=1}^{19}u_j=-1,
\]
with one \(u_j=0\) from the normalized root 1. This gives local coordinates for a future higher-precision attack. It is a separate p-adic normalization from the p=5 transfer; the two sets of residue classes must be joined by characteristic-zero root identities, not by equating residue labels.

This sharpening is a necessary local description, not an exclusion. The remaining task is to express all derivative-witness conditions in the \(u_j\) and combine them with the p=5 incidence data and the other prime reductions.


## 9. Common p=5/p=19 root coordinates

The latest extension to [degree20_p19_simple_root.md](../../research/casas-alvero/degree20_p19_simple_root.md) observes that the p=5 scaling root is also p=19-minimal: after the centroid-centred p=19 normalisation every non-centroid root is a unit congruent to 1. The same characteristic-zero coordinate normalisation can therefore be used at both primes.

With non-centroid roots \(x_j=1+19u_j\), define
\[
P(U)=\prod_{j=1}^{19}(U-u_j),\qquad
f(1+19U)=19^{19}(1+19U)P(U).
\]
The p=5 quartic \(V_\ell\) determines the exact reduction
\[
\bar P(U)=\frac{V_\ell(1+4U^5)}{4(1+4U)}.
\]
The three resulting factors are
\[
\begin{array}{c|c}
V_\ell(T)&\bar P(U)\\ \hline
T(T-1)^2(T-2)&U^{10}(U-1)^4(U-4)^5\\
T(T-1)(T-3)^2&U^5(U-1)^4(U-3)^{10}\\
T^2(T-1)(T+1)&U^5(U-1)^9(U-2)^5.
\end{array}
\]
For a non-centroid witness \(u_j\) to order \(i\), the exact Hasse equation is
\[
(1+19u_j)D_U^{[i]}P(u_j)+19D_U^{[i-1]}P(u_j)=0.
\]
For a centroid witness, it is \(D_U^{[i-1]}P(-1/19)=0\). These formulas preserve the identity of the characteristic-zero witness root. This is a common-coordinate reduction, not yet an elimination of the \(u_j\).

## 10. Every degree-20 support-three stratum is excluded

The new [support-three reduction note](../../research/casas-alvero/degree20_support_three.md) combines the p=5 witness gcds with the simple-centroid and support lower bounds. It reduces the 816 possible three-element supports to 17:
\[
\{1,5,15\},\qquad
\{1,10,k\}\quad (k=2,\ldots,9,11,\ldots,18).
\]
After scaling to make the linear coefficient 1, every candidate is represented by
\[
f_{j,k}(X)=X^{20}+X+BX^j+CX^k.
\]
For each support, the three necessary resultant equations at orders \(1,j,k\), after dividing by their forced coefficient factors, generate the unit ideal in \(\mathbb Q[B,C]\). The exact verifier is [degree20_support_three_groebner.py](../../research/casas-alvero/degree20_support_three_groebner.py); it uses SymPy over \(\mathbb Q\), grevlex order, and F5B. The branch CI reruns all 17 calculations.

Consequently, conditional on the cited support and p=5 structural reductions, a degree-20 counterexample must have at least four nonzero lower coefficients. This is a genuine finite exclusion of the whole support-three case, but it does not address support sizes \(4,\ldots,18\), and the Gröbner computation is not yet formalized in Lean or accompanied by compact Bézout multipliers.


## 11. Current literature status

The checked literature status is summarized in [literature-status.md](../../research/casas-alvero/literature-status.md). In particular, the current text of Ghosh's arXiv paper is conditional on Hypothesis L; the initial arXiv title/abstract has not been synchronized with the revised paper text. The unrestricted conjecture remains catalogued as a research-open problem. The Jandhyala degree-20 multiplicity theorem is a computer-assisted partial result, not a degree-20 resolution.
