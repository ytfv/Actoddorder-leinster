# Metaplectic pullbacks: independent-class obstruction to congruence splittings

Status: exact obstruction to a proposed linear cover construction, and cohomological size criterion; no NIU contradiction.

Let H be the faithful rational Springer NIU candidate, with full complementary density in G^S=restricted product of SL₂(Q_q), q∉S, and A=H∩K^S for K^S=product SL₂(Z_q). The previous projective note proves that every finite-dimensional projective H-representation lifts, hence every nontrivial perfect finite central extension is nonlinear.

## 1. Actual cocycles

The quadratic Kubota cocycle c_q on SL₂(Q_q) gives Mp₂(Q_q), a nonsplit topological central extension by μ₂. For odd q it splits over K_q=SL₂(Z_q). See the explicit formula and splitting discussion in [On multiplier systems and theta functions of half-integral weight](https://www.sciencedirect.com/science/article/pii/S0022314X22002049), and primary [Hida, PdFinal](https://www.math.ucla.edu/~hida/PdFinal.pdf), local Hilbert symbol expression and global reciprocity. In one normalization, x(g)=c if lower-left c≠0 and d otherwise, and c_q(g,h)=(x(g)x(gh),x(h)x(gh))_q.

For fixed rational g,h all but finitely many c_q(g,h)=1 since the arguments are q-adic units and q odd. The product over all places is 1 by Hilbert reciprocity. This gives a splitting of the full adelic cover on rational points, not a splitting at one place nor a finite-dimensional genuine representation of a local cover.

For any subset T of the countable set J of odd q outside S, form the metaplectic double cover E_T of G^S as follows (T empty gives split cover): take restricted product of Mp₂(Q_q) for q∈T and SL₂(Q_q) otherwise, relative to split compact copies of K_q; map onto G^S with discrete central kernel direct sum_{q∈T} μ₂. Quotient by the subgroup of kernel elements with even parity. This subgroup is closed because the full kernel is closed discrete. E_T is locally compact, with a canonical continuous splitting on K^S, and restriction to every selected factor q is its local nonsplit double cover. Under Baer sum, E_T+E_T'=E_{T△T'}, compatibly with K^S splitting. For nonempty T the class does not split continuously over G^S (restrict to any selected factor).

On H this yields a linear map c:F₂^J→H²(H,F₂). The raw product formula above also describes the restriction, because the standard compact splitting differs from raw section by a sign which is trivial for almost all q on each fixed rational matrix (standard Kubota symbols at unramified primes, or choose the restricted-product section directly). Arbitrary subsets cause no convergence issue in the topological construction.

## 2. Algebraically split classes demand independent noncongruence characters

Suppose c(T)=0. The pullback E_T|H has a unique group splitting s_T:H→E_T, uniqueness since H has no nontrivial characters to μ₂. Comparing s_T|A and the canonical split compact section gives δ_T:A→μ₂, an ordinary character.

If δ_T is continuous for the congruence topology on A inherited from K^S, then s_T is continuous there. Since A is open in H for the complementary topology, s_T is continuous on H. A continuous homomorphism from dense H into the locally compact complete group E_T extends to G^S: use the uniform continuity of group homomorphisms for the two-sided uniformity and completeness of locally compact groups. This extension is still a section by density. For nonempty T that contradicts local nonsplit restriction.

