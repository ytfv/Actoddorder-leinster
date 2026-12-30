# Core-to-core crossing cut constraints (30 Dec 2026)
**Status: rigorous necessary conditions, not full figure-eight exclusion.**

Let H_A and H_B be the crossing cores of a hypothetical even figure-eight thrackle C_p vee C_q. Their vertices are self-crossings of the respective lobe. Their abstract edges (called segments below) run between consecutive self-crossings on one original edge. A mixed intersection is core-to-core if it is on a retained segment of both cores. Index all such intersections by h=1,...,t, and write e_h and f_h for their respective core segments. The same segment can occur more than once in this list, but a pair (e_h,f_h) cannot: they have unique original edge labels, whose intersection is unique.

## 1. Cut-space orthogonality and rank

For a connected graph H write Z(H) for its GF(2) cycle space in GF(2)^{E(H)}, and u_e for the functional on Z(H) evaluating the edge coordinate e. Define linear maps
U: Z(H_A) -> GF(2)^t, U(z)_h=z(e_h);
V: Z(H_B) -> GF(2)^t, V(w)_h=w(f_h).
Any cycles in two plane graphs have even transverse intersection. Decompose any cycle-space element into ordinary graph cycles, perturb the two cycles infinitesimally near their own self-crossing vertices if necessary (mixed crossings are disjoint from them), and apply the Jordan curve theorem to each pair. Hence U(z) dot V(w)=0 for all z,w. In particular

    rank U + rank V <= t.                                  (1)

This is independent of the endpoint-face theorem. Let D_A be the set of *distinct* segments of H_A with at least one core-to-core mixed crossing; define D_B similarly. Write d_A=|D_A|, c_A=components(H_A-D_A), counting isolated vertices, and analogously for B. By rank-nullity, rank U = dim Z(H_A)-dim Z(H_A-D_A)=d_A+1-c_A (repeating a coordinate does not change rank); similarly for B. Thus the exact count restriction is

    d_A + d_B + 2 - c_A - c_B <= t.                         (2)

This is the ordinary cycle-space parity argument restricted to the two crossing cores, and is testable without a full mixed-order model.

## 2. Unhit original labels force even crossings along external segments

Let S_A be the set of original A-edge labels occurring in the core-to-core crossings. If p-|S_A| >=4, the retained chains of all original A edges outside S_A form a connected graph K_A. Indeed their label crossing graph is the complement of the induced cycle-adjacency graph. On >=4 labels this complement is connected: a disconnected partition would force each label on one side to be adjacent in the original cycle to every label on the other. Both sides have size at most two, and in the four-label case this forces a K_{2,2} in C_p, impossible for p>=6. Every chain is connected and intersects the chains of all independent labels. K_A contains every A self-crossing except those between two labels in S_A.

If a segment e of H_A with a core-to-core crossing has both endpoints in K_A, it lies on a cycle consisting of e plus a path entirely in K_A. No segment in that path meets H_B at a core-to-core crossing, by definition of S_A. Applying the parity identity to this cycle and arbitrary B-core cycles shows

    for every w in Z(H_B), sum_{h:e_h=e} w(f_h)=0.          (3)

Equivalently the parity vector of B-core segments hit along e belongs to the cut space of H_B. Note that this is a vector of parity counts, not cardinalities of the touched segment set.

Each H_B segment is non-bridge. To see this for a segment with original label b, delete all segments with label b. The other chains form a connected graph containing every self-crossing of H_B, by the same complement argument (q-1>=5). Thus (3) cannot be supported on just one crossing. Therefore, whenever p-|S_A|>=4, a segment with exactly one core-to-core crossing must have a self-crossing endpoint whose two original A labels are in S_A. The symmetric rule holds for B.

## 3. Two crossings

The independently proved core-face-cover theorem forces H_A,H_B to meet: otherwise connected H_B lies in a single complementary face of H_A. By that theorem some A edge has neither endpoint in that face, so its terminal segments are outside the face and its retained core disjoint from H_B. This contradicts the symmetric per-original-edge core-crossing condition. The endpoint-face argument is needed here; the rank condition alone permits t=0.

The non-bridge argument above implies all u_{e_h},u_{f_h} nonzero. For t=1, (1) gives a contradiction. For t=2, (1) requires rank U=rank V=1, so the two segments on each side have identical cycle-space evaluation functionals. They are either the same segment or a two-edge cut (because the sum of their two coordinate functionals vanishes on the cycle space). They cannot be the same on both sides, since the corresponding original edge pair would cross twice.

For distinct segments in a two-edge cut, they cannot share an original label: deleting that entire chain leaves a spanning connected graph. If exactly two distinct original labels are hit and the other labels form a connected crossing graph, deleting their two chains leaves all vertices connected except the possible self-crossing between the two deleted labels. Thus any two-edge cut in this situation isolates that self-crossing, which must have core degree two. This holds for every lobe length >=6: the untouched crossing graph has at least four labels, and the K_{2,2} obstruction above rules out disconnection.

For t=3, (1) implies at least one side has rank one; all three crossings on that side have equal coedge functionals. This gives another small-crossing-order filter, not an exclusion of t>=3 or unrestricted interleavings.

## Limits
The cut inequalities and rules above are exact necessary conditions for actual drawings; they do not prove no such drawing exists. A general contradiction would require combining these parity constraints with the per-edge core-crossing theorem, terminal intervals, and the full planarization criterion.

## 4. Exactly three simultaneous core crossings

There is a further structural consequence beyond the rank-one side. Suppose t=3. Since the cycle-evaluation columns are nonzero and rankU+rankV<=3, one side, say A, has rank 1. Its three nonzero coedge functionals are equal. Orthogonality then forces u_{f_1}+u_{f_2}+u_{f_3}=0 on Z(H_B). The three B-side functionals must be distinct: equality of any two would force the third to vanish. Hence the three B marks occur on distinct segments (indeed on distinct series classes), and those segments form a three-edge cut in the B core. Since H_B is bridgeless, this cut is minimal (no proper subset can be a cut: a singleton is impossible, a pair would leave a singleton by GF(2) cut-space linearity).

On the A side, the common series class consists either of one segment or two segments around a degree-two self-crossing, by the two-cut classification. It cannot contain three distinct segments: if e1,e2 and e1,e3 were cuts, the degree-two crossing isolated by each would need to lie at different ends of e1; then e2,e3 form another cut, but do not have a common degree-two crossing unless the core has a 3-cycle component with no other attachment. More directly, the graph of degree-two core vertices has no adjacent pair: along an original edge a, a self-crossing can contribute core degree two only at the first or last internal crossing of a; when p>=6 there are p−3>=3 internal crossings, so first and last are not adjacent. A series class has at most two distinct segments, since each degree-two corner can join only its two incident segments. Thus all A-side marks lie on at most two original A edges.

For B lobe length q>=8, the three marked B segments involve at most three original labels; at least five labels remain untouched. Their crossing chains form a connected graph containing every B self-crossing except crossings between marked labels, at most three vertices. The minimal 3-edge cut therefore separates a component consisting of at most three of these mutual self-crossings from the connected remainder. (This small-component assertion is also valid whenever at least four labels are untouched.) The opposite side is a bounded piece of one or two original A strands. These conditions do not themselves rule out exact-three, or unrestricted t.
