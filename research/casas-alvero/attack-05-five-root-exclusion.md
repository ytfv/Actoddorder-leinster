# Attack 05B — unconditionally exclude five distinct roots in degree 20

**Status:** unconditional exact rational Gröbner-basis exclusion of the five-distinct-root case in degree 20. No global root-multiplicity bound is used. This is a computer-assisted result, not yet a Lean proof, and it does not settle degree 20.

## Proposition

A degree-20 Casas–Alvero polynomial cannot have exactly five distinct roots.

The largest multiplicity is automatically at most 16: if one root has multiplicity 16, the other four distinct roots each contribute at least one, and the total degree is 20. Thus the argument below does not use the unverified AI-generated claim M ≤ 6 in Jandhyala's preprint.

Together with the known theorem that a complex Casas–Alvero polynomial has at least five distinct roots (Castryck–Laterveer–Ounaïes, Math. Comp. 83 (2014), Theorem 13), this shows that a degree-20 Casas–Alvero polynomial must have at least six distinct roots.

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

Since every mⱼ ≤ 16, this identity applies at every root for k = 16, 17, 18, 19. The order-19 Hasse derivative is linear. Its root is the weighted centroid, and the Casas–Alvero condition forces that centroid to be one of the five roots. Translate that root to 0 and scale a second distinct root to 1. Write the remaining roots as x,y,z. The centroid equation is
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
This is a finite disjunction of witness assignments for each ordered multiplicity tuple. A normalization argument reduces the 125 raw assignments to 32 canonical representatives.

## Exact exhaustive computation

There are 84 unordered five-part partitions of 20. The script enumerates 885 ordered tuples (m₁,m₂,m₃,m₄,m₅): the first entry is assigned to the centroid root, the second to the normalized root, and the three remaining root/multiplicity pairs are interchangeable, so their multiplicities are sorted. This covers every possible assignment of multiplicities to the five labelled roots.

For every one of the 885 tuples, the script constructs the exact polynomials Eⱼ,ₛ in Q[x,y]. It then checks 32 canonical choices of (j₁₈,j₁₇,j₁₆). The normalization is complete: if the order-18 witness is non-centroid, relabel it as root 1; otherwise, if the order-17 witness is non-centroid, relabel that as root 1; otherwise do the same for order 16; if all three witnesses are the centroid, retain (0,0,0). The final three free roots are already quotiented by permutation. Thus the 885·32 = 28,320 checked ideals cover every original witness assignment. In every one of these ideals
\[
(E_{j_{18},2},E_{j_{17},3},E_{j_{16},4})\subset\mathbb Q[x,y],
\]
the exact rational Gröbner basis is {1}. Hence none of the witness assignments has a common zero even over the algebraic closure of Q.

The computation is implemented in degree20_five_root_exclusion.py. The regression suite is test_degree20_five_root_exclusion.py. It also independently checks the root-difference formula by expanding f(αⱼ+T) and comparing the coefficient of T^(20−s) with Eⱼ,ₛ.

Reproduce with:
python3 -m unittest -v research/casas-alvero/test_degree20_five_root_exclusion.py

The repository's Casas–Alvero CI discovers this test automatically and pins SymPy 1.14.0. The exact computation was independently rerun during this investigation. A separate F5B Gröbner-basis run on a deterministic sample of 100 raw assignments also returned {1} in every case.

## Consequence and remaining gap

The five-distinct-root case is excluded without any multiplicity bound. The next degree-20 target is six distinct roots. There are 90 unordered six-part multiplicity profiles of 20, before any additional restrictions are imposed.

This is a computer-assisted exact algebraic exclusion, not a Lean proof. The current computation uses only the order-19 centroid and the conditions at orders 16, 17 and 18; it does not control six or more distinct roots.


## Independent modular cross-check

The separate note [Attack 05B modular cross-check](attack-05-five-root-modular-crosscheck.md) checks every one of the 110,625 raw labelled witness assignments over the sequence \(\mathbb F_{19},\mathbb F_{23},\mathbb F_{17},\mathbb F_{29},\mathbb F_{31}\). The sequential exclusions are 88,690, 20,959, 808, 162 and 6, with no survivors. It does not use the global multiplicity-six claim: the five positive multiplicities of a degree-20 five-root polynomial are automatically at most 16.

The modular argument uses an extension of the p-adic valuation to the field generated by the normalized root differences. Choosing a root difference of minimal valuation makes all other normalized root differences integral; reduction then gives a common zero of the witness equations in residue characteristic p, which the exact coprime-resultant certificates rule out. The custom sparse/Bareiss implementation and an independent SymPy polynomial-ring implementation agree on the selected prime and coprime resultant pair for every system.

This is a cross-check, not an additional Lean formalisation. The characteristic-zero Gröbner-basis proof above remains the primary exact calculation.
