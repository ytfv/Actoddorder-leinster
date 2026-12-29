# Independent audit: cofacial vertex-cover lemma and C6 core-face checker

29 December 2026. This note is an independent proof audit, not a proof of the full Conway conjecture.

## 1. The full-cycle cofacial vertex-cover lemma is valid

**Lemma.** Let (C) be an even thrackled cycle of length at least six in the plane. If a vertex cover (S) of (C) is incident with one common face of the drawing restricted to (C), then a contradiction follows.

**Proof.** Take the common face as the exterior face on the sphere. The planarization of a closed thrackled cycle is connected and Eulerian, so it has no bridges. A regular-neighborhood boundary in the chosen face can be dented through each selected degree-two vertex, giving a Jordan curve (J) which contains every vertex of (S) and meets the drawing only at those vertices. The whole drawing lies in the disk bounded by (J).

If (S=V(C)), join the vertices by straight chords in a disk with the same boundary positions. For each pair of independent cycle edges, their endpoints alternate: their original arcs meet once, and the mod-two Jordan crossing rule forces alternation. Thus the straight chords would form a straight-line thrackle of an even cycle. This is impossible. Indeed, fix chord (v_0v_1). The path (v_2,ldots,v_{n-1}) has (n-3) edges, each crossing (v_0v_1) once. Since (n) is even, (n-3) is odd, so (v_2,v_{n-1}) lie on opposite sides of the line (v_0v_1). The two segments (v_1v_2) and (v_{n-1}v_0) therefore lie in opposite open half-planes except at their endpoints on that line, and cannot cross, although they are independent edges and would have to cross.

Now suppose (S
e V(C)). Between successive vertices of (S) along (C), every gap has length one or two, because (S) is a vertex cover. At least one gap has length two; write it (P=u-w-v). If (u,v) were not consecutive in the cyclic order of (S) on (J), both open boundary intervals between them would contain selected vertices. Along the complementary (S)-sequence on (C), there would then be two consecutive selected vertices (x,y), neither equal to (u,v), lying in opposite intervals. Their gap path (Q) has length (ellin{1,2}). The endpoints of (P,Q) alternate on (J), so the two paths must have odd mod-two intersection. But all (2ell) pairs consisting of one edge of (P) and one edge of (Q) are independent, and each crosses exactly once. Their total intersection count is (2ell), even. Contradiction. Hence (u,v) are consecutive in the boundary order of (S).

