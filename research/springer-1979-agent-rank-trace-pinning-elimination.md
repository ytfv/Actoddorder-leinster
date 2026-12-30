# Two-generator trace pinning: positive component classes and effective denominator tests

Status: exact restricted classes and elimination bounds; no proof that every perfect rational NIU two-generator group has a positive-dimensional character component. The Springer gap remains.

Let K=<A,B>≤SL₂(Q) with irreducible faithful natural representation (in applications Zariski dense). Fricke coordinates are x=tr A, y=tr B, z=tr AB. Distinguish the actual character scheme from trace-only word equations and distinguish positive-dimensional stage components from actual variation on a fixed earlier core.

## 1. Trace-only equations have a deceptive tangent space

For a normal relator subgroup N of F₂, imposing tr(w)=2 for every w∈N is set-theoretically equivalent to the group representation condition on the irreducible locus. Indeed if the image of N consists entirely of trace-2 matrices, then it is either trivial or all nontrivial elements have the same unique unipotent fixed line (two unipotents with distinct fixed lines have product trace different from 2). Normality of N then makes that line invariant under the whole irreducible representation, contradiction. A finite subset of these trace equations suffices set-theoretically by Noetherianity.

But at an actual representation of K, each w∈N evaluates to I and the first derivative of tr(w)−2 along any infinitesimal deformation of the generator pair vanishes, since the tangent to SL₂ at I is traceless. Hence ALL these trace-only equations give zero first derivatives in the smooth irreducible Fricke chart. Even an isolated rational point can have full three-dimensional trace-only Zariski tangent space (nonreduced ideal). One cannot use this apparent tangent dimension as evidence of actual nonrigidity.

For actual matrix relations, on the irreducible chart use instead

    tr(wg)−tr(g)=0,    g∈{1,A,B,AB},

since I,A,B,AB form a basis of M₂ and the trace pairing is nondegenerate for an irreducible pair. These four equations are equivalent to w=I there. A trace−2 projective relation can likewise pin w=±I on a chosen sign chart.

## 2. Exact positive-dimensional component classes

### Regular torsion-word constraints

A relation w^n=I at a point where w is noncentral finite order reduces locally to one trace equation tr(w)=c (distinct eigenvalues and fixed finite-order trace). Thus a presentation with at most two such effective equations gives natural character component dimension ≥1 in Fricke C³ (by local codimension). More relations with identical/dependent trace equations count only toward their actual local ideal.

A perfect two-generator projective rational group cannot itself be presented by only one or two noncentral torsion-word relators: indeed if ALL relators are such torsion powers (r=2 or3), then mod-2 abelianization requires at least two independent exponent vectors from order-3 relators, and mod-3 abelianization at least two from order-2 relators. Hence at least four such relators are required. So the small-count positivity criterion concerns possible nonperfect cofinal stages, not arbitrary perfect presentations. Central word values are excluded from its hypothesis, as w=I needs actual matrix equations.

### Palindromic and reversal relations

Every irreducible pair in SL₂(C) can be simultaneously conjugated to symmetric matrices: solve A^T J=JA, B^T J=JB for symmetric J. Each is one linear constraint in the three-dimensional symmetric matrix space, so there is a nonzero J. A singular nonzero J would have a common invariant kernel line; hence J nonsingular, and can be transformed to the identity. On such a symmetric chart, the pair space has dimension four (each symmetric determinant-one matrix space is smooth dimension two); the character fibers on the irreducible locus have dimension one, given by orthogonal conjugacy (a conjugator of symmetric pairs has C^T C scalar by Schur, can normalize orthogonal). Reversal of words is transpose.

A palindromic identity relator r=rev(r) thus evaluates to a symmetric matrix; r=I imposes at most two local equations (offdiagonal zero, one diagonal 1, determinant gives other). A relator of the form w rev(w)^−1 imposes only one equation, that w be symmetric. Therefore an irreducible natural component is positive-dimensional whenever a given full presentation has total effective count at most two, assigning weight two to palindrome identity constraints, weight one to reversal-symmetry constraints or regular noncentral torsion constraints. Other relations need their own codimension analysis. Reversal-symmetry relators have zero exponent vectors and cannot alone kill abelianization.

An associated rational identity: the additive commutator J=AB−BA anticommutes with the traceless parts of A,B and has determinant −(tr[A,B]−2), nonzero in the irreducible case. Hence JAJ⁻¹=A⁻¹ and JBJ⁻¹=B⁻¹. Simultaneous inversion is a rationally realized automorphism of every irreducible two-generator group, and reversal preserves the relator kernel. This symmetry alone is consistent with both rigid and flexible varieties.

### Width-one conjugate relators

