# No vertex cover on a crossing-core face of an even-cycle thrackle

**Status:** complete proof of a uniform restricted theorem, with independent hostile review of all geometric branches and the omitted-leaf repair. This is NOT a proof of unrestricted Conway's conjecture. It improves the paired-chunk obstruction to arbitrary endpoint-only mixed placements and gives one necessary clause per ordinary edge of the other lobe.

## Statement and consequence

Let A be an actual plane thrackle drawing of C_p with p≥6 even. On each original edge retain its subarc from first to last **internal** crossing (with another edge of A). Their union is the crossing core H. Then no face of H contains a vertex cover of the abstract cycle.

Consequently, in a thrackled even figure-eight A∨B, every edge g of B must cross the crossing core of A. Otherwise the connected arc g lies in one face of H, and if g is ordinary it crosses every A edge at one terminal segment, so this face contains at least one endpoint of every A edge. If g is incident to the common vertex, it misses exactly the two A edges incident there (both covered by the root inside the same core face), and crosses every other A edge at a terminal segment, again giving a cover. Equivalently, there must be an A edge e and internal A crossings c,d on e with c <_e g <_e d. Symmetric for every A edge. In particular any mixed-crossing pattern with all mixed crossings confined to terminal pieces of one lobe is impossible; the other lobe need not have a chunk condition.

## 1. Crossing-core disk and face tree

The crossing core H is connected: the graph on original edge labels with an adjacency for each internal crossing is the complement of cycle adjacency and is connected for p≥6. Along every original edge its retained chain connects all its crossing vertices. Take a small regular neighborhood of H on the sphere and fill every complementary component except the chosen face F. This gives a closed topological disk D; its boundary is a Jordan curve lying in F. Choose the neighborhood small enough that every original vertex in F remains outside D, and the two terminal segments through such a vertex meet the boundary at distinct ports, once each; all other vertices and all crossings remain in D. Write R for the complementary closed disk.

The original vertices in F correspond exactly to disjoint proper arcs (terminal chords) through those vertices in R, each joining its two distinct ports on the boundary. These chords subdivide R into subdisks; their dual graph K is a tree, one edge per such vertex. Its nodes correspond to full-A faces within F, checkerboard colored. No crossings occur in R.

If F contains a vertex cover, every unselected vertex (outside a chosen vertex-cover subset) is isolated along the abstract cycle, i.e. both neighbors are selected. When using a subset S of the vertices in F rather than all vertices in F, the length-2 paths through omitted vertices in F may have middle vertices outside D; below we address this explicitly by using the actual full set in geometric cases and keeping track of omitted vertices.

## 2. Minimality and distance-2 cofacial removal

Suppose a counterexample exists; choose one of minimum even p. A C4 thrackle is impossible by standard closed-walk parity, so p≥6.

Claim: no pair of original vertices at cycle distance 2 is cofacial in the full-A planarization.

Indeed, let P=u-w-v be their simple 2-path. Choose their common face external on the sphere and a Jordan outer boundary through u,v, otherwise disjoint from the drawing, with drawing inside. Such boundary follows a sufficiently small collar of the outer face (degree-two vertices give a single sector in a given face). P divides the interior disk into two caps. The internal vertices of the complementary cycle path all lie on one side of P: each edge between them is independent of both edges of P, so crosses P exactly twice. Choose the other cap, which contains no other original vertices. The flanking edge t-u, starting at u, crosses just the far half of P once and hence initially lies inside the empty cap. Its segment to that crossing, with the prefix of P, forms a removal triangle inside this cap, empty of original vertices. Similarly at v using v-z.

The edge-removal lemma (Misereh–Nikolayevsky, *Annular and pants thrackles*, Lemma 1, citing Cairns–Nikolayevsky) permits replacing t-u-w-v by one edge t-v, or u-w-v-z by one edge u-z, respectively. The lemma applies because the triangle is empty of graph vertices, and the two removed vertices have degree two. Reference: https://dmtcs.episciences.org/articles/4534/download . In either removal the new crossing core is a subset of the old core: the joining crossing becomes a bend, the new retained chain lies within the retained portions of the old chains, and other chains may shrink but do not grow into old terminal pieces.

For any vertex cover S in F, at least one removal preserves a vertex cover by the remaining selected vertices. The preceding removal can fail cover only if t,v are both unselected; the following can fail only if u,z both unselected. Both failures would make edge t-u uncovered. All remaining selected vertices stay in a common new core face (the old F is contained in one such face). Thus a shorter even core-cover thrackle would result, contradicting minimality. This proves the claim.

