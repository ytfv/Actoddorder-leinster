# Finite-index nonsplit torus criterion and centralizer extraction

This note establishes a new sufficient condition in the rational image reduction of Springer 19.79. It does **not** establish that a torus meeting the sufficient condition must occur.

## Theorem

Let H≤SL₂(Q) be Zariski dense, dense in SL₂(Q_p) for every prime p, and have no nontrivial finite quotient. If H∩T(Q) has finite index in T(Q) for some nonsplit rational maximal torus T of SL₂, then H=SL₂(Q).

Here T is the determinant-one multiplicative group of a quadratic field embedded in M₂(Q).

### 1. Two norm forms and the twisting family

By Zariski density choose h∈H not normalizing T, and set T₁=T and T₂=hTh⁻¹. Choose nonsingular anisotropic rational binary quadratic forms q₁,q₂ whose special orthogonal groups are T₁,T₂. Such forms are the field norm under rational identifications of Q² with the corresponding quadratic field. Their two projective roots are their eigenline pairs over Qbar. These pairs are disjoint: sharing one root would force sharing its Galois conjugate, hence the same torus. Write W_i=H∩T_i(Q), finite-index subgroups by conjugation.

For every nonzero rational vector w=(x,1), consider the projective curve

    C_w: q₁(y)=q₁(w)s²,   q₂(y)=q₂(w)t²,    [y₁:y₂:s:t]∈P³.

The point P_w=[x:1:1:1] is rational. The curve is smooth and geometrically connected of genus one. Indeed after geometric rescaling of s,t it is a degree-four cover of P¹ by two square roots of quadratic polynomials with simple disjoint branch pairs. The two quadratic extensions are independent because their branch sets are distinct, and there are four branch points with two preimages of ramification index two each. Riemann–Hurwitz gives genus one. Smoothness also follows directly from independent gradients: when s,t are both nonzero the s,t partial derivatives separate the equations; when just one vanishes, the corresponding simple root ensures its gradient is nonzero. They cannot both vanish.

The involution iota:(y,s,t)↦(y,−s,t) has four geometric fixed points. Thus, in the elliptic curve law with origin P_w, it is negation followed by translation. Define the rational point Q_w=iota(P_w)−P_w.

Only finitely many rational x give torsion Q_w. To see this, identify every C_w over Qbar with the fixed curve C:q₁(y)=S²,q₂(y)=T² by rescaling square roots. In a fixed group law on C the involution is P↦c−P with fixed c, so the image of the elliptic-curve difference Q_w is c−2P, where P is the image of P_w (and group differences are unaffected by translating origins). By Mazur's torsion theorem for elliptic curves over Q, a rational torsion point has order at most 12. Hence if Q_w is torsion, P lies in the finite union of the inverse images of E[n] under P↦c−2P for n≤12. Each is finite and has only finitely many possible projective y-coordinates x. This argument is independent of the choices of square root scaling.

### 2. A sequence accumulating at a branch point at an odd split prime

Choose a sufficiently large odd prime p splitting the common quadratic field of T₁,T₂, and avoiding all coefficient denominators, discriminants and the resultant of the two quadratic forms. Such primes exist by quadratic reciprocity/Dirichlet's theorem, or Chebotarev. Choose an affine coordinate in which all four distinct roots remain finite modulo p. In Q_p let β be a root of q₁(x,1). Then q₂(β,1) is a unit, after integral normalizations of the forms.

Multiplying q₂ by a rational unit does not change its norm-one torus. Choose that unit so q₂(β,1) is a square in Q_p, by prescribing its nonzero residue mod p. Keep the notation q₂ for the rescaled form. There is a nonempty p-adic open set of x arbitrarily close to β with q₁(x,1) a nonzero square in Q_p, because the derivative at the simple root is a p-adic unit: q₁ maps a sufficiently small neighborhood of β bijectively onto a neighborhood of 0, which contains nonzero squares. In that neighborhood q₂(x,1)/q₂(β,1) lies in 1+pZ_p and thus q₂(x,1) is also a square.

Select a rational x in such an open set, sufficiently close to β, and outside the finitely many torsion exceptions in Section 1. Put w=(x,1). Choose local square roots A=√q₁(w), B=√q₂(w), with B close to b=√q₂(β,1). The fixed curve C of Section 1 has good reduction at p (the same independent-gradient proof works modulo p), and the Q_p-isomorphism

    C_w→C, [y₁:y₂:s:t]↦[y₁:y₂:As:Bt]

