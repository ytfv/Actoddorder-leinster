# Reserve-place construction obstruction and the real Greenberg–Shalom barrier

2026-12-30. This follows the explicit real-reserved Schottky example 775f109. The question is whether varying finitely many local reserve places could upgrade that example to an NIU rational group H which is both real dense and full finite-adelic dense. Finite quotients are allowed in this discussion. No such group is constructed.

Distinguish two forms of density: (i) H dense in SL₂(R) and dense in SL₂(A_f), separately; (ii) H jointly dense in every product of the real place and finitely many finite places. Density in the **full simultaneous real plus all finite adeles** is impossible for rational groups (the diagonal rational subgroup is discrete). The arguments below state exactly which form is used.

## 1. Such a model would itself disprove real rank-one Greenberg–Shalom

Suppose H≤SL₂(Q) is NIU and satisfies (i). Then Γ=H∩SL₂(Z) is discrete in SL₂(R) and dense in the open compact K=∏_p SL₂(Z_p), because H is dense in the finite adeles. In particular Γ is Zariski dense (its closure at a finite prime is SL₂(Z_p)). It is commensurated by H: for h∈H, the compact opens K and hKh⁻¹ have finite mutual indices, so their H-preimages do too. Therefore Γ's real commensurator contains the real-dense H.

But Γ cannot have finite index in SL₂(Z), since finite index would force it to contain some positive power of [[1,1],[0,1]], a nonidentity unipotent. As a subgroup of the modular lattice, it is therefore not a lattice in SL₂(R). This is a counterexample to the real rank-one Greenberg–Shalom hypothesis, whether or not H has nontrivial finite quotients.

The primary survey/theorem paper Brody, Fisher, Mj and van Limbeek, *Greenberg–Shalom's Commensurator Hypothesis and Applications*, https://arxiv.org/abs/2308.07785 (published 2025), explicitly records that Greenberg proved the finitely generated real SL₂ case and the general infinitely generated case is open. See the published paper at https://www.sciencedirect.com/science/article/pii/S072308692500091X. Thus the desired upgrade is not a routine density construction; it would resolve a separate major open conjecture negatively. In particular Γ in any such model must be infinitely generated (the finitely generated dense-commensurator case gives a lattice).

No finite quotient or representation uniqueness condition is required for this barrier.

## 2. Finite noncompact cyclic supports

For an infinite-order rational h define C(h) to be the set of places v (possibly real) at which its cyclic subgroup is not relatively compact. It is finite: at finite p outside the denominator support, h is integral, hence its cyclic closure lies in the compact SL₂(Z_p). At the real place a diagonalizable real elliptic element (|tr|<2) has bounded powers, whereas a hyperbolic element has unbounded powers; NIU eliminates nontrivial Jordan-unipotent cases. C(h) is nonempty, since relatively compact cyclic projection at every place would make the rational cyclic subgroup relatively compact in the full adelic group (all but finitely many projections already lie in the standard compact), contradicting rational diagonal discreteness and infinite order.

If a subgroup L≤SL₂(Q) has discrete projection to a finite set P of places, then

**C(h)∩P≠∅ for every infinite-order h∈L.**

Otherwise its infinite cyclic subgroup would map injectively into a compact set in a discrete group. (Every diagonal rational projection is faithful.)

Compact reserve factors cannot remedy a non-discrete certificate: if a discrete subgroup of G×C has C compact, its projection to G is discrete with finite kernel. Indeed a sequence of distinct projected points approaching identity, with a convergent subsequence in the compact coordinate, would give distinct differences tending to identity in the discrete subgroup. Finite kernel is immediate by intersection with a compact. Thus throwing in primes at which a whole stage is integral cannot establish discreteness.

## 3. Pure finite reserve cardinal must diverge; exact disjoint-support witnesses

Assume just full finite-adelic density of H. For every finite set S of primes, H∩∏_{p∈S}SL₂(Z_p) projects densely to the full restricted product outside S (choose an arbitrary outside open and integral condition at S). Pick q∉S and an h in this intersection whose q-adic cyclic subgroup is unbounded, for example whose q-trace is nonintegral. This is possible by density, and h has infinite order.

Recursively, taking S as the union of all previous finite cyclic supports, gives infinite-order h₁,h₂,...∈H whose **finite** noncompact cyclic supports are nonempty and pairwise disjoint. Therefore for any exhaustion H=∪L_n with L_n increasing, once a stage contains h₁,...,h_m, any *purely finite* discrete projection certificate for that stage must use at least m places, by the hitting condition in §2.

