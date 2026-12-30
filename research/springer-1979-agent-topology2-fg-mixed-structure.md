# Finitely generated real-dense rational NIU subgroups: necessary geometric conditions

No proof that every such subgroup is virtually free or has a trace-changing deformation is known here. The following exact reductions delimit the structural route (without assuming the Greenberg–Shalom conjecture).

## One-prime support

Let K≤SL₂(Q) be finitely generated, real-dense, NIU, and contained in SL₂(Z[1/p]). A=K∩SL₂(Z) is commensurated (matrix rational conjugation commensurates SL₂Z). If A is finite, the projection action on the p-tree is proper: each compact-open vertex stabilizer is commensurable with A, hence finite. A finitely generated group acting on a tree with finite stabilizers is virtually free.

If A is infinite it is Zariski-dense: the connected Zariski closure is normal under the dense K by commensuration, hence full rather than trivial. Its real limit set is K-invariant and thus full circle. If A were finitely generated, full limit set implies cofinite Fuchsian lattice, then finite index in SL₂Z, contradicting NIU. Hence every nonvirtuallyfree one-prime candidate necessarily has an infinite-rank integral section. A genuine obstruction is that finitely generated groups can have infinitely generated compact-open stabilizers; finite generation of K does not give finite generation of A.

## General minimal mixed product

Let K≤SL₂(Q) be real-dense NIU with a discrete rational projection to a finite product indexed by J of real/finite places, and suppose every proper subproduct projection is dense, with |J|≥2. (This is the minimal mixed-discrete situation under consideration.) If J contains the real place choose i=infinity; otherwise choose any finite i. Fix compact opens at all other places of J and set A_i to their preimage in K.

* A_i is discrete in factor i by mixed discreteness and compactness of the other factors. It is infinite: if finite, shrink the complementary compact opens to separate its nonidentity elements; the complementary projection (injective for rational matrices) would then be discrete, contrary to its density.
* A_i is commensurated and Zariski-dense (same connected Zariski closure argument). Its limit set in factor i is invariant under the dense local K action, hence the entire projective boundary.
* If i=infinity and A_i is finitely generated, it is a lattice. Its dense commensurator makes it arithmetic by the lattice commensurator theorem. Invariant trace field Q and the actual split rational quaternion algebra (rational squares span M₂(Q) by Zariski density) imply the arithmetic Fuchsian lattice is nonuniform, so contains a nonidentity unipotent. Contradiction.
* If J consists only of finite factors and A_i is finitely generated, it acts cocompactly on its minimal q-tree (translates of a finite union of paths connecting a basepoint to images under generators). The full limit set implies full tree, so it is a uniform tree lattice. The complementary projection of K is dense, hence K is transitive on each of the finitely many complementary vertex types, with stabilizers commensurable with A_i. This gives a cocompact action of K on the whole product of trees: for a tuple move the complementary coordinates to fixed representatives, then use their stabilizer's cocompact i-action. K is a discrete cocompact irreducible lattice in the product of nonarchimedean SL₂ groups. Margulis superrigidity forbids its unbounded Zariski-dense real representation: it would have to extend via a factor to SL₂(R), and no characteristic-zero nonarchimedean local field embeds continuously into R. Contradiction.

Thus every eligible single-factor slice is infinitely generated. If one is finite, minimal mixed discreteness itself fails. This does not imply virtual freeness or nonzero finite-dimensional H¹: the infinite-rank slices are the same unresolved obstruction found in the actual Springer branch.

## Why a rational closed surface subgroup is not automatically excluded

Rational faithful discrete representations of closed surface groups into PSL₂(R) exist (Takeuchi rational approximation of the real surface representation variety). Such subgroups are NIU and not virtually free, but are not real-dense. Enlarging one by a rational element to get real density is not a valid counterexample unless NIU persists. The usual real Klein combination does not apply to an infinite-order elliptic added generator and cocompact Fuchsian surface group; p-adic ping-pong with a compact integral surface projection has arbitrarily deep congruence stabilizers. Mixed-product combination needs new quantitative cancellation estimates.

Likewise adjoining two independent rational eigenvalue scales to get Z² in a split torus and then a generic transverse matrix makes the real closure full but does not prove NIU: at any given finite prime the torus has a rank-one valuation with infinitely many unit powers, preventing naive uniform single-place ping-pong. Multi-place ping-pong must handle different active coordinate supports of successive syllables; no such proof recorded.

Trace flexibility is established for free/virtually free groups and single-place discrete cases in other checkpoints. For a minimal mixed-discrete real-dense rational group all the above stabilizers can be infinitely generated even when K is finitely generated, and finite-index intersections are Zariski dense, preventing simple abelian-edge bending. No argument known here forces flexibility in this residual case.

References: Brody–Fisher–Mj–Van Limbeek, [Greenberg–Shalom's Commensurator Hypothesis and Applications](https://arxiv.org/abs/2308.07785) (general infinitely generated case open; finitely generated real Fuchsian case known); standard Margulis lattice arithmeticity and superrigidity; Wang, [Freeness and discreteness of rational matrix groups with a unipotent element](https://hexagonmath.org/pdf/2612.01692v1) deals specifically with groups HAVING a nonidentity unipotent, not the NIU converse. No central gap closed.