sends P_w to P' near the point O=[β:1:0:b]. The point O is fixed by iota, so taking O as origin on C makes iota precisely negation. For x sufficiently close to β, P' belongs to the kernel of reduction E₁(Q_p) of this elliptic curve with origin O; this is a p-adic formal group and multiplication by integers is continuous in their Z_p-adic argument.

The rational sequence P_w+nQ_w on C_w corresponds under this isomorphism to (1−2n)P' in the O-origin group law. Choose distinct ordinary integers n_j with n_j→1/2 in Z_p (possible because p odd). Then these images converge to O. Since Q_w is infinite order, they are all distinct rational points of C_w. In the affine chart y₂=1, after discarding finitely many terms, write them as

    (y_j,s_j,t_j) with y_j=(x_j,1), s_j,t_j∈Q×.

Then s_j→0 and t_j→b/B≠0 in Q_p. Infinitely many projective y_j are distinct, since C_w→P¹ has finite degree four. Pass to such a subsequence.

### 3. Obtain both unipotents and p-unbounded split scaling at the same rational line

For each i and each y_j there is a unique element u_i(j)∈T_i(Q) taking w to y_j/s_{i,j}, where s_{1,j}=s_j and s_{2,j}=t_j: in the quadratic-field coordinates this is multiplication by the quotient of the two field elements, which has norm one by the curve equations.

Since W_i has finite index in T_i(Q), pass to an infinite subsequence on which the pair of W_i-cosets of u_i(j) is fixed, and choose a base index j₀ therein. Put X=y_{j₀} as a vector and

    a_i(j)=u_i(j)u_i(j₀)⁻¹ ∈ W_i⊂H.
    b_j=a₁(j)⁻¹a₂(j) ∈ H.

Each a_i(j) sends X to (s_{i,j₀}/s_{i,j}) y_j. Therefore each b_j fixes the line QX, with eigenvalue on X equal to

    λ_j = (t_{j₀}/t_j)(s_j/s_{j₀}) → 0 in Q_p.

In particular some b_j has λ_j≠±1 and hence two distinct rational eigenlines X,Z.

Suppose all b_j commute. Then all fix the second rational eigenline Z of this particular b_j. In projective coordinates, a₁(j)(Z)=a₂(j)(Z) for every j. Let f_i be a fractional linear coordinate over Qbar taking the two eigenlines of T_i to 0 and ∞. The elements of T_i act in that coordinate by scaling. Because a_i(j) maps X to the line y_j, the two fractional linear maps

    M_i(y) = f_i⁻¹(f_i(y) f_i(Z)/f_i(X))

coincide on infinitely many distinct projective points y_j. Hence M₁=M₂. Each is nonidentity because X≠Z, and its fixed point pair is exactly the pair of eigenlines of T_i. Those pairs are disjoint, a contradiction.

Thus two b_j do not commute. Since all stabilize X, their commutator is a nonidentity unipotent fixing X (in a basis with X first, the diagonal homomorphism of the upper triangular group kills commutators). Also choose some b_j with v_p(λ_j)>0 by the convergence just proved, and invert it if desired.

### 4. Relative elementary arithmeticity finishes under the original Springer reductions

After rational change of basis sending X to e₁, H contains U(a)=[[1,a],[0,1]] with a∈Q× and a triangular element b whose diagonal is (λ,λ⁻¹), where v_p(λ)≠0. Conjugation by b acts on upper shears by U(z)↦U(λ²z). Consequently H contains U(a·Z[λ²,λ⁻²]) by taking powers and products. Writing λ=c/d in lowest terms, Bézout applied to c²,d² proves Z[λ²,λ⁻²] contains 1/c,1/d, in particular Z[1/p]. Thus H contains U(aR) for R=Z[1/p].

Zariski density supplies a conjugate root group fixing a line different from X. Choose a rational basis of the two fixed lines. In this basis H contains U(a'R) and L(b'R) for nonzero rational a',b'. Choose a positive integer m divisible by suitable numerators and denominators so mR⊂a'R∩b'R. The relative elementary theorem of Vaserstein–Liehl states that the subgroup generated by U(mR) and L(mR) has finite index in SL₂(R): see e.g. Theorem 4.1 with footnote 3 of *On Converse Theorems for Hilbert Modular Forms Assuming Unramified Twists*, https://academic.oup.com/qjmath/article/76/4/1283/8313430 (or Hutchinson, *The second homology of SL₂ of S-integers*, Theorem 2.1, where the printed diagonal condition has a typo).

