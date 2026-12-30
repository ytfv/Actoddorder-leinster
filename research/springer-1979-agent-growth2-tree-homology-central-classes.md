# All-prime central classes and tree homology boundary

Status: stronger exact cohomological criterion, not a Springer contradiction. H is actual faithful rational NIU candidate, A residual commensurated subgroup discrete at one inside place p, and full complementary density in G^S. No finite-generation assumption on H or A is made unless explicitly stated.

## 1. Elementary local cover construction for every prime ℓ

Choose q≥5 outside S with ℓ|(q−1), with infinitely many such q by Dirichlet. Local G_q=SL₂(Q_q) acts on its tree with quotient one edge, hence is the abstract amalgam K₀ *_I K₁, where K₀=SL₂(Z_q), K₁ is the adjacent opposite-type vertex stabilizer, each isomorphic to K₀, and I their common Iwahori. Reduction of I modulo q onto its diagonal torus gives a surjective homomorphism κ:I→F_q^×→C_ℓ. Define
    E_q=(K₀×C_ℓ)*_{I×C_ℓ}(K₁×C_ℓ),
using the untwisted embedding in the first vertex group and twisted embedding (i,z)↦(i,z+κ(i)) in the second. The central C_ℓ is identified across both and remains embedded by the amalgam normal form theorem; the quotient is exactly G_q. The locally compact topology comes from declaring the compact topological vertex groups open, with compatible edge topologies; normal-form multiplication respects this. The resulting central cover splits on K₀ and K₁ individually but does not split on all G_q, even abstractly.

Indeed K₀ and K₁ are perfect: Gaussian elimination over Z_q generates SL₂(Z_q) by elementary root matrices, and choose t∈Z_q^× with t²−1 a unit (q≥5); conjugation by diag(t,t⁻¹) gives every elementary matrix as a commutator. Thus the only section on each split vertex group is its canonical one, and these disagree on I by κ≠0. This construction requires no metaplectic reciprocity nor a global root-of-unity choice, and generalizes the quadratic cover family for the present purpose.

For any vector v in the product F_ℓ^J, where J={q≥5 outside S: q≡1 mod ℓ}, use edge twist v_q κ_q at each q. Take restricted product of the E_q with respect to compact split copies of K₀, then quotient its discrete central direct-sum kernel by kernel of coordinate summation. This gives a central C_ℓ extension of G^S split on K^S, nonsplit on every selected factor with v_q≠0. Baer sum adds v. Its restriction defines
    c:F_ℓ^J→H²(H,F_ℓ).

## 2. Exact dimension dichotomy

By the splitting argument in the previous metaplectic note, ker c embeds linearly into
    Hom(A,F_ℓ)/Hom_cont(K^S,F_ℓ).
For a split pullback choose the unique section on perfect H; compare it on A with the canonical compact section. If this difference character is congruence-continuous, the section extends by density and completeness to G^S, impossible for any nonzero v. Baer sum proves linearity.

Thus if dim H₁(A,F_ℓ) is finite (much weaker than A finitely generated), dim H²(H,F_ℓ)=continuum, the largest possible for countable H. Hence dim H₂(H,F_ℓ)=aleph₀ by vector-space universal coefficients. Since H perfect, H₂(H,F_ℓ)≅H₂(H,Z)⊗F_ℓ. If this condition holds for every ℓ, the integral Schur multiplier has infinitely many independent mod-ℓ quotients for every prime.

There is no finite rank conclusion when A has infinite first Betti number. For ℓ≥5, since A is discrete in SL₂(Q_p) at an inside prime and tree stabilizers finite with rational torsion orders dividing 12, H₁(A,F_ℓ)=H₁(A\T_p,F_ℓ). Indeed finite stabilizer homology vanishes in positive degrees, leaving quotient graph cellular chains. This formula also applies in the centerless NIU case for ℓ=2 (only nonidentity torsion order 3). An infinite virtually free group can have finite graph Betti number even when virtual free rank infinite (e.g. a free product of infinitely many C₃, over ℓ≥5). Conversely an infinite-rank free A has infinite H₁(A,F_ℓ). Do not substitute virtual free rank for graph Betti number unless torsion-free.

## 3. Closed kernel, row-finite character obstruction

The kernel of c in the compact product F_ℓ^J is closed. Use arbitrary set-theoretic sections of each local extension respecting its compact split section, so for fixed h,k∈H the resulting local cocycle values vanish at almost all q (both rational matrices integral there). The splitting equations on a function H→F_ℓ are continuous finite-coordinate equations in the compact product F_ℓ^J×F_ℓ^H. Their solution set is closed; project to F_ℓ^J, a closed image. The unique splitting function for v in the kernel is continuous in v (compact-to-Hausdorff graph argument).

