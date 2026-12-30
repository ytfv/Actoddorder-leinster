# Core–core intersections and series classes

**Status:** rigorous necessary condition, conditional only on the previously established crossing-core vertex-cover theorem. This is not an unrestricted figure-eight exclusion.

Let H(C_p) be the crossing core of one actual even thrackled cycle, p>=6, formed by truncating each original edge to the arc between its first and last *internal* crossing. Core vertices are internal crossings, and core segments are the portions between consecutive internal crossings. Mixed crossings with the other lobe are not core vertices here.

## 1. Edge connectivity of one core

Deleting any at most two labels from the complement of C_p leaves it connected. Indeed if the induced graph on the remaining at least four labels were disconnected, each label in one component would have to be cycle-adjacent to every label in the other components. As cycle degree is two, every bipartition of components has both parts of size at most two. Hence exactly four labels remain in two size-two parts, and the original cycle would contain K_{2,2}; this is impossible for p>=6.

Each retained original-edge chain has at least three crossing vertices (p-3). Delete one or two core segments. All chains belonging to original labels from which no segment was deleted form a connected subgraph K, by the preceding observation. Every surviving core vertex common to any of those chains belongs to K.

If the deleted segments come from just one original edge label, every crossing vertex belongs to K, so deletion does not disconnect the core. If the deleted segments come from distinct labels e,f, the only crossing vertex not already in K is e∩f, if that crossing exists. Any disconnected component must be that single vertex. It is isolated exactly when it had degree two and the two incident core segments were deleted. In particular:

* H is bridgeless.
* Every two-edge cut consists of the two segments incident to a degree-two crossing vertex.
* Such degree-two vertices are pairwise nonadjacent: a segment joining two of them would make both crossings the terminal internal crossings of the same original edge, which has at least three crossings.

Thus suppression of the degree-two core vertices produces a 3-edge-connected multigraph. This assertion concerns only core segments and is independent of the mixed crossing order.

## 2. At least two core–core mixed crossings

In a hypothetical even figure-eight A∨B, the previous theorem gives that every B edge intersects H_A, and every A edge intersects H_B.

If the cores were disjoint, connected H_A would lie in a single face F of H_B. Every B edge would meet H_A on a terminal B segment; hence F contains an endpoint of every B edge, violating the crossing-core vertex-cover theorem for B. Thus the cores meet.

They cannot meet in exactly one point x. Since both cores are bridgeless, there is a graph cycle in each containing the core segment on which x lies. Each is represented by a simple Jordan curve (at crossing vertices it may bend along two selected adjacent or opposite half-edges). Their intersections can occur only at mixed crossings. If x is the unique core–core mixed crossing then the two Jordan curves would have one transverse intersection, impossible.

Hence every hypothetical even figure-eight has at least two distinct mixed crossings that lie strictly between internal crossings on *both* original edges.

## 3. Exact-two classification

Suppose exactly two such crossings x,y exist. In H_A choose any cycle through the segment containing x. In H_B choose a cycle through the segment containing x. Their intersections include x; by parity they include y. Fixing the chosen B cycle, the same argument applies to every cycle of H_A containing x. Therefore every cycle containing x also contains y, and exchanging x,y gives the converse. The same holds symmetrically in H_B.

If x,y occur on different H_A core segments, deleting those two segments must disconnect H_A: otherwise a path avoiding both segments connects the ends of the first, yielding a cycle containing only the first. Section 1 then implies that the segments share a degree-two crossing. Thus x,y lie on one segment after degree-two suppression. Write P_A for the subarc connecting x to y along this segment; it has no internal branching vertex and at most one degree-two crossing. Likewise P_B. The complementary portion of either core after removing the interior of P remains connected (the suppressed edge is not a bridge).

The interiors of P_A,P_B are disjoint. Their union is a Jordan curve whose one complementary disk contains neither core's remaining portion. To see this, at x the two unused half-edges (one from each core) are in the same side of the Jordan curve, as the four transverse half-edges alternate and the used half-edges are adjacent. Each connected complementary portion of its core lies on that same side, since it has no further intersection with the Jordan boundary except x,y. Hence the opposite disk is core-free. It may contain terminal arcs and original graph vertices.

Both P_A and P_B cannot each be part of one original edge: that would mean the same two original edges cross at both x and y. Consequently at least one P has a degree-two *self-crossing* corner where it switches original edge labels. The core-free disk is bounded by a triangle or quadrilateral of original-edge portions.

## 4. Remaining obstacle

The exact-two case is not contradicted by parity alone. Degree-two self-crossing corners have omitted terminal branches, and a disk free of both crossing cores need not be free of original vertices. A Reidemeister-III flip of a triangular boundary may transfer both mixed crossings onto terminal segments, which would contradict section 2 if the flip is valid, but a core-free disk alone does not establish the necessary empty-vertex hypothesis or preservation of mixed crossings. No such flip is asserted here.

In fixed-lobe searches this gives a strict new necessary condition: at least two core–core crossings; if only two, the pair must lie either within a single retained original-edge segment or across a degree-two self-crossing on each lobe. This supplements the previous per-edge crossing-core condition. It does not prove a bound on one lobe length relative to the other.
