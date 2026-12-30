# Positive partial: actual infinite-support determinant deformation on a cyclic orbit

This note gives a fixed actual nonstandard trace witness and a multiplicative map preserving *all* Plücker relations on its cyclic orbit (and conjugate cyclic slices), and a further finite moving-configuration theorem. It does not extend the map to the entire H orbit.

## 1. A fixed actual witness with a fresh prime at every Lucas index

Work in the actual p-open L and its cofinite joint density. For each m=2,…,30 choose distinct fresh good primes q_m≡1 mod 2m, outside the fixed support needed for cofinite joint density and outside p. At q_m prescribe a determinant-one diagonal reduction with trace ζ_m+ζ_m⁻¹, where ζ_m∈F_(q_m)^× has order exactly 2m. Prescribe one further fresh good q₀ at which the element is hyperbolic, ensuring its trace is nonintegral at q₀. Cofinite joint density gives an actual h∈L satisfying these conditions.

Write t=tr h=A/D in lowest terms, D>0. In the quadratic eigenfield let α,α⁻¹ be its eigenvalues. Put U_m(t)=(α^m−α⁻m)/(α−α⁻1), and P_m=D^(m−1)U_m(t). Then P_m is the Lucas sequence for the pair (Dα,Dα⁻¹), whose sum is A and product D², coprime rational integers, and whose ratio is not a root of unity. In particular P_m∈Z, and any prime dividing D does not divide any P_m (the recurrence reduces to P_m≡A^(m−1)). All U_m are nonzero since t is nonintegral at q₀.

