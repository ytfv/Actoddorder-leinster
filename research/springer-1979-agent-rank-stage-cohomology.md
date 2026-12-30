# Ascending-stage cohomology and exclusion of uniformly virtually residually-free exhaustions

Status: rigorous partial exclusions; not a resolution of Springer 19.79.

Let H≤SL₂(Q) be Zariski dense and countable, assume unique irreducible complex representation per dimension (hence the S_n=Sym^n are all of them), and assume the NIU case under investigation. Thus every finite-dimensional complex H-representation has rational character values, since its trace is the sum of traces of symmetric-power composition factors. No semisimplicity assumption is needed.

## 1. Exact cohomology of the countable ascending union

Write H=∪_{i≥1}K_i with K_i ascending. For a finite-dimensional H-module V and its contragredient V*, the bar chain complex with coefficients in V* commutes with the filtered union: each chain has finite support. Filtered colimits of vector spaces are exact, so

    H_k(H,V*) = colim_i H_k(K_i,V*).

Over a field, group cohomology with V is the full linear dual of homology with V* (dualize the bar chain complex; linear dual is exact). Therefore

    H^k(H,V) = lim_i H^k(K_i,V)

in every degree. No finite-dimensionality of the stage groups' homology/cohomology is required.

This also proves that all lim¹ terms of the cohomology inverse system vanish. For a sequence of vector spaces U_i with transition maps u_i, the direct sum telescope map sending the ith copy of x to the ith copy of x minus the (i+1)th copy of u_i(x) is injective: take the first nonzero coordinate of a finite-support input. Its transpose on the product of duals is the difference map defining lim¹, and is surjective because any functional on a subspace extends to the whole vector space. Here U_i=H_k(K_i,V*).

More precisely, for a pinned finite-stage group K_i, let N_j be the kernel of H_k(K_i,V*)→H_k(K_j,V*). The kernel of the map to the direct limit is ∪_{j≥i} N_j. Thus

    im[H^k(H,V)→H^k(K_i,V)]
      = Ann(∪ N_j)
      = ∩_{j≥i} im[H^k(K_j,V)→H^k(K_i,V)].

There is no extra issue of extending a compatible class through infinitely many stages: extension of a linear functional from a subspace of direct-limit homology proves the equality. In degree one, if K_i is finitely generated then the target H¹(K_i,V) is finite-dimensional (cocycles determined by values on finitely many generators), so the descending restriction images actually stabilize to the global restriction image after some finite stage. This holds for every fixed V and i; no uniformity in V or i is implied.

In particular:
* H¹(H,V)≠0 iff some finite-support class in H₁(K_i,V*) survives at every later stage.
* H²(H,V)=0 iff every finite-support class in H₂(K_i,V*) dies at some later stage.
* If H is locally free (or locally virtually free), H²(H,V)=0 for all V, since the stage rational/coefficient cohomological dimensions are ≤1, hence stage degree-two homology vanishes. But H¹ need not be nonzero merely from stage rank growth; all fixed-core images can collapse.

The earlier cross-Ext deformation criterion would give exotic irreducibles if one could establish surviving degree-one classes and dying degree-two classes for its obstruction modules. The identities above precisely separate those requirements.

## 2. Actual representation compactness eliminates locally free exhaustions

A simpler nonlinear argument eliminates locally free H altogether.

