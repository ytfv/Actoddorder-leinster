# Every ordinary opposing edge supports an essential mixed triangle
30 Dec 2026. This is an invariant of any hypothetical even figure-eight, not an exclusion.

Let A be one even-cycle lobe with crossing core H_A, and g an edge of the other lobe not incident with the shared root. It crosses each original A edge exactly once. Call a triangle essential if the Jordan curve formed by segments of three pairwise-crossing original edges has original graph vertices on both sides.

**Claim.** For every pair of original A vertices u,v in distinct faces of H_A, there are two independent A edges a,b such that the mixed triangle (g,a,b) separates u,v. In particular every ordinary edge g participates in an essential mixed triangle, because the core-face-cover theorem implies the A vertices do not all lie in a single core face. Symmetrically for the other lobe.

**Proof.** For any collection of arcs with at least one crossing per arc and no triple crossing, form the crossing-label graph Q with arcs as its vertices and crossings as edges. Split each crossing into two occurrences, one per arc, and link those occurrences by an abstract bridge edge. The expanded graph consists of disjoint path chains plus these matching link edges. Contract the matching link edges to obtain the crossing core H of the collection; contract the disjoint path chains instead to obtain Q. Both contracted edge sets are forests, and their contraction induces a cycle-space isomorphism. The inverse map from a graph cycle of Q to the core is obtained by following the successive original-arc portions between the corresponding pairwise crossings; it realizes triangles as their ordinary Jordan triangle boundaries.

Since u,v lie in different faces of the planar connected H_A, some GF(2) cycle of H_A has different winding parity at them (e.g. the mod2 boundary of one face separates its interior from another face). Let z in Z(Q_A) be its corresponding cycle. Add the new label g, adjacent to every original A-edge label in the crossing-label graph of A union g. The cycle z is the mod2 sum, over all edges ab in z, of triangles g-a-b-g: each z-edge occurs once, and each spoke ga occurs an even number of times because z is Eulerian. Via the same switching isomorphism in the augmented core, the A-core cycle is the mod2 sum of the physical mixed triangle boundaries. This remains true after subdividing the A-core segments at mixed crossings (or enlarging A core chains if g crosses a former terminal portion), since the original arc portions between two A self crossings are unchanged. Winding difference is linear on cycle chains in the punctured plane with u,v omitted. It is nonzero for z, so some mixed triangle has different winding parity at u,v. As its boundary is a simple Jordan curve, it separates them. QED.

Consequences:
- Each nonroot original edge has at least one pair of opposite-lobe crossings whose relative order is locked under ordinary vertex-free triangle RIII moves.
- The full family's essential mixed triangles already detects every distinction between the original A vertices induced by A-core faces, even if only triangles using one fixed ordinary opposite edge g are allowed.
- As the same statement holds for each choice of g, the necessary number of distinct essential mixed triangles is at least (p−2)+(q−2)=p+q−4: the first set has 2 A labels + 1 B label and a distinct B label for every ordinary B edge, the second set has 2 B labels + 1 A label and distinct ordinary A label. These classes are disjoint.

A triangle can separate vertices even if its sides carry many crossing points; vertex-free RIII clearing does not change the partition. Thus this gives a lower bound on genuine locks, not a way to sort all crossing orders. No contradiction with arbitrary essential triangles or general interleavings is claimed.

### Rank strengthening

Let f_A be the number of H_A faces containing an original A vertex, and f_B analogously. Fix an A reference vertex u_0. The map taking a core cycle to its winding-difference vector on the other p−1 original vertices has image of dimension f_A−1: each bounded face boundary realizes the indicator of that face (modulo the all-constant function), and vertices of a given face cannot be distinguished by any core cycle. The cone decomposition shows this entire image lies in the span of signature vectors of mixed triangles involving the designated g. Hence there are at least f_A−1 linearly independent nonzero such signatures, and thus at least that many essential triangles for each ordinary g. Summing disjoint triangle families yields

    # essential mixed triangles >= (q−2)(f_A−1) + (p−2)(f_B−1).

In fact the dimension statement is stronger than a count: the locked triangle signatures contain every face-indicator distinction of the opposite self core. The face theorem gives f_A,f_B>=2; no sharper universal lower bound on f_A or f_B is assumed here.
