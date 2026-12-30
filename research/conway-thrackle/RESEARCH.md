# Conway's thrackle conjecture: collaborative research
**Status: OPEN. No proof or counterexample.** User switched from degree20 Casas–Alvero at 10:13 UTC Dec29. All work on this branch only; existing main unchanged.

## Target and current precise bridge
A thrackle is a drawing of a finite simple graph where every edge pair meets precisely once: adjacent edges at their shared vertex, independent edges at one proper crossing. Prove m≤n for all thrackleable graphs or produce an explicit verified drawing with m>n.
By Woodall's path doubling and Conway doubling, a minimal counterexample can be reduced to two even cycles sharing one vertex, i.e. C_p∨C_q, p,q≥6 even. Fulek–Pach, A computational approach to Conway's thrackle conjecture, PDF p6, https://math.nyu.edu/~pach/publications/thrackle101909.pdf. Thus the decisive uniform theorem is **NO even figure-eight C_p∨C_q of ANY lengths can be thrackled.** Finite examples do not finish this theorem.

## Recent primary breakthrough
Ivan Filković, Conway's thrackle conjecture: an upper bound 6n/5, Dec2026, https://arxiv.org/html/2612.39642v1. Reports all connected bicyclic cases through16 vertices and even figure-eights p+q≤22 excluded by exact SAT necessary-condition encodings + LRAT checks and Lean4 formalized checker/encoder soundness (compiled checks). Bounds floor(6(n−1)/5), bipartite floor(6(n−2)/5); still conjecture open. The stronger face inequalities are sharp (subdivided hexagonal grids), so merely repeating discharging cannot settle universal. First unchecked even pair overall p+q=24 includes (6,18),(8,16),(10,14),(12,12); (12,12) balanced stress test, not all-degree target.
A potential rigorous approach is sign/crossing-order constraints (T triangles, K cut/winding) plus cycle-space ribbon intersection form (full planarization genus zero). A satisfying relaxed SAT assignment is not necessarily a drawing: verify all topological conditions or actual rotation-system genus. Existing source may be read but never commit or publish to external repositories.

## New exact mixed-block compression (29 Dec 2026)

The full block equations give a useful exact support reduction for the remaining mixed equation. With
\(T=W^2+W+U^TU+V^TV\), the other five idempotence block equations imply
\(UT=VT=0\), and \(Ba=0\) gives \(T\mathbf1=0\). Since \(T\) is symmetric, it factors as a bilinear form through
\(\mathbb F_2^{pq-4}/(\operatorname{row}U+\operatorname{row}V+\langle\mathbf1\rangle)\); moreover \(TW=WT\), and this subspace is \(W\)-invariant.
The final equation is equivalent to the induced quotient form vanishing. A rank bound gives residual dimension at least
\((-(p-q)^2+3(p+q)-10)/2\), hence at least 13 when \(p=q=6\).

The rows of \(U,V\) are interval indicators. Applying the discrete-difference map identifies their row ranks with incidence-matrix ranks of gap multigraphs:
\(\operatorname{rank}U=M+1-\kappa(H_U)\), and similarly for \(V\). The mixed defect also has an explicit crossing-order expression
\(T=J+K_AK_B+K_BK_A+U^TU+V^TV\), with \(K_A,K_B\) the two total-order matrices.

Full proof and nonclaims: mixed_defect_quotient_reduction.md.
Dependency-free exact checker: mixed_interval_rank_certificate.js. Its interval-rank identity was independently replayed on 66,066 exhaustive even-interval families (through \(M=8\)) and 3,000 deterministic random multigraph families (through \(M=64\)); the checker also tests the mixed-order matrix identity on 3,000 deterministic random pairs of permutations (through \(M=32\)). These are finite consistency checks, not substitutes for the algebraic proofs in the note. This is a reduction of the last matrix equation, not its solution; the Conway/figure-eight exclusion remains open.

