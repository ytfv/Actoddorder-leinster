# Rational projective orbit obstruction for an NIU Springer candidate

This note records a separate elementary dynamical restriction beyond the previously established local boundary nonamenability and residual tree transience. Let H≤PSL2(Q) be the projective image of a candidate Springer group. We use its previously proved joint density in every finite product of local PSL2(Q_p). Assume H has no nonidentity projective unipotent (equivalently the SL2 lift has no nonidentity unipotent: a trace -2 noncentral element squares to one).

## Theorem: all finite-place orbit decompositions are infinite, with arbitrary depth patterns

For a nonempty finite set S of primes put

    A_S = H ∩ ∏_{p∈S} PSL2(Z_p)

where the intersection is taken under the diagonal embedding. For every H-orbit O in P^1(Q) there exists an H-equivariant map

    F: O → P^1(Q),   F(x) ≠ x for every x∈O.

For each p let δ_p be the chordal metric on P^1(Q_p),

    δ_p([v],[w]) = |det(v,w)|_p / (||v||_p ||w||_p),

using sup norms. Then the following invariant of A_S-orbits is surjective:

    A_S \ O → Z_{≥0}^S,   [x] ↦ (-log_p δ_p(x,F(x)))_{p∈S}.

Consequently O has infinitely many A_S-orbits, and also infinitely many orbits under the smaller integral intersection Γ=H∩PSL2(Z). If any H-orbit on the rational projective line is a union of finitely many Γ-orbits, or even finitely many A_{\{p\}}-orbits for one p, then H contains a nontrivial unipotent. Together with the separately verified Wang bridge this would suffice for the desired Springer quotient conclusion.

Proof. Fix x₀∈O and write B=Stab_H(x₀). In a rational basis with x₀ as the first line, B is triangular. Every commutator in it has diagonal entries 1 and is therefore unipotent. The NIU assumption forces B abelian. If B is trivial, choose any other rational point y₀. Otherwise choose a nonidentity b∈B; an SL2 lift has rational eigenvalues λ, λ⁻¹, with λ≠±1, since the only remaining repeated-root case is a projective unipotent. Its second eigenline y₀ is rational and distinct from x₀. Every element of B commutes with b projectively and fixes x₀, hence preserves y₀: conjugation cannot interchange its two eigenlines while fixing x₀. Thus B fixes y₀. In both cases F(hx₀)=hy₀ is well-defined and equivariant. In the nontrivial stabilizer case B is exactly Stab_H(y₀): apply the same argument to its abelian stabilizer, which contains b. Hence F is the natural partner correspondence on the union of the relevant orbits, an involution if extended to that union (not necessarily a self-map of O).

The local group PSL2(Q_p) is transitive on ordered distinct projective pairs: choose a basis representing the two source lines and another basis for the target pair, then individually scale one column to make the ratio of determinants 1. For every n≥0 there are pairs at exact chordal distance p⁻ⁿ, e.g. [1:0],[1:pⁿ]. The set of matrices carrying (x₀,y₀) to a pair at that distance is nonempty open, because δ_p is locally constant off the diagonal. Joint density in the finite local product gives one h∈H realizing an arbitrary prescribed vector of depths. Finally PSL2(Z_p) preserves δ_p: determinant 1 preserves the numerator, and an integral matrix with integral inverse preserves the p-adic sup norm. The depth vector is therefore constant on each A_S-orbit, proving the claim.

Equivalently, for primitive integral representatives v_x,v_{F(x)} define the positive integer D(x)=|det(v_x,v_{F(x)})|. The integral subgroup Γ preserves D exactly, and valuations of D across any finite collection of primes realize every nonnegative pattern. There cannot be a finite set of possible values of D.

This criterion is stronger than just saying the rational stabilizers are abelian: the partner graph is simultaneously dense in every finite product of local ordered-pair spaces, yet its diagonal distance yields infinitely many orbit invariants for each local compact-open intersection. In the full PSL2(Q) case the integral subgroup PSL2(Z) is already transitive on P^1(Q), exhibiting the desired contrast. The hypothesis of finite orbit count is *not* known to follow from full Springer uniqueness. In particular the Hecke action on A_S-orbits need not be a genuine H-action, because A_S is commensurated rather than normal.

