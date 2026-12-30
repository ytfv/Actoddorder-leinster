# Simultaneous crossing-core obstruction (independent audit, 30 Dec 2026)

Assume the even-cycle crossing-core face theorem in `crossing_core_face_cover_proof.md`. Here every internal and mixed intersection is proper and distinct; the crossing core of each lobe retains each original edge's interval between its first and last self-crossings.

## Lemma 1: core connectivity and two-edge cuts

For a plane thrackled cycle (C_m), (m\ge6), the crossing core is connected and has no bridges. More precisely, remove two distinct points from the interiors of its core segments (a segment runs between successive self-crossing vertices). If the residual core disconnects, exactly one of these holds:

* Both points lie on the same core segment; the open intervening interval is the detached component.
* The points lie on two distinct original edges (e,f) meeting at a self-crossing (c) that is terminal (first or last self-crossing) on both edges. The two cut segments are incident with (c); the detached component consists of (c) and truncated pieces of its two incident core segments.

Proof: the retained chains of all unaffected original edges are connected, because the graph on their labels is the complement of the cycle induced on the unaffected labels. Removing at most two labels leaves at least four labels, and this induced complement is connected: a disconnected partition would require every cross-pair in the original cycle, forcing both sides of size at most two (since cycle degree 2), hence precisely a (K_{2,2}), which is impossible in (C_m) for (m\ge6). Each chain is itself connected. If a single segment point is removed, each resulting part of its original chain contains a crossing with another edge and hence attaches to the unaffected connected union. Thus no bridge.

For two points on the same original edge in different segments, each remaining component along that edge contains a crossing with an unaffected chain, and so attaches to the union. If they are on the same segment the open interval between them is the sole detached component. For two points on distinct original edges (e,f), each cut gives two pieces of a chain, each containing a crossing vertex. A piece that does not attach to the unaffected union must contain only the unique possible mutual crossing (e\cap f). The two such pieces meet there, and therefore the only possible detached component comprises that crossing and two truncated incident segments. This requires the crossing to be terminal on both chains (degree two in the core). The other pieces attach to the unaffected union since each chain has at least three self-crossings.

## Lemma 2: at least two simultaneous core crossings

In a hypothetical even figure-eight thrackle (A\vee B), there must be at least two mixed crossings lying in both crossing cores.

If there were none, the connected core of (B) would lie wholly in one complementary face (F) of the core of (A). The core-face theorem says the vertices of (A) in (F) do not form a vertex cover. Choose an original edge (e) of (A) with neither endpoint in (F). Its retained central segment is in the core of (A); each of its terminal pieces belongs to the complementary face containing its corresponding endpoint. Thus the whole edge (e) is disjoint from the core of (B). But the symmetric consequence of the core-face theorem requires every edge of (A), including either root-incident edge, to meet the core of (B). Contradiction.

If there were one intersection (z), its location is strictly in the interior of a core segment of each lobe, by distinct crossings. The crossed segment of the core of (A) has two distinct incident faces, since there are no bridges. The connected core of (B) minus (z) would be contained in a single face of the core of (A). Yet near (z) it meets both incident faces transversely, contradiction.

## Lemma 3: two-crossing structural restriction

If there are exactly two simultaneous crossings, then both sets of two cutpoints disconnect their respective cores: each individual transverse crossing has distinct incident faces and the residual other core cannot be connected. Lemma 1 applies independently to both cores. In particular, at least one lobe's detached component must contain a terminal-on-both self-crossing of degree two. Indeed if both pairs of cutpoints lie on a single core segment in their own lobe then the same two original edges meet twice, forbidden by the thrackle condition.

Moreover the residual core of each lobe has precisely two components, which lie in precisely two faces of the opposite core. The detached component is a path between the two cuts with either zero or one internal self-crossing vertex; the rest of the core lies in the other face.

## Scope

These are exact uniform necessary conditions, stronger than requiring each original edge to meet the opposite core separately: the latter only gives directed core incidences that might a priori never overlap. This does not rule out the two-crossing case or arbitrary interleavings. A SAT encoding can require the cardinality of simultaneous core-to-core crossings to be at least two, and conditional on exactly two, enforce the same-core-segment/terminal-on-both restriction for both lobes. Crossings are never claimed to exist in any known actual figure-eight.

## Audit notes on previous core face theorem

Verified the underlying edge-removal operation against Misereh–Nikolayevsky, *Annular and pants thrackles*, Lemma 1 and preceding text: the two deleted vertices and middle edge are bypassed at the outer-edges crossing, so the merged retained chain lies in the old retained chains (apart from an arbitrarily small smoothing). The Gram formulas also follow by elementary counting of common prefix-to-suffix crossing pairs and removing the wrap adjacency. I found no new failure in the reduction to the branch-tree cases. The present lemmas only rely on the stated core-face theorem, not on an unproved general thrackle claim.
