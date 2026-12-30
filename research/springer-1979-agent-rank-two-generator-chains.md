# Marked rank-two ascending chains: local visibility, prime avoidance, and inversion-root constraints

Status: conditional/class exclusions for a hypothetical cofinal two-generator exhaustion of H. There is no assumption or proof that general H admits such an exhaustion. Springer 19.79 unresolved.

Let K_i=<a_i,b_i>≤H be ascending fg nonabelian rational stages, with Fricke triples t_i=(x_i,y_i,z_i). The inclusion is expressed by a word pair u_i,v_i in the next two labels, giving an integral polynomial transition Φ_i(t_{i+1})=t_i. NIU ensures noncentral infinite-order elements are semisimple. Trace pinning for a fixed early core means sufficiently late degree-two representation characters restrict to its natural or trivial character; on the natural component its three stage traces are constant.

## 1. Finite-index and stationary root chains

H cannot be the ascending union of finite-index overgroups of a fixed fg Zariski-dense K₀. Choose a prime p outside its denominators, so K₀ bounded at p. Its local closure is compact open: infinite closed compact subgroup has positive-dimensional Lie algebra; invariance under Zariski-dense K₀ forces full sl₂ Lie algebra. Every finite-index overgroup is bounded at p by commensurability. Their fixed vertex subtrees are nested nonempty and lie in the finite fixed subtree of K₀ (principal congruence open fixes a bounded ball/subtree). Thus they share a vertex and H is bounded at p, contradicting no nontrivial finite quotients. This also excludes chains eventually consisting entirely of finite-index inclusions. In particular infinitely many genuinely denominator-expanding inclusions must be infinite-index.

A straight coordinatewise root tower a_i=a_{i+1}^m_i, b_i=b_{i+1}^n_i with fixed labels (no Nielsen changes or inserted shifts) also stabilizes in NIU. Any fixed noncentral rational semisimple element has finitely many rational roots across all exponents: roots lie in its commutative quadratic étale centralizer. In the split case nonzero rational eigenvalue valuations bound the exponent for an infinite-order element; in the quadratic case finite-place valuations similarly suffice unless the eigenvalue is a unit, in which case the quadratic field unit lattice has finite rank and divisibility bounds the exponent (imaginary quadratic units torsion). Torsion roots in the same centralizer are finite as well. Start at a nonabelian stage, so neither labeled generator is central. This gives finite possibilities for the entire chain. Nielsen changes can make root targets vary and defeat this simple fixed-root argument.

## 2. Word-map dominance and local core visibility

For words u,v∈F₂ the Fricke polynomial map (tr u,tr v,tr uv) is dominant over C if their integer exponent-sum matrix has nonzero determinant: the matrix-pair word map SL₂²→SL₂² has invertible derivative at (I,I), the exponent matrix tensored with sl₂, hence is dominant; pass to the character quotient. Generic dominance does NOT imply finite fiber at a specified faithful point or dominance of restricted relator components. Cantat's exact theorem says an injective Fricke self-map induced by an endomorphism of F₂ comes only from an automorphism of F₂ (https://afst.centre-mersenne.org/articles/10.5802/afst.1648/); proper rank-two free subgroups do not give bijections. Neither theorem makes arbitrary local fibers finite.

There is a useful independent abelianization constraint. If all late marked inclusions have nonzero exponent determinant, then H₁(K_i,Q)→H₁(K_{i+1},Q) is surjective (old generator vectors span Q² of next labels). Dimensions are nonincreasing, so if their eventual dimension were positive the maps would stabilize to isomorphisms and give nonzero H₁(H,Q), contradiction. Hence abelianizations eventually finite; in particular such cofinal chains cannot consist of deficiency≥1 presentations, including two-generator one-relator groups. The same applies mod ℓ if all late determinants are invertible at ℓ: eventually H₁(K_i,F_ℓ)=0. This does not make the stage groups perfect; finite torsion abelianization can disappear later.

### Uniformly étale triangular power substitutions

Suppose an inclusion has form, after Nielsen changes,

    u=a^m,    v=a^r b^n a^s,      m n ≠0,

where a,b are next-stage generators, and old pair u,v nonabelian. Put k=r+s. Let T_m denote monic trace-of-power polynomial and U_j the Cayley–Hamilton recurrence as before. In next coordinates x,y,z, first recover x from tr u=T_m(x). Put Y=tr(b^n), Z=tr(a b^n). Then

    tr v = f_k,    tr(uv)=f_{k+m},
    f_j=U_{j−1}(x) Z − U_{j−2}(x)Y.

