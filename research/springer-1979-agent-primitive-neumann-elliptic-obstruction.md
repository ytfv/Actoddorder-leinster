# Primitive action, Neumann complements, and an elliptic-curve obstruction

**Status:** new unconditional exclusion of a substantive geometric branch. A Zariski-dense NIU subgroup M of SL₂(Q) cannot contain the full rational split torus. Furthermore in its action on G/M, a rational root group has infinitely many orbits. This does not establish a contradiction for infinitely many root orbits.

## 1. Primitive action constraints in the maximal full-commensurator branch

Let G=SL₂(Q), H the globally maximal Springer NIU subgroup of the preceding note, M=N_G(H) its unique maximal proper NIU overgroup, and Λ≤H the preserved infinite ZD subgroup commensurated by all G. The action on X=G/M is infinite primitive, and every root group U_q (unipotents fixing q∈P¹(Q)) acts freely: a nonidentity unipotent cannot belong to any conjugate of M.

For x=gM, the point stabilizer in Λ contains Λ∩gΛg⁻¹, of finite index. Thus Λ has finite orbits everywhere on X. For each finite tuple of points, its Λ-stabilizer is again finite index, ZD, and commensurated by H; by the previous all-representation detection theorem it detects every H-invariant subspace/intertwiner in every finite-dimensional H-module.

By contrast H has precisely one finite orbit, the basepoint. A finite H-orbit would be fixed pointwise (H has no finite quotient); if gM is fixed, then H≤gMg⁻¹. Every maximal NIU overgroup of H equals M by the normal-closure theorem, so gMg⁻¹=M and g∈M by maximal-proper self-normalization. All other H-suborbits are infinite.

