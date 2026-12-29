# Hostile audit of the all-length crossing-core face-cover proof

29 December 2026. This is a proof-gap report, not a disproof of the proposed theorem.

## Target claim under audit

The proposed theorem in `crossing_core_face_cover_proof.md` says that no face of the self-crossing core of an even thrackled cycle can contain a vertex cover. Its consequence would force every edge of the other lobe of a figure-eight to cross the first lobe's self-crossing core.

The argument builds a tree (H): its nodes are the full-cycle faces inside a chosen core face (F), and each edge of (H) is one original cycle vertex in (F), represented by its pair of crossing-free terminal tails. This tree description is natural and the local state/Gram calculation is useful. However, the subsequent classification does not cover general trees (H).

## 1. The branch-node connectivity assertion is false for trees

The proof says that, when (H) has more than one branch node, “each branch node has a branch neighbor” because “the branch-core induced subtree is connected.” This is not a graph-theoretic property of a tree.

For example, let (H) have two degree-three nodes (u,v), joined by a path (u-z-v) with (z) of degree two, and attach two leaves to each of (u,v). Then (H) is a tree with two branch nodes, but the subgraph induced by its branch nodes consists of two isolated vertices. The path between them contains a degree-two node. Such degree-two chains are not excluded in the preceding disk/chord construction: adding a noncrossing terminal chord splits one region, and repeated splits can produce a dual tree with subdivided edges.

The orthogonality argument in the proof applies when two branch regions are directly adjacent across one labelled tree edge (x). It does not as written apply to branch regions separated by one or more degree-two regions. In particular, one cannot choose at each branch node a pair of incident labels including a direct branch-to-branch connector unless that connector exists.

Thus the deduction that the branch core is a star, followed by the exhaustive list “single branch node, (K_{1,1}), (K_{1,2}),” has not been established for an arbitrary dual tree.

## 2. A single branch node need not make all vertices of (F) cofacial

The proof's single-branch-node case says “all vertices in (F) cofacial in full (A).” That is true if every edge of (H) is incident to that one region node, i.e. if (H) is literally a star. It is not implied by having only one branch node.

A tree can have one degree-three node with an arm subdivided by degree-two nodes. Only the labels on edges incident to the branch region are incident to that one full-cycle face. The labels farther along an arm are separated from it by intermediate regions and need not be cofacial with it. More generally, the classification must retain arbitrary degree-two chains on all arms, not just between two branch nodes.

The same issue affects the (K_{1,1}) and (K_{1,2}) cases: those arguments use the two or three branch regions as though every other tree edge were a leaf attached directly to them. The tree construction does not establish that.

## 3. A local parity fact that does survive

There is a useful necessary condition along any path of (H), and it may help repair the classification.

Let three consecutive, distinct edge labels on a simple path of (H) be (i,j,k). The pairs ({i,j}) and ({j,k}) are incident to the two region nodes at the ends of the middle edge (j). Those two regions have opposite checkerboard colors. By the state-space argument, the differences (s_i+s_j) and (s_j+s_k) lie in complementary orthogonal projection spaces, so
[
 (s_i+s_j)\mathbin{\cdot}(s_j+s_k)=0.
]
Using the stated cut-state Gram formula (including (s_0=0)), for three distinct indices this equality holds exactly when (i) and (k) have the same parity, opposite to (j). Hence the labels along every simple path of (H) with at least three edges alternate in parity.

This is a genuine constraint on degree-two chains, but it does not by itself bound their lengths or rule out branch nodes separated by such chains. A closing argument would need to combine this path-parity rule with the Gram constraints at branching regions and the actual cyclic order of the vertex labels.

## 4. What is and is not established

- The dual-tree construction and the local checkerboard orthogonality calculation are plausible structural tools.
- The branch-node classification in `crossing_core_face_cover_proof.md` is incomplete because it suppresses degree-two chains without proving they can be removed or normalized.
- Consequently, the all-length core-face vertex-cover theorem and its “every other-lobe edge crosses the core” consequence should be treated as **unproved** until this gap is repaired.
- This audit does not provide a counterexample to that theorem.
- The separate direct C6 core-face enumeration in `c6_core_face_direct_ribbon_audit.cpp` is an exact finite base-case certificate, and it validly excludes the contiguous-endpoint-block regime for C6∨Cq. The earlier two-sided full-face mask checker alone was not a core-face certificate; see `cofacial_cover_independent_audit.md` for the correction.

A minimal repair target is now precise: classify all labelled dual trees (H) with the path-parity condition above, together with the requirement that all labels incident to a region node have their state differences in the same one of the two complementary projection spaces. One must then show that no such tree can carry a vertex cover, or find an actual crossing-order realization that disproves the proposed core-face theorem.
