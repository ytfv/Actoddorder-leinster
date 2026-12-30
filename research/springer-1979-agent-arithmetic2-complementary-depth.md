# Finite-adelically discrete branch: complementary density and commensurator depth

2026-12-30. This is a conditional structural/quantitative lemma in the NIU branch of Springer 19.79, not a proof of unipotent existence.

Let H ≤ SL₂(Q) be Zariski dense, have dense image in each SL₂(Q_p), and suppose Γ=H∩SL₂(Z) is finite (the finite-adelically discrete branch). Assume no nonidentity unipotent (NIU). Let S be a finite set of primes of minimal cardinality such that

A = H∩SL₂(Z[1/S])

is infinite. Such an S exists: the directed union of H_S over finite S equals H, and finite rational SL₂-subgroups have uniformly bounded cardinality. Also S≠∅.

## 1. Complementary restricted-product density

Write G^S = ∏'_{q∉S} SL₂(Q_q) with its restricted-product topology, K^S = ∏_{q∉S} SL₂(Z_q), and π^S the complementary projection. Then A=H∩(π^S)^(-1)(K^S).

For g∈H the compact opens K^S and π^S(g)K^Sπ^S(g)^(-1) are commensurable, since π^S(g) is integral except at finitely many primes. Hence A is commensurated by H. The identity component of the Zariski closure of A is invariant under H, by equality of identity components of Zariski closures of finite-index subgroups. Since A is infinite and H Zariski dense in the connected almost-simple SL₂, A is Zariski dense.

Choose a finitely generated Zariski-dense subgroup A₀ of A. The usual strong approximation theorem for finitely generated Zariski-dense subgroups of the simply connected SL₂ over Q gives an open subgroup in the closure of A₀ in K^S (one can instead restrict to the product outside a finite exceptional prime set and then use the full local closures below; for the finite exceptional factors the closure of A₀ is open whenever A₀ is Zariski dense). Here is a precise way to avoid any issue of independence at exceptional primes: the projection of A₀ to each exceptional SL₂(Z_q) has infinite Zariski-dense closure, whose Lie algebra is an ideal of sl₂ since the closure's Lie algebra is invariant under A₀. Thus it is open. Combining these finitely many factors using compact-open pro-q subgroups at distinct primes with the super-approximation outside the exceptional set gives an open subgroup of K^S in the closure. Alternatively directly use the standard full finite-adelic openness form of strong approximation for Zariski-dense subgroups.

Let C = closure of π^S(H). This is now an open-and-closed subgroup of G^S. For each q∉S, view G_q=SL₂(Q_q) as the supported q-factor. C∩G_q is an open closed subgroup, normalized by C and hence by the dense projection of C to G_q. Therefore C∩G_q is normal in G_q. By topological simplicity of PSL₂(Q_q), and perfection of SL₂(Q_q), this open normal subgroup is G_q. Thus C includes all finitely-supported factors, whose group is dense in the restricted product. Consequently

closure(π^S H)=G^S,   closure(π^S A)=K^S.

The second equality follows because K^S is open and A is exactly its preimage in H.

In particular H/A identifies as a set with G^S/K^S (right cosets gA ↦ π^S(g)K^S). This holds even though H itself is discrete in the *full* finite adeles and need not be jointly dense in any finite product containing S.

## 2. Local discreteness, two axes, and a commensuration index

For every p∈S, A∩SL₂(Z_p)=H_{S\{p}} is finite by minimality of S. Since SL₂(Z_p) is compact open and the finite intersection has isolated identity, A is discrete in SL₂(Q_p). Fix p∈S and an integer r≥1 with

A∩K_p(r)={I},  K_p(r)={g∈SL₂(Z_p): ||g−I||_p≤p^(−r)},

where ||·||_p is the matrix max norm. By Zariski density choose noncommuting infinite-order elements a,b∈A. Every infinite-order element of A is hyperbolic at p: an element with integral trace has relatively compact cyclic closure in SL₂(Q_p), incompatible with p-discreteness unless finite order. Hence a,b are semisimple with distinct eigenvalues, and their nonzero powers have the same centralizers. The joint centralizer is ±I: a noncentral matrix has commutative matrix centralizer over Q, so cannot commute with both a,b.

Set M=max(log_p||a||_p,log_p||b||_p), a positive integer. Since determinant-one 2×2 matrices have inverse of the same max norm, ||a^(±m)||_p≤p^(Mm), and likewise for b.

For g∈H put I(g)=[A:A∩g^(-1)Ag]. Since A projects densely in K^S, the index is **exactly**

I(g)=[K^S:K^S∩π^S(g)^(-1)K^Sπ^S(g)]
    = D_out(g)^2 ∏_{q|D_out(g)}(1+1/q),

