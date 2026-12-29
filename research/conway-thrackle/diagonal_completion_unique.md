# Uniform uniqueness of the rooted idempotent diagonal

**Status: a proved structural reduction; not a proof of Conway's conjecture.**

This complements the general signed-graph diagonal eliminator in `idempotent_diagonal_elimination.py`. The additional fact here is that the interlacement graph of every legal even figure-eight crossing order is connected. Consequently the root-kernel equation pins the diagonal uniquely.

## Theorem 1 — connectedness

Let $p,q\ge6$ be even. The two lobes have edge orders $e_0,\ldots,e_{p-1}$ and $f_0,\ldots,f_{q-1}$. A mixed crossing is labelled $(i,j)$ for the crossing of $e_i$ with $f_j$. The four cells with $i\in\{0,p-1\}$ and $j\in\{0,q-1\}$ are absent because those edge pairs share the root.

Let $G(A)$ join two crossing symbols exactly when their appearances alternate in the concatenated Euler word.

**Claim.** $G(A)$ is connected for every legal assignment of crossing orders.

**Proof.** Among mixed symbols, if $i<k$ and $j<l$, the appearances of $(i,j)$ and $(k,l)$ occur in the order
$
(i,j)_A,\ (k,l)_A,\ (i,j)_B,\ (k,l)_B.
$
They therefore interlace, independently of all within-edge orders. The same holds when both coordinate inequalities are reversed. Thus the mixed subgraph contains the strict product-order comparability graph on the grid
$
S=\{0,\ldots,p-1\}\times\{0,\ldots,q-1\}
$
with the four root-adjacent corners omitted.

That comparability graph is connected. An exhaustive path system to anchor $(1,1)$ is:

- If $i>1$ and $j>1$, connect $(i,j)$ directly to $(1,1)$.
- If $i\in\{0,1\}$ and $2\le j\le q-2$, use $(i,j)\to(2,j+1)\to(1,1)$.
- The remaining cells in rows $0,1$ are $(0,1)$, $(1,0)$, $(1,1)$, and $(1,q-1)$; $(0,0)$ and $(0,q-1)$ are absent. Use $(0,1)\to(2,2)\to(1,1)$ and $(1,0)\to(2,2)\to(1,1)$; $(1,1)$ is the anchor; use $(1,q-1)\to(0,q-2)\to(2,q-1)\to(1,1)$ for the last cell.
- If $j\in\{0,1\}$ and $2\le i\le p-2$, use $(i,j)\to(i+1,2)\to(1,1)$.
- The remaining cells in the last row with $j\le1$ are $(p-1,1)$ and the absent corner $(p-1,0)$. Use $(p-1,1)\to(p-2,0)\to(p-1,2)\to(1,1)$.

Every displayed cell is in $S$ when $p,q\ge6$, and the cases cover $S$.

Every self-crossing also has a mixed neighbour. For a first-lobe self-crossing $x_{ik}$ on $e_i,e_k$, choose $i<k$. Nonadjacency gives $k-i\ge2$ and $1\le i+1\le p-2$. The mixed crossing $c=(i+1,1)$ exists, and its four appearances with $x_{ik}$ occur as
$
x_{ik}^{(e_i)},\ c^{(e_{i+1})},\ x_{ik}^{(e_k)},\ c^{(f_1)}.
$
So they interlace. For a second-lobe self-crossing $y_{jl}$ on $f_j,f_l$, choose $j<l$ and use $c=(1,j+1)$; the appearance order is
$
c^{(e_1)},\ y_{jl}^{(f_j)},\ c^{(f_{j+1})},\ y_{jl}^{(f_l)}.
$
Again they interlace. The mixed subgraph is connected and every self-crossing attaches to it. Hence $G(A)$ is connected. $\\square$

## Theorem 2 — at most one rooted diagonal

Let $A$ be the symmetric zero-diagonal interlacement matrix, $D=\operatorname{diag}(d_1,\ldots,d_c)$, and $B=A+D$, over $\mathbb F_2$.

The diagonal entries of $B^2=B$ give $(A^2)_{ii}=0$, so every row sum of $A$ is even. For $i\ne j$, expansion gives
$
(A^2)_{ij}+A_{ij}(d_i+d_j)=A_{ij}.
$
For a nonedge $A_{ij}=0$, this requires an even number of common neighbours. For an edge $A_{ij}=1$, it prescribes
$
d_i+d_j=1+(A^2)_{ij}.
$
Thus the idempotence equations prescribe the XOR difference of diagonal bits along every edge of $G(A)$.

Since $G(A)$ is connected, any two idempotent diagonals differ by the all-ones vector. There are at most two: $D$ and $D+I$. If $B$ is idempotent, then $B+I$ is also idempotent, since $(B+I)^2=B+I$.

The mixed vector $a$ is nonzero because it has weight $pq-4$. The two candidates act by $(B+I)a=Ba+a$, so they cannot both annihilate $a$. Therefore:

**For every legal crossing-order assignment, at most one diagonal $D$ satisfies both $B^2=B$ and $Ba=0$.** $\\square$

This is an *at-most-one* statement: some crossing orders have no compatible diagonal.

## Fixed-order propagation

For a fixed $A,a$:

0. Reject if $a$ has odd weight; the figure-eight target has $|a|=pq-4$, which is even.
1. Reject an odd row sum of $A$.
2. Reject a nonedge with odd common-neighbour parity.
3. Fix one diagonal bit and propagate $d_i+d_j=1+(A^2)_{ij}$ along the connected interlacement graph.
4. Reject any inconsistent edge.
5. Test the only possible global flip against $Ba=0$.
6. Directly verify $B^2=B$ and $Ba=0$.

The companion JavaScript implements this propagation and direct verification. Its self-test compares against brute-force diagonal enumeration on all connected symmetric zero-diagonal matrices through order five and all nonzero even root vectors; it also checks the mixed-grid connectivity by BFS.

This removes the diagonal search for each fixed crossing order, but **does not** rule out all legal crossing orders. The remaining uniform problem is to prove that every legal order fails one of the resulting order-only constraints, or to find a length-reducing operation. No drawing or counterexample is claimed.

## Reproduction

Run from this directory:

    node diagonal_completion_unique.js --self-test
    node diagonal_completion_unique.js --connectivity 6 8
    node diagonal_completion_unique.js --connectivity 12 12

To check a double-occurrence word, use JSON of the form

    { "word": [0,1,0,2,1,2], "mixed": [0,1,0] }

where `mixed[i]` marks the crossings between the lobes:

    node diagonal_completion_unique.js --check word.json
