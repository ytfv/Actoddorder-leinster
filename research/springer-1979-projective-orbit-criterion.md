# Projective orbit transitivity: explicit counterexample and a relative criterion

This note separates mere projective transitivity from the stronger orbit condition that would resolve the remaining Springer branch.

## 1. Explicit Zariski-dense unipotent-free projectively transitive subgroup

Let L=PSL₂(Z)=⟨s,r | s²=r³=1⟩, where s is the usual order-two generator and u=sr is a generator (up to convention/inverse) of the parabolic stabilizer U of ∞ in P¹(Q).

Define an action of L on the countable dart set

D={a_n,b_n,c_n,d_n : n≥0} ∪ {e}.

The order-two permutation s swaps a_n with b_{n+1} for all n≥0, swaps c_n with d_n for all n≥0, and swaps b_0 with e. The order-three permutation r cycles (a_n b_n c_n) for each n≥0 and fixes d_n and e. These permutations define an action of the free product C₂*C₃. They encode a one-ended ribbon tree with a spine extending in one direction, two leaf edges at the initial vertex and one leaf edge at each later vertex.

With composition right-to-left, u=sr acts by a single bi-infinite cycle

⋯ → a_3 → a_2 → a_1 → a_0 → e → b_0 → d_0 → c_0 → b_1 → d_1 → c_1 → b_2 → ⋯.

In particular U=⟨u⟩ acts freely and transitively on D. Let Γ=Stab_L(a_0). The action is transitive, and transitivity of U gives L=UΓ, hence L=ΓU by inversion. Since P¹(Q)=L/U, Γ acts transitively on the entire rational projective line. On the other hand no nonidentity conjugate of u^k can belong to Γ: such membership would yield a fixed dart of u^k, impossible. Every parabolic element of PSL₂(Z) is conjugate to such a power, so Γ has no parabolics.

Γ is Zariski dense. For each leaf dart d_n choose g_n∈L with g_n a_0=d_n; then g_n⁻¹r g_n∈Γ has order three. These determine distinct order-three subgroups: equality of the subgroups for m,n would force g_m g_n⁻¹ into N_L(⟨r⟩)=⟨r⟩ by the free-product normal form, hence d_m=d_n since r fixes each leaf. Thus Γ contains infinitely many distinct order-three subgroups. A discrete elementary subgroup of PSL₂(R) cannot contain even two distinct order-three subgroups: it would have to preserve a boundary set of at most two points or a point of the hyperbolic plane, and in the latter case the rotation group at that point has a unique order-three subgroup. Therefore Γ is nonelementary and Zariski dense.

Let H be the full preimage of Γ in SL₂(Z). Then H is Zariski dense in SL₂, has no nonidentity unipotent, and is transitive on P¹(Q). Its stabilizer of *every* rational line is exactly {±I}: an integral determinant-one matrix with rational eigenvalue has eigenvalue ±1 (rational algebraic unit), and a noncentral such matrix would be projectively parabolic. Thus the scalar stabilizer subgroup is {±1}, of infinite index in Q×.

This is an explicit counterexample to the implication “finitely many projective orbits ⇒ a large split torus intersection or a nontrivial unipotent”, for general Zariski-dense rational subgroups. It is not a Springer counterexample: H is an integral nontrivial subgroup and has nontrivial finite congruence quotients.

## 2. Partner pairing for any NIU rational H

Now let H≤SL₂(Q) be Zariski dense and unipotent-free. For a rational line x, write H_x for its projective stabilizer. Eigenvalue on x gives an injective homomorphism H_x→Q×, since kernel would consist of unipotents. Thus H_x is abelian.

If H_x contains a noncentral element h, its other eigenspace y is rational and distinct: repeated rational eigenvalue would imply central or unipotent up to sign, and in the latter case its square would be a nonidentity unipotent. Every element of H_x commutes with h and therefore preserves both eigenspaces. Also H_y is abelian and contains h, so likewise preserves x. Thus H_x=H_y. This defines an H-equivariant fixed-point-free partner involution τ on the locus of points with noncentral stabilizer.

If H is projectively transitive with such a stabilizer, τ is global; an element carrying x to τx carries τx back to x, hence swaps the two eigenspaces, has trace zero and squares to −I. In particular a projectively transitive torsion-free (also projectively torsion-free) NIU subgroup must act regularly modulo its central kernel: there is no noncentral stabilizer. This is weaker than a large scalar intersection and is compatible with the example above.

