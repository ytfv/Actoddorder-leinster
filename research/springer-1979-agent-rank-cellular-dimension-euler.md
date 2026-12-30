# Residual cellular dimension, finite-support top cycles, and an Euler-class survivor

Status: rigorous partial criteria for finite-support stages and one global surviving homology class under a torsion condition. Springer 19.79 remains unresolved.

Assume hypothetical NIU Springer H, in the finite-adelically discrete branch for the tree assertions. Fix minimal-cardinality infinite support S, A=H_S, k=|S|. The torsion/Euler assertion below needs only perfectness and faithful rational SL₂ realization, not the finite-adelic branch.

## 1. Exact dimension bounds and lower bound two

For any finite support T, H_T acts properly with finite cell stabilizers on the product of Bruhat–Tits trees at primes in T: a compact-open stabilizer intersection is commensurable with H∩SL₂(Z), finite. The augmented cellular resolution over any characteristic-zero field has projective chain modules (finite group orders invertible). Hence cd_Q(H_T), cd_C(H_T)≤|T|.

A sharper bound when T contains S is

    cd_C(H_T) ≤ |T\S|+1,

and equally over Q. Act on the product only of the trees at T\S; now cell stabilizers are commensurable with A and of characteristic-zero cohomological dimension ≤1 (A discrete in a p-tree for p∈S). The standard equivariant spectral sequence gives this upper bound for arbitrary coefficients. A itself has cd exactly one since infinite and virtually free. More generally if R⊂T has finite H_R, one obtains cd(H_T)≤|T\R| by acting on those remaining trees. This is independent of product density.

There is a global lower bound cd_C(H)≥2. The earlier uniform virtually-free exhaustion exclusion shows H is not locally virtually free. Thus some finitely generated K≤H is not virtually free, lying in a finite support stage. Dunwoody's theorem (Accessibility and Groups of Cohomological Dimension One, Proc. London Math. Soc. 38 (1979), Cor. 1.2, https://doi.org/10.1112/plms/s3-38.2.193) gives cd_Q(K)≥2. The same holds over C: if the complex augmentation ideal were projective, split a complexified free presentation of the rational augmentation ideal, then apply a Q-linear projection C→Q fixing 1 to the coefficients of the splitting. This is Q[K]-linear and descends the splitting, proving cd_Q≤1, contradiction. Monotonicity under subgroups now gives the lower bound on H and on any stage containing this K.

In particular if some H_{S∪{q}} is not locally virtually free, its characteristic-zero cohomological dimension is exactly two. If all such one-prime stages are locally virtually free, the first cd≥2 obstruction may occur in a genuinely multiprime stage; no dimension argument forces it to occur earlier.

These are statements about cohomological dimension (existence of some coefficient module detecting it), not about ordinary homology or finite-dimensional coefficients. Finitely generated rational linear groups need not all be finitely presented (coherence of SL₂(Z[1/p]) is itself a difficult issue, and higher denominator support allows incoherence), so no type-FP assumption or equality with homological dimension of arbitrary fg groups is made. If cd_C(H) is finite, it is at least two; its finiteness/infinitude is not established. An infinite-rank abelian subgroup would imply infinite cd by its arbitrarily large free abelian subgroups, but NIU does not establish such a subgroup.

For completeness the union bounds can be expressed without finite-coefficient hypotheses. With a countable cofinal sequence H_{T_i}, if sup_i cd_C(H_{T_i})≤d<∞ then cd_C(H)≤d+1 by the standard sequential-union mapping telescope resolution: induce each length-d stage projective resolution to H to resolve C[H/H_{T_i}], and use the exact telescope 0→⊕ C[H/H_{T_i}]→⊕ C[H/H_{T_i}]→C→0. Thus global cd is bounded between the supremum of stage cd and one more if that supremum is finite. Ordinary homological dimension is the supremum of stage homological dimensions (bar homology commutes with directed union, lower bound by restriction or induced coefficients/Shapiro). Neither supremum has been computed.

## 2. A concrete Følner cellular criterion for finite-support top cycles

