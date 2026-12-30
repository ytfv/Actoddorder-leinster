# Exact twisted virtual Ext and finite-dimensional submodule obstruction

Let H ≤ SL₂(Q) satisfy Springer uniqueness, with all irreducible complex representations precisely the standard symmetric powers; H is perfect. Let A ≤ H be any Zariski-dense subgroup commensurated by H (no finite generation, finite-covolume or local tree hypothesis). Let V=Sym^r(C²), r≥1, with its standard H-action. Define

    E = colim_{A₀≤fi A} H¹(A₀,V)

over restriction maps, and let H act on virtual classes by conjugation and the H-module action on V. All finite-index subgroups of A are naturally Zariski-dense, since SL₂ is connected.

**Theorem 1.** Restriction induces an isomorphism H¹(H,V) ≅ E^H.

Proof: a cocycle b:H→V has conjugate b_h(x)=h b(h⁻¹xh)=b(x)+(x−1)b(h), so its virtual class is invariant. For injectivity, if b vanishes up to coboundary on some finite-index A₀, subtract that coboundary. For arbitrary h, the intersection A₀∩hA₀h⁻¹ is finite index in A₀. On it both b and b_h vanish, hence (x−1)b(h)=0 for all x in a Zariski-dense subgroup. Because r≥1, V has no invariant vector; thus b(h)=0 for all h.

For surjectivity let an invariant class be represented by c:A₀→V. For h∈H define c_h(x)=h c(h⁻¹xh) on hA₀h⁻¹. Invariance of the class means that on some finite-index subgroup L_h of A₀∩hA₀h⁻¹ one has

    c_h(x)−c(x)=(x−1)v_h.

The vector v_h is uniquely determined: two choices agree on the intersection of their supporting finite-index subgroups, which is naturally dense and has no invariants in V. For g,h∈H, restrict to an intersection of finite-index subgroups in A₀ where all terms are defined; commensuration ensures such a subgroup exists. The identity c_gh−c=(c_g−c)+g·(c_h−c) (where g· denotes conjugation on the argument too) gives v_gh=v_g+g v_h by uniqueness. Thus b(h)=v_h is a global cocycle. If h∈A₀, the ordinary cocycle identity yields c_h−c=δc(h), hence b(h)=c(h) exactly. This proves surjectivity. QED.

**Theorem 2.** Every finite-dimensional H-invariant subspace W⊂E is fixed pointwise by H.

Proof: each virtual class represented on A₀ is fixed by A₀, because inner conjugation including the coefficient action acts trivially on group cohomology (explicit cocycle calculation as above). Intersecting the stabilizers of a basis of W gives a finite-index subgroup A_*≤A acting trivially on W. Since A_* is naturally Zariski-dense, the restriction to A_* of any nontrivial symmetric power of the natural representation is nontrivial. All composition factors of W as H-representation must therefore be trivial by Springer uniqueness, because A_* acts trivially on W and hence on its subquotients. The image of H on W is consequently conjugate to a subgroup of upper unitriangular matrices, hence solvable. Perfectness forces that image to be trivial. QED.

Together these theorems identify the entire locally finite H-submodule of E with H¹(H,V), with trivial H-action. The result applies to a dense local vertex group, a dense integral core, or the canonical minimal-support virtually free commensurated subgroup. It removes a need for strict amalgam or cube descriptions when extending invariant **twisted** first cohomology. It also rules out obtaining a new finite-dimensional nontrivial representation simply from finite-dimensional orbit spans of twisted virtual classes. It extends the earlier additive-character result (which used local amalgam structure) and complements the dense-intersection Ext injection criterion on the quotient branch (41992281).

**Limitations.** This does not show H¹(H,V)=0. Springer uniqueness only controls simple composition factors and does not forbid extensions of distinct standard modules. For r=0, uniqueness of v_h fails and the surjectivity construction has a central obstruction; do not infer the trivial-coefficient version from this proof. No invariant twisted virtual class detecting a missing unipotent has been constructed. The exact nonidentity-unipotent existence gap remains open; no contradiction to all hypotheses is established.

## Short direct proof of universal algebraic density

The same hypotheses imply a sharper structural statement, without invoking cocycles or a local amalgam. For **every** finite-dimensional complex representation σ of H (not necessarily semisimple), the Zariski closure of σ(A) equals that of σ(H), and likewise for every finite-index subgroup of A.

Indeed, put L=Zcl σ(H), N=(Zcl σ(A))⁰. Commensuration of A makes N invariant under conjugation by σ(H): finite-index subgroups have the same identity component of their algebraic closure, and the intersections of A with its conjugates are finite index in both. The algebraic normalizer of N is closed, hence N◁L. Take a faithful finite-dimensional algebraic representation of the affine quotient L/N (the quotient of an affine algebraic group by a closed normal subgroup is affine). Its composition with σ maps A to a finite group, by the definition of N. Its restriction to a finite-index subgroup A' of A is therefore trivial. Springer uniqueness implies all simple constituents are trivial, since A' is naturally Zariski-dense and no nontrivial symmetric power can be trivial on it. Hence the quotient image of H is solvable, and perfectness forces it to be trivial. The faithful quotient representation shows L=N. As any finite-index subgroup of A has the same identity component of its image closure, the claimed universal density follows.

This is a direct alternative to the first-cohomology detection argument in 41992281 for commensurated subgroups. It extends the earlier local-vertex density proof to all naturally dense commensurated subgroups; finite generation of an image and residual finiteness are unnecessary. It does not show density for arbitrary intersections not containing such a subgroup, nor produce any new elements of H.
