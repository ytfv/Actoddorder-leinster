# Attack 05B — exclude five distinct roots in degree 20

**Status:** exact rational Gröbner-basis exclusion, conditional on the multiplicity bound M ≤ 6 claimed in Jandhyala's December 2026 preprint. The source page labels the submission primarily AI-generated and says no part has been checked and understood by a human. Treat the multiplicity bound as unverified until independently audited. This is not a proof of the degree-20 case or of the unrestricted conjecture.

## Proposition

Assume a monic degree-20 Casas–Alvero polynomial has every root multiplicity at most 6. Then it cannot have exactly five distinct roots.

Since the unconditional at-least-five-distinct-roots theorem is already known, this conditional exclusion would imply at least six distinct roots in degree 20 if the M ≤ 6 input is independently established.

## Root-difference equations

Let the distinct roots be α₁,…,α₅, with positive multiplicities m₁,…,m₅ summing to 20. For each root αⱼ, let Δⱼ be the multiset containing mₗ copies of αⱼ−αₗ for every ℓ≠j.

Expanding at a root gives
\[
f(\alpha_j+T)=T^{m_j}\prod_{\ell\ne j}
(\alpha_j-\alpha_\ell+T)^{m_\ell}.
\]
Consequently, for k ≥ mⱼ,
\[
H_k f(\alpha_j)=e_{20-k}(\Delta_j),
\]
where Hₖ is the k-th Hasse derivative.

The multiplicity bound gives mⱼ ≤ 6, so this identity applies at every root for k = 16, 17, 18, 19. The order-19 Hasse derivative is linear. Its root is the weighted centroid, and the Casas–Alvero condition forces that centroid to be one of the five roots. Translate that root to 0 and scale a second distinct root to 1. Write the remaining roots as x,y,z. The centroid equation is
\[
m_2+m_3x+m_4y+m_5z=0,
\qquad
z=-\frac{m_2+m_3x+m_4y}{m_5}.
\]

For s = 2,3,4, define
\[
E_{j,s}(x,y)=e_s(\Delta_j).
\]
The common-root conditions for derivative orders 18, 17 and 16 say that there are indices j₁₈,j₁₇,j₁₆ in {1,…,5} such that
\[
E_{j_{18},2}=E_{j_{17},3}=E_{j_{16},4}=0.
\]
This is a finite disjunction of 125 witness assignments for each ordered multiplicity tuple.

## Exact exhaustive computation

The multiplicity bound leaves 18 unordered five-part partitions of 20. The script enumerates 373 ordered tuples (m₁,m₂,m₃,m₄,m₅), with the first entry assigned to the centroid root, the second to the normalized root, and only the swap of the final two free roots quotiented out. This is a safe over-enumeration: every possible assignment of multiplicities to the five labelled roots occurs.

For every one of the 373 tuples, the script constructs the exact polynomials Eⱼ,ₛ in Q[x,y]. It then checks all 5³ = 125 choices of (j₁₈,j₁₇,j₁₆). In every one of the resulting 373·125 = 46,625 ideals
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4})\subset\mathbb Q[x,y],
\]
the exact rational Gröbner basis is {1}. Hence none of the witness assignments has a common zero even over the algebraic closure of Q.

The computation is implemented in degree20_five_root_exclusion.py. The regression suite is test_degree20_five_root_exclusion.py. It also independently checks the root-difference formula by expanding f(αⱼ+T) and comparing the coefficient of T^(20−s) with Eⱼ,ₛ.

Reproduce with:
python3 -m unittest -v research/casas-alvero/test_degree20_five_root_exclusion.py

The repository's Casas–Alvero CI discovers this test automatically and pins SymPy 1.14.0. The exact computation was independently rerun during this investigation: all 46,625 ideals were unit ideals. A separate F5B Gröbner-basis run on a deterministic sample of 100 assignments also returned {1} in every case.

## Consequence and remaining gap

Assuming the unverified Jandhyala bound M ≤ 6, the five-root exclusion together with the already-known at-least-five-roots theorem would imply that a degree-20 counterexample must have at least six distinct roots. There are 32 six-part multiplicity profiles under the same bound.

This is a conditional, computer-assisted exclusion, not a Lean proof. The next target is the six-distinct-root case (and then larger root counts); the current computation uses only orders 16, 17 and 18 and does not control those cases.
