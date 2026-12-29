# Uniform uniqueness of the rooted idempotent diagonal

**Status: a proved structural reduction; not a proof of Conway's conjecture.**

This note derives a uniform consequence of the full rooted matrix system. It is complementary to the general signed-graph diagonal eliminator in `idempotent_diagonal_elimination.py`: the new point is that the interlacement graph for a legal even figure-eight crossing order is always connected, so the root condition pins the diagonal uniquely.

## Theorem 1 — connectedness of the interlacement graph

Let (p,q\ge 6) be even. Write the first-lobe edges in traversal order as (e_0,\ldots,e_{p-1}), and the second-lobe edges as (f_0,\ldots,f_{q-1}). A mixed crossing is labelled by ((i,j)), meaning the crossing of (e_i) and (f_j). The four labels with (i\in\{0,p-1\}) and (j\in\{0,q-1\}) are absent because those edge pairs share the root.

Let (G(A)) have the ordinary crossing symbols as vertices, joining two symbols exactly when their appearances alternate in the concatenated Euler word.

**Claim.** For every legal assignment of crossing orders, (G(A)) is connected.

### Proof

First restrict to mixed crossing symbols. Their labels form
[
S=\{0,\ldots,p-1\}\times\{0,\ldots,q-1\}
\setminus\{(0,0),(0,q-1),(p-1,0),(p-1,q-1)\}.
]
If (i<k) and (j<l), the four appearances of ((i,j)) and ((k,l)) occur in the order
[
(i,j)_A,\ (k,l)_A,\ (i,j)_B,\ (k,l)_B.
]
Thus these two crossing symbols interlace. The same argument works when both inequalities are reversed. This gives a fixed subgraph of the mixed interlacement graph: the strict product-order comparability graph on (S), where two cells are adjacent when both coordinates strictly increase or both strictly decrease.

That graph is connected. Here is an exhaustive set of paths to the anchor ((1,1)), with the exceptional boundary cells treated separately.

- If (i>1) and (j>1), the cell ((i,j)) is adjacent directly to ((1,1)).
- If (i\in\{0,1\}) and (2\le j\le q-2), use ((i,j)\to(2,j+1)\to(1,1)). Both steps are strict coordinatewise comparisons.
- The remaining cells in the first two rows are ((0,1)), ((1,0)), ((1,1)), and ((1,q-1)); ((0,0)) and ((0,q-1)) are absent. The first two use ((0,1)\to(2,2)\to(1,1)) and ((1,0)\to(2,2)\to(1,1)), respectively. The anchor needs no path. For ((1,q-1)), use ((1,q-1)\to(0,q-2)\to(2,q-1)\to(1,1)).
- If (j\in\{0,1\}) and (2\le i\le p-2), use ((i,j)\to(i+1,2)\to(1,1)).
- The remaining cells in the last two columns with (i\ge2) are ((p-1,1)) and ((p-1,0)); the latter is absent. For ((p-1,1)), use ((p-1,1)\to(p-2,0)\to(p-1,2)\to(1,1)).

All displayed cells belong to (S) for (p,q\ge6). These cases cover every cell of (S).

Now attach the self-crossing symbols. Suppose a first-lobe self-crossing (x_{ik}) lies on (e_i,e_k), with (i<k). Since those edges are nonadjacent, (k-i\ge2); since they are not the wraparound adjacent pair, (1\le i+1\le p-2). The mixed crossing (c=(i+1,1)) exists. In the Euler word its appearances occur in the order
[
x_{ik}^{(e_i)},\ c^{(e_{i+1})},\ x_{ik}^{(e_k)},\ c^{(f_1)}.
]
Hence (x_{ik}) interlaces (c).

Similarly, if a second-lobe self-crossing (y_{jl}) lies on (f_j,f_l), (j<l), then (l-j\ge2), and the mixed crossing (c=(1,j+1)) exists. Its appearances occur in the order
[
c^{(e_1)},\ y_{jl}^{(f_j)},\ c^{(f_{j+1})},\ y_{jl}^{(f_l)}.
]
Hence every self-crossing symbol has a neighbour in the connected mixed subgraph. This proves that (G(A)) is connected. (square)

## Theorem 2 — at most one diagonal satisfies the rooted system

Let (A) be the symmetric zero-diagonal interlacement matrix, (D=\operatorname{diag}(d_1,\ldots,d_c)), and (B=A+D), all over (mathbb F_2).

The diagonal entries of (B^2=B) give
[
(B^2)_{ii}=(A^2)_{ii}+d_i=d_i,
]
so every row sum of (A) is zero.

For (i\ne j), expansion gives
[
(A^2)_{ij}+A_{ij}(d_i+d_j)=A_{ij}.
]
If (A_{ij}=0), the pair must have an even number of common neighbours. If (A_{ij}=1), then
[
d_i+d_j=1+(A^2)_{ij}.
]
Thus the idempotence equations prescribe the XOR difference of (d_i,d_j) along every edge of (G(A)).

By Theorem 1, (G(A)) is connected. Therefore any two diagonals satisfying (B^2=B) differ by the all-ones vector: there are at most two, (D) and (D+I). If one idempotent (B) exists, then (B+I) is also idempotent because
[
(B+I)^2=B^2+I=B+I.
]

Now (a\ne0), since the number of mixed crossings is (pq-4\ge32). The two complementary idempotents act on (a) by
[
(B+I)a=Ba+a.
]
They cannot both annihilate a nonzero vector. Hence:

**For every legal crossing-order assignment, there is at most one diagonal (D) satisfying both (B^2=B) and (Ba=0).** (square)

Notice that this is an *at-most-one* statement: a crossing order may have no such diagonal at all.

## Exact diagonal propagation for a fixed order

For a fixed (A,a), the unique candidate is recovered as follows.

1. Reject if some row sum of (A) is odd.
2. Reject if a nonedge of (G(A)) has an odd number of common neighbours.
3. Set one diagonal bit to zero and propagate (d_i+d_j=1+(A^2)_{ij}) along the connected interlacement graph.
4. Reject if any propagated edge constraint disagrees.
5. Of the two global flips, test the unique one that could make (Ba=0); reject if the off-support coordinates or mixed-coordinate consistency fail.
6. Directly verify (B^2=B) and (Ba=0).

The companion JavaScript implements these steps and independently compares them against brute-force diagonal enumeration on every connected symmetric zero-diagonal matrix through order five and every nonzero even root vector. It also runs explicit BFS checks on the mixed-grid comparability subgraph.

This removes the diagonal search for each fixed crossing order, but **does not** rule out all legal crossing orders. The unresolved uniform problem is to show that every legal order fails one of the resulting order-only parity constraints (or to find a length-reducing operation). No drawing or counterexample is claimed.

## Reproduction

From this directory run:

    node diagonal_completion_unique.js --self-test
    node diagonal_completion_unique.js --connectivity 6 8
    node diagonal_completion_unique.js --connectivity 12 12

A concrete double-occurrence word can be checked using JSON of the form

    { "word": [0,1,0,2,1,2], "mixed": [0,1,0] }

where each crossing label occurs exactly twice and `mixed[i]` marks the crossings between the lobes:

    node diagonal_completion_unique.js --check word.json