Consider a one-replacement stage: S=R∪{p}, S'=R∪{q} distinct minimal supports, so H_R finite. K=H_{S∪S'} acts properly on T_p×T_q. Pass to a finite-index torsion-free subgroup K₀ by taking a principal congruence kernel at an odd prime outside S∪S' (bounded rational matrices, torsion-free congruence kernel). The action is free and type-preserving. The quotient square complex Y=K₀\(T_p×T_q) is connected, locally finite, possibly infinite. Each vertex has p+1 horizontal and q+1 vertical edge incidences and (p+1)(q+1) square incidences. A square has four distinct vertices in the quotient by its two type bits. Multiple edges may occur; count incidences.

**Criterion.** If the vertex graph of Y admits finite Følner sets with size tending to infinity, then H₂(K₀,W)≠0 for every nonzero finite-dimensional coefficient module W.

Proof. Let F_i be such finite vertex sets, with number of boundary edges o(|F_i|). Take the full finite square subcomplex Y_i with these vertices, all edges having endpoints in F_i, and all squares having vertices in F_i. Bounded local valence gives

    #V_i = |F_i|,
    #E_i = ((p+q+2)/2)|F_i| + o(|F_i|),
    #Sq_i = ((p+1)(q+1)/4)|F_i| + o(|F_i|).

Missing edges are boundary incidences; missing squares at vertices of F_i must meet the bounded-radius boundary neighborhood, so are o(|F_i|). Thus

    χ(Y_i) = ((p−1)(q−1)/4)|F_i| + o(|F_i|).

The finite local-system chain complex has each cell contributing dim W. Its Euler characteristic equals dim W · χ(Y_i). The dimension of H₀(Y_i,W) is at most dim W times number of connected components, which is o(|F_i|) since every finite component in the infinite connected quotient has an outgoing boundary edge. (If Y itself finite, the usual finite Euler argument works when χ(Y)dim W>dim H₀.) Therefore

    dim H₂(Y_i,W) ≥ dim W · χ(Y_i) − dim H₀(Y_i,W) > 0

for large i, irrespective of H₁. Since the full Y is two-dimensional with no 3-cells, a nonzero local-system 2-cycle in Y_i is still nonzero homology in Y. The free action on contractible product gives H₂(Y,W)=H₂(K₀,W). ∎

This yields an actual finite-support cellular cycle and, for instance, applies to Sym^n restricted to K₀. It does NOT prove that its image in the finite extension K or a larger denominator stage survives (inclusion can kill non-invariant homology). Coamenability in the local product would suffice to give the Følner property of the quotient vertex graph, but is not established. Infinite covolume/transience/large vertex-free ranks alone do not give Følner sets.

For products of r finite-valence trees with free proper action, there is a simpler general top-cycle sufficient inequality: if a Følner quotient exists and

    Σ_{j=1}^r 2/(p_j+1) < 1,

the number of r-cubes in full finite Følner subcomplexes exceeds the number of (r−1)-cells asymptotically. Indeed cell count per vertex for r-cubes is ∏(p_j+1)/2^r, and for (r−1)-cells is this number times the displayed sum. Hence boundary has nonzero kernel for every nonzero finite-dimensional local system, with no higher cells to kill it. Again this is conditional on actual Følner geometry.

The finite-support cycle problem without Følner is a genuine boundary-kernel problem: in a torsion-free quotient of a product of two trees, a supported twisted 2-cycle cannot have a free support edge incident to just one nonzero square contribution (transport invertible). But the absence of free edges alone does not imply a cycle, nor does infinite-rank fiber homology automatically survive the commuting square constraints.

## 3. Exact global finite-support Euler-class survivor when H has torsion

**Theorem.** If H contains any nonidentity finite-order element, then H₂(H,C)≠0 and H²(H,C)≠0. More strongly, there is a finite-support integer 2-cycle in one H_T whose image survives in every larger stage, in H, and even in SL₂(Q).

This uses only perfectness and the faithful inclusion in SL₂(R). Let

    1 → Z → ~SL₂(R) → SL₂(R) → 1

