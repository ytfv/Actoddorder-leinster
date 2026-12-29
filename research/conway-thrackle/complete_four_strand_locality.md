# Complete four-strand locality for crossing arrangements and its application to figure-eights

This is a finite-assisted structural reduction, not an exclusion of arbitrary even figure-eights. It strengthens the local-to-global direction of the compact tests in Filković, [Conway’s thrackle conjecture: an upper bound of 6n/5](https://arxiv.org/html/2612.39642v1), §3.3, provided **all** four-strand laws are retained.

## Definitions

A complete abstract strand arrangement consists of m distinct directed open arcs, formally crossing once for each pair, with crossing order along each strand and antisymmetric crossing sign. The crossing planarization is a connected graph for m≥2, with four-valent crossing vertices and two degree-one endpoints per strand. Crossing rotations are (e+,f+,e−,f−) for positive sign, swapping the f darts for negative sign. Embedding the graph on its oriented ribbon surface and capping boundaries gives genus g. Planar arrangement means g=0, equivalently every cycle-pair mod2 intersection vanishes. A restriction to a strand subset deletes the other strands and their crossings (smoothing the resulting degree-two vertices).

## Exact local-to-global lemma on five strands

The accompanying C++17 file four_strand_locality_exact_census.cpp exhaustively checks all abstract arrangements on five directed strands, up to relabelling to fix the crossing order of strand0 as 1,2,3,4. This does not discard any pattern: relabel the other four strands by their order on strand0; orientations remain fixed and signs are all enumerated.

For four strands, precompute the planar lookup table for all 6⁴=1296 crossing-order tuples and 2⁶=64 sign patterns. Genus is computed by exact ribbon permutation cycles: edge reversal pairs each departure dart to the next arrival dart along its strand; cyclic rotation at crossings is as specified above, endpoints have a unique dart. Count face cycles of rotation∘edgeReversal; g=(2−V+E−F)/2 with V=binom(m,2)+2m and E=2binom(m,2)+m. Everything is finite integer combinatorics.

For each of the 24⁴=331776 free five-strand order tuples, compute its restrictions to the five four-strand subsets. Each precomputed local allowed-sign set is lifted to a 1024-bit set of global sign patterns and intersected. Exactly **60,736 order tuples and 711,744 signed patterns** survive all five four-strand tests. For each of them run the full genus computation; every genus is zero. Reproduction:

```
g++ -O3 -std=c++17 four_strand_locality_exact_census.cpp -o locality
./locality
# NO counterexample orders 60736 signed 711744
```

Thus all four-strand restrictions planar implies the five-strand arrangement planar. This is an exhaustive finite certificate; no SAT solver or floating-point arithmetic is involved.

## Arbitrary number of strands

The crossing planarization cycle space is naturally the cycle space of K_m on strand labels: for each cycle of the planarization, mark a pair of strands precisely when the cycle uses one dart on each strand at their crossing. Each strand has an even count of such switching crossings, as follows by counting selected segment endpoints modulo2; no degree-one endpoint belongs to a cycle. Conversely, for a K_m cycle (an even subset of crossing pairs), along each strand connect successive selected switching crossings by the intervals between them. At every crossing an even number of darts is then selected. These maps are inverse: the difference of two cycles with the same switching crossings would consist of entire strand intervals with no switches, hence zero because an open strand's endpoints cannot be selected.

In particular the planarization cycles are spanned by triangle cycles T_{0ij}, for i,j!=0, consisting of the intervals between the pairwise crossings of strands 0,i,j. Any two such generators have union on at most five strands. If every four-strand restriction of an arbitrary arrangement is planar, then every five-strand restriction is planar by the exact five-strand lemma. The intersection of any generator pair is unchanged by deleting unused strands: at an omitted crossing each cycle either has no darts on the retained strand or passes straight on the same strand as the other, giving zero local intersection. Thus every generator pair has zero intersection. By bilinearity the entire cycle-space form vanishes, so the ribbon surface has genus0. This proves:

**Theorem (finite-assisted complete locality).** For a complete abstract strand arrangement, planar iff every restriction to at most four strands is planar.

For m<4, use the explicit at-most-four tests; for m≥4, smaller restrictions follow from four restrictions.

## Inverse vertex blow-up for an arbitrary even figure-eight

Begin with an abstract figure-eight crossing pattern, with the cyclic rotation at its common vertex fixed touching. At each original vertex replace each adjacent pair of incident edge ends by a formal crossing. In the crossing order of an edge these formal crossings form an initial (tail) or terminal (head) block, with the original prescribed rotation-list order (reverse at the head), and signs as in Filković §3.3. This yields a complete abstract strand arrangement on all original edges.

A genuine plane thrackle gives a planar blown-up arrangement: replace the original vertex by a small disk and draw its endpoint gadget locally. Conversely assume the complete blown-up arrangement planar. Orient all halfedges at an original vertex outward (reverse incoming strands together with their crossing orders and signs). The endpoint gadget then has crossings with the other halfedges in increasing rotation-list order along every outward halfedge, and positive sign for earlier vs later. For d incident edges, identify rotation-list indices 0,...,d−1. This exact gadget is realized by line segments y=i x−i² for x∈[−M,M], with M>2d. All pairwise crossings occur inside the rectangle, all outward terminals lie at the right boundary, ordered increasingly in y (the counterclockwise boundary order). The old endpoint free tails at the left side are discarded in inversion.

Take the regular neighborhood of this gadget in the actual planar arrangement, including short outgoing terminal segments. Its ribbon rotations match the line-segment gadget, so all attachments to the remainder of the arrangement lie on a single boundary component, in the prescribed cyclic rotation order. All other complementary boundary components may be filled by disks: they contain no portion of the remaining graph, since the full crossing planarization is connected, and no attachment is on any such boundary. The result is a disk containing the entire endpoint gadget. Replace it by a star from a new original vertex to the outgoing terminal segments, preserving their cyclic order. Different vertex gadgets are disjoint: formal endpoint blocks are separate on each strand; filled holes contain no other graph. This replacement removes only formal adjacent-edge crossings. All original independent-edge crossings remain, each exactly once, and original adjacent edges now meet only at their shared endpoint. The original graph is therefore a plane thrackle.

Combining with complete locality gives an equivalent finite-arity realization CSP:

**Corollary.** A touching even figure-eight abstract pattern is realizable iff every four-strand restriction of its formally blown-up pattern has planar ribbon genus.

Every such test consists of the three pairwise intersections of a basis of three triangle cycles T_{abc}, T_{abd}, T_{acd} in the four-strand arrangement. Unlike the weaker compact necessary-condition formula in §3.3, one must include all three equations on **every** four-strand subset, including those whose original edges are adjacent. For even lobes length≥6, the original four-edge subgraphs are forests of the following eight types: four singles; two-edge path plus two singles; two two-edge paths; three-edge path plus single; four-edge path; 3-star plus single; 3-star with one arm subdivided once; 4-star. No four-edge subset contains a cycle. The blow-up turns every type into the same complete crossing arrangement test.

This reduction removes the need for signed cut constraints in an exact feasibility encoding, at the cost of retaining the complete local test set. It does not show that those constraints are unsatisfiable for all even p,q; that is the remaining conjectural step.
