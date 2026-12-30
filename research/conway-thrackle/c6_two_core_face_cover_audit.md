# C6 exact-two core face coverage check
30 Dec 2026. This is a negative/necessary-condition result, not a new figure-eight exclusion.

From the simultaneous-core-crossing theorem, in a hypothetical drawing with exactly two core-to-core intersections, one lobe's two marks are either on a single retained core segment or on two segments at an isolated degree-2 self-crossing. The opposite core occupies exactly two faces of the first core, the faces incident to the marked segments. Every original edge whose endpoints are in neither face must be one of the labels of the marked segments, because every original edge must hit the opposite core.

The dependency-free checker c6_two_core_face_cover_audit.js enumerates all 6^6 C6 crossing orders, rejects odd Gauss words, then exhaustively tries every ordinary crossing rotation on surviving words. After direct Euler sphere test, it merges full faces across the omitted terminal arcs, records each true core face's original-vertex mask, and tests the above necessary condition for each single segment or degree-2 two-segment cut.

Output:
```
{"evenWords":256,"planar":16,"category":{"6,3":16}}
```
Every one of the 16 actual labelled planar rotations has exactly six surviving same-segment choices and three surviving degree-2 choices. For instance order encoded 10231, rotations 227, A-label 0 segment between self-crossings 2 and 1, adjacent faces contain vertices {1,2,4,5} (mask 54); these already cover C6. The degree-2 choice at crossing 1 involving labels 0,3 has the same two faces. Thus face coverage alone cannot rule out exact-two even when one lobe is C6; it can filter half the single segments and constrain the degree-2 options. No opposite lobe realization was produced.
