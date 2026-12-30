# Quantitative Chabauty escape and rational normalizers in finite-adelic-discrete branch

Let H≤SL₂(Q) be Zariski dense, NIU (no nonidentity unipotents), have no nontrivial finite quotients, and be discrete in SL₂(A_f). Write Γ=H∩SL₂(Z), finite. In this note no full representation uniqueness is used until the automorphism observation (except the no-finite-quotient property, which follows from Springer). Results below refine, but do not solve, the remaining unipotent-extraction gap.

## 1. Rational commensurator and normalizer

If g∈GL₂(Q) commensurates H, H∩gHg⁻¹ is finite index in H and in the conjugate group; absence of finite quotients implies that H has no proper finite-index subgroups (use the action on cosets). Thus gHg⁻¹=H. In particular

Comm_GL₂(Q)(H)=N_GL₂(Q)(H).

In projective normalizer notation, let N⊂PGL₂(Q) be the image of the GL₂(Q)-normalizer. Its diagonal image in PGL₂(A_f) is discrete. Proof: fix two noncommuting elements a,b∈H. For any compact C⊂PGL₂(A_f), the lists of conjugates g a g⁻¹ and g b g⁻¹ with g∈N∩C lie in compact subsets of SL₂(A_f), by continuity of the conjugation action. They also belong to H, so each list is finite. The pair determines g projectively because the joint GL₂(Q)-centralizer of a and b consists of scalars (every noncentral 2×2 centralizer is commutative). Hence N∩C is finite. This proves discreteness.

In the SL₂(Q)-normalizer (or the projective normalizer), no nontrivial unipotent (or projective unipotent) occurs. Indeed any such g generates a relatively compact cyclic subgroup of finite adeles (its powers are I+nX for a fixed nilpotent X, up to scalars and signs, and all n∈Z are in the compact profinite integer ring). The discrete normalizer cannot contain this infinite cyclic subgroup. The normalizer itself is therefore NIU.

Under the unique-2-dimensional-irrep hypothesis every abstract automorphism α of H is conjugation by an element of GL₂(Q). First, α composed with the given inclusion is an irreducible complex representation of degree 2, so is equivalent to the inclusion via a complex invertible matrix. The intertwining solution space is 1-dimensional over C by Schur's lemma. The linear equations have rational coefficients (even infinitely many equations, their span has finite basis in the 4-dimensional matrix-variable space), so a nonzero rational solution exists, necessarily invertible. Consequently Aut(H) identifies with N⊂PGL₂(Q), and in this branch its full automorphism group is finite-adelically discrete. This is a genuine use of degree-2 uniqueness, but no contradiction follows from it.

## 2. Quantitative nonconfinedness under integral shears

Fix u=E(1)∈SL₂(Z). For h∈SL₂(Q) denote its exact denominator d(h) by the smallest positive integer d with d h integral. Let F_d={h∈H:d(h)=d}. Because H is finite-adelically discrete and Γ finite,

|F_d|≤|Γ| N(d),  N(d)=d²∏_{p|d}(1+1/p).

Indeed the right K_f=SL₂(Ẑ)-cosets of exact denominator d are the product of local spheres of radius 2k for p^k||d, each of cardinal (p+1)p^(2k−1). The intersection of a right coset with H is at most one right Γ-coset. This argument ignores all real sizes.

Conjugation by u^n preserves exact denominator d. For h∈H noncentral the conjugates u^n h u^-n are pairwise distinct: equality for two integer n would force h to centralize a nontrivial power of u, hence h∈{±E(t):t∈Q}, contradicting NIU (if sign negative square first) unless h is central.

Further, the map n↦u^n h u^-n K_f=u^n hK_f has period dividing d². For h=A/d, A integral, det A=d², one has

h⁻¹ u^{d²} h = I + d² h⁻¹ E_{12} h
              = I + adj(A) E_{12} A ∈SL₂(Z).

Thus u^{d²} fixes hK_f. In every n-residue class modulo d² at most |Γ| of these distinct conjugates can lie in H (they belong to the same K_f-coset). For each noncentral h of exact denominator d,

#{n∈Z:u^n h u^-n∈H}≤|Γ| d².

