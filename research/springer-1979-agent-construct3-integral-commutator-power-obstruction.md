# Integral traces by powering commutator factors: precise arithmetic limitation

For the no-integral-trace branch of a proposed H, every infinite-order element has a nonintegral rational trace. A tempting construction is to take two fixed elements and use powers to clear denominators of their commutator at all bad primes. This note gives a general finite bound on that strategy and an explicit NIU countermodel where it never works. It is not an obstruction to arbitrary words or to varying the two elements.

## Exact commutator scaling

Let g,h∈SL₂(Q), x=tr g, y=tr h, Δ=tr([g,h])-2. Define u_0=0,u_1=1,u_(n+1)=T u_n-u_(n-1). For n,m≥1, Cayley–Hamilton expresses the traceless parts of g^n and h^m as u_n(x) and u_m(y) times the respective original traceless parts. Since (gh-hg)²=ΔI, this gives

 tr([g^n,h^m])-2 = Δ u_n(x)² u_m(y)².

The same formula in absolute exponents holds for negative n,m (signs of Chebyshev factors irrelevant). If Δ≠0 and both elements have infinite order, no positive u_n or u_m vanishes.

At p with v_p(x)<0, monicity gives

 v_p(u_n(x))=(n-1)v_p(x).

At p with x integral, let λ,λ^-1 be eigenvalues in a local field of degree at most two. Both are units and if λ≠±1 then

 u_n(x)=λ^(1-n)(λ^(2n)-1)/(λ²-1).

For an infinite-order semisimple element λ² is not a root of unity. Raising λ² to a fixed residue order and then a fixed p-power puts it in the domain where the p-adic logarithm preserves valuation. There v_p(r^k-1)=v_p(r-1)+v_p(k); exponents outside that residue/deep-power condition have bounded valuation, by the same finite filtration. Consequently there is a constant C depending only on the local eigenvalue such that

 v_p(u_n(x)) ≤ C+v_p(n)

for every n≥1. (Normalize v_p(p)=1 even in the quadratic extension.) This is standard local lifting-the-exponent, and the split repeated-eigenvalue case λ=±1 has u_n=nλ^(n-1) directly. Constants can be obtained from the residue order and the first power entering the logarithm neighborhood.

## Theorem: finitely many power pairs

Assume g,h both have infinite order and nonintegral rational traces, and Δ≠0. There are only finitely many nonzero integer pairs (n,m) for which tr([g^n,h^m]) is globally integral.

Indeed if the two denominator supports overlap at p, both Chebyshev valuations decrease linearly with absolute exponent, so integrality of Δ_nm requires a fixed finite linear bound on |n|+|m|. If they are disjoint, choose p from the denominator support of x and q from that of y. Then

 2(-v_p(x))(|n|-1) ≤ v_p(Δ)+2C_p+2v_p(|m|),
 2(-v_q(y))(|m|-1) ≤ v_q(Δ)+2C_q+2v_q(|n|).

Using v_p(m)≤log_p m gives inequalities n≤A+B log m, m≤C+D log n with nonnegative fixed constants after enlarging them if necessary. Substitution gives n≤A+B log(C+D log n), impossible for all sufficiently large n, and then m is bounded as well. Bounds are effective from the constants. Therefore indefinitely increasing the two powers cannot guarantee integrality in the no-integral-trace branch. Taking further powers of an already nonintegral commutator trace cannot help either, by monicity of the trace power polynomial.

## Explicit all-word NIU countermodel: no successful power pair at all

Set λ=2⁵, μ=3⁵, x₀=37/36, and

 g=diag(λ,λ^-1),
 P=[[1,x₀],[x₀,1+x₀²]],
 h=P diag(μ,μ^-1) P^-1.

A direct matrix computation gives

 Δ=x₀²(1+x₀²)(λ-λ^-1)²(μ-μ^-1)².

At 2 and3, x₀ has valuation -2, so x₀²(1+x₀²) has valuation -8 at both. The λ-difference has valuations (-5,1), and the μ-difference has valuations (3,-5), respectively at (2,3). Hence v₂(Δ)=-12 and v₃(Δ)=-16.

By the displayed Chebyshev formulas and elementary LTE on 3^(2*5)≡1 mod8 and 2^(2*5)≡1 mod3,

 v₂(u_n(tr g))=-5(n-1),    v₂(u_m(tr h))=v₂(m),
 v₃(u_n(tr g))=v₃(n),      v₃(u_m(tr h))=-5(m-1).

If the commutator trace were integral, the two valuations of its trace-two gap would have to be nonnegative, forcing

 v₂(m) ≥ 5(n-1)+6 ≥ n,
 v₃(n) ≥ 5(m-1)+8 ≥ m.

Thus m≥2^n and n≥3^m, impossible for any positive n,m. The same holds for nonzero signed exponents.

### All-word NIU and local behavior

In real projective slope coordinate, g has attracting/repelling points 0,∞, with domains |s|≤1/4 and |s|≥4 (including infinity). The slope map of g is multiplication by λ^-2, so strict ping-pong holds on these domains for g and inverse. The two fixed slopes of h are x₀ and x₀+1/x₀, in (1/4,4), separated by less than one. Choose closed intervals of radius 0.1 around each, disjoint from each other and g's domains. Outside the opposite interval the corresponding cross ratio has absolute value ≤11, and contraction μ^-2=1/59049 places it strictly inside the desired interval. Thus all four maps satisfy strict Schottky ping-pong, giving a free group. Any nontrivial cyclically reduced word and its inverse have fixed points in disjoint attracting intervals, so every nonidentity element is real hyperbolic and NIU.

At 2 the generator h has unit eigenvalues and is contained in a compact conjugate torus; at 3 the same holds for g. At every other finite prime both have unit eigenvalues. Since both cyclic subgroups are infinite, the generated group is individually nondiscrete at every finite place. It is free nonperfect and discrete real; no claim is made about a perfect example.

This demonstrates failure of two-factor commutator powering even on a rational NIU group with opposite denominator supports and no finite-place discreteness. It does not show absence of integral traces among arbitrary group words, nor does it obstruct choosing new g,h in a larger group. The full uniqueness/no-finite-quotient H remains unresolved.
