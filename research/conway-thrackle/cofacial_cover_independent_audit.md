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

## 3. What the two-sided full-face checker does—and does not—show

The companion `c6_core_face_cover_two_sided_audit.cpp` uses the full dart face permutation and marks each original vertex on both of its incident full-face sides. It reports:

```text
planar=16 two_sided_core_face_vertex_covers=0
```

This is a valid census for a vertex cover contained in one **full face of the original cycle drawing**. It is not, by itself, a census of faces of the crossing core. Deleting the crossing-free terminal arcs can merge pairs of full faces, so a core face may contain vertices whose two full-face incidences were in different full faces. The two-sided full-face result must not be used as the core-face theorem's C6 base case.

The earlier compressed checker `c6_core_face_cover_exact_census.cpp` is also invalid for its claimed purpose: it applies `rot` before reversing an endpoint dart in its compressed face transition. Its face labels are not reliable.

## 4. Correct direct core-face certificate for C6

The correct direct checker is `c6_core_face_direct_ribbon_audit.cpp`. For each crossing order and rotation, it first computes all full faces by the direct dart permutation
`x = rot[rev[x]]`. It then deletes each crossing-free terminal arc through an original degree-two vertex by unioning the two full-face IDs incident with that arc. The connected components of this disjoint-set union are exactly the faces of the crossing core. It tests each resulting core face for being a vertex cover of the six-cycle.

I independently compiled and ran the exact saved source with C++17 and `-O3`. The output was:

```text
total=23887872 planar=16 core_face_vertex_covers=0
[[0,3],[1,4],[2,5]] : 16
```

The enumeration covers all (6^6=46,656) crossing orders and (2^9=512) crossing rotations. Exactly 16 labelled rotation systems are planar. In every planar case, the three core faces incident to original vertices have vertex sets ({0,3}), ({1,4}), and ({2,5}), respectively. None is a vertex cover of (C_6).

Reproduce with:

```sh
g++ -O3 -std=c++17 c6_core_face_direct_ribbon_audit.cpp -o c6_core_face_direct_ribbon_audit
./c6_core_face_direct_ribbon_audit
```

This proves the finite (C_6) core-face base case, not the proposed all-length core-face theorem.

## 5. Restricted endpoint-block exclusion for C6∨Cq

The direct core-face certificate does prove the following restricted theorem.

**Theorem.** Let (qge6) be even. There is no thrackle of (C_6\vee C_q) in which, on every edge of the (C_6) lobe, all mixed crossings lie in one contiguous block at a single endpoint, with the block separated from all self-crossings of that edge.

**Proof.** Delete the six terminal endpoint tails containing the mixed crossings, and let (K) be the self-crossing core of the (C_6) lobe. The core is connected: its crossing graph on the six original edges is (K_6-C_6), which is connected. The other lobe (B) is disjoint from (K), hence lies in a single face (F) of (K).

For each of the six (C_6)-edges, choose the endpoint adjacent to its mixed-crossing block. The corresponding terminal tail is disjoint from (K), and contains at least one mixed crossing: the edge has (q) mixed crossings, or (q-2) when it is incident with the common vertex, and both numbers are positive. That tail meets (B) at a mixed crossing. Since the tail is connected and disjoint from (K), it lies wholly in (F), including its chosen original endpoint.

The six chosen endpoints form a vertex cover of (C_6), because one endpoint has been selected on every edge. This contradicts the direct core-face census: no face of (K) is incident with a vertex cover. (square)

This theorem is restricted to a single contiguous endpoint block on each (C_6)-edge. It does not handle interleaving of mixed crossings with self-crossings, does not cover the case where both lobe lengths exceed six, and does not prove the full Conway conjecture. The proposed all-length crossing-core face-cover theorem remains unproved; see `core_face_cover_proof_audit_open_gap.md`.