## 3. A relative cusp-orbit criterion under the Springer hypotheses

**Proposition.** Let H≤SL₂(Q) be Zariski dense with no nontrivial finite quotients. Write Γ=H∩SL₂(Z). If there is even ONE H-orbit O⊂P¹(Q) on which Γ has finitely many orbits, then H contains a nonidentity unipotent.

Proof. Assume H is NIU. On any H-orbit either all stabilizers are central or all have a noncentral element.

Suppose O is of the latter type. The partner τ is defined on O, though it may take values in another H-orbit. For each rational line x choose a primitive integer vector v_x, unique up to sign, and set Δ(x)=|det(v_x,v_{τx})|∈Z_{>0}. Since Γ acts integrally unimodularly, it preserves primitive vectors and Δ is Γ-invariant. By the finite Γ-orbit assumption, Δ is bounded on O.

Choose any noncentral split h in a stabilizer on O. It has distinct rational eigenvalues λ,λ⁻¹ with λ∈Q×\{±1}, so for some finite prime p one eigenvalue has negative valuation −d<0, and call its eigenspace the expanding line in Q_p; the other is the contracting line. By Zariski density choose g∈H carrying a fixed partner pair in O×τ(O) so neither member is the contracting line (finitely many proper algebraic exclusions). Let v,w be their primitive integer vectors. Both have nonzero component along the expanding eigenline in Q_p. Hence for n→∞, the minimum p-adic coordinate valuations of h^n v and h^n w are −nd+c_v and −nd+c_w respectively, for fixed constants c_v,c_w (dominant eigencomponent). To normalize each rational vector to a primitive integer vector, multiply by a rational scalar of valuation nd−c_v or nd−c_w, respectively. Since det(h)=1, this gives

v_p(Δ(h^n[v])) = 2nd−c_v−c_w+v_p(det(v,w)) → +∞.

All h^n[v] lie in O, contradicting boundedness of Δ there. Thus stabilizers on O must be central.

Let Z_H=H∩{±I}. Then O≅H/Z_H as an H-set, and Γ contains Z_H. Finitely many Γ-orbits on O means [H:Γ]<∞. A group with no finite quotients has no proper finite-index subgroup (coset action), hence H=Γ. But a nontrivial subgroup of SL₂(Z) has a nontrivial finite congruence quotient, contradiction. QED.

Consequently a hypothetical Springer NIU image must have infinitely many integral-Γ orbits inside EVERY individual H-orbit of rational lines, not merely infinitely many Γ-orbits on the full projective line. This sharpened criterion uses neither adelic density nor any classification of transitive subgroups, but deriving that finite relative orbit condition from representation uniqueness remains open.


## 4. Ordered pair orbits and exact Borel factorization

Every NIU H has infinitely many H-orbits on ordered pairs of distinct rational lines. Fix one line x. The H-orbits of ordered pairs (x,y), y≠x, correspond exactly to H_x-orbits on the complement of x. If H_x is central, these are singleton orbits. Otherwise H_x lies in a rational split torus and preserves the distinct partner τx. In coordinates sending x,τx to ∞,0, the action on the remaining Q× is scaling by λ² for λ in the eigenvalue subgroup W≤Q×. Consequently distinct rational square classes Q×/(Q×)² give distinct H_x-orbits, and there are infinitely many. Thus finite orbit count on ordered pairs (in particular projective 2-transitivity) would force a unipotent even without the no-finite-quotients assumption.

For transitive H, the exact rational group factorization is S=HB with S=SL₂(Q) and B the upper triangular line stabilizer. The set of right cosets H\S identifies with (H∩B)\B, not automatically with the additive unipotent group. The injective eigenvalue map identifies H∩B with W; in the noncentral case a rational basis fixing the first line simultaneously diagonalizes it. In this coordinate system, right multiplication by U(Q) acts freely on each of its orbits, and their quotient set identifies with W\Q×. The counterexample in Section 1 has W={±1}. Thus the factorization alone gives no finite/cofinite scalar index, and even knowing the full H action on projective points does not establish finite vector-orbit count. Under the full Springer hypotheses only the relative integral-orbit criterion of Section 3 has been proved here.