This rigorously excludes a varying-single-prime argument, or any bounded number of finite reserve primes, even if the chosen reserves are allowed to vary with stages. It is stronger than the observation that a fixed initial generator has only finitely many pole primes.

## 4. Mixed reserve cardinal: exact finite-product discreteness alternative

Suppose H is full finite-adelic dense. For a finite set S of primes put A_S=H∩∏_{p∈S}SL₂(Z_p). The dense complementary projection proves A_S is Zariski dense. Its real closure is either real-discrete or all SL₂(R): if the closure is nondiscrete, its nonzero real Lie algebra of the identity component is invariant under Ad(A_S), hence under the Zariski-dense SL₂. It is an ideal in sl₂(R) and must be all of that simple Lie algebra. Thus the closure is the full connected real group. Rational Zariski density gives real Zariski density here by the elementary rational-linear-equation argument on coefficients of any putative vanishing real polynomial.

If every A_S is nondiscrete in the real place, construct **real elliptic infinite-order elements** h₁,h₂,... with pairwise disjoint finite cyclic supports, as follows. Given the finite union S of previous supports, A_S is real dense, so choose h there with real trace strictly between 0 and 1. The rational determinant-one finite-order traces are integers (roots of unity have algebraically integral sum); thus h has infinite order. It is elliptic, so ∞∉C(h); and h is integral at S, so C(h) is a nonempty finite set outside S. This proves the disjoint-support induction. Any finite projection certificate, now including the real place if desired, must have at least m places after the first m witnesses enter a stage: ∞ cannot hit any witness.

On the other hand, if some A_S is real-discrete, then the projection of H to

SL₂(R) × ∏_{p∈S} SL₂(Q_p)

is itself discrete: restrict the finite coordinates to ∏SL₂(Z_p) and a sufficiently small real identity neighborhood to isolate the identity of A_S. Conversely that mixed projection being discrete implies A_S real-discrete, by compactness of the extra S product and the compact-factor argument of §2. Thus the alternatives are exact:

**Either some fixed mixed finite product already has a discrete H-projection, or every varying finite-product reserve certificate of increasing stages must have unbounded cardinality.**

If H has joint density in every such mixed finite product, the first alternative is excluded. If only separate real and full finite-adelic density is assumed, the first alternative is not excluded by a projection-density argument. But if real density is present and A_S is real-discrete, then A_S is itself a real Greenberg–Shalom counterexample: it is Zariski dense and commensurated by real-dense H, and cannot be a lattice. To see the last claim, a real lattice is finitely generated (in SL₂(R), finite-area Fuchsian orbifold), whereas A_S has full finite-adelic projection outside S and hence denominators at infinitely many primes; a fixed finite set of rational matrix generators has denominators supported on only finitely many primes. This rules out lattice without NIU or finite quotient assumptions for this mixed-discrete alternative.

In particular a proposed bounded-size multiplication of real/p-adic ping-pong reserve places cannot produce the stronger joint finite-product density property. If it produces merely separate density it must realize a thin real subgroup with dense commensurator, not bypass the rank-one Greenberg–Shalom barrier.

Equivalent compactness formulation: if all stages have certificates P_n of cardinal ≤k, the finite support sets C(h) over all infinite-order h in the union admit a hitting set of size ≤k. Proof by induction on k: fix one support C(h₀), pass to a subsequence where all P_n share one of its finitely many places, then remove that place and apply induction to the supports not hit by it. Every fixed finite collection eventually belongs to a stage. A purely finite hitting set is impossible by §3. A hitting set containing ∞ and S finite forbids infinite elliptic elements in A_S, so the Lie-closure argument makes A_S real-discrete. The recursive witness proof above additionally gives explicit stage obstructions rather than compactness alone.

## 5. Limit of the reserved-place model

The real-reserved model of 775f109 cannot be made real dense by simply increasing through real-discrete torsionfree Schottky groups: every infinite-order element of each is real hyperbolic, so their union misses the nonempty open real elliptic trace range (0,1). To get real density one must introduce infinite elliptic rational elements; the finite support of each then obstructs reserve places as above.

Likewise the q-reserved model of c09e287 is already jointly dense away from q, so no larger group containing it can be discrete at a different single finite prime (nor at the real place). Moving the reserved prime is not a harmless extension.

None of this proves that unbounded-size reserves, a fixed mixed product with discrete projection, or a wholly different NIU certification method is impossible. The exact mathematical obstruction is that any full upgraded NIU model already violates the open real Greenberg–Shalom conjecture, with no role for finite quotients. We have not produced one and have not established real recurrence from the full Springer hypothesis.
