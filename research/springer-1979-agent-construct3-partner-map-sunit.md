# Rational split-torus partners and exact S-unit power obstructions

## 1. Partner map in a rational NIU group

Let H≤SL₂(Q) have no nonidentity unipotent. Put X⊆P¹(Q) equal to the rational lines fixed by some noncentral split semisimple element of H.

For x∈X, put H_x={g∈H:gx=x}. In a rational basis with first line x this group is upper triangular. Its commutators are unipotent, hence identity. Thus H_x is abelian. Pick a noncentral split element a∈H_x, with second eigenline y≠x. Every member of H_x commutes with a and preserves both eigenlines; conversely every member of H_y commutes with a and preserves x. Thus H_x=H_y, the intersection with the split torus having eigenlines x,y. The line y is uniquely determined. Consequently
    partner:X→X,   partner(x)=y
is a fixed-point-free involution equivariant under H. Distinct split tori represented noncentrally in H have disjoint pairs of fixed lines.

If some g∈H sends x to its partner y, equivariance gives gy=x, so g is antidiagonal in the pair basis and g²=−I. In particular a torsion-free NIU group (or one not containing −I) cannot have both partners in the same H-orbit.

Perfectness/no finite quotients by themselves give no abstract contradiction to such pairs: PSL₂(Q), an infinite simple group, acts transitively on the set of ordered pairs of distinct rational projective points. Each stabilizer is a split torus, and coordinate swap is an equivariant fixed-point-free involution. This is an abstract action countermodel only: the ordered-pair set is not the actual projective-line action of a NIU subgroup. It shows the latter geometric/action constraints are essential; one cannot infer a finite quotient merely from an equivariant two-to-one partner quotient.

If H is dense in SL₂ over a particular local completion, the partner graph, whenever nonempty, is dense in the product of that local projective line with itself. Indeed it contains the H orbit of a fixed ordered pair, and SL₂ of the local field acts transitively on ordered pairs of distinct lines (a diagonal rescaling makes the change-of-basis determinant 1). Its closure therefore contains all such pairs. More precisely at any x∈X, choose a local matrix fixing x and sending its partner to any prescribed distinct line; approximate this matrix by H. The first coordinates converge to x and the partners to that new line. Thus partner is discontinuous at every point of its domain in each place where H is dense, and cannot be extended as a continuous or rational involution there. Local density alone supplies approximate collisions but not equality of rational lines.

## 2. S-unit lemma and cosets of a single torus

Call a rational matrix rational-split in this section when both eigenvalues are rational; this includes repeated roots ±1, whether or not the matrix is semisimple. Equivalently its trace has the form r+r⁻¹ for some r∈Q*. Excluding such traces thus excludes nonidentity unipotents automatically.

Use the standard S-unit equation theorem in the form: in a finitely generated multiplicative subgroup of a number field's multiplicative group, nondegenerate zero-sum tuples of any fixed length have only finitely many possible pairwise ratios (divide by a selected term and apply [Evertse–Schlickewei–Schmidt, Linear equations in variables which lie in a multiplicative group, Annals 155 (2002)](https://annals.math.princeton.edu/2002/155-3/p04)). Every zero-sum tuple decomposes into minimal zero-sum blocks, within which the same ratio finiteness applies.

**Theorem.** Let A be an infinite finitely generated subgroup of a rational semisimple torus in SL₂(Q), and k∈SL₂(Q) fixed.
- If the torus is nonsplit over Q, the coset Ak has only finitely many rational-split elements.
- If it is split over Q and k does not preserve either of its two eigenlines, the coset Ak has only finitely many rational-split elements.
- If the torus is split and k preserves at least one eigenline, every element of Ak has rational eigenvalues. If A,k belong to a NIU group, k must then preserve both eigenlines, by the triangular-commutator argument.

**Proof.** Let λ(a) be an ordered eigenvalue of a in the common eigenbasis, with inverse as its other eigenvalue. This parametrizes the torus injectively, over Q in the split case and over its quadratic splitting field E in the nonsplit case. Write c,d for the two diagonal entries of k in this basis. Then
    tr(ak)=c λ(a)+d λ(a)⁻¹.
All matrices in Ak have entries in a fixed Z[1/S] after choosing finitely many generators. The eigenvalues λ(a),λ(a)⁻¹ are integral over that ring, so are S-units of E. If tr(ak)=r+r⁻¹ for rational r, the same monic characteristic equation gives r,r⁻¹∈Z[1/S]. Enlarge the finite set of places of E to include the coefficients c,d when nonzero.

Assume first c,d≠0. Apply the S-unit theorem to
    c λ + d λ⁻¹ − r − r⁻¹ = 0.
A nondegenerate tuple has finitely many ratios, including (c/d)λ², hence finitely many λ. Any degenerate tuple must split into two cancelling pairs. The pair −r,−r⁻¹ cannot cancel over Q. The only possible pairings therefore match cλ and dλ⁻¹ respectively to r,r⁻¹ in some order, forcing cd=1 and cλ∈Q*.

