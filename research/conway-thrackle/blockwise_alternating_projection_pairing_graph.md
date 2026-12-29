# Blockwise alternating-projection pairing graph

Date: 29 Dec 2026.

This note extracts a combinatorial consequence of the full block equations in
`gauss_block_projection_and_countermodels.md`. It is a uniform reformulation
for every even (p,q\ge 6), not yet a contradiction.

## Mixed-crossing blocks are even

Let (M=pq-4), and list the mixed crossing symbols in first-lobe order as
(d_0,\ldots,d_{M-1}), and in second-lobe order as
(c_0,\ldots,c_{M-1}). Each mixed symbol is one pair
((e_i,f_j)), with the four root-adjacent pairs omitted.

On any edge of the first lobe there are either (q) or (q-2) mixed
crossings; on any edge of the second lobe there are either (p) or (p-2).
Every one of these block lengths is even. Consequently, when either global
mixed order is concatenated by original edges, every edge-block begins at an
even global rank.

## Exact projection equalities

Use the notation of the block decomposition
[
B=\begin{pmatrix}X&0&U\\0&Y&V\\U^T&V^T&L\end{pmatrix}.
]
The within-lobe equations give symmetric idempotents
(X_0=X+E) and (Y_0=Y+F), where (E,F) are the mixed-prefix parity
diagonals. Put (Q_X=I+X_0) and (Q_Y=I+Y_0). Since (X_0,Y_0) are
symmetric idempotents, their images and complementary images are orthogonal:
[
\operatorname{im}X_0\perp\operatorname{im}Q_X,qquad
\operatorname{im}Y_0\perp\operatorname{im}Q_Y.
]

The cross equation (XU+UL=U), in the form derived in the cited block
reduction, is equivalent to
[
X_0u(c_b)=X_0u(c_{b+1})\quad(b\text{ even}),
]
[
Q_Xu(c_b)=Q_Xu(c_{b+1})\quad(b\text{ odd}),
]
with the cyclic end conditions (Q_Xu(c_0)=Q_Xu(c_{M-1})=0).
Here (u(c)) denotes the column of (U) indexed by (c). The equation
(YV+VL=V) gives the symmetric identities in first-lobe order:
[
Y_0v(d_b)=Y_0v(d_{b+1})\quad(b\text{ even}),qquad
Q_Yv(d_b)=Q_Yv(d_{b+1})\quad(b\text{ odd}),
]
and (Q_Yv(d_0)=Q_Yv(d_{M-1})=0).

The identities imply the following difference-vector statement:
- for even (b), (u(c_b)+u(c_{b+1})\in\ker X_0=\operatorname{im}Q_X);
- for odd (b), (u(c_b)+u(c_{b+1})\in\ker Q_X=\operatorname{im}X_0);
and likewise for (v) along first-lobe order.

## Four perfect matchings

Define (M_B^0) by pairing consecutive mixed crossings at even/odd positions
((c_0,c_1),(c_2,c_3),\ldots,(c_{M-2},c_{M-1})).
Because every second-lobe edge block has even length, every pair of (M_B^0)
lies within a single second-lobe edge. Define (M_B^1) by the cyclic shifted
pairs
[
(c_1,c_2),(c_3,c_4),\ldots,(c_{M-1},c_0).
]
Both are perfect matchings; their union is the single Hamilton cycle given by
the cyclic second-lobe mixed order. The even/odd projection equalities say
that (M_B^0)-differences of (U)-columns lie in
(operatorname{im}Q_X), while (M_B^1)-differences lie in
(operatorname{im}X_0). The wrap pair is valid because both endpoint
(Q_X)-projections are zero.

Similarly, the first-lobe order defines perfect matchings (M_A^0,M_A^1)
whose union is its mixed-order Hamilton cycle. Differences of (V)-columns
on (M_A^0) lie in (operatorname{im}Q_Y), and those on (M_A^1) lie in
(operatorname{im}Y_0).

Only the unshifted matching (M_B^0) is block-internal: each of its pairs
lies in one second-lobe original-edge block because all such block lengths
are even. The shifted matching (M_B^1) pairs the last position of one
even-sized block with the first position of the next, including the cyclic
wrap pair; it therefore has block-boundary connector edges. The same
distinction holds for (M_A^0,M_A^1). Their unions are still the cyclic
mixed-order Hamilton cycles, and together the four matchings form a
4-regular graph on the (M) mixed-crossing symbols (for the target range,
there are no duplicate matching edges). Any argument using edge-block
locality must distinguish the unshifted pairs from these shifted connectors.

## What remains

This pairing graph is a uniform encoding of the alternating-projection part
of the full matrix system. It does **not** by itself imply a contradiction:
the four matchings can coexist as a combinatorial object.

A closing argument must also use the remaining exact identities
[
UV^T=0,\
U^TU+V^TV+L^2+L=0,
]
where (L_{cd}=1) precisely when the two mixed symbols have the same
relative order in the two lobe orders (for (c\ne d)). For a matched pair
(c,d), the vector (u(c)+u(d)) records exactly those internal first-lobe
crossing intervals whose membership differs between (c) and (d);
the analogous statement holds for (v(c)+v(d)). The projection identities
put these difference vectors in orthogonal complementary subspaces.
The unresolved task is to combine their interval-cut Gram products with
the displayed (UV^T) and mixed Gram identities, while retaining the
actual edge-block orders. No arbitrary-length exclusion follows from this
note alone.
