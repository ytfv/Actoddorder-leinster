# Bounded-index free-quotient criterion for actual finite overlap systems

This is a conditional exclusion criterion, not a theorem that NIU forces the criterion.

Let H be a countable group having one complex irreducible representation in every positive dimension, with these irreducible characters rational-valued (as in the current Springer reduction). Fix b in H and a positive integer D. Suppose there is a cofinal collection of finitely generated subgroups M containing b with the following property: some subgroup N≤M of index d≤D has a homomorphism q:N→F to a free group with q(b^{D!})≠1. Here b^{D!} is automatically in N, since the permutation action of b on M/N has order dividing d!.

Then such H is impossible. This criterion needs no free amalgam on the actual finite-stage groups and preserves all their intrinsic overlap relations.

## Proof

Replace F by the finitely generated free image of q. On a given M use the algebraic family of representations σ:F→SL₂(C) freely varying the matrices of a free basis. Form

  R_σ = Ind_N^M(σ∘q) ⊕ 1^{2(D−d)}.

This is a dimension-2D representation of M. All matrices are in SL_{2D}, since the coset permutation permutes even-dimensional blocks and every block determinant is 1. All relations of M hold identically.

Put z=b^{2D!}. As b^{D!} lies in the core of N, z fixes every coset. Thus

  tr R_σ(z) = 2(D−d) + Σ_{i=1}^d tr σ(q(r_i^{-1}b^{D!}r_i)^2),

where r_i are left coset representatives, including r_1=1.

The trace expression is a regular function of the freely varying generator matrices. It is nonconstant. To see this, take a faithful real Schottky representation of F whose basis elements are high powers of hyperbolic matrices having mutually disjoint endpoint pairs. Along simultaneous powers tending to infinity, each nonidentity cyclically reduced word has unbounded absolute trace. This follows directly by expanding the word in dominant and subordinate eigenprojections: the unique leading-eigenvalue product has a nonzero cyclic coefficient, since consecutive letters are not inverse and their attracting/repelling eigenlines are distinct. Accordingly the i=1 summand tends to +infinity. Every other summand is at least 2, since for a real determinant-one matrix X, tr(X²)=(tr X)²−2 and every nonidentity Schottky word is hyperbolic (identity also gives 2). The rank-one case is immediate from a diagonal generator.

This regular trace function is defined over Q. By constructibility its image is a cofinite subset of C, with its finite exception set algebraic over Q. Hence every fixed transcendental τ belongs to the image, on every cofinal stage M. This can alternatively be seen by taking a point of the generic fiber over Q(τ) and embedding the resulting finite-type field in C fixing τ.

For any finite system of multiplication equations for elements of H, choose a stage M containing those elements and b. The actual representation R_σ solves those equations, with tr R_σ(z)=τ. Field compactness (or a nonprincipal ultraproduct followed by embedding the countably generated characteristic-zero field of matrix entries in C fixing τ) now produces a dimension-2D representation of all H with trace τ on z.

Every finite-dimensional representation has a composition series, and its trace is the sum of the irreducible composition-factor traces, whether or not the representation is semisimple. Under our rational-character hypothesis this trace must be rational: contradiction.

## Application to the virtual overlap problem

For a finite overlap system F⊂L∩a⁻¹La, apply the criterion to an actual stage M containing F,a,b, and the marked products in question, not to the independent-amalgam surrogate. The induced representation satisfies every intrinsic relation in that stage; in particular it satisfies all equations ρ(afa⁻¹)=ρ(a)ρ(f)ρ(a)⁻¹. The common witness is tr ρ(b^{2D!})=τ, at bounded representation dimension rather than necessarily dimension two.

Local residual freeness is the D=1 special case. A cofinal class of stages with uniformly bounded-index subgroups separating the prescribed b-power in free quotients also suffices. No analogous argument applies directly when the indices tend to infinity: the induced representation dimensions then diverge. Nor has NIU been shown to imply the free-quotient criterion. In particular nonabelian overlap stabilizers may still defeat this approach. The central problem remains open.


## Important refinement: under no finite quotients, bounded index gives no extra power

Suppose H has no nontrivial finite quotient. Choose an increasing cofinal sequence of stages M_i and subgroups N_i as above. Pad the coset actions M_i→S_{[M_i:N_i]} to S_D. For a nonprincipal ultrafilter, these finite-valued maps have an eventual ultralimit on every fixed element of H, defining a homomorphism H→S_D. It must be trivial.

Consequently, for every fixed finitely generated M_0≤H containing b, there are arbitrarily late indices i for which all its generators act trivially on M_i/N_i. Thus M_0≤N_i. Restricting q_i:N_i→F_i to M_0 gives a free-group homomorphism detecting b because q_i(b^{D!}) is nontrivial. Conversely local b-detection is the D=1 case.

Hence, in the original no-finite-quotient setting, the bounded-index criterion is **equivalent** to local detection of just this prescribed b in free quotients. It is weaker in its stated single-element hypothesis than uniformly virtually residually free stages, but the bounded-index mechanism itself does not extend the known local b-detection method. No proof deriving such detection from actual L intersections is obtained here. The induction argument above is independently valid but need not be used in this setting.
