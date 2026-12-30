# Mixed-tree one-element filling geometry

Status: concrete geometric information about the fixed element to be filled in the discrete mixed branch; no actual bounded-degree representation or compatible global filling produced. The aim is the one-bounded-element criterion in springer-1979-agent-rank-cross-prime-bounded-representation.md.

Assume the closure of H diagonally in G_p×G_q (distinct primes) is discrete, the alternative to full joint density proved in 9cef8956. Let U⊂G_p be a torsion-free compact open pro-p subgroup, L=H∩U. Then L acts freely on the q-tree and is free of infinite rank (it cannot be fg in the one-hyperbolic-generator setup H=<L,a>). Its projection is dense in U and q-discrete.

## 1. The boundedness-test element can be primitive with finite p-fixed tree

Choose finitely many elements of L generating U densely by the Frattini quotient. In the free group L these lie in a finite-rank free factor F₀ (take all free-basis letters in their supports). Choose a free basis element x outside F₀. Every xw with w∈F₀ is primitive, by the free-basis Nielsen substitution x↦xw, and these elements are p-dense in U.

Every sufficiently small neighborhood in SL₂(Q_p) contains noncentral semisimple elements with nonsquare discriminant, hence elliptic elements whose torus is p-nonsplit (for example use a quadratic extension of Q_p and its norm-one torus near identity). This is an open condition away from repeated eigenvalues. Thus some primitive l=xw is p-nonsplit. Since L acts freely on the q-tree, l is q-hyperbolic and its natural trace is q-nonintegral; it is suitable for the finite-stage one-bounded-element criterion.

Its fixed subtree S=Fix_{T_p}(l) is finite: otherwise a locally finite fixed subtree is unbounded and has a fixed end, which would be a rational p-adic eigenline, contradictory to nonsplitness. For any m coprime to p,
  Fix(l^m)=Fix(l).
Indeed l lies in compact pro-p U, and its procyclic closure is unchanged by a power prime to p, so it fixes exactly the same vertices.

## 2. Finitely many direct transported filling classes, uniform in m prime to p

For every p-vertex v write H_v for its stabilizer. A conjugate h l^m h⁻¹ lies in H_v iff h⁻¹v∈S (m prime to p). Since S has finitely many vertices, and H acts transitively on each vertex type, choose finitely many h_w with h_w w=v for the appropriate vertices w∈S. Every such h is in H_v h_w. Thus the conjugates of l^m lying in H_v have only finitely many H_v-conjugacy classes, with representatives h_w l^m h_w⁻¹, uniform in m. The same bound applies to every stage J containing all the fixed h_w and l, with H_v replaced by J_v.

The p-vertex groups in this mixed-discrete branch project discretely to G_q; their torsion-free finite-index intersections with deep p-open groups are free (J∩U acts freely on q-tree). Thus these finitely many local filling words lie in a finite-rank free factor of such a free vertex subgroup. The rest of a free basis is unaffected by a local presentation imposing only those relators. This is the concrete favorable local geometry, though it does not yet guarantee matching across all finite-index edges.

Important limitation: imposing l^m=1 globally also kills every higher power l^{m p^k}. These powers have fixed p-subtrees growing without bound (they tend to identity in U and hence fix arbitrarily large balls), and can be transported into additional vertex conjugacy classes. The finite list above only controls direct conjugates of l^m, not all its newly killed powers. Thus it cannot be used as a finite global relator list for vertex intersections of the normal closure.

## 3. Uniform q-axis overlap under bounded p-transport

Let A_q(l) be the q-axis of l. For any fixed R, among h∈H such that d_{T_p}(S,hS)≤R, there is a uniform bound on the length of overlap of A_q(l) and hA_q(l) provided these axes are distinct.

Indeed take base vertices in S and A_q(l). The p-displacement of h is bounded by R+2 diam(S) after using the chosen p base vertex. If two q-axes overlap, translate along the two axes by powers of l on the left and right of h to place their respective basepoints near one chosen point in the overlap, within a bounded multiple of the fixed q-translation length. Such powers preserve S and fix the p base vertex, so p-displacement remains bounded. The new representative l^i h l^j therefore lies in a fixed compact subset of G_p×G_q (both local vertex displacements bounded). By diagonal discreteness only finitely many such representatives exist. Left/right powers do not change the original overlap length up to isometry of the first axis, and distinct axes remain distinct. Distinct axes of rational NIU conjugates cannot share an infinite ray: a common q-end would be a shared eigenline, forcing commutation (rational triangular commutator or Galois conjugate eigenline), hence equal axes. Thus each of the finitely many distinct-axis intersections has finite length, and the maximum gives the claimed bound.

This supplies a genuine small-cancellation-like fact for high powers at fixed p-transport radius. It may be useful for local free-group fillings at bounded levels. But it is not a uniform bound across arbitrary p-powers: fixed p-subtree radii increase with v_p of the exponent, so the relevant R increases. Nor does standard cubical small cancellation on the whole product immediately apply, since p-hyperplane carriers can run parallel to the entire q-axis, giving unbounded wall-pieces. No global Cohen–Lyndon or Freiheitssatz conclusion is asserted.

## 4. Why bounded-index edge filling is not yet compatible

In the Bass–Serre decomposition of a locally p-dense stage, edge stabilizers have finite index p+1 in both neighboring vertex stabilizers. Killing a vertex element which does not fix an incident edge forces its action on the finite coset set to disappear in the corresponding quotient. The edge inclusion can therefore collapse, so the usual Dehn filling argument which relies on injectivity of the edge maps does not apply directly. Even if a chosen l^m fixes a selected edge, its conjugates at boundary vertices of their finite fixed subtree move other adjacent edges. Their higher p-power transports compound the issue from section 2.

One could construct genuine representations of free vertex groups making selected primitive elements torsion, and even fill finite lists of high powers using classical small-cancellation over free groups. But to extend to J these representations must agree on full finite-index edge groups (including all the transported-power relations), not just on a finite collection of selected loops or coset representatives. No bound on the required resulting dimension follows.

In the alternate favorable-looking case where a p-vertex subgroup in this mixed discrete branch were finitely generated and nonelementary q-discrete while J were dense at q, its q-limit set would be invariant under the dense commensurator J, hence the full boundary. For a finitely generated discrete tree group this makes it a cocompact q-lattice on its minimal tree. The p-edge transitive diagonal J would then be a cocompact irreducible lattice in G_p×G_q, and the usual higher-rank S-arithmetic superrigidity would contradict its unbounded Zariski-dense real inclusion (continuous real linear maps of the nonarchimedean simple factors have relatively compact/trivial images). Thus one cannot generally assume finitely generated vertex groups in this branch in order to apply the usual finite-rank filling machinery.

## Conclusion

The actual mixed-discrete branch supplies a particularly favorable primitive l with nonintegral q-trace, finite p-fixed tree, finitely many direct transported conjugacy classes under powers prime to p, and bounded q-axis overlap for bounded p-transport. These are quantitative properties of the precise test element, not merely abstract free-group flexibility. But finite-index edge compatibility and propagated higher powers prevent current local Dehn filling arguments from yielding a global finite-dimensional representation bounding l and detecting a fixed g. No positive filling or complete solution has been proved.
