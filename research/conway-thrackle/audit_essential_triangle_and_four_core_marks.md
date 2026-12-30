# Independent audit, and exact four-mark classification
30 Dec 2026. Audited `essential_mixed_triangle_per_edge.md`, `core_cut_rank_and_unhit_labels.md`, and `crossing_core_face_cover_proof.md`. No new defect identified. This is not a complete Conway proof.

## Audit
The cone argument is valid in augmented core: contracting occurrence links or original label paths contracts forests, and preserves abstract cycle space. A self-core cycle's image remains its old geometric chain after mixed subdivision. By Eulerian parity, the cone triangles cancel all apex spokes. Their winding-difference signatures add linearly; the old core-face signature dimension is exactly the number of occupied faces minus one (bounded-face mod-2 boundaries give the nonconstant indicators). Thus the rank and triangle count lower bounds hold.

The exact-three proof is valid: each evaluation column is nonzero since unhit-label chains span connectedly after deleting any single label. Orthogonality forces rank-one side and sum zero of three opposite coedges; zero or a repetition is impossible. This is a minimal three-edge cut. Distinct collinear coedges form a two-edge cut, and every such cut isolates a degree-two self-crossing. Distinct degree-two vertices cannot be adjacent on a retained strand: internal crossing chain has at least three vertices and only its extreme vertices can have degree two in core. Therefore series classes have at most two segments.

For the core-face theorem, the Gram formulas include vertex zero; branch core means all degree≥2 tree nodes, so paths with interior degree two are not omitted. Double-star caps are disjoint by nonalternation of their endpoints and opposite side choices. In the three-node case, omitted neighbors must lie next to exactly one selected connector, and their regular neighbors lie in the opposite interval; after absorbing the omitted leaf caps, across-connector paths are disjoint in abstract endpoints and hence cross exactly four times, contradicting alternating ports. The edge-removal argument's new retained arc is the literal unchanged piecewise old arc with the joining crossing interpreted as a bend; one can also smooth in an arbitrarily small neighborhood away from original vertices. No reliance on a same-face collar after deleting terminal arcs.

## Exactly four simultaneous core-to-core crossings
Write A_i, B_i for the nonzero coedge-evaluation vectors in the dual cycle spaces at the four mixed marks. The identity is sum_i A_i ⊗ B_i=0. Thus ranks of their spans sum to at most four.

### Case I: rank one on a side
Without loss A_1=A_2=A_3=A_4. Then sum_i B_i=0. Four nonzero vectors summing to zero are either two repeated pairs (including all equal), or four distinct. In the latter case every proper nonempty subcollection has nonzero sum (a triple sum zero would force the fourth vector zero); consequently the four distinct marked B segments form a minimal four-edge cut. The A marks all lie in one series class, on at most two original labels. If B also has rank one, both sides have at most two labels; uniqueness of crossings implies exactly two labels on each, with all four possible pairs used. Hence both sides are suppressed series classes containing a degree-two self-crossing.

### Case II: rank two on both sides
Choose an A basis x,y. Every A_i equals x,y, or x+y. Let G_x,G_y,G_{x+y} be corresponding index groups (possibly empty). Tensor equality is equivalent to equality of the three sums of B_i over these groups, including zero for empty group.

Up to permutation of the basis directions, the possible nonzero multiplicities are (3,1,0), (2,2,0), (2,1,1). The first is impossible, since an empty group forces all sums zero but a singleton contributes a nonzero vector. In (2,2,0), the two B_i in each A group are equal, and the two groups' B directions must be distinct to have rank two. Thus the pair partition into series classes is identical on both sides. Each repeated pair uses a common series class of width at most two segments; it cannot hit the same physical segment on both sides, by original crossing uniqueness.

In (2,1,1), the two singleton A groups have equal B direction z, and the B directions on the doubled A group sum to z. Neither is zero and neither equals z; they are distinct and independent. Consequently B also has multiplicities (2,1,1), and its doubled group is exactly the two singleton indices of A. In particular the two paired series classes on opposite sides are disjoint as index sets. These cases exhaust all t=4 coedge patterns, before imposing any geometric or crossing-order restrictions.

### Limit
These are exact necessary cut patterns, not exclusions. In particular no proof of impossibility of four crossings, and no general upper bound on t, follows. 