Let E_D be the set of integers n for which H∩u^nHu^-n contains some noncentral element of denominator≤D. By the preceding estimates,

|E_D|≤|Γ| Σ_{d≤D} d²|F_d|
     ≤|Γ|² Σ_{d≤D} d⁴ ∏_{p|d}(1+1/p)
     = O_Γ(D⁵).

The final bound follows by expanding the product as Σ_{e|d} μ²(e)/e and summing d=e j: the result is ≤C D⁵ Σ_e e^-2.

Consequently for any fixed α<1/5, outside a set of density zero of integers n in [−N,N], the intersection H∩u^n H u^-n contains no noncentral element with denominator ≤N^α (precisely, the exceptional fraction is O(N^(5α−1))). This is a *growing-height*, not merely fixed-finite-set, Chabauty degeneration. The denominator is invariant under all u-conjugations, so it applies equally to intersections of two translates u^{n₁} H u^{−n₁} and u^{n₂} H u^{−n₂}, by their difference n₁−n₂.

One can greedily choose many conjugates in [1,N] with this property pairwise: pick n_i avoiding the union of translates n_j+E_D and n_j−E_D and each singleton n_j. At least ⌊N/(2|E_D|+1)⌋ distinct conjugates can be chosen whose every pairwise intersection has no noncentral denominator≤D. With D=N^α this grows polynomially for α<1/5. The sets themselves are distinct: for any nonzero n, u^n cannot normalize H by section 1.

These observations do not prove malnormality of H or existence of a unipotent in H. They also do not imply that H and its translates generate a NIU subgroup: mixed words outside the intersection may be unipotent.

## 3. What the induced permutation representation does and does not see

Let S=SL₂(Q). Restrict the permutation action S↷S/H to H. The orbit of gH has stabilizer H∩gHg⁻¹. Such an orbit is finite iff the stabilizer equals H (no nontrivial finite-index subgroups). In the latter case H≤gHg⁻¹, but the inclusion may have infinite index on the reverse side, so **do not identify these singleton orbits with N/H without a two-sided commensuration proof**. They are exactly the cosets gH with g⁻¹Hg≤H. For the translates generated by u^n, n≠0, no such proper conjugate inclusion occurs: if H≤u^nHu⁻n then for any h∈H all u^{−kn}hu^{kn}, k≥0, remain in H, while they lie in one fixed compact set of finite adeles. Finiteness would force h centralizing u^n, contradicting Zariski density.

Thus u^n H, n≠0, lie in infinite H-orbits. Under full Springer uniqueness all finite-dimensional unitary representations of H are trivial (a nontrivial symmetric-power constituent cannot be unitary because H contains elements with unbounded real eigenvalues). Hence the finite-dimensional subrepresentation part of ℓ²(S/H) consists only of the H-fixed subspace, itself supported on singleton orbits. None of the infinite orbits u^nH can provide an exotic compact representation by ordinary restriction or finite-dimensional invariant-subspace extraction. Even if we use Chabauty limit regular faithfulness, this gives potentially infinite-dimensional representations, which are not subject to Springer uniqueness.

## 4. Finite-word near-free extension with generic shear, and its limitation

For any finite list of alternating mixed cyclically reduced words with noncentral factors in H and conjugated factors u(t)Hu(t)⁻¹, choose a rational line ℓ not fixed by any of these finitely many factors. Conjugate ℓ to the standard first coordinate, so all the relevant factors have nonzero 21 entries. Then for any fixed such mixed cyclic word its trace after replacing the second copy by shear conjugates is a nonconstant polynomial in t, with explicitly nonzero leading term.

Specifically, write u(t)=I+tN, N=E_{12}. A word of alternating form a₁ u(t)b₁u(t)⁻¹ ... a_r u(t)b_ru(t)⁻¹ has leading degree 2r term with coefficient (−1)^r tr(a₁ N b₁ N ... a_r N b_r N)=(−1)^r ∏(a_i)₂₁ (b_i)₂₁≠0. Thus all the finitely many words simultaneously avoid trace ±2 for all but finitely many integral t. If H has a single rational line with central-only stabilizer, the same line works for every noncentral factor and transcendental t gives a faithful embedding of the free product amalgamated over the actual center in SL₂(Q(t)), all mixed noncentral words avoiding unipotents. But specialization to any *one* rational t is not justified: countably many words may impose exceptional rational t covering all of Q. Finite-adelic discreteness controls fixed denominator sets only, not all word denominators, and no uniform specialization argument was obtained. Also when H has noncentral rational line stabilizer, conjugating it by a nontrivial shear fixing that line immediately gives a same-line pair with nonidentity unipotent commutator (unless they commute, which fails for a split semisimple element and its properly shifted second eigenline). Thus the central-stabilizer hypothesis in the transcendental argument is essential.