Let (R) be the cap bounded by (P) and the boundary interval from (u) to (v) containing no other selected vertex. No other original vertex lies in (R): every other unselected vertex (w') has a selected neighbor different from (u,v); its incident edge crosses each of the two edges of (P) once, and cannot cross (J). Starting outside (R), it therefore ends outside (R).

Let (h) be the edge immediately preceding (P), ending at (u). It is adjacent to the first edge (uw), so does not cross it, and is independent of the second edge (wv), so crosses (wv) exactly once. Its other endpoint is outside (R), hence its initial segment from (u) lies inside (R) and leaves (R) at its unique crossing (x) with (wv). The segment (ux) of (h), together with (uw) and the part (wx) of (wv), bounds a simple triangle in (R). This triangle contains no original vertex.

Shortcut the three-edge path consisting of (h) followed by (P): retain (h) up to (x), then (wv) from (x) to (v), and smooth at (x). This gives a simple new edge from the other endpoint of (h) to (v), and deletes exactly the two internal vertices (u,w).

For completeness, check every remaining edge (g). The middle deleted edge (uw) is independent of every remaining edge, so (g) crosses it once. Its endpoints lie outside the empty triangle, so (g) meets the triangle boundary an even number of times. It therefore meets that boundary exactly twice: once on (uw), and once on one of the deleted portions of (h) or (wv). Since (g) crosses each of (h,wv) once whenever independent, the other one of those two crossings lies on the retained portions, so the new edge crosses (g) exactly once. For the two edges adjacent to the new endpoints, the same parity argument puts their unique crossing with the other old outer edge on its deleted portion, so they have no proper crossing with the new edge. All other edge-pairs are unchanged. Thus the shortcut is a thrackle of an even cycle of length (n-2).

The remaining set (S\setminus\{u\}) is a vertex cover of the shortened cycle and is still cofacial: the outer Jordan boundary can be smoothed at the now-deleted vertex (u), without meeting the retained drawing. Iterate. Since the length drops by two, eventually either the selected set is all vertices (the straight-chord contradiction) or the cycle reaches length four, which is not thrackleable. (square)

**Scope warning.** This lemma concerns a face of the drawing of the *entire cycle*. It cannot be applied directly to a face of the self-crossing core obtained by deleting endpoint tails: restoring those tails can split that core face. The branch's distinction between a full-cycle cofacial cover and a core-face cover is necessary.

## 2. Audit of the original C6 core-face-cover census

The committed `c6_core_face_cover_exact_census.cpp` does not certify the stated zero count.

Its full face permutation is correctly traversed as `x = rot[rev[x]]`. But the later attempt to compress degree-two vertices is defective:
```cpp
int t=rot[h];
while (rev[t]>=36) t=rot[t];
cr[h]=t;
```
When `rev[t]` is an original-vertex dart, the face walk has traversed that edge and arrived at the original vertex. The next face-permutation step is `rot[rev[t]]`, not `rot[t]`. Thus `cr` is not the claimed compressed face transition, and the ensuing `fc`, `fa`, and `fb` are not reliable face labels.

There is a second independent incidence issue. A degree-two original vertex has two local face sides. In a connected Eulerian planarization those sides are distinct, because no incident edge is a bridge. A core face can meet the vertex on either side. Therefore a correct cover search must mark the vertex in the masks of **both** incident face ids; it must not require those two ids to be equal or mark only one.

## 3. Corrected full-dart checker and exact C6 result

The accompanying `c6_core_face_cover_two_sided_audit.cpp` avoids the faulty compression entirely. During the direct traversal of every dart face orbit it stores `face_of[dart]`. For original vertex (i), the darts `36+2*i` and `36+2*i+1` belong to its two incident face sides. The checker marks (i) in both face masks, then tests whether any face mask covers all six cycle edges.

I compiled and ran this corrected source with C++17. Its exact output was:

```text
planar=16 two_sided_core_face_vertex_covers=0
```

The enumeration is exhaustive for a thrackled (C_6): each of its six edges has three independent-edge crossings, giving (6^6) crossing orders; the nine crossings have (2^9) rotation choices. The direct rotation-system face count selects exactly 16 planar cases. In none is there a face incident to a vertex cover of the six-cycle.

## 4. Consequence: a genuine restricted exclusion for (C_6\vee C_q)

This exact C6 result rules out the following restricted class for every (q\ge6): on each edge of the (C_6) lobe, all mixed crossings lie in one contiguous endpoint block, entirely before or entirely after all self-crossings of that edge.

Indeed, remove those endpoint tails and let (K) be the connected self-crossing core of the (C_6) lobe. It is connected because the graph on the six original edges whose links are their self-crossings is (K_6-C_6), which is connected. The other lobe (B) is disjoint from (K), hence lies in one face (F) of (K). For every edge (e) of the (C_6) lobe, choose the endpoint adjacent to its mixed-crossing block. The tail from that endpoint to the first self-crossing is disjoint from (K), and it contains at least one mixed crossing (there are (q) or (q-2) such crossings on the edge). Since it meets (B\subset F), that entire tail lies in (F); in particular its chosen endpoint is incident to (F).

The six chosen endpoints form a vertex cover, since each cycle edge chose one of its endpoints. This contradicts the corrected C6 census, which found no core face containing a vertex cover. So the endpoint-block regime is excluded when one lobe is (C_6).

This is **not** a proof for arbitrary mixed crossing orders: if mixed crossings interleave with self-crossings, there need not be a crossing-free endpoint tail, and the core-face argument does not apply. Nor does the result rule out endpoint-block regimes when both lobe lengths exceed six. No counterexample or full planar realization is produced.

## Reproduction

```sh
g++ -O3 -std=c++17 c6_core_face_cover_two_sided_audit.cpp -o c6_core_face_cover_two_sided_audit
./c6_core_face_cover_two_sided_audit
```


## 4. Direct core-face base audit and scope clarification

The two-sided mask program in §3 is a test for a vertex cover contained in one **full face** of the original cycle drawing. It fixes the one-sided incidence bug described in §2, but it does not merge full faces separated by the crossing-free terminal arcs. Since a face of the crossing core can split into several full faces when those arcs are restored, that program alone is not a certificate for absence of a core-face vertex cover.

The correct direct topological test is now saved in:
- \`c6_core_face_direct_ribbon_audit.cpp\`
- \`c6_core_face_direct_ribbon_audit.md\`

It enumerates every C6 edge-order assignment and every crossing rotation, counts faces directly from the dart permutation, and then uses a disjoint-set union to merge the two full faces on either side of each deleted terminal arc through an original degree-two vertex. These merged components are precisely the crossing-core faces. It then tests each component for being a vertex cover.

I compiled and ran the exact saved source with C++17 and \`-O3\). Output:
\`\`\`
total=23887872 planar=16 core_face_vertex_covers=0
[[0,3],[1,4],[2,5]] : 16
\`\`\`
This is an independent rotation-system confirmation of the C6 core-face base case, distinct from the matrix/projection calculation in \`C6_crossing_core_cover_census.js\). The all-length branch classification remains a separate geometric proof obligation; neither finite checker settles the unrestricted figure-eight problem.