## 3. Checkerboard projections and the Gram calculation

Take the internal Gauss word of A around the cycle, starting at original vertex 0. Its crossing labels are the independent edge pairs, indexed by edge labels 0,…,p−1. Let I be the F2 interlacement matrix. From the checkerboard circuit-nullity criterion for an actual plane immersed circle, a diagonal D_0 gives a symmetric idempotent X=I+D_0; the complementary checkerboard matrix is I+Id+D_0 = X+Id.

For clarity, the face-equivalence criterion can be proved without assuming an identification of matrix rows with faces. Color the black checkerboard state circles by bits and let θ be the color on each Euler interval. At crossing c define x_c as the before/after color difference at one Euler visit; the smoothing pairs imply the same difference at the other visit. Between visits, θ_before2 = θ_after1 + (Ix)_c. If black smoothing is χ (swap strand continuations), the equality at paired ends imposes (Ix)_c=0; if ψ (join incoming together and outgoing together), it imposes (Ix)_c=x_c. Thus x∈ker X, and conversely any such x with an initial color determines a valid state-circle coloring. At original vertex i, the color differs from that at 0 by x·s_i, where s_i is the active cut vector of internal crossing labels with one edge index <i and the other ≥i. Connected plane planarization gives one state circle per corresponding face boundary. Therefore vertices i,j incident to SAME black face iff s_i+s_j∈(ker X)^⊥=im X, and to same white face iff s_i+s_j∈ker X. (Interchanging the two names makes no difference.) In particular differences attached to black equality and white equality are orthogonal.

The Gram matrix is explicit:
* s_0=0;
* for 0<i<j<p, s_i·s_j = i(p−j)−1 ≡ 1+ij mod2, since all crossing pairs between prefix and suffix occur except wrap adjacency;
* s_i·s_i = i(p−i)−2 ≡ i mod2, as the two boundary-adjacency pairs are excluded.

Expanding shows:
1. For distinct state pairs {i,j},{i,k} sharing i, (s_i+s_j)·(s_i+s_k)=0 **iff** j,k both have parity opposite to i.
2. For disjoint state pairs {i,j},{k,l}, the dot product is (i+j)(k+l) mod2, i.e.1 iff both pairs cross parity.
These formulas include vertex 0 directly using s_0=0.

## 4. Classify the branch core of K

Recall K is the tree of full-A faces within core face F, with edges labeled by the vertices of A in F. A branch node means degree≥2. If branch nodes meet along state i, then any other state j at one node and k at the other must have opposite parity to i, by orthogonality and formula (1). Thus all other incident states at either node have parity opposite i. If one branch node has two branch neighbors, the two connecting states have opposite parity; no third incident state can be opposite to both, so its total degree is 2.

Moreover if opposite-color branch nodes are not adjacent, choose at each a pair of opposite-parity incident states (possible whenever branch core has >1 node, by its branch neighbor). The pairs are disjoint, so formula (2) contradicts orthogonality. Therefore the branch core is a complete bipartite connected tree of maximum degree≤2: either a single node, K1,1, or K1,2 (up to exchange of colors). K2,2 is impossible for a tree. Degenerate tree with no branch nodes contains ≤1 vertex label and cannot cover C_p.

Case single branch node: all vertices of A in F cofacial. A vertex cover contains a cycle-distance-2 pair (successive selected vertices have gaps at most2, and if all gaps1 then all vertices selected). Contradicts minimality.

## 5. Double-star K1,1

Let connector state be original vertex x. All other vertices in F have parity opposite x, split into leaf groups L and R at the two branch nodes. Since this full set contains a vertex cover, ALL vertices of opposite parity to x must be in F: if a majority-parity vertex were absent, both neighboring minority vertices would have to be present, but only x is present. The only minority vertex in F is x.

In disk R, connector terminal chord T_x splits the boundary into two intervals containing the leaf ports of L or R respectively. Terminal leaf chords each have two ports in their group's interval. The original cycle decomposes into the two length1 paths from x to its adjacent majority vertices, and a chain of p/2−1 length2 paths through the other minority vertices. Their trimmed versions are proper arcs in D, because the intermediate minority vertices lie outside F. Denote the two short arcs by P_0,P_1; their ports at x are the two ends X0,X1 of T_x. They are disjoint in D, since their original edges share x and have no proper crossing.

