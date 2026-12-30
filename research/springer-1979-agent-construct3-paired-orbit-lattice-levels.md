# Integral lattice levels of a paired rational-line orbit

This note concerns rank's centerless NIU/CSA paired-line observation. It is an arithmetic description of finite determinant levels, not a proof that those levels have an invariant mean or that a split stabilizer has finite index.

Assume a nontrivial split torus stabilizer occurs in H. In a rational basis take the associated ordered pair to be (Qe₁,Qe₂), and write its stabilizer as D(A), where

  D(r)=diag(r,r⁻¹),  A≤Q×.

In the centerless NIU branch the two eigenlines lie in distinct H-orbits, and the equivariant partner relation gives a paired orbit Ω of ordered distinct rational lines. Let Λ=H∩SL₂(Z) in this rational basis. For a pair (x,y)∈Ω choose primitive integral vectors v_x,v_y and signs making D=det(v_x,v_y)>0.

## 1. Fixed determinant level

Put P=(v_x,v_y), so det P=D. Any h∈H taking the standard ordered pair to (x,y) has the form

  h=P diag(r,(Dr)⁻¹),   r∈Q×.

Changing h within its right stabilizer multiplies r by an element of A. Changing primitive signs consistently changes r by −1.

The SL₂(Z)-left equivalence classes of integral P with primitive columns and positive determinant D are indexed by a mod D with gcd(a,D)=1. Indeed map the first primitive column to e₁ by an integral determinant-one matrix; the second becomes (a,D), and changing the first-column normalization changes a by a multiple of D. Conversely the resulting triangular normal forms of the same residue class are integrally equivalent.

Within a fixed left equivalence class of P, Λ-orbits of the realized pairs are classified by the scaling class r modulo ±A. To verify sufficiency, choose primitive signs and h_i=P_i diag(r_i,(Dr_i)⁻¹) with r₂/r₁∈A. Then

  h₂ D(r₁/r₂) h₁⁻¹ = P₂ P₁⁻¹ ∈ Λ,

because the left equivalence gives P₂P₁⁻¹∈SL₂(Z). This element takes the first pair to the second. Necessity follows by reversing the argument, with the possible common minus sign from primitive representatives.

Consequently if [Q×:±A] is finite, the level Ω_D has at most φ(D)[Q×:±A] different Λ-orbits.

## 2. In the finite-adelic dense branch, every scaling class occurs at level one

Assume H is dense in the restricted finite adelic SL₂ (in the chosen rational basis). For every r∈Q×, the open set SL₂(Ẑ)D(r) contains h∈H. Then hD(r)⁻¹ is rational and integral at every prime, hence equals k∈SL₂(Z). The image ordered pair of h is the integral primitive basis pair of k, of determinant level one, with scaling class r.

Therefore the Λ-orbits of the level-one paired configurations are in bijection with Q×/(±A) under this density hypothesis.

## 3. Obstruction to extending finite-level averaging

The level Ω_D is not H-invariant. For primitive representatives write h v_x=λ_h(x)v_{hx}, and similarly for the partner y. Determinant one gives exactly

  D(hx,hy)=D(x,y)/|λ_h(x)λ_h(y)|.

Each prime valuation of D is an arithmetic cocycle; under a fixed finitely generated subset of H only the finitely many denominator primes can change, by bounded exponents per multiplication. Thus the number of determinant *values* reachable from a fixed D in a word ball grows polynomially in its radius. But the above bound on orbit classes at each D includes φ(D), which can itself grow exponentially in the radius. It does not imply subexponential orbit growth or an invariant mean.

Even finite Λ-orbit count at D=1 does not contradict the earlier rational-line averaging theorem: the set must be H-invariant to produce an H-invariant boundary measure, whereas D varies. Transporting a pair back to D=1 cannot be accomplished by Λ or its stabilizer, both of which preserve the pair's primitive determinant.

The full split-torus overgroup classification (King, *Subgroups of the special linear group containing the diagonal subgroup*, 1990) gives a unipotent if a Zariski-dense H contains all of D(Q×), but it does not imply that the actual paired stabilizer has finite index in Q×. No argument from full irreducible uniqueness producing such an index bound, finite orbit count, or a Frobenius kernel subgroup has been found.
