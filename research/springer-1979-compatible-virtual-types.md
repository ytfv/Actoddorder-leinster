# Compatible virtual irreducible types of the full commensurated core

Let G=SL₂(Q), and Λ≤H≤G be the Zariski-dense subgroup commensurated by all G in the full-commensurator branch. Call a finite-dimensional complex Λ-representation ρ strongly irreducible if every finite-index subgroup of Λ acts irreducibly. Call its virtual isomorphism class G-invariant if for every g∈G there is a finite-index subgroup Λ_g≤Λ∩g⁻¹Λg and an invertible intertwiner T_g with

    T_g ρ(x) T_g⁻¹ = ρ(gxg⁻¹)  (x∈Λ_g).

## Projective extension

Under these hypotheses the projective intertwiners define a unique homomorphism τ:G→PGL(V) extending the projectivization of ρ. Indeed any two choices T_g agree up to scalar by restriction to the intersection of their two domains and Schur's lemma (strong irreducibility). For g,h, on a finite-index subgroup of Λ contained in Λ_h, Λ_gh and h⁻¹Λ_g h, both T_g T_h and T_gh implement conjugation by gh. Such an intersection has finite index because Λ is commensurated by G. They therefore differ by a scalar. This gives τ(gh)=τ(g)τ(h). For λ∈Λ one can take T_λ=ρ(λ), proving the extension assertion.

If ρ is unitary, so is τ projectively: T_g* T_g commutes with ρ(Λ_g), by equality of unitary images, hence is a positive scalar times identity. After scaling T_g is unitary. Compose τ with the faithful action of PU(V) on End(V) by conjugation, obtaining a finite-dimensional unitary representation of G. This must be trivial: the known rational root argument gives only algebraic irreducible symmetric powers for G, whose nontrivial dimensions have eigenvalues of modulus >1 on a split rational diagonal; complete reducibility applies to the unitary representation. Thus τ is trivial. In particular ρ is scalar and irreducibility forces dim(V)=1.

Exactly the same extension proof works with G replaced by H, under H-invariance of the virtual class and commensuration by H. In that case finite-dimensional unitary representations of H are trivial by Springer uniqueness and real density (any nontrivial Sym^r includes an eigenvalue off the unit circle on an element of H with |trace|>2).

## Further restriction on nonunitary G-invariant types

Assume full G-invariance. The conjugation representation Ad∘τ:G→GL(End V) extends to a complex algebraic representation of SL₂(C); this is the established all-representations root-logarithm theorem for rational SL₂. Its image lies in the algebraic subgroup Ad(PGL(V)), since the original rational matrices are Zariski dense in SL₂(C) and Ad(PGL(V)) is closed (it is the algebraic automorphism group of the full matrix algebra by Skolem–Noether). Composing with the algebraic inverse of Ad gives an algebraic homomorphism SL₂(C)→PGL(V). It lifts to a linear algebraic homomorphism SL₂(C)→SL(V): pull back the central isogeny SL(V)→PGL(V); the identity component of the resulting algebraic group is a central isogeny onto SL₂(C), hence trivial covering by simple connectedness. Its restriction σ to rational G satisfies ρ(λ)=χ(λ)σ(λ) for a scalar character χ of Λ. Since ρ is irreducible, σ is irreducible on Λ and hence on G, so σ is Sym^{dim V−1}. Thus every strongly irreducible G-invariant virtual type is a scalar twist of the expected algebraic one.

## Scope and limitation

Finite-image types of Λ appearing in finite Λ-orbit Hecke modules are not strongly irreducible except dimension one, because their restriction to a finite-index kernel is trivial. In particular the above result does not force a nontrivial finite Hecke orbit type to extend. Nor does finite-dimensionality of a Hecke module produce a G-invariant virtual isomorphism class satisfying these premises. The missing step would be a compatible strongly irreducible nonalgebraic type, or a nontrivial compatible strongly irreducible unitary type of dimension≥2. This is an exact obstruction on a potential extension method, not a proof that H contains a unipotent.
 
## Maximal normal extension: local grading

In the maximal full-Springer H normal in maximal NIU M, the prior tensor classification proves every nontrivial subgroup Q of M/H has some nontrivial finite-dimensional complex representation. Consequently M/H is locally graded: every nontrivial finitely generated subgroup Q has a proper subgroup of finite index, indeed a nontrivial finite quotient. Its representation has a nontrivial finitely generated linear image, which is residually finite by Mal'cev, so a finite quotient detects some nonidentity image. In particular no nontrivial finitely generated subgroup of M/H may have trivial profinite completion. This strengthens the quotient criterion to purely finite quotients on finitely generated subgroups, but gives neither residual finiteness of M/H nor its triviality.
