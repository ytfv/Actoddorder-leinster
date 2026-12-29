# Independent audit: cofacial vertex-cover lemma and C6 core-face checker

29 December 2026. This note is an independent proof audit, not a proof of the Conway conjecture.

## 1. The full-cycle cofacial vertex-cover lemma is valid

**Lemma.** Let (C) be an even thrackled cycle of length at least six in the plane. If a vertex cover (S) of (C) is incident with one common face of the drawing restricted to (C), then a contradiction follows.

**Proof.** Take the common face as the exterior face on the sphere. Since the cycle planarization is connected and Eulerian, it has no bridges. A regular-neighborhood boundary in the chosen face can therefore be dented through each selected degree-two vertex, giving a Jordan curve (J) which contains every vertex of (S) and meets the drawing only at those vertices. The whole drawing lies in the disk bounded by (J).

If (S=V(C)), join the vertices by straight chords in a disk with the same boundary positions. For each pair of independent cycle edges, their endpoints alternate: their original arcs meet once, and the mod-two Jordan crossing rule forces alternation. Thus the straight chords would form a straight-line thrackle of an even cycle. This is impossible. Indeed, fix chord (v_0v_1). The path (v_2,ldots,v_{n-1}) has (n-3) edges, each crossing (v_0v_1) once. Since (n) is even, (n-3) is odd, so (v_2,v_{n-1}) lie on opposite sides of the line (v_0v_1). The two segments (v_1v_2) and (v_{n-1}v_0) therefore lie in opposite open half-planes except at their endpoints on that line, and cannot cross, although they are independent edges and would have to cross.

Now suppose (S
e V(C)). Between successive vertices of (S) along (C), every gap has length one or two, because (S) is a vertex cover. At least one gap has length two; write it (P=u-w-v). If (u,v) were not consecutive in the cyclic order of (S) on (J), both open boundary intervals between them would contain selected vertices. Along the complementary (S)-sequence on (C), there would then be two consecutive selected vertices (x,y), neither equal to (u,v), lying in opposite intervals. Their gap path (Q) has length (ellin{1,2}). The endpoints of (P,Q) alternate on (J), so the two paths must have odd mod-two intersection. But all (2ell) pairs consisting of one edge of (P) and one edge of (Q) are independent, and each crosses exactly once. Their total intersection count is (2ell), even. Contradiction. Hence (u,v) are consecutive in the boundary order of (S).

Let (R) be the cap bounded by (P) and the boundary interval from (u) to (v) containing no other selected vertex. No other original vertex lies in (R): every other unselected vertex (w') has a selected neighbor different from (u,v); its incident edge crosses each of the two edges of (P) once, and cannot cross (J). Starting at (J\setminus R), it therefore ends at (J\setminus R).

Let (h) be the edge immediately preceding (P), ending at (u). It is adjacent to the first edge (uw), so does not cross it, and is independent of the second edge (wv), so crosses (wv) exactly once. Its other endpoint is outside (R), hence its initial segment from (u) lies inside (R) and leaves (R) at its unique crossing (x) with (wv). The segment (u x) of (h), together with (uw) and the part (wx) of (wv), bounds a simple triangle in (R). This triangle contains no original vertex.

Shortcut the three-edge path consisting of (h) followed by (P): retain (h) up to (x), then (wv) from (x) to (v), and smooth at (x). This gives a simple new edge from the other endpoint of (h) to (v), and deletes exactly the two internal vertices (u,w).

For completeness, check every remaining edge (g). The middle deleted edge (uw) is independent of every remaining edge, so (g) crosses it once. Its endpoints lie outside the empty triangle, so (g) meets the triangle boundary an even number of times. It therefore meets that boundary exactly twice: once on (uw), and once on one of the deleted portions of (h) or (wv). Since (g) crosses each of (h,wv) once whenever independent, the other one of those two crossings lies on the retained portions, so the new edge crosses (g) exactly once. For the two edges adjacent to the new endpoints, the same parity argument puts their unique crossing with the other old outer edge on its deleted portion, so they have no proper crossing with the new edge. All other edge-pairs are unchanged. Thus the shortcut is a thrackle of an even cycle of length (n-2).

The remaining set (S\setminus\{u}) is a vertex cover of the shortened cycle and is still cofacial: the outer Jordan boundary can be smoothed at the now-deleted vertex (u), without meeting the retained drawing. Iterate. Since the length drops by two, eventually either the selected set is all vertices (the straight-chord contradiction) or the cycle reaches length four, which is not thrackleable. (square)

**Scope warning.** This lemma concerns a face of the drawing of the *entire cycle*. It cannot be applied directly to a face of the self-crossing core obtained by deleting endpoint tails: restoring those tails can split that core face. The branch's distinction between a full-cycle cofacial cover and a core-face cover is necessary.

## 2. Audit of the committed C6 core-face-cover census

The committed file `c6_core_face_cover_exact_census.cpp` should not currently be treated as a certificate for absence of a core face containing a vertex cover.

It first computes the face permutation on all darts as
[
  phi(d)=\operatorname{rot}(\operatorname{rev}(d)).
]
It then compresses the degree-two original vertices to a permutation `cr` on crossing darts, with face transition (x\mapsto\texttt{cr[rev[x]]}). For an original vertex (i), the two endpoint darts `36+2*i` and `36+2*i+1` are its two incident face sides. The expressions
[
 \texttt{fc[cr[rev[36+2*i]]]},\qquad
 \texttt{fc[cr[rev[36+2*i+1]]]}
]
therefore label the two face incidences at that vertex. In a connected Eulerian planarization they must be distinct: if both sides of an incident edge belonged to one face, that edge would be a bridge, while every edge of a connected Eulerian graph lies on a cycle.

The committed code instead executes `if(fa!=fb) BAD` and then marks the vertex only in `masks[fa]`. This is the wrong incidence test for cofaciality. A face may be incident with a vertex on either of its two sides, and the test must mark the vertex in **both** incident face masks. The current source consequently does not certify the stated zero count; the recorded C6 core-face conclusion remains unverified pending a corrected run.

## 3. Corrected reproducible checker

The accompanying `c6_core_face_cover_two_sided_audit.cpp` keeps the same exhaustive crossing-order/sign enumeration, but records the face id of every dart during the direct face-permutation traversal. For each original vertex it marks that vertex in the masks of both incident face ids. It then tests whether any face mask covers all six cycle edges.

Run:

```sh
g++ -O3 -std=c++17 c6_core_face_cover_two_sided_audit.cpp -o c6_core_face_cover_two_sided_audit
./c6_core_face_cover_two_sided_audit
```

No output count is claimed in this note: the corrected source has been saved for execution and review, but was not run in this session. A nonzero witness must still be checked against the full planar rotation system; a zero count is only the exact C6 core-face-cover subproblem, not a uniform endpoint-chunk theorem.
