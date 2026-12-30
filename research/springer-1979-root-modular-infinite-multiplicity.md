# Infinite root multiplicity in every faithful smooth local PSL₂ module

30 Dec 2026. This strengthens the necessary Frattini module structure from d4d1a07e/36245d4b, in both residue-matching and cross-characteristic cases. It does not derive the existence of a rational unipotent in H.

Let X be a nontrivial smooth representation of G=PSL₂(Q_q) over a finite field F_ell (q,ell primes); smooth means every vector has open stabilizer. Abstract simplicity makes the action faithful. For a nonidentity upper root τ=u(x) (x∈Q_q^×), its cyclic closure is u(xZ_q). Define δ=diag(q,q^-1) projectively; δ^n τ δ^-n=τ^(q^(2n)). Every vector fixed by τ^(q^s) for some s because those elements and their generated compact subgroups converge to the identity. Claims:

1. Both ker(τ−1) and im(τ−1) are infinite-dimensional.
2. If ell=q, with N=τ−1, every Y_m=N^m ker N^(m+1) (m≥0) is infinite-dimensional. Thus any prescribed finite number of mutually independent Jordan chains of any prescribed finite length occurs in X, inside τ-invariant subspaces.
3. If ell≠q, over algebraic closure, τ is locally diagonalizable. Every occurring eigenvalue (necessarily of q-power order, including 1) has infinite multiplicity. The orders of occurring eigenvalues are unbounded.

## Defining characteristic

Binomial identity gives N^(q^s)v=(τ^(q^s)−1)v=0 for large s. N is locally nilpotent and nonzero by faithfulness. If Nv≠0, then
 N^(q^(2n)) δ^n v=δ^n Nv ≠0
so arbitrarily long chains occur. This forces Y_m nonzero for every m, by taking the bottom m+1 entries of a sufficiently long chain. Y_(m+1)⊂Y_m by applying N once to a preimage. Let r=q². Conjugacy N^r~N yields isomorphism of quotients ker N^(m+1)/ker N^m ≅ ker N^(r(m+1))/ker N^(rm). The left quotient identifies with Y_m by N^m. Filter the right quotient by consecutive kernels; their successive quotients identify with Y_j. Consequently, whenever the left dimension is finite,
 dim Y_m = Σ_(j=rm)^(r(m+1)−1) dim Y_j.
If some dim Y_m were finite, the descending nonzero Y_j tail would have eventually constant positive finite dimension d. For all sufficiently large m, the displayed equality becomes d=rd, contradiction. Hence every Y_m is infinite-dimensional. Selecting any number of independent vectors w_i∈Y_m and choosing v_i∈ker N^(m+1) with N^m v_i=w_i gives independent full Jordan chains: in a putative relation, apply the largest power of N needed to isolate the terms of least N-exponent, using independence of bottoms, then repeat. Taking m=0 gives infinite fixed dimension, and Y_1⊂im N gives infinite rank.

## Cross characteristic

Extend scalars to algebraic closure; smoothness persists (each vector a finite sum). τ is locally diagonalizable since every vector lies in a finite cyclic module annihilated by t^(q^s)−1, separable when ell≠q. Thus X decomposes as algebraic direct sum of τ-eigenspaces X_λ, λ of q-power order. If the orders were bounded, a power τ^(q^s) would act trivially, contradicting faithfulness.

Cartan conjugation gives
 δ^n X_λ = ker(τ^(q^(2n))−λ)= ⊕_(μ^(q^(2n))=λ) X_μ.
For λ=1, these nested sums exhaust X, since all eigenvalues have q-power order. If dim X_1 finite, each sum has this same finite dimension and contains X_1, so all equal X_1. Then τ trivial, impossible. Hence fixed space infinite.

For λ≠1 of order q^k with k≥1, fix n. At least one μ with μ^(q^(2n))=λ occurs, and its exact order is q^(k+2n). Put c=diag(u,u^-1) for u=1+q^(k+1)∈Z_q^×. It acts on the cyclic closure of τ by conjugating u(xz) to u(xu²z). Thus c permutes τ-eigenspaces by multiplication of their character exponents by u^(-2), understood modulo their q-power order. In particular, c preserves the displayed sum of extensions since u²≡1 mod q^k. The orbit of μ under c has size ord_(q^(k+2n))(u²); all its distinct eigenspaces are nonzero. This order tends to infinity with n: the orders form a divisibility-increasing sequence, and a bounded one would give (u²)^M=1 in Z_q, hence in Q since u is a rational integer >1. For arbitrarily large n the direct sum therefore has arbitrarily large dimension, while it is isomorphic to X_λ. Thus dim X_λ infinite for every occurring λ≠1. Such λ exists because τ not trivial, so im(τ−1) infinite-dimensional too. These conclusions descend for image and kernel dimensions to F_ell because scalar extension is exact.

## Scope in the invisible kernel setting

Apply to X=(P/Φ(P))^∧ in the full invisible-kernel branch when P is pro-ell and a pure active PSL₂(Q_q) acts nontrivially, as obtained conditionally in d4d1a07e. It excludes every possible Frattini dual with finite root fixed dimension, finite root rank, finite multiplicity at a single occurring cross-characteristic root character, or finite multiplicity of arbitrarily long chains in defining characteristic. It does not require compact opens to be topologically finitely generated, and includes q≠ell. In particular one cannot recover a finite-dimensional detector by a finite root-isotypic eigenspace that is stable under its compact torus normalizer.

The assertion does not automatically apply to a canonical quotient W if the local factor acts only modulo compact inner automorphisms rather than literally; the full P branch above provides a literal action. Infinite-dimensional smooth modules remain possible, including standard compact induction, so no contradiction to the original Springer hypotheses follows yet.