For m=2,…,30 the chosen q_m divides P_m and no earlier P_j: modulo q_m the denominator D is a unit, and U_j(t) vanishes exactly when ζ_m^(2j)=1, i.e. m|j. For m>30 the [Bilu–Hanrot–Voutier primitive-divisor theorem](https://oskar-bordeaux.fr/handle/20.500.12278/166397) for Lucas sequences gives a prime dividing P_m but none of the earlier terms. Such a prime is never a divisor of D. Thus **every index m≥2 introduces a new rational prime**.

Fix a real transcendental τ>2. Assign an odd multiplicative φ:Q*→C* recursively as follows. Set φ(q)=q for every prime dividing D. At step m≥2 choose one newly introduced prime in P_m; assign arbitrary nonzero values (e.g. identity values) to the other unassigned prime factors and choose a suitable complex root as the value at the distinguished new prime to enforce
```
φ(P_m)=D^(m−1) U_m(τ).
```
All earlier assignments remain intact. Nonzero complex roots always exist, and signs are accounted for by φ(−1)=−1. Assign the standard value to any remaining primes. This gives
```
φ(U_m(t))=U_m(τ)   for every m≥1,
φ(t)=τ≠t,
φ(tr h^m)=T_m(τ)   (T_m=U_(2m)/U_m).
```
The twist ν(x)=φ(x)/x must have infinite support: for distinct prime indices ℓ, the polynomials U_ℓ(X) are pairwise coprime and nonconstant (their roots correspond to nontrivial ℓ-th roots of unity for the eigenvalue-ratio). Hence the rational functions U_ℓ(τ)/U_ℓ(t), evaluated at transcendental τ, are multiplicatively independent modulo Q*. A finite-support twist has finitely generated image and cannot contain these.

For any rational base vector v not an eigenvector of h,
```
det(h^i v,h^j v)=U_(j−i)(t) det(v,hv).
```
The mapped determinant is φ(det(v,hv)) U_(j−i)(τ), exactly a rank-two kernel from a matrix of trace τ with suitable initial determinant. Therefore every Plücker identity on the entire cyclic orbit holds, with an actual fixed nonstandard trace witness h. The same argument holds on every cyclic orbit of every H-conjugate of h, since its trace is t and the base determinant merely changes the overall scalar. This is genuine infinite-support flexibility on infinitely many exact relations.

The mixed Plücker relations involving points from different cyclic slices are not covered. Full H uniqueness says some such additional constraints must obstruct a global extension with changed h trace; the construction does not show how to satisfy them all.

## 2. Exact finite moving-configuration deformation by prime valuation separation

This is a more general algebraic specialization lemma. Let P₁,…,P_r be any finite family of nonzero rational regular functions on SL₂, and R any finite list of nonzero rational constants to be fixed. Factor the P_j in the UFD Q[SL₂] as
```
P_j = c_j ∏ F_i^(e_ij)
```
with distinct rational irreducible nonconstant factors and c_j∈Q*. The UFD assertion follows by localizing at the upper-left coordinate a: the localization is Q[a^±1,b,c], and (a) is a prime ideal since its quotient is Q[b^±1,d]; apply Nagata's lemma.

For each F_i choose a smooth algebraic point of its divisor away from all other divisor factors. Distinct rational irreducibles have disjoint sets of generic geometric components; characteristic zero gives a nonempty smooth locus. Choose a fresh good prime q_i with a residue-degree-one reduction of the point, avoiding denominators and degeneracies (e.g. a splitting prime of its defining number field). At q_i choose a local matrix with
```
v_qi(F_i)=1,   v_qi(F_j)=0 (j≠i).
```
The simple zero lifts and can be perturbed in a transverse coordinate by one uniformizer to have valuation exactly one. Choose all q_i outside the prime support of R and the constants c_j. Cofinite joint density gives actual h∈L satisfying every local condition. Alternatively, for this finite specialization alone, h can be chosen in ONE fixed finitely generated Zariski-dense F by strong approximation at sufficiently good q_i.

For any complex target matrix h' avoiding the zeros of the factors, set
```
φ(x)=x ∏_i (F_i(h')/F_i(h))^(v_qi(x)).
```
The valuation matrix is the identity. Thus φ fixes the old rational constants and gives φ(P_j(h))=P_j(h') for every j simultaneously. In particular, if the P_j are the nonzero determinants of a finite projective orbit configuration expressed by words in the moving matrix h and fixed matrices, the mapped determinant values exactly equal those of the target configuration with h replaced by h'. Identically zero determinants remain zero, so all its Plücker identities hold. Including the trace polynomial allows the moving actual witness's trace to be changed.

This is exact finite arithmetic specialization, not local approximation of complex trace equations.

## 3. Combining finite moving configurations with the entire cyclic deformation

In the actual p-open setting one can combine the preceding two constructions. Given the finite P_j and old rational constants R, first choose factors and good diagonal valuation primes q_i as above. Choose N≥30 and larger than q_i+1 for all the initial q_i. Add the irreducible factors of U_m(tr g) for all m≤N to the polynomial list, choosing fresh diagonal primes for the newly occurring factors, off all earlier factors. Any such new prime dividing an added Lucas polynomial has rank of apparition ≤N. At the initial q_i some added factors may also have nonzero valuations, but this only makes the combined valuation matrix block triangular: new primes have valuation zero on all earlier factors, and identity matrix on the new factors. Correct the new factor values after the earlier ones.

Choose actual h∈L satisfying these finitely many diagonal local conditions, p-congruent to I, and hyperbolic at every exterior prime dividing the old rational constants and polynomial coefficient constants (and at an extra fresh prime if needed). To do this choose hyperbolic factors for the finite requested hyperbolic sites, with generic rank-one projection products as in the simultaneous-hyperbolicity note. The diagonal primes may be chosen away from the finite supports of these factors from the start; common powers approach I there and at p. Left multiply a fixed b∈L realizing the diagonal local neighborhoods, near I at p, and avoiding the finitely many leading trace hyperplanes at the requested hyperbolic places. All its sufficiently far product terms satisfy the conditions.

Now t=A/D is nonintegral, all old exterior constant primes divide D, and p divides the numerator discriminant A²−4D² since h≈I at p. Thus old constants can be fixed by assigning standard values on the denominator primes and p, and these cannot be new primitive Lucas divisors. Pick complex h' with transcendental trace τ and all required polynomial values nonzero. Use the block triangular valuations to match all finite factors, hence also every Lucas term through N, fixing D and the old constants. Any primitive divisor of a later P_m, m>N, avoids the assigned valuation primes: each old q_i had rank ≤q_i+1≤N, each new diagonal q_j has rank ≤N, and discriminant primes are excluded by the primitive definition. (At a good q with distinct roots the eigenvalue ratio order divides q−1 or q+1; repeated-root cases have rank q.) Therefore continue the original recursive assignment for all m>N. This gives one infinite-support φ preserving the finite moving configuration **and** every cyclic slice of h, changing its trace exactly.

## Scope and fixed-witness issue

These are positive arithmetic partial results. They show that finite orbit configurations with a freely movable element, and even infinitely many cyclic relations for that element, admit nonstandard multiplicative specializations. But **the chosen actual h depends on the finite mixed polynomial list**. Once h is fixed, arbitrary later orbit constraints involve its actual rational determinant values, and the local valuation primes cannot be chosen again independently for that same h. Even choosing h in one fixed finitely generated F for the finite specialization does not fix this: the word expressing h in F introduces further path relations depending on the chosen h. Countable compactness needs a single fixed witness surviving every finite subsystem, not varying witnesses. No such global extension, unipotent, or collision is proved here.