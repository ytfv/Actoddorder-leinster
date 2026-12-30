# Exact joint spectral corner and product conformal density on the mixed quotient

Standing assumptions: mixed discrete H≤G_p×G_A, dense in each full factor, A=H∩K_A inside-p discrete, and D=H∩K_p complementary-discrete, as in 4e41365. Both their natural graph walks are critically transient (4e41365, 1ed3c00). This note gives an exact joint spectral relation stronger than norm duality, and constructs an actual common positive critical harmonic ray and product conformal density. Neither is a square-integrable ground state.

## 1. Both spherical actions are commuting positive kernels on one graph

Use projective groups and let K_p be a base vertex-type stabilizer. The common spherical double-coset space is

    Z = H \ (G_p×G_A) / (K_p×K_A)
      ≅ A\G_p/K_p ≅ D\G_A/K_A.

It is countable and has the Haar-induced reversible vertex weights (up to one normalization). The two identifications are the suspension identifications of the previous notes. Let P be the inside-p two-step nearest-neighbor tree operator (return to chosen vertex type). For each complementary prime q, let Q_q be the two-step local spherical Hecke walk, holding other coordinates fixed. All are bounded self-adjoint Markov operators on ℓ²(Z), positivity-preserving as kernels, and positive semidefinite as Hilbert operators: a two-step tree walk on one type is the composition of the one-step map between the two type spaces and its adjoint. They commute: opposite-factor actions commute, and distinct outside factors commute. They have finite row support, since each single-place two-step walk has finitely many possible vertices or finite Hecke degree. P is irreducible on Z by connectedness of the inside-p quotient (restricted to one vertex type). Q_q need not be individually irreducible.

Write ρ₀=||P||, ρ_q=||Q_q||, all strictly positive.

## 2. The joint spectral support contains the top corner exactly

This is an elementary positive-kernel principle, stronger than an inequality of separate operator norms.

Use the normalized delta vectors e_x=1_x/sqrt(m(x)). For any Q among the Q_q, and any x,y∈Z, irreducibility of P gives k and c>0 with P^k e_x≥c e_y pointwise. Then positivity of kernels and commutation give, for every n,

    c² ⟨e_y,Q^n e_y⟩
      ≤ ⟨P^k e_x,Q^n P^k e_x⟩
      = ⟨e_x,Q^n P^{2k}e_x⟩
      ≤ ρ₀^{2k} ⟨e_x,Q^n e_x⟩.

The last inequality uses positive semidefiniteness and commutation (P^{2k}≤ρ₀^{2k}I). Reverse x,y for the converse. Thus the nth-root growth of each Q diagonal sequence is independent of x. By the spectral theorem it is the highest spectral point seen by e_x; since the delta vectors span densely, this common point is precisely ||Q||. The same holds for P. (For spectral nonnegative sequences the root limit is the supremum of their spectral support.)

Now take any finite family T₁,...,T_m of P and the Q_q, with ρ_i=||T_i||. Positivity of the matrix kernels yields

    ⟨e_o, (∏_i T_i^n)e_o⟩ ≥ ∏_i ⟨e_o,T_i^n e_o⟩,

because the intermediate states may all be o. Taking nth roots gives lower limit ≥∏ρ_i, while the norm product is an upper bound. Commutation gives (∏T_i)^n=∏T_i^n, hence

    **||∏_i T_i|| = ∏_i ρ_i.**

More strongly, the joint spectral measure of e_o for this family is supported on ∏[0,ρ_i] and its support contains the corner (ρ₁,...,ρ_m), since the maximum of the product is attained only at this corner and must equal ∏ρ_i by the preceding root limit. Every neighborhood of that corner has positive spectral mass. For the countable family of all places, the finite-corner property likewise gives the common corner in the joint compact spectrum by the finite intersection property.

There are approximate common eigenvectors at all finitely many local tops simultaneously, by joint spectral projection onto a sufficiently small corner neighborhood. They can be taken nonnegative: replacing a vector by its absolute value does not decrease any Rayleigh quotient of a nonnegative kernel, and norm is unchanged. This is a precise spectral relation, but not an eigenvalue claim.

## 3. A genuine positive common eigenfunction at every local top

The previous corner can be promoted to a positive pointwise eigenfunction (not necessarily summable). Include P in a finite family T₁,...,T_m, and set

    M_n = ∏_i T_i^n,    a_n=⟨e_o,M_n e_o⟩,
    f_n(v)=(M_n e_o)(v)/(M_n e_o)(o).

All f_n are positive for n sufficiently large at each fixed v, and f_n(o)=1. We give the required compactness and eigen-equation estimates, since arbitrary normalization of approximate ℓ² eigenvectors would not suffice.