In the chosen rational basis, H thus intersects SL₂(Z) in a finite-index subgroup. Rational basis change preserves Zariski density, local density and absence of finite quotients. The unconditional adelic factorization theorem in springer-1979-agent-arithmetic.md now applies, and gives [SL₂(Q):H]=[SL₂(Z):H∩SL₂(Z)] finite. SL₂(Q) has no proper finite-index subgroup, so H=SL₂(Q). ∎

This conclusion uses the original Springer-derived all-place density/no-finite-quotient hypotheses in its last step. It does not assert that a finite-index norm-one nonsplit torus alone forces all rational primes to occur in a group.

## 5. Extracting the missing finite-index torus from integral conjugacy classes

Now additionally assume Γ=H∩L infinite, where L=SL₂(Z), so H is dense in finite adeles and S=H L by the earlier arithmetic theorem. Fix an integral hyperbolic g∈Γ (such g exists if Γ is infinite, since finite-order rational matrices have bounded order and an infinite torsion linear subgroup here would contradict the bound on finite subgroup orders; choose an infinite-order element, which in L is hyperbolic or parabolic; in the prospective unipotent-free branch it is hyperbolic). Its centralizer T=C_S(g) is a norm-one real quadratic torus over Q, nonsplit because integral hyperbolic matrices cannot have rational eigenvalues: such eigenvalues would be integer units ±1 by the rational-root test.

There is an exact bijection

    (T∩H)\T/(T∩L)  ↔  {Γ-conjugacy classes of elements
                          simultaneously L-conjugate and H-conjugate to g}.

For t∈T, choose k_t∈H∩tL using S=HL. Map t to the Γ-class of k_t⁻¹ g k_t, which lies in Γ because k_t=tℓ_t with ℓ_t∈L. Changing k_t within the same coset multiplies it on the right by an element of Γ. If s=a t c with a∈T∩H,c∈T∩L, then k_s can be chosen a k_t, yielding the same class. Conversely, if the two classes coincide, there is γ∈Γ with k_t⁻¹g k_t=γ⁻¹k_s⁻¹g k_sγ. Thus a=k_sγ k_t⁻¹ lies in T∩H, and sL=a tL, so s=a t c for c∈T∩L. The image is exactly as claimed: if a matrix in Γ has expressions k⁻¹gk=ℓ⁻¹gℓ for k∈H,ℓ∈L, then kℓ⁻¹ lies in T and provides the preimage.

The group T∩L is virtually cyclic by Dirichlet's unit theorem in the real quadratic order determined by the integral lattice. Since it contains the infinite-order element g∈H, its intersection with H has finite index in T∩L. Consequently the displayed Γ-class set is finite if and only if T∩H has finite index in T. The theorem above then proves H=S under the Springer reductions.

What remains: prove that for at least one integral hyperbolic g this simultaneous H/L conjugacy class splits into only finitely many Γ-conjugacy classes. It is known that an integral hyperbolic trace gives only finitely many L-conjugacy classes, but the chosen single L-class can split infinitely in the infinite-index subgroup Γ. Representation uniqueness of H only gives characters constant on H-conjugacy and does not visibly bound this splitting. Finite quotients of the virtually free Γ can distinguish distinct Γ-classes but cannot be extended automatically to finite-dimensional representations of H. No proof of the remaining extraction is claimed.

## 6. Extension: finite index in a cofinite-prime torus unit group

The theorem still holds under the weaker assumption that W=H∩T_F has finite index in T_F, where F is any finite set of split primes of the quadratic field, and T_F⊂T(Q) consists of norm-one elements whose two eigenvalues over Q_q are units for every q∈F. (At nonsplit primes the norm-one condition already gives units.) This condition is intrinsic and is preserved under rational conjugation, so W_i has finite index in the corresponding T_{i,F} for both conjugate tori.

Choose the split target prime p outside F, and perform Section 2 including choice of a rational x with Q_w infinite order. We refine the sequence n_j to ensure that the elements used in Section 3 can be taken in T_{i,F} before applying the finite-index pigeonhole argument.