## Parallel independent work
1. Topology: touching rotation, arc winding and topology of two even cycles.
2. Algebra: ribbon intersection form, rank, mod2 global identities.
3. Arithmetic/signs: signed crossing cut identities, combinatorial uniform contradiction.
4. Exact computation: scalable full crossing-order/rotation/planarity constraints and (12,12) stress test; certificate, not numerical.
5. Reduction/literature: independently audit all-length reduction, strengthen it if useful.
6. Hostile auditor: verify each proposed lemma, construct countermodels to inadequate conditions and ensure realization checks.
7. Coordinator: unify proofs, independently replay finite tests, maintain this checkpoint and coordinate with existing ChatGPT session.

## New full-block algebra consequence (29 December 2026)
For the exact block system
\[
B=\begin{pmatrix}X&0&U\\0&Y&V\\U^T&V^T&L\end{pmatrix},\quad B^2=B,
\]
put G=U^TU and H=V^TV. The cross equations, symmetry, and mixed block equation imply the separate commutant constraints GL=LG and HL=LH, as well as GH=0 and G+H=L²+L. On the stable invertible part of L²+L, these split into complementary idempotents. This is a new necessary algebraic organization, not a closing lemma. It has been saved with a dependency-free exact finite algebra audit:
- `gram_commutant_lemma.md`
- `gram_commutant_block_audit.py`
The next unresolved step is to combine the commutant/Fitting structure with the actual interval-order form of U and V. It does not currently exclude all even p,q.

## Coordination
Existing user ChatGPT conversation https://chatgpt.com/c/6b32651e-59c0-83ed-9bd5-3730a3f053ea asks thrackle full proof and is currently marked working. At 10:14 it had no visible new result and did not support send_message. This branch serves shared checkpoint; read its latest results and coordinate when authorized idle/chat messaging available; don't invent direct communication. User can paste this branch link. Do not start new separate Work/Codex sessions.

## Exact diagonal elimination for a fixed crossing order (29 December 2026)

A further exact reduction is now saved in:
- `idempotent_diagonal_elimination.md`
- `idempotent_diagonal_elimination.py`

For a fixed interlacement matrix A and root vector a, the diagonal D in B=A+D need not be searched exponentially. Existence of D with B^2=B and Ba=0 is equivalent to: (i) A has even row sums; (ii) every nonedge of the interlacement graph has even common-neighbour parity; (iii) edge constraints d_i+d_j=1+(A^2)_{ij} are consistent on every cycle of the interlacement graph; and (iv) the mixed vertices pin d_i=(Aa)_i consistently, while (Aa)_i=0 off the mixed set. This is an exact necessary-and-sufficient criterion for the fixed A,a system, not yet a uniform obstruction for legal figure-eight crossing orders.

The Python checker returns either a diagonal, rechecked directly against B^2=B and Ba=0, or a short verifiable obstruction (odd vertex degree, odd common-neighbour nonedge, odd signed cycle, or conflicting mixed pins). Its independent self-test compared against brute-force diagonal enumeration in 16,933 exhaustive cases through order five, over every symmetric zero-diagonal A and every even-weight a; all failure certificates were replayed. This finite algebra test validates the diagonal eliminator, not Conway's conjecture.

The next target is now diagonal-free: prove that every legal crossing-order matrix of every even C_p vee C_q triggers one of these exact obstructions. Full crossing-order structure and the mixed Gram commutant/interval conditions remain to be exploited; no proof or counterexample has been found.


## Edge-cut radical of the crossing-incidence cut space (29 December 2026)

A new exact structural lemma is saved in:
- `edge_cut_radical_and_projection.md`
- `edge_cut_radical_certificate.js`

Let H be the graph on original figure-eight edges, joining two labels exactly when those original edges are independent, and let S be its unsigned incidence matrix (one column per formal crossing). For every even p,q≥6, H is connected and
\[
\ker(SS^{\mathsf T})=\langle\chi_A,\chi_B\rangle,
\qquad
\operatorname{rank}(SS^{\mathsf T})=p+q-2.
\]
Consequently, for the cut space W=im(S^T) with its standard GF(2) dot product,
\[
\operatorname{rad}(W)=\langle a\rangle,
\]
where a is exactly the mixed-crossing indicator from the rooted criterion. This gives an intrinsic incidence-space interpretation of the root-kernel condition.