For each v, pick k,c>0 with both P^k e_o≥c e_v and P^k e_v≥c e_o (self-adjointness). The upper bound follows from positivity and commutation:

    ⟨e_v,M_n e_o⟩ ≤ c⁻¹⟨e_o,P^k M_n e_o⟩
                     ≤ c⁻¹ ρ₀^k a_n.

For n≥k write M_n=P^k M'_n with M'_n the product with exponent n−k on P. Then

    ⟨e_v,M_n e_o⟩ = ⟨P^k e_v,M'_n e_o⟩ ≥ c⟨e_o,M'_n e_o⟩,
    a_n ≤ ρ₀^k ⟨e_o,M'_n e_o⟩.

Thus the normalized values f_n(v) are bounded above and strictly below away from zero for large n (fixed weight ratios m(o),m(v) are harmless). Also the diagonal ratio ⟨e_v,M_n e_v⟩/a_n is bounded by the comparison in §2 applied to the commuting product M_n.

Let σ_o be the joint spectral measure of e_o. The probability measures proportional to (∏λ_i)^n dσ_o concentrate at the unique maximum corner, by §2 and elementary separation of the product away from any corner neighborhood. Consequently

    ⟨e_o,(T_i−ρ_i)^2 M_n e_o⟩ / a_n → 0.

Cauchy–Schwarz with the positive operator M_n, using commutation, gives

    |⟨e_v,(T_i−ρ_i)M_n e_o⟩|/a_n
      ≤ sqrt(⟨e_v,M_n e_v⟩/a_n)
        sqrt(⟨e_o,(T_i−ρ_i)^2 M_n e_o⟩/a_n) → 0.

Take a diagonal subsequence of f_n to obtain a pointwise positive f normalized at o. Every T_i has finite row support, so the residual estimates pass to the limit and give T_i f=ρ_i f for every operator in the family.

Finally the normalized positive P-critical harmonic family is compact in pointwise topology by path Harnack bounds and finite row support. Each condition Q_q f=ρ_q f is closed there. Every finite collection of these conditions has a solution by the construction just given. The finite intersection property therefore gives one positive function f such that

    **P f=ρ₀ f, and Q_q f=ρ_q f for EVERY outside q.**

No finite-dimensionality of the critical cone, recurrence, or Springer irreducible uniqueness is needed. This strengthens the previous finite-cone common Hecke eigen-ray criterion (035ed57).

For the independent lazy outside product walk Q of 1ed3c00 with update probabilities ε_q summable, the operator is the norm limit of finite products ∏_{q≤N}((1−ε_q)I+ε_q Q_q), since the probability of any omitted update is at most Σ_{q>N} ε_q. The joint corner theorem therefore gives

    ||Q|| = ∏_q (1−ε_q+ε_q ρ_q),   ||P Q|| = ρ₀ ||Q||.

And the positive f above is an actual eigenfunction Q f=||Q|| f, even though f may be unbounded: the number of simultaneously updated coordinates is finite almost surely, each finite product acts on f by the product of its eigenvalues, and the positive sum over all finite update sets gives the stated infinite product by Tonelli. Thus f is simultaneously critical for both full-factor chains.

This does not contradict the previous absence of square-integrable ground states: f cannot belong to ℓ²(Z), since either individual critical-transience theorem excludes that. The joint corner is in spectral support, not an atom.

## 4. Mixing the normalized critical operators cannot create recurrence

Let S=P/ρ₀ and T=Q/||Q||, commuting positive semidefinite contractions with nonnegative kernels. For common positive f the Doob transforms of S and T using f are commuting Markov operators (diagonal conjugation), and their return coefficients at o are just the original normalized coefficients. Set

    a_{k,l}=⟨e_o,S^k T^l e_o⟩.

By spectral order and commutation,

    0≤ a_{k,l} ≤ min(a_{k,0}, a_{0,l}),

while positivity gives a_{k,l}≥a_{k,0} a_{0,l}. The separate critical-transience results say Σ_k a_{k,0}<∞ and Σ_l a_{0,l}<∞. In particular the product Doob walk is transient (diagonal n,n bounded by either marginal).

More generally any convex mixture with fixed t∈(0,1) is transient at the normalized top. Indeed S and T commute, so

    Σ_{n≥0} ⟨e_o,(tS+(1−t)T)^n e_o⟩
      = Σ_{n≥0} Σ_{k=0}^n binom(n,k)t^k(1−t)^(n−k) a_{k,n−k}
      ≤ Σ_k a_{k,0} Σ_{n≥k} binom(n,k)t^k(1−t)^(n−k)
      = (1/t) Σ_k a_{k,0} <∞.

The joint corner shows the norm of the normalized mixture is exactly 1. Thus selecting a mixture of the two critical walks cannot turn their joint approximate eigenray into recurrence. (No assertion about the unconstrained double sum Σ_{k,l} a_{k,l} is made; marginal sums alone do not control it.)