Suppose a presentation K=<a,b | R> has every relator in the subgroup generated by b and a b a⁻¹ (arbitrarily many relators). At a faithful Zariski-dense NIU representation, b is noncentral semisimple. Keep b and a b a⁻¹ fixed by replacing a→a D(t), where D(t)=diag(t,t⁻¹) in the b eigenbasis. All relators remain true. The trace of a varies as a₁₁ t+a₂₂ t⁻¹, nonconstant unless both diagonal entries zero. In that exception a inverts b and the image is solvable, contradiction. Thus a genuine curve goes through the natural character. This includes cyclic-edge width-one HNN presentations and avoids relator-count limitations. Such a presentation itself has a stable-letter homomorphism onto Z, so is not perfect; it can only be used as a possible cofinal-stage class.

### Virtually free rational groups

More generally any finitely generated Zariski-dense virtually free subgroup of SL₂(Q) has a positive-dimensional natural character component. Choose a reduced finite graph of finite groups for K. All rational finite subgroups cyclic. A nonloop edge with noncentral group and proper embeddings into both adjacent cyclic vertices is impossible in a faithful rational realization: outside elements of both vertices commute with a common noncentral element, hence each other, contradicting the reduced amalgam commutator. Also a central vertex cannot meet a nonloop edge: it is either trivial (collapsible) or generated by −I with proper trivial edge, then centrality contradicts the reduced commutator. Consequently for a graph with v≥2 vertices, all vertices are noncentral and all spanning-tree edges central.

For the adjoint module, H⁰(K,Ad)=0 by Zariski density, higher H²=0 by virtually free, and tree Mayer–Vietoris gives

    dim H¹(K,Ad) = Σ_edges dim Ad^{edge} − Σ_vertices dim Ad^{vertex}.

Central finite groups give invariant dimension three, noncentral cyclic one. If v≥2, spanning-tree edges give a lower bound 3(v−1)−v=2v−3>0. For a single noncentral vertex and two or more loops the dimension is at least one; a lone central-edge loop gives dimension two; a lone noncentral-edge loop normalizes the noncentral cyclic subgroup (same-order embeddings in cyclic vertex), giving a solvable torus normalizer, excluded. A single central vertex needs at least two stable letters for Zariski density, giving positive dimension as well. No-edge finite case excluded. H¹(Ad)≠0 and H²(Ad)=0 integrate to a nonconstant character by the earlier formal deformation criterion (or smoothness of the representation scheme of a finitely presented group with unobstructed cocycles). Hence no isolated faithful natural character in this class.

The prior uniform virtually-free exhaustion exclusion is stronger for full H, but this proves specifically natural component positivity.

### Core visibility caveat

Positive-dimensional natural stage components alone do not contradict pinning of traces of a fixed earlier core F: the restriction fiber can be positive-dimensional (e.g. the restriction from F₂ to <a,[a,b]> varies b by a commuting torus while that subgroup stays fixed). A sufficient visibility condition in a two-generator stage is that F contains nonzero powers of each of a,b,ab (powers may vary with stage). Fixing their traces pins all x,y,z to finitely many roots via monic Chebyshev polynomials, so a positive-dimensional component cannot be invisible. More generally three fixed-core trace polynomials with independent differentials at the natural point imply local finite fiber. Neither visibility hypothesis is established for arbitrary cofinal stages.

## 3. Effective elimination height bound in a fixed torsion Fricke chart

Fix x=0 or1, and suppose the rational point (y₀,z₀) is isolated in the actual character scheme due to a finite collection of relators of length at most L (near the irreducible chart). Then its coordinate denominators have an explicit bound exp(O(L³)). This is quantitative, not a proof that isolated points cannot exist.

Here are details with elementary overestimates. The matrix algebra word reduction in basis I,A,B,AB uses

    BA=−AB+xB+yA+(z−xy)I,
    ABA=B+zA−yI,
    A²=xA−I,   B²=yB−I,
    A⁻¹=xI−A,  B⁻¹=yI−B.

Right multiplication by a generator/inverse increases coefficient polynomial total degree by at most two and increases total coefficient l1-norm by at most a fixed constant (8 is a convenient bound from the multiplication table). Thus actual relator equations of §1 with g=1,A,B,AB have degree ≤d=2L+5 and integer coefficient height H≤2·8^{L+2}+2.