## Status

We have a stronger quantitative nonconfinedness theorem, automorphism/normalizer discreteness, and an induced-representation obstruction. None contradicts all-degree uniqueness for a faithful rational rank-two H. In particular proof of confinement, or an implication from extreme Chabauty escape to a bounded-degree exotic representation, is still missing. The previous independently verified Wang bridge closes the step after finding a nonidentity unipotent, not this existence step.


## 5. Maximal Springer subgroup in this branch: co-Hopfian and one-sided self-commensurator rigidity

There is a legitimate maximality reduction that preserves *all* the hypotheses, rather than just NIU. Let ℑ be the family of Zariski-dense subgroups H'≤SL₂(Q) containing the given H, with exactly one irreducible abstract complex representation in every positive dimension, NIU, and finite-adelically discrete.

Every increasing chain in ℑ has a union in ℑ. NIU and rationality are automatic, while the intersection of the union with SL₂(Z) is finite: its increasing finite intersections all have order at most six (finite subgroups of SL₂(R) conjugate to circle subgroups, and the rational trace restricts orders to 1,2,3,4,6). Thus finite-adelic discreteness is preserved.

To check representation uniqueness carefully, let ρ be an irreducible representation of the union of degree d. Burnside's theorem says the linear span of its group image is M_d(C). A finite subset already spans, so one member H_i of the chain contains the subset, and ρ restricted to H_i is irreducible. By uniqueness it is equivalent to Sym^(d−1) of the natural rational representation (irreducible by Zariski density). For every larger H_j it remains irreducible and equivalent to that same symmetric power. Any intertwiner differs from the first by a scalar, because it intertwines the restriction to H_i and Schur's lemma applies. Hence the first fixed intertwiner works on the entire union. Existence in each degree is automatic from the Zariski-dense natural symmetric powers. So Zorn gives a maximal H in this family (rename it H).

Every nontrivial group homomorphism H→SL₂(Q) is injective and is conjugation by a rational element of GL₂(Q). Indeed, exactly one 1-dimensional complex representation implies H is perfect; a reducible 2-dimensional image lies in a solvable triangular group, so a homomorphism with such image is trivial. A nontrivial homomorphism is irreducible and thus equivalent to the natural inclusion. Rationality of a conjugator follows from the 1-dimensional rational intertwining space as in section 1.

Now suppose gHg⁻¹⊂H for a rational g∈GL₂(Q). The ascending chain H⊂g⁻¹Hg⊂g⁻²Hg²⊂... consists of members of ℑ, so its union belongs to ℑ. Maximality forces equality and hence gHg⁻¹=H. The same conclusion holds when gHg⁻¹⊃H directly by maximality. Thus a maximal H is **co-Hopfian**: every nontrivial endomorphism H→H is an automorphism.

Since no finite quotients implies no proper finite-index subgroups, we even have exact one-sided virtual rigidity:

if H∩gHg⁻¹ has finite index in **either** H or gHg⁻¹, then H=gHg⁻¹.

Consequently for maximal H the finite H-orbits of S/H in section 3 are precisely singleton normalizer cosets N_S(H)/H. All other cosets give infinite H-orbits, and the finite-dimensional unitary part of ℓ²(S/H) is exactly ℓ²(N_S(H)/H), on which H acts trivially. This is the stronger conclusion that was not justified before maximality.

In particular it would suffice, in the finite-adelically discrete counterexample branch, to prove that every such H has a proper nontrivial self-embedding, or admits a rational g with one-sided proper inclusion. No such theorem follows from local density, infinite rank of the commensurated minimal-support free subgroup, or the current representation-theoretic constraints. Co-Hopfian rigidity is an additional consequence of a valid maximality reduction, not in itself a contradiction.
