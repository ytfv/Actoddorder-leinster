# Vertex-free triangles: actual RIII clearing and a one-edge normal form

**Status:** unconditional local lemma for thrackle drawings; not an unrestricted figure-eight exclusion. 30 Dec 2026.

## Definitions

Work on the sphere; the plane is recovered by choosing a point off the drawing. Assume the standard simple drawing conventions (distinct ordinary crossings, no three edges crossing together, no original graph vertex at an ordinary crossing). Let (a,b,c) be three pairwise-crossing original edges. Their three crossings and the three segments joining them form a simple Jordan triangle. Write (T) for either closed complementary disk; its boundary contains no graph vertex. Suppose all original graph vertices are outside (T). A triangular face is an *empty triangle* if its interior has no part of the drawing, so an ordinary Reidemeister III (RIII) move is possible.

At each corner of (T) the two unused continuation rays of the corresponding original edges must both be outside (T): if inside, the edge would need to leave (T) again to reach its original endpoint, but it already meets the other two boundary edges at its prescribed two corners and cannot meet either again. This is the convex-corner property in the local topological sense, not a geometric angle assumption.

Every original edge (d\notin\{a,b,c\}) meets the boundary at at most three transverse crossings, at most one per side. Both endpoints are outside (T); parity gives zero or two boundary crossings. If two, its intersection with (T) is a single proper arc connecting distinct sides. Thus any nonempty interior contains at least one such proper arc, which cuts off a strictly smaller corner triangle.

## Lemma 1: elementary clearing

A vertex-free triangle can be made empty by a finite sequence of ordinary RIII moves, every move having its empty triangular domain contained in the current triangle. No crossing pair is created or deleted, and no graph vertex is moved. Then one may flip the prescribed triangle itself.

**Proof.** Induct on (m(T)), the number of ordinary crossing points in its closure other than its three corners. If zero then the interior has no arcs (an arc inside would have two crossings on the boundary), and it is empty.

Otherwise, choose a proper arc of a fourth edge (d) inside (T), joining two distinct sides, say (a,b). It cuts off the corner triangle (T') with sides on (a,b,d), contained in (T). Its two new corner crossings on (a,b) contribute to (m(T)) but not (m(T')), and all other points counted by (m(T')) are points counted by (m(T)). Hence (m(T')\le m(T)-2).

By induction clear (T') using empty triangle flips within the evolving (T'), without flipping (T') itself. The subtriangle remains a corner subtriangle of the evolving (T): an elementary flip that does not involve all three sides of (T') preserves the relative order of its three corner crossings on each of those sides, except for a harmless swap with a noncorner crossing. In particular the two (d)-crossings remain on the sides of (T), so containment is preserved. A flip of all three sides of (T) is also impossible within the proper subtriangle.

For clarity, the effect of any such empty triangular flip contained in (T), not involving all three of its sides, on (m(T)) is as follows.

* If no side of the flipped triangle is on the boundary of (T), all its three crossings remain interior and (m(T)) is unchanged.
* If one side is on the boundary of (T), the opposite crossing (the crossing of the other two sides) is swept from inside to outside (T); the other two remain boundary crossings. Thus (m(T)) decreases by one.
* If two sides are on the boundary of (T), their mutual crossing is a corner of (T); the remaining two crossings are swept past that corner, out of the boundary segments. Thus (m(T)) decreases by two.

These claims follow from the local RIII move: in a small disk around the empty triangular face it keeps all six ports in cyclic order, reverses the three crossing orders, and changes only those three crossing points' positions relative to the boundary sides. Other crossings lie outside the support. The empty face lies on the chosen interior side, so the changes are outward, not inward.

