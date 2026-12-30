# Fixed-core character variation in finite free amalgams: dimension and Fox-rank criteria

These are sufficient criteria for actual trace variation even without formal unobstructedness. They do not yet follow from the actual rational NIU product-tree stages.

## 1. Local dimension versus fixed-core fiber tangent dimension

Let P=A*_{E}B be an amalgam of finitely generated free groups with ranks a,b,e. Let F≤A be a fixed finitely generated free core. Use a rational two-dimensional representation whose images on A,B,E,F are all Zariski-dense in SL₂; composing with Sym^{d−1} gives ρ:P→SL_d(C), d≥2, irreducible on each of these groups. Put M=sl_d(C) with action Adρ and D=d²−1.

A representation of P is a tuple of a+b arbitrary matrices in SL_d subject to e matrix equalities (one per free generator of E). Locally each such equality imposes at most D scalar equations: it is the pullback of the diagonal in the smooth product SL_d×SL_d. The local dimension of every component of the representation scheme through ρ is therefore at least (a+b−e)D, by Krull's height theorem. Near the irreducible ρ, conjugation orbits have dimension D (centralizer in SL_d finite), and the geometric character quotient has local dimension at least
[
 (a+b-e-1)D.
]

The fiber of the restriction character map to F at this character consists, on the irreducible-F open set, of representations whose restriction to F is conjugate to ρ|F. The latter conjugacy orbit is smooth with tangent B¹(F,M); equality of characters implies conjugacy for irreducible complex representations. Thus the tangent dimension of this local character fiber is bounded above by
[
 \dim\ker\big(H^1(P,M)\to H^1(F,M)\big).
]
One can see the bound directly before quotienting: the tangent space of the preimage of the smooth F-orbit is contained in the preimage of B¹(F,M) under restriction of Z¹; subtract the D-dimensional orbit on P. The local dimension of this fiber is at most that tangent bound, whether or not the P-representation scheme is reduced or unobstructed.

Bass–Serre Mayer–Vietoris injects H¹(P,M) into H¹(A,M)⊕H¹(B,M), because M^E=0 (absolute irreducibility on E and traceless adjoint coefficients). Let
[
 \kappa_A=\dim\ker\big(H^1(A,M)\to H^1(F,M)\big).
]
Since the vertex groups are free and M^B=0, H¹(B,M) has dimension (b−1)D. Consequently the fixed-core fiber tangent dimension is at most κ_A+(b−1)D. The strict inequality
[
 (a-e)D>\kappa_A
]
therefore forces actual variation of the F-character on some component through ρ. Unlike a mere H¹ criterion, this argument survives higher-order obstructions: a whole component has dimension larger than the pinned-character fiber.

If F is a free factor of A of rank f≥2, restriction of cocycles on free bases is surjective and κ_A=(a−f)D. The simple sufficient inequality is then f>e. If F=A, this becomes a>e.

There is a sharper version when H¹(B,M)→H¹(E,M) is injective (for example if E is finite index in B, by the standard restriction-corestriction identity in characteristic zero). In the MV kernel of the difference of restrictions, the B component is then uniquely determined by the A component. Thus the fixed-core tangent bound is just κ_A, and the sufficient inequality is
[
 (a+b-e-1)D>\kappa_A.
]
For a free-factor core this is b+f>e+1.

These statements apply to the finite-degree free amalgam approximations of actual groups K discussed earlier: if the approximation includes the fixed core words and all defining relations needed in degree d, any representation supplied by the dimension argument gives a K representation with new core character. An open component with varying character avoids the finitely prescribed Springer characters.

## 2. Fox restriction matrix formulation

For F free of rank f with chosen generators written as words in a free basis of A, let R be the Fox restriction matrix from M^a to M^f: evaluating a cocycle on those words gives the corresponding linear map on Z¹. Both A and F have zero M-invariants. Restriction takes B¹(A,M) isomorphically onto B¹(F,M) (both parametrized by M). Therefore
[
 \operatorname{rank}(H^1(A,M)\to H^1(F,M))=\operatorname{rank}R-D,
\qquad
 \kappa_A=aD-\operatorname{rank}R.
]
The above sufficient inequalities are equivalently
[
 \operatorname{rank}R>eD,
\]
or in the sharper case of injective B-to-E restriction,
[
 \operatorname{rank}R>(e+1-b)D.
]

The following rank bounds give testable sufficient conditions without F being a free factor.

## 3. All-degree symmetric-power rank lower bound from finite convolution

Work in the projective image of the rational matrix group and in even symmetric powers, where signs of lifts are irrelevant. Let
[
 M_0=\sum_{g\in S} C_g\,g
]
be any matrix over the complex group algebra, with finite support S of distinct projective matrices, coefficient matrices C_g of size v×u. Combining duplicate projective supports is understood. Evaluate it on Sym^n(V), n even, to obtain an operator from (Sym^n V)^u to (Sym^n V)^v.

