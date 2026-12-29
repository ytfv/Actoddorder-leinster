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

Writing the non-centroid roots as \(\alpha_j=1+\varepsilon_j\) gives
\[
v_{19}(\varepsilon_j)>0,\qquad
\sum_{j=1}^{19}\varepsilon_j=-19,
\]
with one \(\varepsilon_j=0\) from the normalized root 1. In a ramified number field, positive valuation does not imply divisibility by 19: \(\varepsilon_j/19\) need not be integral. The safe integral local polynomial is \(E(T)=\prod_j(T-\varepsilon_j)\), with \(\bar E(T)=T^{19}\) at 19.

This sharpening is a necessary local description, not an exclusion. The remaining task is to express all derivative-witness conditions in the \(\varepsilon_j\) and combine them with the p=5 incidence data and the other prime reductions.


## 9. Common p=5/p=19 scale, with separate integral coordinates

The centroid-centred p=19 reduction shows that every non-centroid root has the same 19-adic valuation: after scaling by a least-valuation non-centroid root, each such root is a unit reducing to \(1\). Therefore the non-centroid root selected as the p=5 scale is also p=19-minimal. We may use the same characteristic-zero scale at both primes.

In the common coordinate, write the non-centroid roots as \(x_j=1+\varepsilon_j\), and set
\[
E(T)=\prod_{j=1}^{19}(T-\varepsilon_j),\qquad
f(1+T)=(1+T)E(T).
\]
At 19, all \(\varepsilon_j\) have positive valuation, so \(E\) is integral and \(\bar E(T)=T^{19}\). We do **not** assert that \(\varepsilon_j/19\) is integral at 19.

For the p=5 calculation put \(T=19U\), \(u_j=\varepsilon_j/19\), and \(P(U)=\prod_j(U-u_j)\). These \(u_j\) and the coefficients of \(P\) are integral at 5, because 19 is a 5-adic unit and the \(x_j\) are integral in the p=5 normalization. They need not be integral at 19. The exact identity is
\[
f(1+19U)=19^{19}(1+19U)P(U).
\]

If the p=5 quartic reduction is \(V_\ell\), so that \(\bar f(X)=V_\ell(X^5)\), then \(19\equiv4\pmod5\), \(19^{19}\equiv4\pmod5\), and Frobenius gives \((1+4U)^5=1+4U^5\). Hence
\[
\bar P(U)=\frac{V_\ell(1+4U^5)}{4(1+4U)}.
\]
The three explicit p=5 reductions are
\[
\begin{array}{c|c}
V_\ell(X)&\bar P(U)\\ \hline
X(X-1)^2(X-2)&U^{10}(U-1)^4(U-4)^5\\
X(X-1)(X-3)^2&U^5(U-1)^4(U-3)^{10}\\
X^2(X-1)(X+1)&U^5(U-1)^9(U-2)^5.
\end{array}
\]
Equivalently, the p=5 reduction of the p=19-integral polynomial \(E\) is
\[
\bar E(T)=\frac{V_\ell((1+T)^5)}{1+T}
=\frac{V_\ell(1+T^5)}{1+T},
\]
namely
\[
\begin{array}{c|c}
V_\ell(X)&\bar E(T)\\ \hline
X(X-1)^2(X-2)&T^{10}(T+1)^4(T-1)^5\\
X(X-1)(X-3)^2&T^5(T+1)^4(T-2)^{10}\\
X^2(X-1)(X+1)&T^5(T+1)^9(T-3)^5.
\end{array}
\]
These formulas are compatible under \(T=4U\) over \(\mathbb F_5\). The \(E\)-description is integral at 19; the \(P\)-description is useful at 5. There is no valid mod-19 reduction of \(P\) without a further divisibility estimate.

The exact witness equations can be written integrally in the \(T\)-coordinate. Put \(F(T)=(1+T)E(T)=f(1+T)\). For a non-centroid witness \(x_j=1+\varepsilon_j\), the order-\(i\) condition is
\[
(1+\varepsilon_j)D_T^{[i]}E(\varepsilon_j)
+D_T^{[i-1]}E(\varepsilon_j)=0.
\]
For a centroid witness \(X=0\), which corresponds to \(T=-1\), it is
\[
D_T^{[i-1]}E(-1)=0.
\]
These are exact characteristic-zero equations in p=19-integral coordinates. Reducing them further requires controlling their positive valuations and the ramification; the residue equation \(\bar E=T^{19}\) alone makes the non-centroid derivative terms vanish modulo the maximal ideal.

This is a common-scale formulation, not an elimination of the remaining Hasse-witness equations.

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


## 12. Order-1 witness multiplicity filter

The order-1 Casas–Alvero condition forces at least one multiple root. Since the centroid is simple, this witness must be a non-centroid root of multiplicity at least two. The marked-incidence verifier now filters the three all-simple p=5 multiplicity profiles and counts the remaining choices: 3,721 profiles, 16,856 candidate order-1 witness root tokens, and 2,772,708 partial assignments to orders 1, 5, 10, 15, and 19. The exact per-reduction and multiplicity histograms are in [degree20_witness_incidence.md](../../research/casas-alvero/degree20_witness_incidence.md).

This only applies the necessary order-1 multiplicity condition. It does not yet impose the actual order-1 derivative equation on a chosen multiple root, and it does not eliminate any of the remaining 3,721 profiles.