Fix an infinite-order g∈H (exists by Zariski density and Schur's theorem for finitely generated torsion linear groups; alternatively NIU + rational finite order trace set). For a free finite stage K_i containing g, Hom(K_i,SL₂) is the irreducible variety SL₂^r. The trace of g is nonconstant on it: trivial evaluation gives 2, natural inclusion gives tr(g)≠2 (NIU). The image of this regular function is cofinite in C by constructibility and irreducibility; it is defined over Q, so all its omitted values are algebraic. Equivalently, finite lists of forbidden trace values can be avoided.

For every finite set of multiplication equations of H, choose a stage containing the elements concerned, also g, and evaluate a representation there with tr(g) outside any prescribed finite list of rational numbers. This makes the countable polynomial system of all multiplication equations with tr(g)≠q for each q∈Q finitely satisfiable over C (write inequalities with inverse slack variables). Its ideal over Q is proper. A maximal ideal quotient is a countable characteristic-zero field, which embeds into C. Thus there is an actual complex representation H→SL₂(C) with irrational trace at g. This contradicts rationality of all representation characters under Springer. No finite generation or finite presentation of H is assumed, and no infinitesimal integration is used.

## 3. Stronger uniform virtually residually-free exclusion

**Theorem.** Suppose for some fixed M, a cofinal sequence of finitely generated subgroups K_i of H has a residually free subgroup N_i of index ≤M. Here residually free means each nonidentity element is detected by a homomorphism to a free group. Then H violates the Springer uniqueness hypothesis.

**Proof.** Fix infinite-order g∈H, and pass to cofinal stages containing it. Write r_i=[K_i:N_i]≤M, and pass to a cofinal subsequence with constant r. Let L=lcm(1,...,M). The permutation action of g^L on the r cosets of N_i is trivial, so each conjugate k_j⁻¹g^L k_j (for coset representatives k_j) belongs to N_i. Each has infinite order. Choose a homomorphism f_i:N_i→a free group nontrivial on at least one of these conjugates by residual freeness. The image F_i is finitely generated free, since N_i is finitely generated by Schreier.

Choose a faithful Schottky representation α:F_i→SL₂(R), so all nontrivial elements are hyperbolic (or for rank one use a hyperbolic diagonal generator). Its squares have trace >2 on every nontrivial element and trace 2 on identity. As τ varies through Hom(F_i,SL₂), form the induced K_i-representation

    Ind_{N_i}^{K_i}(τ∘f_i),

of dimension 2r. For the fixed element g^{2L}, the trace is a sum over the r cosets of traces of τ(f_i(k_j⁻¹g^{2L}k_j)), since g^{2L} acts trivially on cosets. This trace is a regular function on SL₂^rank(F_i). At trivial τ its value is 2r; at α all summands are ≥2 and at least one is >2. It is nonconstant. Hence for any finite list of forbidden rational traces an induced representation of dimension 2r avoids all of them.

The same countable polynomial compactness argument as in §2, now with dimension 2r fixed and element g^{2L}, constructs an actual complex representation of H whose trace is irrational. This contradicts rationality of every H-representation character. ∎

No faithfulness or rigidity of the induced representations is required. Even varying ranks and arbitrarily complicated finite presentations within the uniformly virtually residually-free class cause no difficulty.

**Corollary.** H cannot have a cofinal sequence of finitely generated virtually free subgroups.

For completeness the uniform index is automatic for rational SL₂. Every finite subgroup of SL₂(Q) is conjugate over R into SO₂, hence cyclic; a finite-order rational trace is a rational algebraic integer in [−2,2], so possible orders are 1,2,3,4,6. A finitely generated virtually free group is the fundamental group of a finite graph of finite groups (Karrass–Pietrowski–Solitar). Let each vertex group act freely on 12 points, via copies of its regular action. The restrictions of any two adjacent vertex actions to the common edge group are free actions on 12 points and therefore conjugate in S₁₂. Choose matching conjugations along a spanning tree and choose the necessary conjugating permutations for stable letters associated to remaining edges. Bass–Serre presentation now gives a homomorphism K_i→S₁₂ having a free action on each vertex group. The preimage of a point stabilizer has index at most 12 and intersects every conjugate vertex group trivially. It acts freely on the Bass–Serre tree and is free. Apply the theorem with M=12.

This excludes all locally virtually free groups, regardless of rank growth, and strengthens finite-isomorphism-type exhaustion exclusions to an infinite abstract class. Classical graph-of-groups facts are used only for this corollary.

## 4. Remaining gap for actual denominator stages

The actual groups H∩SL₂(Z[1/S]) and their finitely generated subgroups need not be virtually free or uniformly virtually residually free. In the canonical minimal-support case, the existence of one infinite-rank commensurated virtually free subgroup does not imply that groups generated by it and new denominator elements retain residual freeness or have a uniformly bounded index subgroup with that property. An amalgam with infinite finite-index edge groups can lose residual freeness. Hence this exclusion does not settle NIU or Springer.

The exact inverse-limit identities remain valid for arbitrary actual stages, but a proof that a degree-one class survives and all relevant degree-two classes die is still missing. A degree-dependent high-symmetric-power rank estimate at each fixed stage does not supply a surviving class for one fixed V.
