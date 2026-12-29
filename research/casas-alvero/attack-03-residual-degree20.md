# Attack 03 — residual degree-20 witness equations conditional on the claimed multiplicity-six bound

**Status:** exact reduction of the remaining degree-20 problem; no exclusion theorem claimed.

## 1. The new input

Jandhyala, *Root multiplicities of hypothetical Casas–Alvero counterexamples: degree twenty and the degrees 8p^a*, Hexagon v1 (20 December 2026), **claims** that every root of a hypothetical degree-20 counterexample has multiplicity at most 6 (Theorem B). The author's current project page describes the discovery and verification process: Codex produced the main proof and first implementation; Claude re-derived the hand arguments, wrote a second independent implementation with mutation tests and found corrections; Codex reviewed four rounds of fixes; and the author directed the work and takes responsibility. The preprint is not peer reviewed, and we have not independently audited all hand arguments and finite checks, so Theorem B remains a **preprint claim** in this research track.

All reductions below that assume (m_j\leq6) are conditional on this unverified input. They do **not** settle degree 20.

Primary source and provenance warning: https://hexagonmath.org/2612.04894v1

## 2. Exact residual equations

Suppose a monic degree-20 polynomial has distinct roots
\[
\alpha_1,\ldots,\alpha_r
\]
with multiplicities
\[
m_1,\ldots,m_r,\qquad \sum_{j=1}^r m_j=20,
\]
where every \(m_j\leq 6\) (conditional on the unverified input above). In particular \(r\geq 4\).

Fix a root \(\alpha_j\). Factor around that root:
\[
f(\alpha_j+T)
=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
The order-k Hasse derivative evaluated at \(\alpha_j\) is the coefficient of \(T^k\). Therefore, for \(k\geq m_j\),
\[
H_k f(\alpha_j)
=[T^{k-m_j}]
\prod_{\ell\ne j}(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
The product has degree \(20-m_j\), so complementary-degree symmetry gives the exact identity
\[
\boxed{
H_k f(\alpha_j)
=e_{20-k}\Big(
\underbrace{\alpha_j-\alpha_1,\ldots}_{m_1},
\ldots,
\underbrace{\alpha_j-\alpha_r,\ldots}_{m_r}
\Big)
}
\tag{*}
\]
where the block for \(\ell=j\) is omitted and each other difference is repeated \(m_\ell\) times. This is just the coefficient formula for a product of linear factors; no approximation or reduction modulo a prime is involved.

Since \(m_j\leq6\), no root is an automatic witness for orders \(k=6,\ldots,19\): each condition must come from an actual vanishing of the displayed coefficient. For \(k=6\), a root of multiplicity exactly 6 cannot be the witness, because the coefficient is the nonzero product of all its root differences. Thus the CA property forces, for each \(s=1,\ldots,14\), at least one index \(j\) such that
\[
e_s(\Delta_j)=0,
\qquad
\Delta_j=\{(\alpha_j-\alpha_\ell)^{[m_\ell]}:\ell\ne j\}.
\]
Here the exponent \([m_\ell]\) means repetition in a multiset, not a power.

This is the central residual system. It has only 14 high-order witness conditions, and its equations have a uniform elementary-symmetric form.

## 3. The centroid condition is forced

For \(s=1\), equation (*) says that some root \(\alpha_j\) satisfies
\[
0=e_1(\Delta_j)
=\sum_{\ell\ne j}m_\ell(\alpha_j-\alpha_\ell)
=20\alpha_j-\sum_{\ell=1}^r m_\ell\alpha_\ell.
\]
Consequently at least one root is the weighted centroid
\[
\alpha_j=\frac1{20}\sum_\ell m_\ell\alpha_\ell.
\]
Translate that root to 0 and scale a second root to 1. The remaining root variables then satisfy the exact linear relation
\[
\sum_{\ell\ne j}m_\ell\alpha_\ell=0.
\]
This removes translation and scaling and gives a smaller polynomial system.

The order-18 condition is the next equation: some root must have \(e_2(\Delta_j)=0\). If the centroid root itself is the order-18 witness, then
\[
e_2(\Delta_j)
=-\frac12\sum_{\ell\ne j}m_\ell\alpha_\ell^2,
\]
so the weighted second moment must vanish. If another root witnesses order 18, its corresponding quadratic equation applies instead.

## 4. Finite multiplicity-profile reduction

The claimed bound \(m_j\leq6\), if valid, leaves exactly 282 unordered integer partitions of 20 with largest part at most 6. The number of distinct roots is between 4 and 20. Exactly five profiles have four distinct roots:
\[
(6,6,6,2),\quad(6,6,5,3),\quad(6,6,4,4),\quad
(6,5,5,4),\quad(5,5,5,5).
\]
The exact enumeration is implemented in [degree20_multiplicity_profiles.py](degree20_multiplicity_profiles.py) and regression-tested. The five four-root profiles have been checked by [Attack 04](attack-04-four-root-exclusion.md), but this adds no known theorem: Castryck–Laterveer–Ounaïes already prove unconditionally that every complex CA polynomial has at least five distinct roots. There are 18 five-root multiplicity profiles under the claimed (m_j\leq6) bound.

## 5. Concrete next attack

For each multiplicity profile:

1. Choose a centroid root and normalise it to 0; normalise one other root to 1.
2. Impose the weighted-centroid linear relation.
3. For each \(s=1,\ldots,14\), choose a witness root \(j_s\) and impose \(e_s(\Delta_{j_s})=0\).
4. Quotient the witness assignments by permutations of roots having equal multiplicity and by any remaining profile symmetries.
5. Use exact elimination over \(\mathbb Q\), with saturation by all root-difference products to enforce distinctness.
6. A contradiction must be a checkable ideal-membership / unit-ideal certificate. A nonempty variety is not automatically a counterexample: the equations for orders 1 through 5 and the original factorisation must still be imposed.
7. Independently verify every certificate and compare it with the four-prime reductions in Jandhyala's proof.

Do not brute-force complex numerical roots and infer nonexistence from failure to find a solution. Do not claim that the multiplicity bound alone settles degree 20.

## 6. What this formulation contributes

The reduction (*) packages every high-order witness condition into elementary symmetric functions of the root-difference multiset, with degree index \(s=20-k\) independent of the multiplicity of the witness root. This is a useful exact formulation for computation; no novelty claim is made for the identity itself.

The four-root calculation in Attack 04 is redundant with the known at-least-five-roots theorem. If the claimed multiplicity bound survives audit, the next target is the 18 five-root profiles: after centroid and affine normalization, these give two free coordinates. Proceed profile by profile and use exact elimination certificates, not an undirected search over all coefficient vectors.
