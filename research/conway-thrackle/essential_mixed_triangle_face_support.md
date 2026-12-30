# Exact occupied-face support criterion for essential mixed triangles
30 Dec 2026; no full exclusion claimed.

Let H_A be the crossing core of a thrackled even cycle A. Fix an edge g of the other lobe disjoint from the common root, so g crosses every A edge. Let Q_A be the crossing-label graph of A. For each crossing ab in Q_A, form the mod-2 column c_ab indexed by core faces: its coordinate at face F is the coefficient of ab in the corresponding Q_A cycle obtained from the mod-2 boundary of F via the switching cycle-space isomorphism. Concretely, start in the full planarization with four corners of ab and merge faces across terminal arcs to obtain H_A faces; count those four corners mod 2 for each merged face.

Let O be the set of occupied core faces (faces containing original A vertices). Let S_g be the set of ab such that triangle g,a,b separates some pair of original A vertices. Then

    span{c_ab : ab in S_g} contains {x : support(x) subset O, sum_F x_F = 0}.

This is stronger than a cardinality condition because it constrains the crossing labels of the triangles, not only their number.

Proof: fix an original A vertex u0 in face F0. For any original A vertex u in face F, set t_ab(u)=1 iff g,a,b separates u and u0. For each mod-2 face boundary cycle, cone the corresponding Q_A cycle to g; the mod-2 sum of the resulting triangle boundaries has the same winding difference at u,u0, by the exact switching isomorphism. Therefore the matrix whose columns are c_ab sends t(u) to e_F+e_F0. Since t(u) is supported on S_g and each F in O contains an original A vertex, the span contains all stated generators. QED.

This is the exact necessary condition at the linear face-signature level: conversely if the column span contains the stated subspace, one can independently solve for a formal binary signature vector t(u) supported on S_g for each u. No actual crossing order or drawing is promised by the converse. If S instead denotes all triangles essential relative to the entire figure eight, then S contains S_g, so the same necessary test applies.

## C6 exact support audit

Dependency-free companion c6_essential_triangle_support_audit.js enumerates every 6^6 crossing order, applies Gauss even-word necessary parity, checks every sign/rotation for Euler sphere, and merges full faces across terminal arcs. For each of the 16 planar labelled rotations, it computes each c_ab and tests each of the 2^9 possible supports by exact column-span enumeration, followed by inclusion-minimality.

The crossing-pair order is
(0,2),(0,3),(0,4),(1,3),(1,4),(1,5),(2,4),(2,5),(3,5).
For ALL 16 rotations the inclusion-minimal support masks in this order are identical:

18,21,42,45,67,69,70,81,105,130,133,144,168,196,280,290,293,296,304,329,332,356,392.

The number of occupied core faces is 3. The only size-2 supports are masks 18,130,144: two of the three diameter pairs (0,3),(1,4),(2,5). Thus if exactly two g-triangles separate A vertices, both must use opposite A edges. Any globally essential-triangle support (potentially larger, because triangles may separate B vertices alone) must contain at least one listed mask. A solver can impose the 23-term monotone DNF, or its equivalent clauses, for every root-free g. This does not require minimality or triangle sorting.

For example, order code 10231 and signs 227 yield face-mask columns [72,576,520,640,1536,1152,1032,1088,192] with target generators [576,1088]. Bit positions here are DSU representatives of merged faces (gaps in bit indices harmless).

No claim that any support mask lifts to realizable mixed triangles. This finite filter and general linear lemma do not give a full proof of Conway.

## Single-label avoidance in C6

None of the 23 inclusion-minimal supports is contained in a star of Q_A: in every listed mask, the intersection of the endpoint-label sets of its selected crossings is empty. It follows that for every ordinary g and every specified A edge a0, some triangle separating original A vertices has form g,a,b with both a,b different from a0. In particular no one A label can serve as the common factor of all genuine triangle locks on g. This follows mechanically from the support list, without assuming essential triangles are adjacent in g's crossing order.