## 5. The joint eigenray gives a product multiconformal probability

There is a geometric interpretation of the common positive f. Lift it from Z to the H-invariant function on T_p^0×∏'_{q∉S} T_q^0, separately critical harmonic in every local coordinate. Include the inside p in the index set. Let λ_i=sqrt(ρ_i) for each two-step local eigenvalue. Each λ_i≥2sqrt(q_i)/(q_i+1): at the basepoint a local quotient return probability is at least the ordinary tree return (lifted walks returning exactly to the base also return to the quotient), so the spectral top is at least the tree top. Also λ_i≤1. Set

    r_i = ((q_i+1)λ_i − sqrt(((q_i+1)λ_i)^2−4q_i))/(2q_i),
    s_i = −log r_i ∈ [ (log q_i)/2, log q_i ].

Extend an even-vertex positive λ_i²-harmonic function to the odd vertices by λ_i⁻¹ times the average over their even neighbors. This gives a positive λ_i-harmonic function on the full local tree. Such extensions in distinct coordinates are linear positive operations which commute.

For completeness the local positive harmonic representation is elementary. For a positive λ-harmonic function g on a (q+1)-tree, let r be the smaller root above. The kernel K(v,ξ)=r^(−b_ξ(v)) has eigenvalue λ. For an edge x→y away from o, define cylinder mass

    μ(C_y) = [g(y)−r g(x)] / [(r⁻¹−r) r^(−d(o,x))].

This is nonnegative: the nonnegative λ-harmonic martingale stopped at the first hit of x from y gives g(y)≥E_y[λ^(−τ_x);τ_x<∞] g(x)=r g(x), where the adjacent first-hit generating function is the tree root r. The neighbor eigen-equation and r⁻¹+q r=(q+1)λ show consistency of masses under subdivision: summing over children of x gives exactly the cylinder mass at x, and summing the root cylinders gives g(o). Hence these masses define a finite positive boundary measure. Its kernel transform equals g because the same edge formula and root value recover all vertex values along paths; uniqueness follows because cylinder masses determine the measure. This works including the spectral endpoint r=q^(−1/2).

Apply the cylinder mass constructions successively to the separately harmonic function on the product. For each fixed cylinder in one coordinate its mass is a finite linear combination of coordinate evaluations (use the odd-vertex extension when necessary), hence is a separately harmonic function in each other coordinate, and is nonnegative by the preceding argument. Distinct-coordinate mass operations commute. Iteration gives consistent nonnegative finite-coordinate cylinder probabilities (f(o)=1). By the usual product extension theorem there is a unique finite probability μ on the compact product of all local end spaces such that

    f((v_i)) = ∫ ∏_i K_i(v_i,ξ_i) dμ((ξ_i)),

where v differs from the basepoint in only finitely many coordinates, so the product is finite. Uniqueness follows from the same cylinder reconstruction.

Because f is invariant under diagonal H, this measure obeys the exact multiconformal covariance law

    **d(h_*μ)/dμ(ξ) = ∏_i K_i(h_i o_i,ξ_i)**  for h∈H.

Indeed the Busemann cocycle identity gives K_i(h_i v_i,ξ_i)=K_i(h_i o_i,ξ_i)K_i(v_i,h_i⁻¹ξ_i). Substituting into the representation of f(hv)=f(v) and using uniqueness of the product cylinder reconstruction gives the displayed identity. Only finitely many factors differ from one for a fixed rational h, by the restricted-product embedding. Thus μ is H-quasi-invariant and has exact conformal exponents s_i determined by the individual spectral tops.

This is a canonical type of product conformal-density existence result; it does **not** imply μ is product visual, absolutely continuous relative to visual product, homogeneous, stationary for any of the full-factor actions on X, or conservative. Even marginals are only visibly quasi-invariant, not necessarily conformal, because the density depends on the other coordinates. No such stronger inference is made.

## 6. Precise unresolved relation

We now know an actual common positive joint critical eigenray and corresponding H-multiconformal probability always exist in this branch. Therefore proving existence of an unbounded common eigenfunction alone cannot solve the gap; previous critical-transience obstructions exclude only ground-state/martin-recurrent or finite-rank stabilizing behavior, not such a generalized eigenvector.

A useful new conditional target is to show this product conformal measure must be equivalent to a visual product measure, or that the jointly critical eigenfunction spans a finite-dimensional H-translation module on a suitable product vertex space, or that its Doob transform has an additional recurrence stronger than the mixtures above (e.g. a suitable multiparameter recurrence). None follows merely from the corner relation. In particular positivity and commuting Hecke operators force the joint spectral corner, but also make every normalized convex mixture critically transient, so a generic recurrence argument in the joint spectrum cannot suffice. The full Springer irreducible uniqueness has not yet constrained this infinite-dimensional joint spectral support.