Do not infer root-group transitivity from primitivity. Classical Neumann nonparabolic complements are examples for PSL₂(Z), not for PSL₂(Q); see [Brenner–Lyndon, Coset graphs](https://www.cambridge.org/core/books/abs/proceedings-of-groups-st-andrews-1985/coset-graphs/966D620C04648C70AD9664A478DCF26A).

## 2. Pairing from split tori inside NIU groups

If M contains two infinite split torus subgroups sharing a rational eigenline q, both lie in the triangular stabilizer B_q. The diagonal projection B_q→Q× has unipotent kernel, so is injective on M∩B_q. Hence M∩B_q is abelian. The two torus subgroups commute and therefore have identical eigenline pairs (centralizer of any noncentral split semisimple element is its torus).

Consequently all pairs of rational eigenlines of infinite split torus subgroups in M are pairwise disjoint or identical. Their union S⊂P¹(Q) admits a uniquely defined fixed-point-free involutive pairing f:S→S, equivariant under M.

If M contains the full standard torus T={D(a)=diag(a,a⁻¹):a∈Q×}, S contains M·∞∪M·0 and is infinite by Zariski density. Equivariance gives
\[
f(a^2x)=a^2f(x)\quad (a\ne0,\ x\in S).
\]
A finite-index subgroup T₀≤T gives the same equality for a in the corresponding finite-index multiplicative subgroup.

## 3. Elliptic square-ratio lemma

**Lemma.** Let m(z)=(Az+B)/(Cz+D) be any rational Möbius transform with all A,B,C,D nonzero and AD−BC≠0. For all but finitely many rational x, the equation
\[
v^2=\frac{m(xu^2)}{m(x)}
\]
has infinitely many rational pairs (u,v), with infinitely many distinct u². Exclude x=0 and zeros/poles of m.

Proof. For the parameter x transcendental, the smooth projective model E_x of the displayed equation is genus one: as a double cover of the u-line it has four distinct branch points, namely the two roots of Axu²+B and the two roots of Cxu²+D. It has distinct rational points P=(1,1), Q=(-1,1); choose P as origin.

Over the function field K'=Q(x)(√x,√m(x)), the change U=√x u, V=√m(x)v identifies E_x with the fixed smooth projective genus-one curve
\[
E:\quad V^2=m(U^2).
\]
Over an algebraic closure of Q choose an origin on E. Under the change of variables P maps to the generic point R=(√x,√m(x)) of E: U²=x is transcendental and the pair satisfies its defining equation. Q maps to σ(R), where σ(U,V)=(-U,V). This involution has geometric fixed points above U=0, since m(0) is finite nonzero. It is nontrivial, so on the elliptic curve it is of the form σ(Z)=W−Z for a constant point W (translate a fixed point to the origin; the only nontrivial order-two origin-preserving automorphism in characteristic zero is negation). The group-theoretic difference of images of Q,P is therefore W−2R. It is nonconstant as a rational map of the fixed elliptic curve (multiplication by 2 is finite nonconstant), and thus is not a torsion point over the function field: the n-torsion of a constant elliptic curve consists of finitely many constant geometric points, for each n.

So Q is not torsion on E_x over Q(x). Spread out over a nonempty open subset of the rational x-line where the family is smooth, with sections P,Q and identity P. For each n∈{1,…,12}, the equality [n]Q=P defines a proper closed subset of this open curve (separatedness and generic non-torsion); hence has only finitely many rational points. By [Mazur's rational torsion theorem](https://www.numdam.org/articles/10.1007/BF02684339/), a torsion point on a rational elliptic curve has order ≤12. Hence outside the union of those finitely many specialization exceptions, Q has infinite order in E_x(Q). Its multiples give infinitely many rational points. The discarded affine zeros/poles are finite and u² is a nonconstant finite-degree map, so there are infinitely many distinct square parameters u² with u,v nonzero finite. QED.

The finite-exception conclusion is important: this is not a heuristic generic-positive-rank claim or an appeal to density of rational squares in R.

## 4. Full split torus impossible in a ZD NIU subgroup

Suppose M is ZD NIU and contains T. Choose m∈M with all four entries nonzero (a nonempty Zariski-open condition). Choose x in the infinite pairing domain S avoiding the finite exceptional set of §3 and the points where x,f(x),m(x),f(m(x)) are 0 or ∞. This excludes only finitely many because the pairing is an involution, and m is injective and preserves S.

For each of infinitely many distinct t=u² supplied by the lemma, we have m(tx)=v²m(x). Equivariance under T and m gives
\[
m(t f(x))=f(m(tx))=v^2 f(m(x))
=\frac{m(tx)}{m(x)}f(m(x)).
\]
Thus the rational-function identity in t holds at infinitely many values:
\[
m(t f(x))=\frac{f(m(x))}{m(x)}m(tx).
\]
It is an identity globally. Evaluating at t=0 is legitimate and m(0)=B/D≠0, forcing the constant ratio to be 1. Injectivity of m now forces f(x)=x, contradicting the fixed-point-free pairing.

Therefore no Zariski-dense NIU subgroup of SL₂(Q) contains the full split torus, even without assuming projective transitivity.

## 5. Finite number of root-orbits impossible

More strongly, for any ZD NIU M≤SL₂(Q), U(Q) has infinitely many orbits on G/M.

Suppose there are k<∞ orbits. The same k applies to each conjugate root group U_q, by equivariance under conjugation. Let T_q be a full rational split torus in B_q complementary to U_q. It normalizes U_q and acts on the finite set of U_q-orbits. The kernel T_q,0 is finite index. In particular it preserves the orbit of the basepoint M. Since U_q acts freely, identify that orbit with the additive rational line, based at M and using a rational root parametrization.

Any D(a)∈T_q,0 acts on this line by an affine map with linear part a², by the conjugation identity D(a)E(t)D(a)⁻¹=E(a²t) (in the chosen root coordinate). Pick a with a²≠1, possible in the finite-index subgroup. Its affine action has a unique rational fixed point. All commuting T_q,0 elements fix the same point. Translate it to M by an element of U_q. The resulting conjugate of T_q,0 is contained in M, infinite split, and has q as one of its eigenlines because U_q fixes q.

Since q was arbitrary, the pairing in §2 is now defined on **all** P¹(Q). For the standard q=∞, conjugate M by an element of U to arrange that it contains a finite-index T₀ of the standard T; this retains the full pairing domain and NIU. Let L≤Q× be the finite-index multiplicative subgroup corresponding to T₀.

Choose m∈M with all entries nonzero. Choose a rational x satisfying §3, and let (u_i,v_i) be its infinitely many nonzero rational points with distinct u_i². There are finitely many coset pairs (u_i L,v_i L), so one occurs infinitely often. Pick one baseline (u₀,v₀) in that infinite set, avoiding the finitely many u₀² for which x'=u₀²x or f(x') or m(x') or f(m(x')) is 0 or ∞. This is possible since the pairing is globally defined and injective. Then for all points in the selected coset pair, define
\[
t_i=(u_i/u_0)^2,\quad s_i=(v_i/v_0)^2.
\]
Both come from elements of L. Since m(x')=v₀²m(x), the elliptic equation gives m(t_i x')=s_i m(x'). Equivariance under T₀ and m now yields
\[
m(t_i f(x'))=s_i f(m(x'))=\frac{m(t_i x')}{m(x')}f(m(x')).
\]
Infinitely many distinct t_i again give the rational-function identity, and evaluation at zero forces f(x')=x', contradiction.

Thus k cannot be finite. In particular a Neumann complementary factorization G=UM is impossible in the ZD rational NIU case.

No assertion is made that every ZD NIU group containing merely a finite-index torus is impossible without further hypotheses: the pigeonhole baseline may leave a partial pairing domain. The finite-orbit assumption is exactly what supplied a full pairing domain here.

## Remaining gap

In the primitive maximal NIU action constructed from the full-commensurator hypothetical H, every root acts freely with **infinitely many** orbits; Λ has finite orbits; H has one singleton orbit and infinitely-sized remaining orbits. These conditions strengthen the geometric restrictions but do not rule out an infinite-orbit action. Neither primitivity nor the pair-generation property has yet been shown to imply finitely many root orbits.


## 6. Strengthening: no finite-index split torus, no finite T-orbit on root quotient

The apparent partial-pairing caveat at the end of §5 can be removed. This agrees with the independently established earlier finite-index torus exclusion in the project.

Suppose M is ZD NIU and contains a finite-index subgroup T₀ of T, corresponding to L≤Q×. The pairing domain S from §2 consists of all points that belong to the eigenpair of a noncentral split element of M; it need not be the whole projective line. Use the elliptic square-ratio lemma on an arbitrary nonzero finite rational x, and pigeonhole infinitely many solutions in one coset pair (u_iL,v_iL), with distinct u_i². Choose a baseline (u₀,v₀), x'=u₀²x, and t_i=(u_i/u₀)², s_i=(v_i/v₀)² as before. Then for every selected i,
\[
m(t_i x')=s_i m(x').
\]
Choose an i with t_i≠1. The element
\[
h_i=m^{-1}D(v_i/v_0)^{-1}mD(u_i/u_0)\in M
\]
fixes x'. It is noncentral: otherwise conjugation by m carries the noncentral diagonal D(u_i/u₀) into T (up to a central sign), so m normalizes T, contradicting all its entries nonzero. Since M is NIU, this noncentral element fixing a rational line is split semisimple of infinite order, rather than triangular with repeated eigenvalue. Thus x' **automatically belongs to S**. Both x',m(x') are finite nonzero by the affine choices; neither partner can be 0 or ∞, since those already form a pair under T₀. The same rational-function identity now applies on S without needing a full pairing domain. Contradiction.

Hence **no ZD NIU subgroup of SL₂(Q) contains even a finite-index subgroup of any rational split maximal torus**.

Consider the T-action on the root orbit space \(\mathcal Y=U\backslash G/M\). For \(\mathcal O=UgM\), its stabilizer is precisely
\[
T_{\mathcal O}=\pi_T(B\cap gMg^{-1}),\quad B=UT,
\]
where \(\pi_T:B\to T\) is the diagonal projection. Indeed t preserves UgM iff t gM=u gM for some u∈U, iff u⁻¹t∈gMg⁻¹. The projection is injective on the NIU intersection. If the intersection contains any noncentral element, it is abelian and therefore contained in the centralizer of that element, a split torus conjugate to T by U; otherwise it is central. Thus each T-orbit is naturally T/T_{\mathcal O} with stabilizer a multiplicative subgroup conjugate back into M by rational elements.

If a T-orbit were finite, T_{\mathcal O} would have finite index in T. The foregoing would produce a finite-index split torus subgroup in gMg⁻¹, impossible. Equivalently, T_{\mathcal O} acts by commuting affine maps on the free U-orbit, and a nontrivial scaling has a unique rational fixed point; conjugating that point to gM supplies the forbidden torus. Therefore **every T-orbit on U\G/M is infinite**, a stronger conclusion than merely infinitely many U-orbits.

## 7. Why abstract amenability does not force a finite orbit

The Borel B=U⋊T is amenable, but its amenability imposes no finite orbit on the above root quotient merely from freeness of U. For an elementary model, let B act on itself by left multiplication. U acts freely, U\B≅T, and T acts regularly with one infinite orbit; more generally on B/L for L≤T of infinite index, U acts freely (since U normal and U∩L=1) and the root quotient is T/L, again an infinite T-orbit. These actions admit B-invariant means by amenability. Thus an invariant mean, even if one could construct one on the actual root quotient, does not by itself give the needed finite orbit. This elementary model is not a primitive G-action or a rational Springer countermodel; it only excludes an inference based on Borel amenability alone.

In the full-commensurator primitive case, finite-adelic density also gives G=SL₂(Z)H (invert G=HSL₂(Z)), hence X is a transitive SL₂(Z)-set with stabilizer M∩SL₂(Z). The finite Λ-orbits in §1 have unbounded sizes: if uniformly bounded by n, every Λ-permutation would have order dividing lcm(1,…,n), whereas the G-action kernel is central by maximal proper M and simplicity of PSL₂(Q), and Λ has infinite-order elements. Thus no bounded-degree finite-permutation compression follows from the finite Λ-orbit fact.

**Open next step:** derive a finite T-orbit from the additional primitive/full-commensurator/pair-generation structure, not from freeness or amenability alone; or find a different contradiction.


## 8. Lean verification of the affine pivot

`Springer/PrimitiveAffine.lean` (source commit 1e9d089e3d6edc089ba4c59d22b754897d63ea77) has three declarations: `affine_fixed`, `affine_fixed_unique`, `common_affine_fixed_point`. They formally prove that a commuting family of maps of the rational affine line with one nonidentity square scaling has a unique common rational fixed point, using the explicit candidate b/(1−a²). The isolated workflow commit 130b28bcbef2a025298fd4fa0e8a54df06ca54b7 passed [GitHub Actions run 52734049597, job 163210527004](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52734049597/job/163210527004). Each #print axioms report was exactly [propext, Classical.choice, Quot.sound]; no sorryAx. The only warnings were stylistic tactic-linter suggestions. This validates the arithmetic affine fixed-point pivot, not the full unformalized elliptic/primitive action argument.

Since the residual maximal H satisfies pair-generation, adjoining any g∉M to H generates G (it contains gHg⁻¹); in particular adjoining any one nonidentity unipotent does so. Nevertheless a group generated by a point stabilizer and one translation need not have a transitive translation subgroup. The relative orbit graph is connected but has infinite subdegrees, as all H-orbits off the basepoint are infinite. There is presently no proof this graph has finite valence, a compact quotient imposing finite T-orbits, or any other property that completes the NIU contradiction.