For each q∈F, E_w(Q_q) is compact and has an open formal subgroup near the identity (also for bad reduction, using the local elliptic group). Choose a positive integer M₀ with M₀ Q_w in each such subgroup. Put d=v_p(M₀). Select an integer n₀ with n₀≡1/2 mod p^d (when d=0 there is no restriction). The rational point P_w+n₀Q_w is not a branch point for either projection because both rational norm forms are anisotropic. Hence the functions u_i(n), viewed as functions of the rational point P_w+nQ_w via the well-defined vector y/s_i in the projective coordinates, are q-adically continuous near this base point and take values in T_i(Q_q). For points sufficiently close at q their ratios u_i(n)u_i(n₀)⁻¹ have unit eigenvalues at q, since the compact subgroup of unit eigenvalues of the split torus is open.

Replace M₀ by M=M₀·∏_{q∈F}q^k for a sufficiently large k. Since M₀Q_w already lies in a formal subgroup at each q, multiplication by large powers of q sends it arbitrarily close to zero. Thus n≡n₀ mod M suffices for all the required q-adic neighborhoods. This refinement does not change v_p(M)=d. By the Chinese remainder theorem there exist distinct integers n_j≡n₀ mod M with n_j→1/2 in Z_p. They satisfy exactly the same p-adic branch convergence as before, while for all j and both i the elements

    u_i(n_j)u_i(n₀)⁻¹ ∈ T_{i,F}.

Use the finite W_i-cosets of these relative elements, pass to an infinite common-coset subsequence and choose the base j₀ there. Then u_i(n_j)u_i(n_{j₀})⁻¹∈W_i, precisely as in Section 3. Every subsequent step is unchanged, giving both the aligned unipotent and the p-unbounded scaling and hence H=S.

Thus a candidate proper H must meet every nonsplit quadratic torus in infinite index even after restriction to norm-one elements integral at any finitely many specified split primes. This weakening does not yet provide existence of an appropriate torus.

## 7. Partial-adelic factorization without assuming the integral intersection infinite

The exact factorization and centralizer-class obstruction can also be localized. Choose a finitely generated Zariski-dense subgroup K⊂H, and let S₀ be a finite set of primes containing the denominators of its generators. Write L_{S₀}=SL₂(Z[1/S₀]). Strong approximation now implies that the closure of K in the compact group ∏_{p∉S₀}SL₂(Z_p) is open.

Consider the restricted product G^{S₀}=∏'_{p∉S₀}SL₂(Q_p). The closure of the projection of H to G^{S₀} contains the open compact just obtained. Thus for each p∉S₀, its intersection with the supported one-place SL₂(Q_p) contains a principal congruence subgroup. That intersection is normal under the dense projection of H to SL₂(Q_p), hence under the whole local group; elementary conjugations by diagonal matrices then show the intersection is all SL₂(Q_p). The finite-support products are dense, proving the projection of H is dense in G^{S₀}. Consequently

    SL₂(Q) = H L_{S₀}

by intersecting each open adelic coset with H. This needs no assumption H∩SL₂(Z) infinite.

Put Γ_{S₀}=H∩L_{S₀}. The same argument as Section 5 gives, for any infinite-order g∈Γ_{S₀} with nonsplit quadratic centralizer T, an exact bijection

    (T∩H)\T/(T∩L_{S₀}) ↔ Γ_{S₀}-classes simultaneously
                                        L_{S₀}-conjugate and H-conjugate to g.

The proof uses the displayed factorization instead of S=H L; all steps remain valid. The centralizer T∩L_{S₀} is an S₀-unit norm-one subgroup of a quadratic order localized at S₀, so is finitely generated. If T∩H contains a finite-index subgroup of T∩L_{S₀}, finiteness of the class set suffices for the nonsplit torus theorem exactly as before. A concrete rank-one instance is an imaginary quadratic centralizer with precisely one split prime of the field in S₀: its norm-one localized unit group has rank one (split primes each contribute one rank, inert and ramified primes contribute none, and the archimedean norm-one unit group has rank zero). An infinite-order g in the intersection therefore spans a finite-index subgroup.

This formulation extends the possible class-count approach to the branch where the standard integral intersection is finite, but still leaves the class-count problem itself unproved.
