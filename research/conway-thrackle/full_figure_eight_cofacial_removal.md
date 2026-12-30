# Full figure-eight cofacial minimality obstruction

Let a plane thrackle of the even figure-eight \(A\vee B=C_p\vee C_q\) be minimal in the sum \(p+q\) among all thrackled even figure-eights, \(p,q\ge6\). Let \(r\) be its shared root. Here "cofacial" means in a common face of the specified planarization (including boundary incidence), not merely in the same connected complementary component of a crossing core.

## Theorem (full cofaciality)

If \(u,w,v\) are successive vertices in either lobe and their 2-path \(P=u-w-v\) avoids \(r\), then \(u,v\) are not cofacial in the full planarization of \(A\vee B\).

Suppose otherwise, and call that lobe \(A\). By choosing the common face to be external on the sphere, take a Jordan boundary through \(u\) and \(v\) with the remainder of the drawing inside its closed disk and with no other points of the drawing on the boundary. Here \(u,v\) have degree two, and the construction can be made via a sufficiently small regular-neighborhood boundary of the connected planarization, filling every complementary component except the common face, then narrowing its collar at \(u,v\). Since the two edges of \(P\) meet only at \(w\), \(P\) is a simple arc and separates this disk into two caps.

Write the complementary cycle path as \(v-z-\cdots-t-u\). Every edge between consecutive internal vertices on this path is independent from both edges of \(P\), hence crosses each once. Its two endpoints consequently occupy the same cap. Therefore all internal vertices on the complementary path occupy one cap, including \(r\) since \(P\) avoids \(r\). Likewise every edge of \(B\) is independent from both edges of \(P\), including the two root-incident edges of \(B\), and crosses each once. Thus all original vertices of \(B\) are in the cap containing \(r\). The other cap contains no original graph vertex besides \(w\) on its boundary.

The flanking edge \(t-u\) has exactly one proper crossing with \(P\), on \(w-v\), and its endpoint \(t\) is in the occupied cap. Its segment from \(u\) to that crossing must therefore lie in the empty cap. Together with the segment of \(P\) from \(u\) to that crossing it bounds an empty triangle in this cap; the vertices \(t,v\) are not in its interior. The edge-removal operation on \(t-u-w-v\) of Misereh–Nikolayevsky, *Annular and pants thrackles*, Lemma 1 (https://dmtcs.episciences.org/articles/4534/download), is valid because the triangle contains no original vertex and both removed vertices \(u,w\) have degree two. The root is not removed. The result is a thrackled even figure-eight of lengths \(p-2,q\), or if \(p=6\), a thrackle with a four-cycle, impossible by standard parity. Either case contradicts the assumptions. The other flanking branch \(u-w-v-z\) provides the symmetric removal if needed.

The same argument applies to the other lobe.

## Root caveats

If \(r=w\), neither flanking removal is allowed because the middle vertex of the 2-path has degree four. If \(r=u\) or \(r=v\), one flanking removal can avoid deleting \(r\), but there is no automatic empty-cap conclusion: the vertices of \(B\) off the root need not occupy the same cap as the internal vertices of the complementary \(A\)-path, because the root is on the cap boundary rather than in the occupied cap. In these endpoint-root cases the argument only gives a valid shortening if the cap containing the internal vertices of the complementary \(A\)-path also contains every nonroot vertex of \(B\) (then choose the flanking removal that does not delete the root). No unconditional assertion is made in either root-near case.

## Why common crossing-core face does not suffice

The theorem requires an outer Jordan collar through \(u,v\) disjoint from the **whole drawing**. If \(u,v\) belong to one face of one lobe's crossing core, inserting that lobe's terminal chords can separate them into distinct full-lobe faces. Further, inserting the other lobe's crossings and terminal segments can separate vertices cofacial in the single-lobe drawing into distinct faces of the full drawing. Even if \(u,v\) lie in a common face of the union of both crossing cores, the omitted terminal pieces of either lobe can subdivide that face. Without connectivity in the full complementary region one cannot choose the required Jordan collar, so no corresponding exclusion of distance-two vertices sharing a core face follows.

For that reason this is a sound minimality clause on **full planarization faces**, not a clause on the crossing-core face incidence graph. The independent core-face vertex-cover theorem uses minimality within a different class of single-cycle drawings and cannot be transplanted to arbitrary minimum figure-eight drawings without controlling the other lobe.