where D_out(g)=∏_{q∉S} q^{k_q}, k_q=max(0,−min_{ij}v_q(g_ij)), is the common denominator supported outside S. The formula is the local Cartan double-coset cardinality (sphere at distance 2k_q in the q-adic Bruhat–Tits tree), equal to (q+1)q^(2k_q−1) if k_q≥1 and 1 otherwise.

Indeed, the finite coset space of the complementary K-intersection is entirely met by the dense π^S A. Commensuration also gives a direct elementary bound without complementary density: the H index is at most the corresponding compact-open index; equality then follows from the density lemma.

## 3. Escape of complementary denominator for p-small noncentral commensurators

For any noncentral g∈H∩K_p(N), one has

**N < r+2 M I(g)**

(with an inconsequential change to ≤ if using strict congruence-ball definitions). Proof: right multiplication by a on the finite set (A∩g^(-1)Ag)\A has a finite orbit of the base class. Thus some m with 1≤m≤I(g) satisfies a^m∈A∩g^(-1)Ag. Its commutator with g is in A, and

||[a^m,g]−I||_p
 = ||(a^m g a^(−m)−g)g^(-1)||_p
 ≤ p^(2Mm−N).

If N≥r+2MI(g), then [a^m,g]∈A∩K_p(r)={I}, so g commutes with a. Repeat the argument for b, forcing g central, contrary to our choice.

In terms of actual rational denominator:

N < r+2 M D_out(g)^2 ∏_{q|D_out(g)}(1+1/q)
  ≤ r+2 M D_out(g)^2 (1+log D_out(g)).

The last inequality expands the Euler product into a sum over squarefree divisors, bounded by the harmonic sum through D_out. Consequently, any sequence of noncentral g∈H tending to I in SL₂(Q_p) with congruence depths tending to infinity must use complementary denominator at least on the order of √(N/log(2+N)). In particular the denominator outside S cannot be bounded along such a sequence. This is **not** the usual archimedean height escape: it compares depth at a prime in the minimal infinite support to arithmetic complexity *outside* that support, and uses actual commensuration index rather than trace alone.

A slightly sharper trace-sensitive formulation uses the exact eigenvalue valuations of a and b instead of M, or optimizes the pair of fixed noncommuting axes. No uniform upper bound on I(g) in terms of N follows from the hypotheses. Thus the inequality is compatible with dense local projections and does not produce a unipotent.

## 4. Endpoint correspondence for two primes in the minimal support

Suppose p,q∈S, p≠q. Let E_p be the set of attracting fixed points in P¹(Q_p) of infinite-order elements of A, and similarly E_q. Both are dense: each contains the orbit of a fixed axis endpoint under the dense p- (respectively q-) projection of the commensurator H, since some positive power of every H-conjugate of an infinite-order element of A lies in A.

There is an H-equivariant bijection E_p→E_q sending a's attracting endpoint at p to its attracting endpoint at q. To prove well-definedness, suppose infinite-order a,b∈A share their attracting p-endpoint. They are rational matrices triangular in a suitable p-adic basis, so their commutator has trace 2; by NIU they commute. They generate an abelian subgroup discrete in SL₂(Q_p), contained in a split p-adic torus, whose valuation image is discrete cyclic and whose unit subgroup is finite. The signs of their valuations agree (common attracting endpoint). Hence positive powers coincide, possibly after removing finite torsion; equivalently a^m=b^n for positive m,n. Therefore their attracting q-endpoints agree. The inverse uses the same argument with p and q reversed. H-equivariance uses commensuration and positive powers.

If the projection H→SL₂(Q_p)×SL₂(Q_q) is jointly dense, the graph of this correspondence is dense in the full product of the two boundaries (the orbit of a single pair is dense). In particular it admits **no continuous extension**, and indeed is discontinuous at every point of E_p. This rules out, conditionally, any uniform orbit-comparison argument that would yield such a continuous extension. It does not rule out a discontinuous correspondence, and joint density is not available when the two factors themselves are a minimal discrete projection.

When there are at least two primes in S, this endpoint correspondence is an intrinsic structural feature of the minimal support group A, not a pairing of rational eigenlines of H. It can pair endpoints that are only quadratic algebraic over Q and split locally, and needs only discreteness of A at the two places. It also shows precisely why finite generation of A would be powerful (both full minimal trees would be coarsely covered by A-orbits, producing continuous boundary conjugacy via quasi-isometry), whereas infinite rank allows nonproper boundary behavior.

## Status

These lemmas are unconditional under the stated finite-adelically discrete NIU assumptions, using standard strong approximation/topological simplicity. They do not prove character variation or unipotent existence. Specifically: no contradiction follows from unbounded complementary commensuration index, and no continuous boundary comparison has been derived from full Springer uniqueness. Wang's independently verified single-U bridge is unaffected.