More concretely, for fixed a∈A, express a as a finite product of commutators in H by perfectness. Outside finitely many q where some factor is nonintegral, the canonical compact splitting computes all those commutators and their product exactly. The section value on a relative to the compact section therefore depends only on finitely many v_q. Thus the splitting-character map is row-finite before passing modulo continuous characters. This does not constrain its image dimension if A has infinitely many independent abelian generators.

A finite central class on H splits globally iff it splits on every group of the finite-support exhaustion H_{S∪Q}: choose a compact product of possible sections, impose finite sets of splitting equations, and use compactness. No inverse-limit compatibility assumption is needed because coefficients are finite. For our family its restriction to H_{S∪Q} depends only on coordinates q∈Q (other factors have canonical compact splittings). Thus no hidden lim¹ class can overturn this particular local-to-global splitting criterion.

## 4. Exact homology via finite-support tree products

Let ℓ≥5, or ℓ=2 in the centerless NIU branch. Let X be finite-support product of all complementary trees based at standard even vertices, and X_Q product over finite Q, the remaining coordinates fixed. X and X_Q contractible, H and H_{S∪Q} act without cell inversions since SL₂ preserves vertex types. Full complementary density identifies orbit complexes with respectively finite-support infinite cube and finite cube [0,1]^Q. There is one representative for each cell of this cube.

Cell stabilizers A_σ are commensurable with A by rational compact-open intersections. Each is discrete in the same inside SL₂(Q_p) (finite-index intersection with discrete A), and therefore acts on its tree with finite stabilizers. The stated ℓ inverts all their finite subgroup orders. Hence H_j(A_σ,F_ℓ)=0 for j≥2. Brown's equivariant homology spectral sequence has E¹_{i,j}=direct sum over i-cell representatives H_j(A_σ,F_ℓ); the differential is the cellular incidence map with inclusion-induced homology maps and conjugations for choices of representatives. The j=0 row is the ordinary contractible quotient cube chain complex. No higher differential enters or exits the surviving j=1 row homology, since j≥2 vanishes and the j=0 row is zero at positive i after E². Thus for n≥1,
    H_n(H,F_ℓ) ≅ H_{n−1}( C_*(cube; σ↦H₁(A_σ,F_ℓ)) ),
and analogously on every finite support Q with finite cube. For H perfect the coefficient-chain H₀ vanishes. This does not say its H₁ vanishes: that is exactly H₂(H,F_ℓ).

For a finite support Q, if A finitely generated then all A_σ finitely generated, each coefficient group finite-dimensional, and the resulting homology groups finite-dimensional. This says nothing uniform as Q grows; indeed section 2 proves the H₂ dimensions cannot stay globally bounded. In all cases each H_{S∪Q} has cd_{F_ℓ}≤|Q|+1 by the same stabilizer tree resolution, but |Q| unbounded. Neither an exhaustion by finite-dimensional actions nor countability gives a finite global degree-two bound. For ℓ=2 with central −I, the two-row argument fails because finite stabilizers can have nonvanishing higher homology; section 2 still holds without this extra condition.

## 5. Why no all-degree uniqueness upper bound follows

The desired conclusion group SL₂(Q) itself has full Springer irreducible uniqueness, faithful rational inclusion, residual A=SL₂(Z) finitely generated, and full complementary density. Section 2 already establishes continuum H²(SL₂(Q),F_ℓ) for every ℓ directly, without invoking the known Schur multiplier computation. This is also consistent with the rank-one Steinberg/K-theory computations in [Hutchinson, The second homology of SL₂ of S-integers](https://arxiv.org/abs/1412.0953). The abstract full Springer hypothesis cannot prohibit such large finite-coefficient H²; only a genuinely NIU-specific argument could.

Even infinite rational H₂ is compatible with full abstract Springer: take SL₂(Q)×(direct sum of countably many Thompson T). T is finitely generated infinite simple and every finite-dimensional complex representation is trivial by Malcev. Its H²(T,Z) has nonzero free rank (e.g. Euler class from the computations of [Ghys–Sergiescu](https://eudml.org/doc/140083)); universal coefficients for perfect T give a nonzero integer functional on H₂. Coordinate retractions and Künneth produce infinite rational H₂ of the product. Each finite-dimensional representation kills the entire direct-sum factor, so all Springer irreducibles are unchanged. This example is not faithful rational and does not contradict the target theorem, but excludes abstract representation-theoretic finiteness arguments.

Remaining missing step: a NIU-specific bound on the first homology coefficient-chain H₁, or on noncongruence splitting characters in actual A, or an independent linear realization of a nonzero class. The exact chain formula and arbitrary-prime classes clarify the target but do not provide such a bound.