For nonsplit torus elements, λ has norm 1 in E/Q. If cλ,cλ' are rational then λ/λ'∈Q* with norm 1, hence equals ±1. Thus at most two λ can occur from all degenerate solutions. For split torus elements, cd=1 is equivalent by det(k)=1 to the product of its off-diagonal entries being zero, i.e. k preserves at least one eigenline. Therefore when it preserves neither, no degeneracy occurs.

If exactly one of c,d vanishes the equation has three nonzero terms, no proper cancelling subsum (because then a single term remains), so the S-unit theorem directly gives finite r and λ by ratios. If both vanish the trace is zero and no rational r solves r+r⁻¹=0. In the split triangular exception the product ak is triangular rational for every a, and therefore rational-split. The NIU statement follows as in §1. ∎

This is an exact arithmetic obstruction to attempts to find a split element by sweeping infinitely many powers of a fixed nonsplit element (or arbitrary parameters in one finitely generated nonsplit torus coset). It does not say the finite exceptional split elements cannot include the sought one.

## 3. Products of powers from distinct quadratic fields

Fix infinite-order semisimple matrices h₁,...,h_s∈SL₂(Q) with pairwise distinct nonsplit quadratic eigenfields E₁,...,E_s, and let λ_i be ordered eigenvalues of h_i. Fix rational matrices g₀,...,g_s∈SL₂(Q).

**Theorem.** There are only finitely many integer tuples (n₁,...,n_s) for which
    g₀ h₁^{n₁} g₁ h₂^{n₂} ... g_{s−1} h_s^{n_s} g_s
is rational-split.

**Proof.** Let E be the multiquadratic compositum of the E_i and G=Gal(E/Q). Let χ_i:G→{±1} be the nontrivial character corresponding to E_i. Since E_i are distinct, the χ_i are distinct; no linear-disjointness assumption is needed. We have σ(λ_i)=λ_i^{χ_i(σ)} by norm one.

For each i write h_i^{n_i}=λ_i^{n_i}P_i+λ_i^{−n_i}(I−P_i), where P_i is its fixed spectral projector over E. Expanding the trace of the displayed product gives a Laurent polynomial
    F(n)=Σ_{ε∈{±1}^s} c_ε ∏ λ_i^{ε_i n_i},
with fixed coefficients c_ε∈E. Discard zero coefficients. If no nonzero terms exist, the trace is zero and no split value occurs. As above all eigenvalues and any rational r with F(n)=r+r⁻¹ belong to a common finite S-unit group after enlarging S for the coefficients.

Partition the terms of F(n)−r−r⁻¹=0 into minimal cancelling blocks. The block containing −r must contain at least one monomial term (−r and −r⁻¹ alone cannot cancel rationally). The S-unit theorem gives only finitely many ratios of that monomial to r. Divide the coefficient c_ε out. We obtain finitely many possibilities for
    R=∏ λ_i^{ε_i n_i}/r.
For each j apply the multiplicative character norm
    N_j(R)=∏_{σ∈G} σ(R)^{χ_j(σ)}.
The rational r disappears because Σ χ_j=0. Character orthogonality gives N_j(R)=λ_j^{ε_j n_j |G|}. Since λ_j has infinite order, a fixed R and ε determine at most one n_j. Hence the tuple possibilities are finite. ∎

This remains true with arbitrary fixed rational interleaved matrices. Repeated appearances of the same eigenfield require separate treatment, since character norms no longer isolate distinct exponents.

## 4. Sparsity for arbitrary fixed word templates

A related conclusion survives repeated appearances of each variable if the trace Laurent polynomial is nonconstant. Let F(n)=Σ_{α} c_α∏ λ_i^{α_i n_i} be any fixed Laurent polynomial in the above λ_i^{n_i}, with distinct exponent vectors α∈Z^s and nonzero coefficients, containing at least one nonconstant monomial. Suppose rational-split values r+r⁻¹ of F occur with r a unit in a fixed localization of Z (e.g. F is the trace of a fixed matrix word in powers of fixed rational h_i). Then the integer tuples giving split values lie in a finite union of coordinate hyperplanes n_j=N.

Indeed partition the S-unit equation into minimal blocks as before. If the block containing −r contains a nonconstant monomial, a finite ratio and the character norm pin some n_j with α_j≠0. If that block contains only constant terms besides −r, choose a block containing a nonconstant monomial. It must contain another term; if that other term is −r⁻¹, the same argument applies. Otherwise the two Laurent terms have distinct exponent vectors (equal exponents have already been combined), so their finite ratio pins some n_j with exponent difference nonzero. There are finitely many term pairs and finitely many block patterns. This proves the asserted containment.

In particular for any finite collection of fixed words W in the variables h_i whose trace at all n_i=1 is not 2, the trace Laurent polynomial is nonconstant because at all n_i=0 its value is 2. Choose every n_i outside the finite forbidden coordinate sets. Then all the selected word traces W(h_i^{n_i}) fail to be rational-split, simultaneously and exactly, including no traces ±2 among those words. This is a genuine finite-pattern avoidance theorem, not an all-word construction: there is no uniform bound here across infinitely many different word templates.

## 5. Distinct nonsplit eigenfields are abundant