After (T') is cleared, flip it. It has two sides on (T), so (m(T)) drops by two. This leaves another vertex-free triangle (T) with smaller complexity. Apply induction to that triangle, completing the clearing. Every operation can be supported away from original vertices. QED.

## Lemma 2: protected clean side

Suppose the side of a vertex-free triangle lying on edge (a) contains no noncorner ordinary crossing. Then all preliminary clearing moves in Lemma 1 can be chosen away from (a). Indeed every proper arc inside (T) must join the other two sides (b,c), so the selected corner subtriangle is bounded by (b,c,d) and does not meet (a). Inductively clear and flip that corner subtriangle away from (a); this preserves the clean side condition and shrinks (m(T)). After all preliminary moves, flip the original triangle across (a). The net effect on the complete crossing-order list on (a) is exactly the exchange of the two adjacent distinguished crossings. All other entries and their positions are unchanged. The other edges' crossing orders need not be unchanged.

## Corollary: necessary extremal one-edge condition

Fix a thrackleable graph (G), an oriented edge (a), and any total order on the labels of edges that cross (a). There are finitely many crossing-order lists on (a); choose a thrackle drawing attaining the lexicographically least one. If two adjacent list entries (b,c) form an inversion (with respect to the chosen label order) and (b,c) cross one another, their triangle with (a) must have original graph vertices on **both** sides. Otherwise choose a vertex-free side on the sphere, apply Lemma 2, and obtain a drawing with lexicographically smaller list. Consequently a triangle with a clean side and no vertices on one side may always be swapped on the protected edge; this is a sound symmetry-breaking condition on one designated edge, not on all edges simultaneously.

In a connected graph the essentiality test can be reduced to local signed order data. For a selected side of the triangle, each corner has a bit describing whether its two continuation rays enter that side. Its two corresponding original edge endpoints inherit that bit, as neither continuation crosses the boundary again. For every other original edge (h), the endpoints differ in side exactly when the number of crossings of (h) with the three triangular side segments is odd; whether a crossing is on such a segment is read from the order on that side edge. Thus all vertices lie on one side iff the three corner bits agree and every other original edge has even triangular-boundary intersection count. Sufficiency uses connectedness: triangle edges connect endpoints of the common bit; all other edges with even count connect equal bits, and propagation joins every vertex. Necessity is immediate. Corner bits are available from the crossing rotations and the chosen boundary traversal. This gives an exact test for whether an adjacent inverted pair is forbidden in a lex-minimal drawing.

For explicit signed-order encoding, orient each original edge and traverse the triangle in order ab → bc along b, bc → ca along c, ca → ab along a. Let t_i=±1 describe whether traversal on i agrees with its original orientation (read from that edge's crossing order). At a corner entered along edge i and exited along edge j, define τ=t_i t_j σ(i,j), where σ(i,j) is the oriented crossing sign, positive when the ordered pair of forward local tangents gives the ambient orientation. The two continuation rays lie in the left-hand triangle disk exactly when τ is negative. Thus the three corner bits agree exactly when the three τ agree. For a nonboundary edge h, the triangular-boundary crossing parity is the XOR, over a,b,c, of whether its crossing lies strictly between the two triangle corners on that edge (zero if no such crossing exists). This makes the lex-minimality exclusion an explicit finite Boolean condition using crossing orders and signs.

## Limitations and relation to prior work

Ordinary RIII is standard in thrackle research (Misereh–Nikolayevsky, *Annular and pants thrackles*, https://dmtcs.episciences.org/articles/3883/download, p.5). The clearing proof here explicitly treats triangles containing crossing arcs but no original graph vertices; it does not assume the triangle begins empty. A direct alternate proof of a **redrawing** lemma is to choose a thin disk around the vertex-free triangle, meeting each original edge in at most one proper arc (convex-corner and parity facts above), then replace its arcs by generic straight chords with the same cyclic endpoint order. Alternating endpoints determine all crossing counts, and one may arrange the three main chords nearly concurrent and perturb to either orientation. The elementary proof above is stronger for a protected clean side.

This does not prove that all crossings can be globally sorted, that arbitrary triangle flips are permitted when graph vertices are enclosed, or that multi-edge lexicographic objectives can be optimized by Lemma 2. Different blocked inversion triangles may overlap and may contain the same original vertex, so there is no immediate uniform bound on the number of blocked inversions. A general theorem forcing an unblocked adjacent inversion (or a family of compatible swaps reducing the figure-eight crossing obstruction) remains missing.