General elimination lemma: if an isolated rational point lies in the common zero locus of integer bivariate polynomials of degree ≤d, coefficient height ≤H, its denominators are bounded by

    (2d)! [(d+1)H']^{2d},
    H' = max(2^{d(d+2)}(d+1)^2 H, d²H).

Proof: choose one nonzero equation P vanishing there and retain its primitive integer irreducible factors that vanish at the point, with multiplicity if desired, giving P₀. Factor coefficient bound follows by Kronecker substitution y=t,z=t^{d+1}, injective on monomials of individual degree≤d, making a univariate divisor of degree≤d(d+2); the standard univariate Mignotte bound gives the displayed first term. For each of at most d distinct factors of P₀ there exists an original equation not divisible by it, else its curve would contradict isolation. Choose a linear combination Q of those at most d equations with integer coefficients in {0,...,d}, avoiding divisibility by every factor (each bad condition is a proper linear subspace; finite grid count). Its height≤d²H. Thus P₀ and Q coprime. The two Sylvester resultants in y and z are nonzero (where one polynomial has degree zero in the eliminated variable, interpret resultant in the usual way), each vanishes at the corresponding coordinate, and their coefficient l1 bound is at most (2d)![(d+1)H']^{2d} by determinant expansion. Rational root theorem bounds the denominators. ∎

The application gives log denominator O(L³) with absolute constants in this chart. Consequently any family of isolated torsion-chart characters with unbounded denominator heights requires unbounded isolating relator length. This does not prevent isolation by increasingly complex relator systems as supports grow; no uniform L is known. It refines the earlier finite-isomorphism/presentation-type obstruction but cannot replace it by an unconditional argument.

## 4. Chebyshev elimination at nonsplit/wild primes

Use the local one-torsion chart of the previous note: x=0 or1; y integral and z of depth a>0 at a nonsplit/wild prime; A finite order and B elliptic. For a cyclic alternating defining relator w_i, let

    L_i(Y) = ∏_{its nonzero B exponents k} U_{k−1}(Y),

where negative k is interpreted by the recurrence (signs immaterial). The exact leading-depth lemma of 5c09dc5 implies v_p(L_i(y))≥a for every such relator (indeed some individual factor has valuation ≥a).

If gcd_Q[Y](L_i)=1 then use a polynomial integer Bezout identity Σ P_i L_i=N≠0. It gives

    a ≤ v_p(N).

Thus any family with a common bounded nonzero Bezout constant at its torsion Nielsen charts has bounded pole depths from this obstruction.

There is an explicit criterion for the absence of every bad residue root. Over an algebraically closed field, a common root u of these products with distinct characteristic roots λ,λ⁻¹ forces the order d≥2 of λ² to divide at least one B exponent in every relator's list; at a repeated root of t²−u t+1, the characteristic prime must divide at least one exponent in every list (U_{k−1}(±2)= ±k). Therefore if there is **no** integer d≥2 dividing at least one absolute B exponent in every list, the L_i have no common root over any residue field, and no such local pole can occur. Cross-coprime exponent lists for two relators are a simple sufficient condition.

For p=2 or3 the exact repeated-power threshold is even more restrictive. Because y is rational p-integral, the eigenratio residue order is in {1,3} at p=2, and in {1,2} at p=3 (split roots in F_p or nonsplit norm-one in F_{p²}, square ratio). The orbit period m from the preceding note is this order times a p-power. Since a>0, m>1. Hence one of primes 2,3 must divide a B exponent in EVERY local alternating relator. In particular if in each of the torsion Nielsen charts B↦A^j B there is at least one valid relator whose B exponents are all coprime to 6, then the group cannot be dense at 2 or3.

This gives a cofinal-stage exclusion for full H not requiring positive component/core visibility: H is dense at 2 and3 and contains a finitely generated subgroup dense at either fixed prime (standard dense two-generator theorem; e.g. Conder–Leung–Schillewaert, *Basic nonarchimedean Jørgensen theory*, J. Austral. Math. Soc. 117 (2024)). Thus sufficiently late cofinal stages are dense there. A family of one-torsion two-generator stages with the above clean-relator condition in every torsion Nielsen chart cannot be cofinal. No proof actual stages have clean exponent lists; earlier mixed-relator counterexamples show individual bad-exponent constraints coexist with abstract perfectness.

## 5. Actual split rational isolated point when NIU is omitted

It is invalid to conclude all perfect rational two-generator natural characters are flexible without exploiting NIU. A concrete countermodel with a unipotent uses

    A=J=[[0,-1],[1,0]],  B=u(1/6).

This group is perfect by h₂,h₃ conjugation killing B³,B⁸ in abelianization, and A=w(−1) expressed in B and A conjugates (as proved in earlier relator note).

Even the two actual relations A⁴=I and h₂ B h₂⁻¹=B⁴, with h₂=B¹² A B³ A⁻¹ B¹² A, isolate its natural Fricke point. Near that irreducible point A⁴=I fixes x=0. Trace conjugacy gives the nonconstant polynomial equation T₄(y)=y, hence y=2 locally. Here T₄ is the monic trace-of-power polynomial. B is therefore nonidentity unipotent; by Fricke uniqueness the pair is conjugate to J,u(t) with t=z near 1/6. Computing the word h₂ in this chart gives

    h₂ = [[24t−432t³, −(1−36t²)], [1−36t², 3t]].

The conjugacy relation requires h₂ to preserve the unique fixed line of u(t), so 1−36t²=0, isolating t=±1/6. Thus this split rational natural character is isolated even by a tiny relator subset. The power-conjugacy of infinite B with unequal powers is exactly what NIU forbids; this countermodel is NOT NIU.

## Remaining gap

The positive component classes, exact visibility caveat, effective elimination bound, and clean-relator cofinal exclusion are rigorous. The generic isolated rational countermodel has U, while rational-trace quaternionic rigid examples in the literature agent's separate note are nonsplit; neither answers whether an arbitrary perfect two-generator **split rational NIU** stage must have a positive-dimensional natural component. Arbitrarily complicated mixed relations can violate the sufficient chart/relator hypotheses. No full Springer proof is obtained here.