The coefficient determinant in (Y,Z) is ±U_{m−1}(x): the two rows follow the recurrence with shift matrix determinant one, independent of k. Recover y via T_n(y)=Y, and z via

    Z=U_{n−1}(y)z−U_{n−2}(y)x.

Because u and v generate a nonabelian group, neither a^m nor b^n is central. For semisimple NIU generators this makes both U_{m−1}(x) and U_{n−1}(y) nonzero. Since T'_m=m U_{m−1}, all these recovery steps are locally étale at the natural point. For the plain power-pair map u=a^m,v=b^n the Fricke Jacobian determinant is m n [U_{m−1}(x)U_{n−1}(y)]².

Composition with Nielsen maps keeps finite local fiber. Hence for a chain of such triangular/power/Nielsen inclusions, finite-stage pinning of an early pair's three traces forces every sufficiently late natural character component to be isolated at its faithful point: the map to the early triple is locally étale, but constant on that component. This is a true core-visibility criterion, unlike unqualified generic dominance. It excludes cofinal such chains in the earlier positive-dimensional presentation classes. It does not prove every late positive-codimension NIU character is flexible.

## 3. Arithmetic transition restrictions without character dimension assumptions

### Finite morphism repertoire

If the Fricke polynomial map Φ is finite over Q, its coordinate functions are integral over the output polynomial algebra. Clear denominators in monic integral equations to obtain integrality over Z[1/N] of each input coordinate over outputs. Therefore p-integral output forces p-integral input for every p∤N. If all marked inclusions use a fixed finite repertoire of such finite morphisms, choose p outside their exceptional denominators and the initial triple denominator. All stages remain p-integral, hence bounded (the integral trace order span I,A,B,AB), contradiction.

This includes infinite-index free-word examples: u=a, v=b[a,b] gives

    Φ(x,y,z)=(x,y,z(κ−1)),    κ=x²+y²+z²−xyz−2,

monic cubic in z over Z[x,y], hence finite over Z. Generic finite fibers do not suffice: the power-pair map has exceptional nonproper loci at Chebyshev roots.

### Prime avoidance for triangular/power maps

Given p-integral old output of a triangular substitution, monic powers first make x,y integral. If gcd(mn,p(p²−1))=1, both Chebyshev U factors are p-units: a zero modulo p corresponds either to eigenvalue ratio of finite order dividing p±1, or repeated root with p dividing the exponent. Thus the Wronskian recovery in §2 is integral and new z integral. Nielsen changes preserve p-integrality in both directions.

Consequently if there is a prime p integral for one stage and coprime in this sense to EVERY later exponent, H cannot be the union. In particular a fixed finite exponent-prime repertoire R consisting only of primes ≥5 is impossible: CRT choose prime p outside initial denominators with p mod r∉{0,±1} for r∈R, then Dirichlet in that reduced residue class. Repertoires involving 2 or 3 evade this particular prime-avoidance argument.

A new p-denominator under a plain power step requires a Chebyshev factor vanishing mod p, so the corresponding old power-generator trace is ≡±2 mod p via

    T_m(x)²−4 = (x²−4) U_{m−1}(x)².

Thus new primes are among divisors of old generator trace discriminants for that particular step. Nielsen moves can vary those discriminants, so no global finite set follows.

The commutator discriminant Δ=tr[a,b]−2=−det(AB−BA) obeys

    Δ(u,v)=[U_{m−1}(x)U_{n−1}(y)]² Δ(a,b)

for triangular words (additive matrix commutator scales by the two U factors, with outer A^r,A^s determinant one). Nielsen automorphisms preserve Δ. Thus its sign and rational squareclass are invariant across such chains. For a general word pair only polynomial divisibility of Δ(u,v) by Δ(a,b) is immediate from the irreducible reducible-character hypersurface; no squareclass claim is made.

## 4. Fixed inversion coset and the nonsquare discriminant obstruction

For an irreducible pair let J=AB−BA (additive matrix commutator). It is trace zero, det=−Δ≠0, and anticommutes with the traceless parts of A,B, so conjugation by J simultaneously inverts both generators. Its projective class is an involution.