be the universal covering central extension, and e the integral group 2-cocycle given by a normalized section (section of abstract groups as sets). The universal cover is torsion-free: a finite-order matrix is conjugate into SO₂, whose full preimage is its universal cover R; lifting the conjugation proves any finite-order lift must be identity.

An abstract proof: since H is perfect, H₁(H,Z)=0, and the universal coefficient theorem injects H²(H,Z) into H²(H,R) (identify H²(H,Z)=Hom(H₂(H,Z),Z)). If e restricted to H vanished over R it would therefore vanish integrally, so the inclusion would lift to the universal covering group. A lift of an injective representation is injective; this contradicts torsion-freeness of the universal cover.

Here is the explicit finite-support survivor. Fix g∈H of order m>1. In the normalized integer bar complex H₁(H,Z)=0, so choose a finite 2-chain c with ∂c=[g] (equivalently take finite commutator witnesses for g). Put

    t = Σ_{j=1}^{m−1}[g^j | g],      z = m c − t.

The bar boundary formula telescopes to ∂t=m[g], hence z is a 2-cycle. All words in c and t lie in some finite support H_T.

Write central generator as ζ and section s, so s(x)s(y)=ζ^{e(x,y)}s(xy). Multiplying the lifts of g gives s(g)^m=ζ^{e(t)}. A rotation of exact order m has angle 2π a/m with gcd(a,m)=1, and any lift has winding mth power congruent to a mod m. Conjugate g to its rotation and lift the conjugator, so e(t) is nonzero modulo m. Consequently

    e(z)=m e(c)−e(t) ≠ 0 mod m.

The Euler cocycle is defined on all SL₂(R), hence on every group in the chain H_T≤H_{T'}≤H≤SL₂(Q). Its nonzero integer pairing proves the same cycle class is nonzero with complex coefficients in all these groups. ∎

This answers one finite-support-survival question concretely, with no assumption of semisimple cohomology or support exchange. It applies also to −I if present (m=2). The torsion-free case is not settled by this argument. An abstract dense subgroup of a covering group need not have a non-splitting Euler extension solely from density/perfectness.

This is trivial-coefficient H². It does not establish nonzero H²(H,Sym²), nor does it help produce H¹(H,C), which vanishes by perfectness. In the earlier cross-Ext deformation criterion, it means the large End(U⊕W) obstruction group cannot vanish wholesale in the torsion-containing case (it contains trivial coefficient summands). The sharper Lie-algebra obstruction criteria using sl₂, or orthogonal/symplectic forms on distinct same-parity symmetric powers, avoid trivial summands and are not ruled out by this Euler class.

## 4. Limits of survival arguments

A finite-support nonzero class in H₂(H_T,W) need not survive in the union. For a true added-prime amalgam K=A' *_E B' with A'=H_T and E finite index in both, the inclusion H_d(A',W)→H_d(K,W) has kernel

    inc_A'(ker[H_d(E,W)→H_d(B',W)]),

by the homology Mayer–Vietoris sequence. Transfer only gives surjectivity of the individual inclusions H_d(E)→H_d(A'),H_d(B') over characteristic zero; it does not force either kernel to be zero. Equality of the two kernels or another detector cocycle could prove survival, but neither follows from finite index alone. The Euler construction in §3 supplies exactly such a detector on every larger group. No comparable global detector for a nontrivial symmetric-power coefficient is known here.

Finally, top cohomology with group-ring coefficients cannot be computed by merely taking compactly supported cochains on the universal product of trees unless the action is suitably cocompact/finite type: in the infinite-orbit quotient, equivariant group-ring-valued cochains may have arbitrary orbitwise support. This prevents an unsupported top-degree nonzero inference from the geometry of the ambient trees.

The cd lower bound, conditional Følner cycles, and conditional torsion Euler survivor are rigorous. Support exchange alone has not been shown to force a Følner quotient, torsion, or a surviving finite-support symmetric-power class. The required H¹/H² deformation conditions and the unipotent existence gap remain open.