For any nonempty finite set T in the projective group, define the finite convolution matrix
[
 (M_0)_T:\mathbb C[T]^u\to\mathbb C[ST]^v
]
by left multiplication by the group-algebra matrix. If |ST|≤n+1, choose a generic vector w∈C² whose images t·w, t∈ST, are projectively distinct. Such w exists because equality of images for two distinct projective matrices excludes at most two projective lines, and there are finitely many pairs.

The pure powers (t·w)^⊗n for t∈ST are linearly independent by Vandermonde interpolation for the Veronese curve in dimension n+1. Moreover Sym^n(g) takes the pure power for t exactly to the pure power for gt, with no projective multiplier ambiguity for even n (choose determinant-one lifts). Therefore the restriction of the represented M_0 to the subspace indexed by T is literally the finite convolution matrix (M_0)_T, with independent output vectors indexed by ST. In particular
[
 \operatorname{rank}(M_0|_{\operatorname{Sym}^n})\ge\operatorname{rank}(M_0)_T.
]

Since the projective group is infinite, choose multiple right translates T t_i with the ST t_i pairwise disjoint, greedily avoiding a finite forbidden set. The corresponding convolution blocks are disjoint. Filling as many blocks as n permits proves
[
 \liminf_{\substack{n\to\infty\\n\ \mathrm{even}}}
 \frac{\operatorname{rank}(M_0|_{\operatorname{Sym}^n})}{n+1}
 \ge \sup_{T\ne\varnothing}
 \frac{\operatorname{rank}(M_0)_T}{|ST|}.
]
For singleton T, this gives r₀/|S| where r₀ is the rank of the vertically stacked coefficient matrices C_g (the rank of the map c↦(C_g c)_g).

If the operator is injective on the group-ring module and the support subgroup is amenable, Følner T give the full column-rank asymptotic u. For nonamenable supports this finite-convolution bound may be weaker; no full-rank theorem for arbitrary nonamenable rational matrix supports is asserted.

For adjoint coefficients of Sym^{d−1}, use the characteristic-zero decomposition
[
 M=\bigoplus_{j=1}^{d-1}\operatorname{Sym}^{2j}V.
]
The same group-ring matrix preserves these summands, so ranks add. The normalized liminf for M is bounded below by the same convolution supremum, since summand dimensions 2j+1 sum to D and any finite initial segment is negligible. In particular the singleton-support lower bound gives rank ≥(r₀/|S|)D−r₀(d−1) at every d.

This is a genuine all-degree estimate for Fox restriction matrices or other group-ring linearizations. A strict margin over the thresholds of §2 gives actual core variation for sufficiently large d with fixed group/word data.

### A triangular-minor sufficient condition

Suppose the Fox restriction matrix has an f×f triangular minor whose diagonal entries are monomial units times nonzero Laurent polynomials in individual infinite-order semisimple elements of the rational subgroup. Shift each Laurent polynomial by a monomial to an ordinary polynomial of fixed degree. On Sym^{2j} the eigenvalues of such an element are distinct (its natural eigenvalue has infinite multiplicative order), so the kernel dimension of its polynomial is at most the polynomial degree. On M the kernel is consequently O(d). A triangular block matrix has kernel dimension at most the sum of diagonal-block kernel dimensions. Thus rank R≥fD−O(d), and the inequalities f>e (or b+f>e+1 in the injective restriction case) again suffice asymptotically. This can apply even when F is not a free factor.

## 4. Why the actual-stage rank inequality is still missing

Infinite index of one edge inclusion alone places no bound on its free rank in terms of vertex ranks. Even in a free group on a,b, the subgroup generated by a^i b a^{-i} for i=1,...,m has rank m (subset of the Schreier free basis of the kernel of exponent-a), and is infinite index for every m. Thus arbitrary high edge rank is compatible with an infinite-index free inclusion.

In actual finite-degree sub-amalgam approximations, the number of edge generators and the lengths of Fox words can grow with the representation degree and stage. A fixed-group asymptotic estimate for d→∞ cannot be applied uniformly to such varying data without an independent complexity bound. The product-only discrete geometry rules out both finite-index inclusions in a fg approximation, but does not yet give one of the strict rank inequalities above, nor the needed uniform Fox-support bound.

If an actual K is finitely presented, the finite-subamalgam approximation can be chosen to witness all of its defining relations at once. The natural map P₀→K then has a section defined by the chosen K generators, and K is an actual retract of this fg free amalgam. However its edge group is an arbitrary finitely generated free subgroup, not known to be cyclic or malnormal; virtual-special or Hall retraction results cannot automatically be applied to the global amalgam. The earlier uniform Hall-cover bound inside one free vertex does not solve this compatibility problem.

No proof of a suitable rank/edge-complexity inequality from the actual rational NIU structure has been found. The criteria above identify exactly what a new structural estimate would have to supply.