## The stationary/IRS route loses the rational partner data

Let μ be any probability measure on the countable H whose support generates H as a semigroup. Each H-orbit in P^1(Q) is countable and infinite (local density rules out finite orbits). There is no μ-stationary probability on such an orbit. Indeed a summable nonnegative mass function of total mass 1 has a strictly positive attained maximum M. Stationarity at a maximizing point x implies every μ-support predecessor g⁻¹x also has mass M. The semigroup hypothesis propagates this to the entire infinite orbit, a contradiction. The same argument rules out a stationary probability anywhere on P^1(Q), by decomposition into its at most countably many invariant orbits and normalization of a positive-mass orbit.

Likewise consider the countable family of projective rational point stabilizers {Stab_H(x): x∈P^1(Q)}, with the conjugation action. Under NIU each nontrivial stabilizer fixes exactly its rational partner pair, as proved above. Its normalizer preserves the unordered pair, and has infinite index in H by density (the pair stabilizer is contained locally in a proper algebraic subgroup). Thus each nontrivial stabilizer has an infinite conjugacy orbit. There is no nontrivial stationary random subgroup supported on this countable family, by the same maximizing-atom argument. If the trivial group belongs to the family, its Dirac measure is the only possible stationary distribution there. In particular there is no nontrivial invariant random stabilizer obtained by averaging the rational action. With a visual measure on a local projective line, generic stabilizers are trivial anyway: every nonidentity matrix fixes at most two projective points, and H is countable.

These observations explain why a stationary measure or IRS obtained directly from rational points cannot preserve the NIU partner information. The equivariant partner F is defined only on a countable dense orbit, so the local Lebesgue/visual measure class supplies no nonzero measure there. One cannot apply the previously proved cross-local kernel obstruction without producing a genuinely nontrivial measurable kernel on a positive-measure region. Neither representation uniqueness nor finite entropy has yet provided this missing mechanism.

## Precise new sufficient target

It suffices to find a prime p and a rational H-orbit O satisfying |A_{\{p\}}\O|<∞, or a finite covering of O by Γ-orbits. These are concrete orbit-finiteness targets that contradict the NIU partner theorem. No claim that these follow from character-variety contraction is made.


## Polynomial interpolation on the partner graph yields no extra irreducibles

The ordered-distinct-pair variety is the affine quadric

    X = {M in sl2 : M² = I}
      = { (a,b,c) : a²+bc=1 }.

Indeed a pair (x,y) corresponds to the linear operator with +1 eigenline x and −1 eigenline y. Conversely every such M gives this ordered pair. The construction is equivariant for the conjugation action of SL2. The partner graph of any H-orbit maps to a Zariski-dense subset of X, since H is Zariski dense and SL2 is transitive on X over C. Restriction of regular functions to that graph is therefore injective.

In fact its coordinate algebra over C, as a locally finite rational SL2 module, is exactly

    C[X] ≅ ⊕_{n≥0} Sym^{2n}(C²),

one copy of every even symmetric power. Here is a direct argument. Filter C[X] by total polynomial degree. The degree-n associated-graded piece is the corresponding piece of C[a,b,c]/(a²+bc), of dimension 2n+1 (subtract the multiples of the degree-two relation). The degree-one representation is the self-dual adjoint representation Sym². The nth power of its highest-weight coordinate is nonzero modulo the quadratic relation (the highest-weight coordinate is one of b,c, and is not divisible by that relation); it is a highest-weight vector of weight 2n. Finite-dimensional complete reducibility and highest-weight theory identify this whole graded piece with Sym^{2n}, by the dimension count. Each finite degree filtration splits as a rational SL2 module, giving the asserted direct sum. Its restriction to H remains irreducible degree by degree, by Zariski density.

Thus the natural finite-dimensional polynomial interpolation spaces arising from F give precisely the already expected symmetric powers, not an alternative irreducible. In particular the adjoint copy is obtained from the coordinates of the projector/eigenline-pair operator, and is entirely compatible with the Springer hypothesis. Even though the graph of F is a function on a rational orbit, it is Zariski dense in the pair variety; no polynomial relation selecting its second argument as an algebraic function of the first is available. This is a specific obstruction to trying to promote the partner data to a new representation using finite polynomial interpolation alone.