Baer sum and uniqueness give δ_{T△T'}=δ_T δ_T'. Thus
    ker(c) ↪ Hom(A,F₂) / Hom_cont(K^S,F₂).
Continuous characters on A extend uniquely to K^S by density; the quotient notation is exact. This injectivity needs neither NIU nor finite generation, only complementary density and H perfect.

If A is finitely generated, the target is finite-dimensional. Since F₂^J has cardinality and algebraic dimension continuum, the image in H²(H,F₂) has dimension continuum. In particular H₂(H,F₂) is infinite-dimensional (universal coefficients over the field). For arbitrary infinite-rank A the same injection remains, but may have enough room to absorb all local classes.

Even the finite-support version forces infinitely many independent nonsplit local combinations when A is finitely generated. The all-ones combination can be related to the omitted finite places and infinity by reciprocity; this does not force arbitrary independent finite or infinite subsets to vanish. The conclusion is compatible with ambient SL₂(Q), whose large Schur multiplier is already known; no representation-rigidity bound on H₂ is available.

## 3. Nonsplit does not mean linear

For prime cyclic kernel, a nonsplit central extension E→H of perfect H is perfect: E' surjects H, and E'∩kernel either all or trivial. Trivial would give a group section. Thus every nonzero c(T) creates a perfect central cover, but by the earlier projective theorem it is nonlinear under Springer. No contradiction without an independent linear realization. Borel–Tits and Steinberg results for entire local groups rely on dense root-generated algebraic structure; the abstract NIU H lacks root elements, so they do not supply genuine finite-dimensional representations.

If −I∈H, the real and 2-adic metaplectic pullbacks are certainly nonsplit: a lift of −I has square equal to the nontrivial deck element since (−1,−1)_∞=(−1,−1)_2=−1. This is visible on C₂ itself. The covers are perfect and nonlinear under Springer. Still no contradiction. For odd q the same Hilbert symbol is +1 and this torsion test gives no obstruction.

Any continuous finite-dimensional complex representation of Mp₂(Q_q) is trivial. Indeed the target Lie group has no small subgroups, so a sufficiently small compact open subgroup is killed. The kernel is open normal, its projection to SL₂(Q_q) is open normal and hence whole (PSL₂(Q_q) abstract simple, SL₂ perfect); the residual quotient is a finite central quotient, trivial since Mp₂(Q_q) perfect. This applies also to a representation of the full preimage of H if it is continuous in the inherited local topology, by dense extension. In particular the genuine continuous infinite-dimensional Weil representation cannot yield a nonzero finite-dimensional genuine invariant subspace merely by restricting to dense H: finite-dimensional subspaces are closed and their invariance would extend by continuity to the whole cover.

## 4. Real finite covers

Let G̃ be the universal topological cover of PSL₂(R), with deck generator z. Every continuous finite-dimensional complex representation of G̃ differentiates to a finite-dimensional sl₂-module, then integrates through SL₂(R); z acts by at most sign (−I in SL₂(R)), so z² is killed. For a finite quotient G̃/mZ, odd m forces the whole deck group killed, even m permits at most an order-two quotient. In particular any nontrivial finite topological cover of SL₂(R) itself has deck kernel killed in every continuous finite-dimensional representation.

If H contains a projective element of order 3, the threefold cover of PSL₂(R) restricts nonsplit: its lift of that circle rotation has cube a nontrivial deck element and multiplying by deck elements cannot change the cube. The pullback to projective H is perfect and nonlinear (projective multiplier classification on H/Z only permits multiplier of order at most 2). This genuinely detects an obstruction class but does not supply a linear projective model.

The loophole in using ambient Lie nonlinearity directly is that abstract representations of a dense countable subgroup need not be continuous. Our projective theorem rules out genuine finite-dimensional representations of perfect finite covers of H without assuming continuity, conditional on Springer. It does not independently establish that a metaplectic pullback is linear. Even genuine infinite-dimensional local representations, and finite-dimensional representations over compact split subgroups, do not solve that missing step.

## 5. Edge criterion (one complementary prime)

For odd q∉S, the group H_{S∪{q}} is dense in the complementary q factor and acts transitively on edges of its Bruhat–Tits tree, with two vertex orbits (types). Thus it is an amalgam A₀*_{B}A₁, with A_i the two vertex stabilizers and B their common edge stabilizer. The local Mp₂ cover splits on both maximal compact stabilizers (the second via conjugation by an element of GL₂(Q_q) taking standard vertex to adjacent type; invariance of the unique metaplectic cover). Restrict their continuous sections to A_i. Their difference on B is a character κ:B→μ₂, the pullback of the local Iwahori discrepancy. The pullback cover splits on H_{S∪{q}} iff κ lies in
    res₀ Hom(A₀,μ₂) + res₁ Hom(A₁,μ₂).
This follows directly from the universal property of the amalgam: any splitting restricts to sections differing by characters, and adjusted sections agreeing on B glue. If both characters are required to be congruence-continuous in the full complementary topology and the local cover still globally nonsplit on the completion, that restricts gluing, but no restriction applies to arbitrary noncongruence mod-2 characters. This is a concrete cohomological obstruction, not a linearity criterion.

**Remaining missing implication:** exhibit a nonzero multiplier in actual H realizable in finite dimension independently of Springer, or prove a nonsplit perfect finite cover linear, or derive an upper bound on noncongruence splitting character space / H₂ contradicting the exact size criterion. Neither global reciprocity nor local cover machinery provides that implication.
