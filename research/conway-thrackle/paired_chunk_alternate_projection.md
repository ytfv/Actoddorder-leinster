# Paired-chunk model: alternate vertex projection obstruction

This supplements gauss_block_projection_and_countermodels.md. It concerns ONLY the special model where mixed crossings form a chunk at the beginning of even-index edges and the end of odd-index edges in each lobe. It does not exclude general interleavings.

Let p=2k≥6. At the even cut position i (before edge i) let s_i denote the cut incidence vector of internal crossing labels with one endpoint edge <i and the other ≥i; use s_0=0. For distinct nonzero even i,j, s_i·s_j=1: the count for i<j is i(p−j) minus the unique excluded wrap-neighbour pair (0,p−1). For i=j the count is i(p−i) minus two excluded neighbour pairs, hence 0. The s_i are distinct (indeed independent for i>0 by connectedness of the internal crossing graph). For differences between unordered distinct pairs of these states, their dot product is 1 iff those pairs have exactly one common state, and 0 if disjoint. This follows by expanding with the Gram formula (also handles s_0=0).

Assume the necessary idempotent equations hold, so X₀ is a symmetric idempotent internal matrix. The two complementary projections X₀, Id+X₀ have orthogonal images. Put an edge of type black between distinct states with equal X₀ images, and white if their Id+X₀ images are equal. No pair can have both types since the states are distinct. More importantly no black edge and white edge can share an endpoint: their differences lie in complementary orthogonal subspaces but have dot product 1 by the preceding calculation.

Every ordinary B edge meets all p A edges, so its mixed sequence contains every state exactly twice. The alternating projection equations proved in the preceding note force consecutive distinct states to be joined by a black/white edge. Since this sequence visits all states, the equality graph is connected. By no mixed-type incident edges it is monochromatic. Because the root state is zero, either all s_i lie in ker X₀, or all lie in im X₀. Geometrically this suggests the alternate vertices of the internal lobe lie on one checkerboard face; the algebraic condition itself is sufficient for our restricted case.

## Exact C6 exclusion

The companion JS file alternate_vertex_C6_census.js exhaustively enumerates 6^6=46656 possible internal crossing orders, each edge carrying 3 crossings. It computes interlacement, checks even degrees and offdiagonal idempotence equations, solves diagonal bits by graph propagation, and enumerates every component flip. Counts:

* 256 even-degree words;
* 8 surviving common-neighbour parity zero on noninterlacing pairs;
* 8 with consistent diagonal equations on interlacing pairs;
* 0 matrices with both s_2,s_4 in kernel or both in image.

Thus the paired-chunk model cannot satisfy all Gauss equations if either lobe length is 6.

This does not imply any general C6∨C_q exclusion, since the chunk assumption is nontrivial.

## Linear relaxation warning

The equations X₀s_i=0 for all even cuts, plus even-degree parity, are linear over F2 in the pairwise order-comparison bits within each original edge and the diagonal bits: interlacement of chords on four distinct edge blocks is a constant, and if they share one endpoint block it is affine in one comparison bit. For p=6 these linear equations have rank23 on27 variables, 16 assignments; four respect all edge-order transitivity constraints, none are idempotent. For tested p=6,8,…,32 the linear system is consistent. Do not infer a contradiction from these equations without using full idempotence.

A possible general geometric route is to prove that an even-cycle thrackle cannot have all alternate vertices on one face. This was computationally checked for p=6 above but IS NOT established for arbitrary p. If those vertices lie on the outer boundary, the two-edge paths joining consecutive such vertices have nonadjacent intersection parity even, forcing their boundary endpoints to follow the cycle order. Each path and its corresponding boundary interval bounds a cap containing no other original vertices: any nonincident half-edge crosses the path twice, and an adjacent half-edge at a shared boundary endpoint starts inside the cap (because the two neighboring paths cross three times), then crosses once and ends outside. The two flanking edges have alternating endpoints inside this cap and hence their unique crossing occurs there. No contradiction from these cap facts is yet proved.
