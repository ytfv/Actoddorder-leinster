# Degree-20 attack: multiplicity-filtered support strata

**Status:** research plan and exact reduction; not a proof of the degree-20 case.

## 1. Current target

The unrestricted characteristic-zero Casas–Alvero conjecture is open. The smallest unresolved degree is 20. The normal form already used in this workspace is

\[
P(x)=x^{20}+\sum_{j=1}^{18}a_jx^j,
\]

with the root shared by P and P^(19) translated to zero. Let

\[
S=\{j\in\{1,\ldots,18\}:a_j\ne0\}.
\]

For i not in S, the Hasse derivative D^[i]P vanishes at zero, so only indices i in S impose a nonautomatic witness condition.

Marashdeh's 2026 descent-set reduction rules out support sizes one and two in characteristic zero (indeed, the two-element support obstruction is stated in every characteristic). Thus a counterexample must have |S| at least 3. The support-three stratum is the first remaining case.

## 2. A new degree-20 restriction to exploit

Vamshi Jandhyala, *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a*, version 1 dated 20 December 2026, states:

> Every root of a degree-20 Casas-Alvero counterexample has multiplicity at most 6.

The degree-20 theorem is computer-assisted. The paper combines reductions modulo 2, 5, 17 and 19 with a finite case analysis; it reports two independent implementations. The paper's own data-availability statement points to the code and outputs at https://github.com/jvvk/mathematics/tree/casas-alvero-degree-twenty-v1/casas-alvero-degree-twenty and Zenodo DOI https://doi.org/10.5281/zenodo.25166146.

**Verification policy:** this is a recent external preprint, not yet independently reproduced in this repository. Treat its multiplicity bound as a conditional input until we inspect and reproduce its finite checks. Do not silently promote it to an established dependency.

For our centred polynomial, the multiplicity of the root zero is exactly min(S). Therefore, conditional on the degree-20 multiplicity theorem,

\[
\min S\le6.
\]

This sharpens the first support-three batch. There are

\[
\binom{18}{3}-\binom{12}{3}=816-220=596
\]

three-element supports with minimum at most 6, rather than all 816. Also, since every root has multiplicity at most 6, any degree-20 counterexample would have at least four distinct roots.

### Centroid-simple-root reduction

The order-19 Hasse derivative has the unique root equal to the centroid. The 19-adic argument in [Degree20CentroidSimpleRoot.md](Degree20CentroidSimpleRoot.md), using the integrality part of Jandhyala's Lemma 2.1, shows that this centroid is itself a simple root of every hypothetical degree-20 counterexample. This is a conditional input until that external lemma and its hypotheses are independently checked.

After translating the centroid to zero, the polynomial has zero constant and \(X^{19}\) coefficients, while its \(X\)-coefficient is nonzero. Hence
\[
\boxed{\min S=1.}
\]
This is stronger than the multiplicity-only restriction \(\min S\le6\) or the older \(\min S\le10\). It reduces the actual support-three family to
\[
S=\{1,s,t\},\qquad 2\le s<t\le18,
\]
which has \(\binom{17}{2}=136\) members, and the actual support-four family to 680 members. The existing 760-case support-three computation covers this 136-case subfamily as part of a larger set; it need not be rerun merely to use this restriction.

## 3. Reduced equations on a support

For i at least 2, the automatic factor lemma in AutomaticFactors.md gives a_i divides R_i, where

\[
R_i=\operatorname{Res}_x(P,D^{[i]}P).
\]

Also a_1 squared divides R_1. Define

\[
Q_1=R_1/a_1^2,\qquad Q_i=R_i/a_i\quad(i\ge2).
\]

On the torus corresponding to a fixed support S, the Casas–Alvero conditions are exactly Q_i=0 for i in S. For |S|=3, this is a square system in three nonzero coefficient variables. Square-ness is not an inconsistency argument: each of the 596 systems must be excluded by an exact certificate or by a uniform theorem.