## 7. Finite tensor rank of the joint conformal measure forces the visual product and every radius equal to one

This gives a precise finite-rank target that is stronger than merely constructing a common positive eigenray. Let μ be any positive probability on the product of the inside-p end space B_p and the full complementary end space B_A satisfying the multiconformal law of §5, with the exponents there.

First, if μ factors across one local coordinate i as μ_i×μ_rest, then ρ_i=1. Indeed for h∈H integrate the product Radon–Nikodym identity over the complementary coordinates. This gives

    (h_i)_* μ_i = c(h_i) K_i(h_i o_i,·) μ_i,
    c(g)=1 / ∫ K_i(g o_i,ξ_i) dμ_i(ξ_i).

The normalized identity only involves the local component h_i. Its two sides are weak-* continuous in a local g (the compact boundary action and Busemann kernel are continuous; on a compact neighborhood the kernel weights converge uniformly). Local density extends it to every g∈G_i. For g in the vertex compact stabilizer K_i the weight is identically one, so μ_i is K_i-invariant and must be the usual visual probability ν_i, since K_i is transitive on the boundary. Its known transformation law has exponent log q_i. Comparing with the identity at s_i shows s_i=log q_i (take g moving o_i; the Busemann function takes distinct values on positive visual cylinder sets, so a normalization scalar cannot absorb a nonzero exponent difference). Thus ρ_i=1.

More generally, if μ=μ_p×μ_A factors across the inside p and the *whole* complementary product, the same normalized argument applies to G_A itself, because H has dense complementary projection and K_A acts transitively on the full product B_A, with unique invariant product visual probability. The kernel on that block is continuous as a function of g∈G_A: in a sufficiently small restricted-product neighborhood all but a fixed finite set of coordinates remain integral and have weight identically one. Hence both marginal measures must be visual, and testing a matrix supported at a single complementary coordinate proves every s_q=log q. So such a two-block factorization forces all radii one.

**Theorem (finite tensor rank obstruction).** If μ has finite tensor rank across B_p×B_A, even as finite signed or complex measures,

    μ = Σ_{j=1}^d α_j ⊗ β_j,

then μ is exactly the visual product and all ρ_i=1. Conversely if all radii are one, the visual product is such a rank-one critical measure (corresponding to the constant joint eigenfunction). Thus whenever any local radius is <1, every joint critical conformal probability necessarily has infinite tensor rank across this split, and in particular cannot factor.

Proof. Reduce the finite expansion to linearly independent families of α_j and β_j. For the local block define the weighted representations on finite signed/complex measures

    R_i(g)α = K_i(g o_i,·)^(-1) g_*α,

using the product kernel on the complementary block. The Busemann cocycle identity makes these actual representations; their action is weak-* continuous in g. The joint covariance identity of μ reads

    (R_p(h_p) ⊗ R_A(h_A)) μ = μ.

The finite-dimensional left slice space E=span{α_j} is determined intrinsically from μ: test its second coordinate against each continuous function on B_A and span the resulting first-coordinate measures. Independence of the β_j makes this exactly E, since continuous functions separate finite signed measures. As R_A(h_A) is invertible, covariance implies E invariant under R_p(h_p) for all h∈H. Finite-dimensional subspaces of this Hausdorff locally convex weak-* space are closed, and the p-projection is dense. Hence E is invariant under the full G_p, and the restricted action is a finite-dimensional continuous complex representation.

Every such representation of PSL₂(Q_p) is trivial. Indeed the image of a compact open subgroup is a compact profinite subgroup of a finite-dimensional complex Lie group and hence finite (a closed subgroup of a Lie group is Lie; a compact totally disconnected Lie group is finite). Thus the representation kernel contains an open subgroup, is closed normal, and contains both full root groups via conjugating short unipotents by diagonal scalings; they generate the local group. So R_p fixes every measure in E. In particular K_p acts by ordinary pushforward and fixes these measures; finite signed measures invariant under the transitive compact K_p action are scalar multiples of visual ν_p (Haar averaging proves this also for signed or complex measures). Therefore E has dimension one and μ=ν_p⊗β for some positive probability β, by positivity of μ. Invariance of the nonzero ν_p under the full weighted local action forces s_p=log p as above. The resulting two-block factorization then gives β equal to the complementary visual product and all s_q=log q by the dense complementary argument.

Hence finite tensor rank of the joint conformal measure is an exact new target for any branch with a subunit spectral radius. It is strictly stronger than existence of the generalized common eigenfunction (already proved unconditionally), and does not require finite rank of the whole critical cone. The Springer uniqueness assumption concerns finite-dimensional H-modules; it does not presently imply this finite tensor rank of a measure on two compact boundaries, so the central gap remains.