For any full solution B=A+D, the compressed matrix T=BS^T obeys
\[
T^{\mathsf T}T=ST,\qquad
\operatorname{rank}T=p+q-1-\dim(W\cap\ker B)\le p+q-2.
\]
Equality holds exactly when W∩ker(B) is the forced radical span(a). The uniform proof and the finite exact rank checker are recorded in the two files. This is a partial reduction only: no contradiction with the full crossing-order constraints, and no proof of the conjecture, has been established.

A second exact full-block filter follows immediately from the Gram identity: with (G=U^TU), (H=V^TV), (F=L^2+L),
[
\operatorname{rank}(L^2+L)\leq \operatorname{rank}U+\operatorname{rank}V\leq \frac{p(p-3)+q(q-3)}2.
]
It is saved in `gram_commutant_lemma.md`. This can reject a fixed mixed crossing order before considering the self-crossing orders; a uniform lower bound showing it always rejects has not been proved.


## Uniform connectedness pins the diagonal (29 December 2026)

The proof and reproducible checker are saved in:
- `diagonal_completion_unique.md`
- `diagonal_completion_unique.js`

For every legal even figure-eight crossing order, the full ordinary-crossing interlacement graph is connected. The mixed-crossing subgraph contains the strict product-order comparability graph on the p-by-q edge grid with the four root-adjacent corners removed; this graph is connected for p,q≥6. Every self-crossing attaches to a mixed crossing by choosing an internal edge between its two lobe edges. The proof gives explicit paths to the mixed-grid anchor and explicit interlacing neighbours for every self-crossing type.

For B=A+D, the off-diagonal entries of B²=B prescribe
`d_i+d_j = 1+(A²)_{ij}` on every interlacement edge, while nonedges require even common-neighbour parity. Connectedness means there are at most two idempotent diagonals, D and D+I. Since the mixed vector a is nonzero, at most one of these can also satisfy Ba=0. Thus the diagonal is uniquely determined, if it exists, by a fixed crossing order; it need not be searched over 2^c possibilities.

The companion JavaScript performs parity propagation and direct matrix verification. Its self-test compares the propagation with brute-force diagonal enumeration on every connected symmetric zero-diagonal matrix through order five and every nonzero even root vector, and checks mixed-grid connectivity on representative even length pairs. An independent local implementation of the algebra audit passed 11,199 connected-matrix/root-vector comparisons; a separate BFS audit checked all even p,q from 6 through 40.

This is only a diagonal-elimination improvement. It does not rule out every legal crossing order and does not prove Conway's conjecture. The remaining target is to show that the resulting order-only parity constraints are inconsistent for every legal crossing order, or to prove a length-reducing operation.


## Independent C6 full-face audit (29 December 2026)

The two-sided full-dart checker `c6_core_face_cover_two_sided_audit.cpp` fixes the face-incidence convention and checks whether a vertex cover lies in one **full face of the original cycle drawing**. It reports:
```
planar=16 two_sided_core_face_vertex_covers=0
```
This is not a crossing-core face certificate: deleting a crossing-free terminal arc can merge two full faces. Do not use this result by itself to infer absence of a vertex cover in a core face. The distinction and correction are recorded in `cofacial_cover_independent_audit.md`.

The valid C6 crossing-core base certificate is the separate direct rotation-system program `c6_core_face_direct_ribbon_audit.cpp`, which merges full faces across all six deleted terminal arcs before checking vertex covers. Its independently replayed output appears in the section “Independent direct C6 crossing-core face audit” below.

## Hostile audit of the proposed general crossing-core face theorem

The all-length claim in `crossing_core_face_cover_proof.md` is not yet independently established. The proof treats the branch-region subtree of the dual tree as connected and uses branch-node cases as if all other tree edges were leaves attached directly to the branch nodes. A tree may have degree-two region chains separating branch nodes, or subdividing arms from a single branch node. The stated deductions (“each branch node has a branch neighbor” and “single branch node implies all labels are cofacial”) do not follow from the tree property. The precise gap and a surviving local path-parity constraint are recorded in:
- `core_face_cover_proof_audit_open_gap.md`