Every Q_i is weighted-homogeneous for wt(a_j)=20-j. Hence if the common zero locus of the three reduced equations is zero-dimensional, its only possible affine-cone point is the origin; that is incompatible with all three support variables being nonzero. A computer proof should output a checkable certificate, e.g. a Groebner basis with pure powers of all three variables in the leading-monomial ideal, together with the exact coefficient field and monomial order.

## 4. Concrete work programme

1. Reproduce the degree-20 multiplicity-at-most-6 computation from the cited paper before using it as a theorem dependency. Record the exact source revision, commands, outputs, and independent checks.
2. Implement support-restricted Hasse resultants directly, cancelling the automatic factors before Groebner computations.
3. Enumerate the 596 support triples with min(S) at most 6, using exact rational arithmetic. Do not use floating-point elimination.
4. First test whether the three reduced equations are zero-dimensional on each support. Save compact certificates, not just a Boolean is_zero_dimensional result.
5. If a support-three stratum survives, analyse its witness-root pattern directly. The support and descent-set reduction allows multiple recycled roots; never assume one common witness for several derivative orders.
6. Only after support size three is resolved, move to larger supports. Any use of the root-multiplicity theorem must be clearly marked as conditional until independently checked.

## 5. Sources

- Marashdeh, *A descent-set obstruction for the Casas–Alvero conjecture* (2026): https://arxiv.org/abs/2608.14726.
- Jandhyala, *Root multiplicities of hypothetical Casas-Alvero counterexamples: degree twenty and the degrees 8p^a* (20 December 2026): https://hexagonmath.org/2612.04894v1.
- Schaub–Spivakovsky, *A note on the Casas-Alvero Conjecture*: https://arxiv.org/abs/2312.08742.

## Research log

### 2026-12-29 — multiplicity-filtered degree-20 target

- Confirmed against the December 2026 literature that degree 20 is the smallest unresolved degree.
- Identified the new claimed multiplicity bound 6 for every root of a degree-20 counterexample.
- Derived the exact reduction from 816 to 596 support-three strata, conditional on that bound.
- No degree-20 case has been excluded by this note; no proof of the conjecture is claimed.


## Follow-up update — support-three elimination and support-four frontier

Subsequent work on this branch has advanced beyond the original plan above:

- **Support size three:** using the older degree-20 multiplicity bound \(M\le10\), the 760 possible supports with \(r=\min S\le10\) have been excluded by exact triangular elimination. For every support, the univariate polynomial \(F(w)\) and \(\operatorname{Res}_v(G_0,G_1)\) have gcd \(1\) over \(\mathbb Q[w]\). The certificate uses degree-preserving reduction modulo \(p=65521\), with all input and resultant degrees checked. A second independently implemented CAS audit remains outstanding.
- **Centroid reduction:** the 19-adic argument in Degree20CentroidSimpleRoot.md proves the centroid is a simple root; the note gives a self-contained proof of the valuation-and-integrality lemma from the weak Nullstellensatz and coefficient recurrence. Thus the actual centred support has \(1\in S\). In particular, the actual support-three family has only \(\binom{17}{2}=136\) members; the completed 760-case scan covers this family as a subset.
- **Support size four:** 16 exact exclusions are recorded: all 15 supports \(\{1,2,3,u\}\) for \(4\le u\le18\), and \(\{1,2,4,5\}\). The generic, singular, and coincident-witness branches are checked for every one of these supports.
- **Uniform singular support-four branch:** the exact script support_four_singular_sweep.py checks all 680 supports and proves \(\gcd(\Delta,A_0,B_0,C_0)=z(z-1)^2\). Thus the singular Cramer branch reduces uniformly to the impossible \(z=0\) case or the coincident-witness case \(z=1\).
- **Remaining degree-20 target:** centroid normalisation leaves 680 possible support-four sets. Twenty-nine are fully excluded. For every one of the 680 supports, the singular Cramer branch and the coincident-witness branch z=1 are now excluded uniformly; the remaining 651 still require the nonsingular generic branch. Supports of size five and above are also untreated. No full degree-20 proof is claimed.
