# Fixed-point-free Frobenius action and moment topology

Status: new exact module boundary, no contradiction. H is faithful Zariski-dense rational NIU candidate, V=Q² its natural module. For h≠1, det(h−I)=2−tr(h)≠0. Thus H acts freely on V\{0}, as also on R²\{0} and C²\{0}. The affine E=V⋊H is an infinite Frobenius group: nontranslation (v,h), h≠1, has unique fixed point (1−h)⁻¹v, while nonidentity translations have none. Distinct complements at two points intersect trivially.

## 1. Finite Frobenius complement arguments do not transfer

The finite perfect complement classification Zassenhaus (perfect finite Frobenius complement ≅SL₂(5)) assumes finiteness; see [Perfect Frobenius Complements](https://users.math.msu.edu/users/meierfra/preprints/frobenius/frobenius.pdf), whose arguments use finite kernel and complement. An infinite perfect linear group can act fixed-point-freely, e.g. SU(2) on C² (every nonidentity unitary determinant-one matrix has no eigenvalue 1). This compact example is not rational and violates full abstract uniqueness (Galois twists of its nonrational traces); it shows that perfectness plus finite-dimensional fixed-point-free action alone is not an infinite substitute.

For a finite list of nonidentity elements of rational NIU H, any sufficiently large good reduction prime avoids their finitely many denominators and nonzero determinants det(h−I), so each chosen reduced matrix remains fixed-point-free. But by strong approximation, a fixed finitely generated Zariski-dense core maps onto SL₂(F_q) at almost all q; its reduction contains nonidentity root elements fixing vectors. Hence one cannot replace the infinite complement by finite fixed-point-free reduction images. The problem lies in unbounded word length. The finite-list condition does not become a condition on the entire finite image.

There is a cohomology vanishing theorem for a fixed-point-free action of a **subnormal abelian subgroup**, P. M. Curran, [Fixed-point-free actions on a class of abelian groups](https://scispace.com/pdf/fixed-point-free-actions-on-a-class-of-abelian-groups-2h039xklzd.pdf). No nontrivial subnormal abelian subgroup of the actual nonabelian Zariski-dense H is provided by NIU: a noncentral abelian subnormal subgroup would have solvable Zariski closure, and repeated normality up the subnormal chain conflicts with simple algebraic quotient. If central −I is present its standard cohomology contraction already gives odd-weight H^*(H,V_n)=0. Absent −I, no such available subgroup.

## 2. Free augmentation/bar modules

The augmentation ideal I of the additive group algebra Q[V] has basis e_v−e_0 for v≠0. H freely permutes this basis, so I is a direct sum of regular QH modules (one per orbit of nonzero vectors). Its quotient I/I² is naturally V; more generally I^n/I^{n+1}≅Sym^n(V) over characteristic zero, by the usual symmetric-algebra associated graded of an abelian group algebra. This can be proved by direct limit of lattices in Q², each with Laurent polynomial augmentation algebra, and filtered colimits.

Likewise the normalized bar chains C_n(V,Q), n≥1, are free QH modules: each basis tuple has nonzero entries and a stabilizer fixing one is trivial. Their homology is V in degree 1 and ∧²V≅Q in degree 2, zero above, because V is a direct limit of rank-two free abelian lattices. This is an **unbounded** free complex, not a bounded projective resolution of V or Q. Scalar multiplication m on V commutes H, and acts on homology by m and m²; the two distinct weights separate these homologies in the derived category (the connecting class in Ext² is annihilated by their difference). No contradiction to a large projective dimension follows.

The I-adic completion has formal logarithm v↦log e_v and is canonically the completed symmetric algebra on V. Thus it does contain finite-dimensional simple H-submodules, while the uncompleted free module I has no nonzero finite-dimensional submodules (the translates of any nonzero finite-support vector under an infinite group span infinitely many independent vectors, by choosing disjoint translates). A claim that finite-dimensional representation semisimplicity splits I→V would therefore be false: even if all finite-dimensional extensions split, this source is infinite-dimensional.

## 3. Dense multiplicity-one moment embedding

Fix v≠0. For each n≥0 define F_n:QH→Sym^n(V) by
    Σ_h c_h h ↦ Σ_h c_h (hv)^{⊗n}.
Each F_n is H-linear for left regular action. The product map F is injective: points hv for distinct h are distinct by NIU. Given a finite nonzero linear combination, a polynomial on V taking value 1 at one selected point and 0 at all other finitely many points exists by elementary polynomial interpolation over Q. Its homogeneous terms detect a nonzero F_n.

Moreover every finite block of F is onto. The orbit Hv is Zariski dense in V since H is Zariski dense in SL₂ and SL₂ has dense nonzero orbit. A linear functional annihilating the image of a finite block would be a polynomial vanishing on Hv, hence identically zero; homogeneous grading forces all its components zero. Therefore QH is densely embedded as a cyclic left H-module in the product of pairwise nonisomorphic simple modules Sym^n(V), each appearing once.

This embedding is stronger than the standard polynomial matrix coefficient embedding into End(Sym^n), but it is **one-sided**. Define the moment topology on QH by the kernels of finite blocks; Q-discrete coefficients, completion = product of the Sym^n. The following is exact:
    
    Right multiplication R_k on QH is continuous for this topology
    if and only if kv lies in Qv.

Proof. If continuous, F_1∘R_k factors through some finite block of F, as a linear map (its kernel contains that block kernel). It is H-linear, since left and right multiplication commute, and the finite-block map is surjective. By irreducibility and pairwise nonisomorphism, only the Sym¹ block can contribute, and its endomorphism is scalar by absolute irreducibility. Evaluating at 1 gives kv=λv. Conversely if kv=λv then F_n∘R_k=λ^n F_n, proving continuity.

If all right multiplications were continuous, the completion's continuous commutant consists of diagonal scalars (same finite-block Schur argument), hence is commutative, forcing right regular H abelian. But in the actual ZD situation right multiplication by any k moving the line Qv is discontinuous; this holds already by the elementary calculation, independently of Springer full uniqueness.

Why full all-degree uniqueness cannot automatically remedy the topology: the intrinsic topology from all semisimple finite-dimensional quotients uses every map QH→V_n, parametrized by an arbitrary cyclic target vector w∈V_n; the moment topology selects only w=v^{⊗n} for each degree. Already in degree 1, another independent w supplies a quotient map not continuous for the selected topology. Thus uniqueness of isomorphism classes gives no uniqueness of equivariant quotient maps or continuity of the right action. No new irreducible is produced by these many maps (all have the same codomain).

## 4. Geometric interpretation and remaining target

The free orbit identifies H with Hv, so the right action can be recovered from an equivariant frame section on that rational orbit. For another independent vector w, the function hv↦hw is H-equivariant and necessarily nonpolynomial: a polynomial equivariant map V→V under ZD H is equivariant under SL₂, hence scalar (stabilizer of a nonzero vector is a root group, whose fixed vectors span that vector's line). This is precisely the discontinuity above. Such orbitwise functions are allowed on a countable rational set and need not be measurable/continuous in any completion.

Thus a new route would require proving a regularity property of these right-translation/frame maps from actual arithmetic and no finite quotients, not from abstract Springer isomorphism-class counts. No such regularity result obtained.