This is a gap in the proof, not a counterexample to the theorem. Until the degree-two chains are classified, do not use the general core-face theorem or its endpoint-only consequence as a proved uniform reduction.

## Uniform uniqueness of the diagonal

The full interlacement graph of every legal even figure-eight crossing order is connected; hence the rooted constraints (B^2=B), (Ba=0) admit at most one diagonal (D). The mixed-grid connectivity proof and direct propagation checker are in `diagonal_completion_unique.md` and `diagonal_completion_unique.js`. This is an exact search-space reduction, not a uniform exclusion.


## Independent direct C6 crossing-core face audit

The restricted crossing-core theorem's C6 base case now has a separate rotation-system audit:
- \`c6_core_face_direct_ribbon_audit.cpp\`
- \`c6_core_face_direct_ribbon_audit.md\`

The checker enumerates all \(6^6\cdot2^9=23{,}887{,}872\) labelled crossing-order/rotation combinations, tests planarity by the dart face permutation, and then uses disjoint-set unions to merge full faces across the six deleted crossing-free terminal arcs. These merged components are the faces of the crossing core. Output:
\`\`\`
total=23887872 planar=16 core_face_vertex_covers=0
[[0,3],[1,4],[2,5]] : 16
\`\`\`
This validates the finite C6 base only. It does not prove the all-length core-face theorem or exclude arbitrary even figure-eights. The distinction between full faces and crossing-core faces is also recorded in \`cofacial_cover_independent_audit.md\`.


## Four-edge window clause (29 December 2026)

A new uniformly valid local restriction on the complete-strand order system is saved in:
- `four_edge_window_local_clause.md`
- `four_edge_window_exact_check.py`

For any four consecutive edges of either lobe, write their end-edge crossing orders as the two binary choices in the note. The combination in which the first edge orders its two nonadjacent crossings as (third, second), while the fourth edge orders them as (second, first), has no planar four-strand realization. Each of the other three order combinations has exactly two compatible assignments of the three ordinary-crossing signs after fixing the three degree-two endpoint-gadget signs. The checker enumerates all 32 admissible cases and certifies planarity by the rank of the GF(2) face-boundary map, independently of the existing C++ rotation-genus census.

This gives a clause for every four-edge window, not merely a finite length test. It is not a closing lemma: three local order combinations remain possible, and no global contradiction from overlapping windows or mixed-lobe four-strand restrictions has been established. The all-even-length figure-eight exclusion remains open.


## Symplectic matching formula for the mixed-block rank (29 December 2026)

A new exact order-only rank formula is proved and independently checked in:
- `mixed_symplectic_matching_rank.md`
- `mixed_symplectic_matching_rank.js`

For the two mixed-crossing orders, form the unshifted and cyclically shifted consecutive perfect matchings (mathcal A_0,mathcal A_1) and (mathcal B_0,mathcal B_1). If (kappa_{alphaeta}) is the component count of (mathcal A_alphacupmathcal B_eta), then the operator induced by (L^2+L) on the symplectic quotient (mathbf1^perp/langlemathbf1angle) has exact rank
[
M+2-sum_{alpha,etain{0,1}}kappa_{alphaeta},qquad M=pq-4.
]
Since (L^2+L=U^	op U+V^	op V) in a full solution, this gives a fixed-mixed-order rejection certificate whenever that rank exceeds (p(p-3)/2+q(q-3)/2), without choosing either lobe's self-crossing order.

The direct quotient-matrix computation and the four matching component counts agreed in 576 exhaustive order pairs for (M=4), 518,400 exhaustive pairs for (M=6), and 1,500 deterministic random pairs for (M=8,10,12,16,32). The checker also verifies the order-operator idempotence, adjoint, and half-rank identities.

Deterministic random samples of legal edge-block orders triggered the rank rejection in 499/500 cases for (6,6), 200/200 for (6,8), 193/200 for (6,10), and 200/200 for (8,8). These are samples, not exhaustive counts. One legal (6,6) sampled mixed-order pair has quotient rank 17 against 18 available self-crossing coordinates and therefore passes this rank filter. It is not a full block-system solution and is not a drawing. The identity is a useful exact prefilter, not a uniform contradiction.

**Matching offset caution:** the shifted matching (mathcal A_1) or (mathcal B_1) has a connector across each successive pair of even-sized edge blocks; only the unshifted matching is wholly internal to individual edge blocks. Do not assume the shifted matching stays in one original-edge block.


## Independent replay of the symplectic matching rank formula

A second implementation is now saved in:
- `mixed_symplectic_matching_rank_independent_audit.js`
- `mixed_symplectic_matching_rank_independent_audit.md`

It uses ordinary GF(2) arrays and Gaussian elimination, not the primary BigInt implementation. It independently compares the quotient commutator rank to the four matching-component formula on all 576 pairs at M=4, all 518,400 pairs at M=6, and 1,500 deterministic random pairs at M=8,10,12,16,32. It also reproduces the sampled legal edge-block rank-rejection counts and explicitly prints a (6,6) rank-17 pass with kappa=(4,4,4,5). This pass is not a completion of the full system.

The earlier `blockwise_alternating_projection_pairing_graph.md` statement about matching locality is corrected: only the unshifted perfect matching remains inside original-edge blocks; the shifted matching has connectors across consecutive block boundaries.


## Resumed research checkpoint (30 Dec 2026, 02:22 GMT)

The daily usage limit interrupted work after 10:40 Dec 29. All previous results were retained. Research resumed Dec 30; six new native specialists are working on independent approaches, not separate Work/Codex sessions. The previously linked ChatGPT conversation has switched to Kourovka 19.79, and is not a live thrackle collaborator; direct messaging remains unsupported. No claim of continuous computing during the interruption.

### Exact planar realization and uniform local tests

- `exact_rooted_interlacement_criterion.md`: for any legal crossing-order word, exact realization iff B=A+D satisfies B²=B and Ba=0 over GF(2), where a marks mixed crossings. Independently checked against ribbon genus on all rooted words through five ordinary crossings; not an exclusion.
- `complete_four_strand_locality.md`: for a complete pairwise-crossing strand arrangement, checking all four-strand restrictions is necessary and sufficient for planarity. Endpoint blowup/contraction gives the signed local test used in `four_strand_compact_sat.js`. The exact four-strand table is represented by 84 conditional two-sign affine equations and 3 forbidden middle patterns; the table agreed exhaustively with the ribbon census.
- 6+6 known UNSAT reproduced in 0.14 s. Full 12+12 solver timed out after 300 s, so no new unrestricted finite exclusion. First unsettled pairs remain 6+18,8+16,10+14,12+12.

### Repaired core-face theorem and simultaneous core crossing obstructions

The old audit warning above is historical: the proof in `crossing_core_face_cover_proof.md` now defines every nonleaf as a branch node (degree >=2), so degree-two chains are included. The omitted-leaf cap absorption is also repaired. Independently hostile-reviewed: an even-cycle thrackle's crossing core has no face containing a vertex cover; therefore every edge of the opposite lobe must intersect that core in at least one mixed crossing. This excludes all endpoint-only mixed placements, not general interleavings.

New root proof `core_cut_rank_and_unhit_labels.md` and independent specialists' `core_core_intersection_rank.md`, `simultaneous_core_crossing_obstruction.md` strengthen the theorem: the two cores must meet in at least two simultaneous core-to-core crossings. For t such crossings, images of both cycle spaces in GF(2)^t are mutually orthogonal; the ranks sum to <=t. In the case of exactly two, each pair of marked points lies either on one core segment or on the two segments incident to an isolated degree-two self-crossing, and at least one side must be the latter type. If at least four untouched original labels remain, a segment with precisely one simultaneous crossing must touch a self-crossing between two touched labels. This gives new necessary constraints for arbitrary lengths; no closure of general interleavings.

Current next steps: use simultaneous core-crossing cut restrictions in exact solver, seek a uniform topological contradiction/shortening, exploit exact mixed-block algebra. No proof or verified counterexample yet.

### Additional refinements, 02:26 GMT

- `mixed_gap_quotient_cut_transfer.md`: every occupied mixed gap of one lobe has a unique active self-crossing cut state. Its planar gap quotient is connected Eulerian with no cut of size 2, so every nonzero cut has size at least 4. Mixed gap incidence transfers cycles of either quotient to cuts of the other; includes a weight-two cycle constraint and rank bound. This is a stronger exact necessary filter, not a full exclusion.
- `vertex_free_triangle_clearing_normal_form.md`: finite ordinary RIII clearing of vertex-free triangles, with protected clean-side swaps. A single designated edge may be lexicographically minimized; every adjacent inversion then either involves noncrossing edges or has a triangle that separates original vertices. This supplies sound one-edge symmetry breaking, not a simultaneous global sorting assumption.
- `full_figure_eight_cofacial_removal.md`: in a minimal full figure-eight thrackle, any two vertices at cycle distance 2 whose connecting 2-path avoids the root cannot be cofacial in the full planarization. This is not a claim about faces of the crossing core.
- `simultaneous_core_crossing_obstruction.md`: in the asymmetric exact-two case (one core segment versus two adjacent degree-2 corner segments), the resulting core-free triangular cap must contain an original vertex, else a redraw eliminates the two crossings. The symmetric quadrilateral remains open.
- `c6_two_core_face_cover_audit.js` and `c6_two_core_face_cover_audit.md`: direct finite audit of all 16 planar labelled C6 rotations shows face coverage alone allows 6 one-segment and 3 degree-two exact-two configurations in every rotation. Thus merely extending the core-face theorem to pairs of adjacent faces or pruned cores would be false.
- Computation specialist attached a native solver and applied exact C6 route selectors and enhanced adjacent-route compatibility. 6+6 pattern 0 UNSAT in 0.44s. 6+18 is being tested, with no claimed new exclusion yet.

- Exactly three simultaneous core crossings are now classified at the cut level in `core_cut_rank_and_unhit_labels.md`: three equal coedge functionals on one lobe (all marks in one suppressed segment), three distinct coedge functionals forming a minimal 3-edge cut on the other. If at least four original labels remain untouched, the latter cut isolates at most three mutual self-crossings. The independent C6 three-cut census in `c6_core_three_cut_audit.js` finds the exceptional 4/5 split as well, so the at-least-four-untouched qualification is necessary.

- `essential_mixed_triangle_per_edge.md` proves another uniform obstruction: every ordinary opposing edge g participates in an essential mixed triangle (with original vertices on both sides). Indeed cone any self-core cycle in the crossing-label graph to g, and expand via the exact switching cycle-space isomorphism. If f_A,f_B count occupied self-core faces, there are at least (q−2)(f_A−1)+(p−2)(f_B−1) distinct essential mixed triangles, spanning the corresponding vertex-face distinctions for each fixed ordinary opposite edge. No uniform exclusion of essential triangles is known.
- `localized_mutation_poset_audit.md` independently verifies the protected RIII clearing and locked-pair poset, extending symmetry-breaking to a lex tuple minimum by choosing the earliest-priority edge inside a vertex-free proper-arc disk. The crossing-label graph triangle-space spanning proof appears in `vertex_free_triangle_clearing_normal_form.md`.
- First 6+18 full fixed-C6 pattern3 solver timed out at 180s; weaker 2A+2B-type relaxation was SAT after 4.17s (not a drawing), 3B relaxation timed out 120s. Route graph alone admits compatible closed chains of all tested even lengths. Enhanced exact and generic core2 runs remain bounded; no new unrestricted finite certificate.

**End of bounded computational run:** `c6_route_frontier_experiment_1230.md`. Enhanced full 6+18 pattern3: 184,607 vars/2,417,012 clauses, timeout180.27s with 90,001 conflicts. Generic full 12+12 with core2/root-endpoint minimality: 178,803 vars/2,103,043 clauses, timeout120.26s with 143,647 conflicts. All solvers stopped; no new figure-eight pair excluded. 8+16 and 10+14 not attempted in this run. In next scheduled run prioritize strengthening with protected normal forms, cut constraints and smaller finite subcases rather than simply rerunning identical timeouts.

## 30 Dec 02:47 scheduled research round

No newer primary proof found; Filković arXiv:2612.39642 remains the latest located general bound. Six specialists performed independent proof attacks and bounded exact experiments.

- `four_core_crossings_cut_classification.md`, independently `audit_essential_triangle_and_four_core_marks.md`: complete rank/cut classification for t=4 simultaneous crossings, not a full exclusion. In rank1+rank1, each core's marks lie in a degree-two-corner series class, all four mixed label pairs occur, and a drawing minimizing simultaneous intersections needs two disjoint triangular caps each containing an original graph vertex (otherwise local mutation reduces t). Prior core theorem and exact-three classification independently re-audited.
- `gap_overlap_matching_kernel_transfer.md`: exact mixed matching kernel transfer and stronger rank bound from gap-overlap components. New local rules from full XU+UL=U: every consecutive cyclic opposite-gap pattern g,h,g has h=g; g,h,k,g has h=k. More generally every equal-gap pair bounds a checkerboard-adjusted interval whose gap parity is in the cut space.
- `alternating_gap_transition_graph.md` strengthens the last to a global union-find test: alternating adjacent gap pairs define two equivalence partitions; a bipartite transition graph J on classes, edge per occupied gap, must satisfy Z(J)⊆Cut(G_A). In particular no parallel edges, even if induced by long chains of pair identifications. Mirror holds.
- `essential_mixed_triangle_face_support.md` and `c6_essential_triangle_support_audit.js`: required columns of essential triangles span the entire occupied-face even indicator subspace, not just a rank count. All 16 planar C6 rotations have same 23 minimal support masks. None is contained in a star, hence no single A original label can support all locks for fixed ordinary g when A=C6.
- `essential_triangle_voltage_support.md`: exact fundamental-cycle voltage formulation, gives separation oracle for a proposed unlocked subgraph. A nonzero-voltage cycle requires at least one essential triangle on it. Converse algebraic only.
- `even_excursion_vertex_merger_shortcut.md`: new conditional shortening with an even-excursion between outer edges; if the two internal endpoints are cofacial after deletion and cap has all remaining vertices on one side, clear vertex-free cap and merge endpoints at crossing. Cofacial test is cut-space parity on retained segments; new exact order-only rejection for minimal drawings. Opposite-lobe parity can follow from matched reverse routes, but retained-lobe parity and cofaciality still obstruct pumping.
- Exact C6 route solver strengthened by tying route pair compatibility directly to mixed order bits rather than asserting existential compatible order, and constraining face equality at B self crossings. Bounded solver results pending. No new unrestricted exclusion claimed.

**End of 02:47 scheduled run:** exact adjacent-order/face C6 solver: known 6+6 pattern0 UNSAT 0.98s (254 conflicts); full 6+18 pattern3 strengthened 189,376 vars / 2,936,876 clauses timed out at 120.71s (48,423 conflicts). The 2B-only relaxation still SAT after forced alternating-chord intersection clauses; not a drawing. All processes stopped; no new pair excluded, 8+16 and10+14 remain untested. Solver files/experiment note updated through commit 76d72248. Symmetry reduces 16 signed C6 patterns to 8 representatives. Next run: consider lazy actual proper-chord parity constraints on model counterexamples, and exploit minimality/cut/voltage filters on generic models; don't simply repeat the same timed-out formula.

Global alternating-gap graph checker now also has exact equivalence proof for all adjusted-interval rules + total parity, counterexample 0001102211 passing all cyclic local rules yet collapsing distinct opposite gaps, and executable `alternating_gap_transition_check.js` with 3 passed self-tests.