Under triangular substitution the old inversion element is projectively a^{r−s}J_new. Under a Nielsen automorphism its coset modulo the generated group is unchanged: simultaneous inversion is central in Out(F₂)=GL₂(Z), so inversions on different Nielsen pairs differ by an inner word (the conjugator is unique projectively by irreducibility). Hence a fixed initial rational projective involution J₀ normalizes all later K_i and H in such a marked chain. The extension <H,J₀> has index at most two over H, and the projective extensions at each stage are generated by three involutions J_i, J_i a_i, J_i b_i. Normalization alone does not force J₀∈H or a unipotent.

**Nonsquare Δ obstruction** (independently developed by construct3, see commit 6733ca1272a90842df33fb6ed927b631a70b3f43): If Δ's fixed squareclass is nonsquare in Q, choose an odd prime p inert in Q(√Δ), outside initial denominators and det J₀. Represent J₀ integrally with unit determinant. The old inversion J_i can be projectively represented by kJ₀ for k in the old subgroup, hence integral with same unit determinant and nonsplit characteristic polynomial modulo p, as long as the old pair is integral.

Local lemma: if J is trace zero integral with unit det and nonsplit char polynomial modulo odd p, and g∈SL₂(Q_p) is inverted by J with integral trace, then g itself is integral. Choose integral cyclic basis with J=[[0,δ],[1,0]], δ a nonsquare unit (pick a vector independent of its J image mod p). Write g=tI+X, t=tr(g)/2 integral. Inversion means JXJ⁻¹=−X, so X=[[u,−δv],[v,−u]], and det condition gives

    u²−δ v²=t²−1 ∈ Z_p.

The anisotropic residue quadratic form implies u,v integral: if a coordinate has negative minimal valuation, dividing out common depth gives nonzero residue pair and norm of strictly negative valuation. Contradiction.

At a triangular step J_old inverts a (projectively a^{r−s}J_new), and a^m is integral, so trace a integral by monic T_m. Local lemma gives a integral. Then J_new=a^{s−r}J_old projectively has integral nonsplit unit representative too. It inverts b, whose power b^n=a^−r v a^−s is integral; same lemma gives b integral. Nielsen moves preserve integrality and the inversion representative via group words. Induct forever at p. This contradicts H unbounded at every prime, for ARBITRARY power exponents along such a chain when Δ is nonsquare. Thus only split squareclass can remain in this particular chain class.

## 5. Actual all-word NIU split-squareclass root counterexample

The anisotropy restriction is essential even for genuine rational NIU groups, not just isolated matrices. Strengthening construct3's local split example, for every prime p≥5 take

    W = [[p,1/p],[p(p²−1),p]],
    B = [[7,4],[12,7]].

Both determinant one, inverted by J=diag(1,−1); additive commutator diagonal gives Δ a nonzero rational square. Old pair (W²,B) integral; new pair (W,B) has

    tr(WB)=14p+4p(p²−1)+12/p

nonintegral at p. Hence the genuine power inclusion <W²,B>≤<W,B> introduces a new prime.

All-word NIU holds by explicit real Schottky ping-pong. W fixed lines in projective coordinate are ±r=±1/(p√(p²−1)); take intervals radius r/4. B is the square of [[2,1],[3,2]], fixed lines ±1/√3; take intervals radius .1. These four intervals are disjoint for p≥5. In cross-ratio coordinate of each generator, the transformation scales by inverse square expanding eigenvalue. For W, outside repelling interval |cross-ratio|≤9 and contraction <.011, so image cross-ratio modulus <.1, placing it within r/4 of attracting line. For B the initial modulus <12.55 and contraction (2+√3)^−4<.0052 gives modulus <.066 and distance <.082<.1. Inverse estimates identical. Strict ping-pong proves all nontrivial reduced words hyperbolic and hence NIU for the whole free group (old subgroup too).

Thus split Δ genuinely allows a root transition to introduce arbitrarily large new prime even with all-word NIU and faithful rank2 free stages. These examples are not perfect and cannot themselves be cofinal Springer constructions (locally virtually free exclusion). They show that a universal single-transition split-root integrality lemma is false. A global obstruction would need perfectness, infinitely many successive transitions, or new arithmetic input.

## Conclusion

Finite-index chains, straight root towers, finite-map repertoires, prime-avoiding exponent repertoires, and nonsquare-discriminant triangular/power/Nielsen chains are rigorously excluded as cofinal hypothetical H. Finite local fibers also force isolation under pinning along the triangular class. Arbitrary rank-two word inclusions need not be of these types, and split-squareclass root expansion is genuinely possible in NIU free groups. No proof for arbitrary increasingly complex rank-two stages, or the general Springer problem, follows.
