# Uniform uniqueness of the rooted idempotent diagonal

**Status: a proved structural reduction; not a proof of Conway's conjecture.**

This complements the general signed-graph diagonal eliminator in idempotent_diagonal_elimination.py. The additional fact here is that the interlacement graph of every legal even figure-eight crossing order is connected. Consequently the root-kernel equation pins the diagonal uniquely.

## Theorem 1 — connectedness

Let p,q ≥ 6 be even. Write the first-lobe edges in traversal order as e₀,…,eₚ₋₁, and the second-lobe edges as f₀,…,fᵩ₋₁. A mixed crossing is labelled (i,j), meaning the crossing of eᵢ and fⱼ. The four labels with i ∈ {0,p−1} and j ∈ {0,q−1} are absent because those edge pairs share the root.

Let G(A) have the ordinary crossing symbols as vertices, joining two symbols exactly when their appearances alternate in the concatenated Euler word.

**Claim.** G(A) is connected for every legal assignment of crossing orders.

**Proof.** First restrict to mixed crossing symbols. Their labels form the p-by-q grid of cells (i,j), with the four root-adjacent corners omitted. If i<k and j<l, the four appearances of (i,j) and (k,l) occur in the order

    (i,j)_A, (k,l)_A, (i,j)_B, (k,l)_B.

Thus these two crossing symbols interlace. The same argument works when both inequalities are reversed. This gives a fixed subgraph of the mixed interlacement graph: the strict product-order comparability graph, where two cells are adjacent when both coordinates strictly increase or both strictly decrease.

That graph is connected. Here is an exhaustive set of paths to the anchor (1,1), with exceptional boundary cells treated separately.

- If i>1 and j>1, the cell (i,j) is adjacent directly to (1,1).
- If i ∈ {0,1} and 2 ≤ j ≤ q−2, use (i,j) → (2,j+1) → (1,1).
- The remaining cells in the first two rows are (0,1), (1,0), (1,1), and (1,q−1); (0,0) and (0,q−1) are absent. Use (0,1) → (2,2) → (1,1) and (1,0) → (2,2) → (1,1); (1,1) is the anchor; use (1,q−1) → (0,q−2) → (2,q−1) → (1,1) for the last cell.
- If j ∈ {0,1} and 2 ≤ i ≤ p−2, use (i,j) → (i+1,2) → (1,1).
- The remaining cells in the last row with j≤1 are (p−1,1) and the absent corner (p−1,0). Use (p−1,1) → (p−2,0) → (p−1,2) → (1,1).

Every displayed cell belongs to the grid with the four corners removed when p,q ≥ 6, and these cases cover every cell.

Now attach the self-crossing symbols. Suppose a first-lobe self-crossing xᵢₖ lies on eᵢ,eₖ, with i<k. Since those edges are nonadjacent, k−i ≥ 2; since they are not the wraparound adjacent pair, 1 ≤ i+1 ≤ p−2. The mixed crossing c=(i+1,1) exists. In the Euler word its appearances with xᵢₖ occur in the order

    xᵢₖ on eᵢ, c on eᵢ₊₁, xᵢₖ on eₖ, c on f₁.

Hence xᵢₖ interlaces c.

Similarly, if a second-lobe self-crossing yⱼₗ lies on fⱼ,fₗ, with j<l, then l−j ≥ 2 and the mixed crossing c=(1,j+1) exists. Its appearances occur in the order

    c on e₁, yⱼₗ on fⱼ, c on fⱼ₊₁, yⱼₗ on fₗ.

Hence every self-crossing symbol has a neighbour in the connected mixed subgraph. This proves that G(A) is connected. □

## Theorem 2 — at most one diagonal satisfies the rooted system

Let A be the symmetric zero-diagonal interlacement matrix, D=diag(d₁,…,d꜀), and B=A+D, all over GF(2).

The diagonal entries of B²=B give (A²)ᵢᵢ=0. Since A is symmetric with zero diagonal, (A²)ᵢᵢ is exactly the row sum of A at i, so every row sum of A is even.

For i≠j, expansion gives

    (A²)ᵢⱼ + Aᵢⱼ(dᵢ+dⱼ) = Aᵢⱼ.

If Aᵢⱼ=0, the pair must have an even number of common neighbours. If Aᵢⱼ=1, then

    dᵢ+dⱼ = 1+(A²)ᵢⱼ.

Thus the idempotence equations prescribe the XOR difference of dᵢ,dⱼ along every edge of G(A).

By Theorem 1, G(A) is connected. Therefore any two diagonals satisfying B²=B differ by the all-ones vector: there are at most two, D and D+I. If one idempotent B exists, then B+I is also idempotent because (B+I)²=B+I.

Now a is nonzero, since the number of mixed crossings is pq−4 ≥ 32. The two complementary idempotents act on a by

    (B+I)a = Ba+a.

They cannot both annihilate a nonzero vector. Hence:

**For every legal crossing-order assignment, there is at most one diagonal D satisfying both B²=B and Ba=0.** □

Notice that this is an at-most-one statement: a crossing order may have no such diagonal at all.

## Fixed-order propagation

For a fixed A,a:

1. Reject if a has odd weight; the figure-eight target has |a|=pq−4, which is even.
2. Reject if some row sum of A is odd.
3. Reject if a nonedge of G(A) has an odd number of common neighbours.
4. Set one diagonal bit to zero and propagate dᵢ+dⱼ=1+(A²)ᵢⱼ along the connected interlacement graph.
5. Reject if any propagated edge constraint disagrees.
6. Test the only possible global flip against Ba=0; reject if the off-support coordinates or mixed-coordinate consistency fail.
7. Directly verify B²=B and Ba=0.

Choose a mixed crossing r as root. The equation Ba=0 pins dᵣ=(Aa)ᵣ. If r=v₀,v₁,…,vₜ=v is any path in G(A), every solution must satisfy dᵥ=(Aa)ᵣ ⊕ [1+(A²)ᵥ₀ᵥ₁] ⊕ ⋯ ⊕ [1+(A²)ᵥₜ₋₁ᵥₜ]. Thus path-independence is exactly the signed-cycle consistency condition; every other mixed vertex must agree with its own root pin (Aa)ᵥ, and every self-crossing must have (Aa)ᵥ=0. This is an explicit order-only expression for the entire diagonal, with no diagonal search.

The companion JavaScript implements these steps and directly verifies the returned matrix. Its self-test compares the propagation against brute-force diagonal enumeration on every connected symmetric zero-diagonal matrix through order five and every nonzero even root vector. It also runs BFS checks on the mixed-grid comparability subgraph.

This removes the diagonal search for each fixed crossing order, but **does not** rule out all legal crossing orders. The unresolved uniform problem is to show that every legal order fails one of the resulting order-only parity constraints (or to find a length-reducing operation). No drawing or counterexample is claimed.

## Reproduction

From this directory run:

    node diagonal_completion_unique.js --self-test
    node diagonal_completion_unique.js --connectivity 6 8
    node diagonal_completion_unique.js --connectivity 12 12

A concrete double-occurrence word can be checked using JSON of the form

    { "word": [0,1,0,2,1,2], "mixed": [0,1,0] }

where each crossing label occurs exactly twice and mixed[i] marks the crossings between the lobes:

    node diagonal_completion_unique.js --check word.json