Every length2 chain path connects L to R, for if its endpoints were in the same group, they would be cofacial at cycle distance2, contrary to minimality. Each short arc P_j bounds a cap in D whose boundary interval from its Xj port to its majority port stays fully within the chosen majority group interval. These two caps are disjoint: their boundary intervals do not overlap (if in the same interval, overlap would make the short arcs interlace, impossible; if different intervals, automatic), and P_0,P_1 disjoint.

If p≥8, there is a middle length2 chain path Q nonadjacent to both short paths. Its endpoints are in opposite L/R intervals, hence at least one endpoint outside each cap. Q crosses each short path exactly twice, so both endpoints are outside each cap. Its first half crosses both short paths once each, so its middle original vertex belongs to the interior of BOTH caps. Contradiction.

For p=6 use the exact base census in §7.

## 6. Three-node branch core K1,2

Let connector states x,y be opposite parity; the middle branch node has degree2. Leaf groups L at x-side and R at y-side have uniform parity: L opposite x (same y), R opposite y (same x). In disk R, disjoint connector terminal chords T_x,T_y separate their leaf intervals. The cyclic order of ports is

    X0, (L ports), X1, Y0, (R ports), Y1

up to reversals and swapping; no other terminal ports between the two interval groups.

Choose an inclusion-minimal vertex cover S **among vertices in F**; let r=p−|S|. For any omitted vertex, its two neighbors lie in S and have same parity. If neither neighbor is a connector, both are regular leaves in the same group (parity determines group), hence cofacial at distance2, impossible by minimality. Thus every omitted vertex neighbors a selected connector and r≤4. Each selected vertex has an omitted neighbor (inclusion-minimality), so |S|≤2r. If either connector is omitted, there is at most one selected connector, r≤2 and p≤6. Hence for p≥8 both connectors selected.

Each omitted vertex has exactly one connector neighbor (both would have same parity, contradict x,y opposite). Since every regular selected vertex needs an omitted neighbor, and each omitted vertex can have at most one regular neighbor, |S|−2≤r. Therefore p≤2r+2; p≥8 implies r≥3. One connector has both its cycle-neighbors omitted, the other at least one.

Some omitted vertices may nevertheless belong to F. These are regular leaf chords, because both connectors are selected. Absorb each such omitted leaf chord and its leaf cap from R into D: the cap is the region cut off by that chord which contains no other terminal chords, with a boundary interval containing no other terminal ports. These leaf caps, including their boundary intervals, have disjoint interiors and distinct ports. Enlarge D by each cap and a sufficiently thin collar past the corresponding chord, avoiding every retained chord and original retained vertex. The enlarged D remains a Jordan disk, contains the omitted original vertex and both its terminal halves, and has the same cyclic order of all retained ports (only omitted port pairs have been removed). Any omitted middle vertex outside F was already inside D. Therefore the length2 paths through every omitted vertex, after truncating the selected terminal portions, are proper arcs in the enlarged D. All proper crossings between these arcs remain inside D, as they were in the original crossing core.

For an omitted neighbor of x, its 2-path from x to its other neighbor (a regular R leaf) becomes a proper arc in D from X port to R interval. Similarly omitted neighbor of y gives Y port to L interval. Such pairs across connectors are nonadjacent (distinct endpoints, distinct middles). If x has both X0→R and X1→R paths, and y any Y0→L or Y1→L, then one pair has alternating boundary endpoints: Y0-L interlaces X1-R, Y1-L interlaces X0-R. But any two nonadjacent length2 paths cross exactly4 times, even. Contradiction. Symmetric if y has both.

## 7. Exact C6 base census

C6_crossing_core_cover_census.js enumerates all 6^6=46656 internal crossing orders (3 per edge), parity tests, diagonal idempotence, and all component flips. Counts: 256 even-degree words, 8 pass common-neighbor parity and consistent diagonal equations, 16 idempotent matrices counting diagonal choices. For every one, the components of the full original-vertex face-incidence graph are [[0,3],[1,4],[2,5]]. None is a vertex cover. Any crossing-core face corresponds to a connected component (reinsert its terminal chords), so no C6 core-cover thrackle.

## Status and next bridge

All branch classes are excluded. The C6 base is finite and independently reproduced. This proves the stated crossing-core face theorem and excludes every endpoint-only placement, with the per-edge core-crossing condition valid for both ordinary and root-incident edges. Unrestricted mixed placements remain open.