Every Zariski-dense subgroup H of SL₂(Q) contains a finitely generated Zariski-dense subgroup J. Here is a specific argument avoiding a general Noetherian claim (dense torsion in an abstract algebraic torus would be a counterexample to that general claim). Rational finite subgroups of SL₂ have order at most six since they are conjugate over R to cyclic rotation groups and rational torsion has cyclotomic degree at most two. If H were torsion, Schur's theorem would make each finitely generated subgroup finite; the uniform order bound would force H itself finite. Hence choose an infinite-order element h. If semisimple its powers are Zariski dense in a torus; choose g∈H such that that torus and its g-conjugate have no common eigenline (a nonempty algebraic open condition on g). The closure of the subgroup generated by h and ghg⁻¹ then contains two tori with disjoint fixed-line pairs and cannot be in any proper algebraic subgroup of SL₂. If h is not semisimple, h² is a nontrivial unipotent; choose a conjugate with different fixed line and use the two one-parameter unipotent subgroups in the same way. In either case J is obtained from two elements. By Matthews–Vaserstein–Weisfeiler strong approximation, reduction of J onto SL₂(F_p) is surjective for all sufficiently large primes outside a fixed denominator set. See [Weisfeiler, Strong approximation for Zariski-dense subgroups of semi-simple algebraic groups, Annals 120 (1984)](https://boris.weisfeiler.com/papers/1984-annals.pdf).

Fix any finite list of quadratic fields. Chebotarev gives infinitely many sufficiently large odd primes p splitting in all these fields. At such a prime lift a regular nonsplit element of SL₂(F_p) through J. Its rational characteristic polynomial discriminant is a p-adic unit nonsquare, so its splitting field is quadratic and is not among the chosen fields (which all embed in Q_p). Including Q(i), Q(√−3) in the excluded list also rules out all finite-order noncentral rational SL₂ matrices, since their eigenvalue orders can only be 3,4,6. Induction yields infinitely many distinct nonsplit quadratic eigenfields and infinite-order elements of H.

This conclusion requires neither perfectness nor no finite quotients. Those stronger hypotheses have not been used to force a split field. Strong approximation of a finite-stage subgroup does not furnish an exact rational square discriminant: local splitting at finitely many primes or even at one completion cannot establish global splitting. The S-unit finiteness above makes broad one-parameter and fixed-template searches nontrivial Diophantine problems rather than consequences of local density.

## Status

No split torus or paired orbit collision has been forced from the full Springer hypotheses here. The results give a rigorous partner-map description and exact arithmetic limits for power-equation approaches, including a finite-pattern nonsplit avoidance theorem. They do not produce an all-word faithful rational NIU counterexample.

## 6. Abstract consistency of the CSA / perfect / no-finite-quotient package

A torsion-free NIU subgroup of SL₂(Q) is CSA: centralizers of nonidentity elements are intersections with semisimple tori and hence abelian. If a maximal abelian subgroup A has nontrivial intersection with gAg⁻¹, the common nontrivial element has abelian centralizer, so the two maximal abelian subgroups coincide. A normalizer of a noncentral torus acts on its eigenline pair either trivially, hence centralizes the torus, or by swapping; in the latter case the matrix is antidiagonal in an algebraic eigenbasis and squares to −I, impossible in a torsion-free subgroup. Thus maximal abelian subgroups are malnormal, which together with abelian centralizers is the CSA condition.

These abstract conditions plus perfectness and no finite quotients are themselves compatible. Here is an explicit countable example not asserted to have a faithful rational matrix realization. Take an ascending direct limit of copies of F₂=<a,b> by the maps at stage n
    a ↦ u^{n!},    b ↦ (a u a⁻¹)^{n!},    u=[a,b].
The two displayed images do not commute: centralizers of nontrivial elements in a free group are cyclic, and the normalizer of such a centralizer is itself, so commuting of u and a u a⁻¹ would force a to centralize u, which it does not. Their nonzero powers also do not commute. They generate a free group of rank two by Nielsen–Schreier, and a two-element generating set of a rank-two free group is a basis (free groups are Hopfian). Thus every transition is injective. Both images are in the commutator subgroup, making the direct limit perfect. For any finite target group Q and any fixed earlier stage, choose a later transition n with |Q| dividing n!: under any homomorphism of the limit to Q the image of that stage is killed at this transition, so the limit has no nontrivial finite quotient.

The limit is locally free, hence torsion-free and CSA: every finite witness to failure of commutative transitivity or malnormality would already lie in a finitely generated free subgroup. More explicitly if x,y in one centralizer commute with a nonidentity element, they do so inside a common free stage and hence commute; if a conjugator has nontrivial intersection with a maximal abelian subgroup, take a finite stage containing the witnessing elements and use malnormality of cyclic centralizers there to force the conjugator to commute with the common element. Therefore the limit meets the abstract requirements. It is not a Springer counterexample because there is no faithful rational rank-one realization with the prescribed unique representation (the compact-density/finite-stage free obstructions already exclude such a realization). This illustrates why one cannot force a split torus or endpoint contradiction by CSA/perfectness/no-finite-quotient arguments without additional arithmetic or representation information.
