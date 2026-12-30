# Voltage graph for essential mixed-triangle supports
30 Dec 2026. This is a complete linear test on a proposed set of unlocked pairs, not a realization theorem.

Fix a self-lobe A and an ordinary opposite edge g meeting every original A edge. Let Q be the connected crossing-label graph of A, and let V=GF(2)^{p-1} record winding differences at original A vertices relative to a fixed reference. Let W:Z(Q)->V be the map obtained by switching cycles into the crossing core H_A and taking vertex winding differences. This is exact for a fixed self-order and its planar realization; its rank is the number of occupied core faces minus one.

For each ab in E(Q) define t_ab∈V to be the signature of the mixed triangle with labels (g,a,b). Let T send a standard edge basis vector to t_ab. The cone-cycle identity proved in essential_mixed_triangle_per_edge.md says T restricted to Z(Q) is W.

Choose a spanning tree F of Q. Define a fixed voltage v_ab=0 on tree edges; on each non-tree edge e=ab define v_e=W(z_e), with z_e its fundamental cycle relative to F. Then for *every* actual g there are (uniquely up to common additive constant) vertex potentials λ_a∈V such that

    t_ab = v_ab + λ_a + λ_b.

Proof: the map v agrees with W on the fundamental cycle basis. Hence t+v vanishes on Z(Q). Summing t+v along a tree path from a fixed anchor defines λ. For a non-tree edge, vanishing on its fundamental cycle gives the same endpoint-potential formula. Conversely every potential assignment is a linear extension of W. This converse is only algebraic, not geometric.

## Exact support criterion
Let S⊆E(Q) contain every triangle that is essential relative to the A vertices (t_ab≠0); in particular S can be any proposed upper bound on the essential set. Then on E(Q)\S one needs λ_a+λ_b=v_ab. Such potentials exist iff every cycle in the subgraph (V(Q),E(Q)\S) has W-image zero. This is a polynomial-time balance test by propagation through each connected component. It also constructs all algebraically admissible potentials. Equivalently S hits every cycle whose corresponding physical core walk separates some pair of original A vertices. This is stronger than only a cardinality lower bound: a support with at least rank(W) edges may still fail if it misses a particular nonzero-voltage cycle.

## Non-monochromatic and full-vertex caveat
An actual triangle that separates *both* lobes' vertices is locked under vertex-free RIII; t_ab≠0 is a sufficient lock condition. A triangle with t_ab=0 can still separate B vertices, hence may still be locked. The support criterion applies to A signatures or any superset thereof. One cannot infer that all algebraically allowed t_ab are geometrically realizable, nor that a balanced subgraph permits global simultaneous sorting. For any set of truly unlocked comparisons the zero-voltage condition is necessary, and gives an independent exact SAT separation oracle: find a nonzero W fundamental cycle in the proposed unlocked subgraph and add the clause that at least one comparison on it must be essential.

Using the crossing-coordinate factorization, the same claim can be expressed as: if H_A is planar and C is its face-boundary matrix (with full core faces), and P projects face colorings to differences at occupied faces, the columns at the self-crossings changed by essential triangles must span the appropriate occupied-face parity subspace. This is the same linear theorem, not an additional independent condition.

No unrestricted figure-eight exclusion has followed from this support test yet.
