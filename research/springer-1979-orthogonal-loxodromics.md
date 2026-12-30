# Orthogonal loxodromics: strengthened geometry and arithmetic bound

Research note, not a resolution of Springer 19.79.

Let K≤SL2(Q) be finitely generated, torsion-free, with a discrete diagonal embedding into ∏_{r∈P} SL2(Q_r), where P is a minimal set of finite places on which its diagonal action on the product of trees is proper. Assume its local projections are dense. Compare Button, https://arxiv.org/abs/2603.06139 (orthogonal loxodromics for minimal tree-product actions).

## Split at all retained places

Every proper nonempty subproduct projection of K is dense. Indeed, for its closure L, pass to the compact open subgroup L∩∏ U_r with U_r pro-r (deep enough congruence groups). If L is nondiscrete this group is nontrivial and is the product of its separate prime components: powers and CRT isolate each component of every element. Thus L meets some supported local factor nontrivially, in fact noncentrally by depth choice. Its intersection with that factor is closed normal in the factor, because L projects densely there. It contains the full factor by simplicity modulo center. Peel off the factor and repeat. Any nonempty remaining discrete projection contradicts minimality of P; if initially L discrete the same contradiction applies. This argument uses distinct primes and topological simplicity modulo center.

For any p∈P choose at each r≠p a nonempty open set of noncentral split elliptic matrices, e.g. a neighborhood in SL2(Z_r) of a diagonal unit whose eigenvalues are distinct. This is open because a nonzero square discriminant is an open condition locally. Proper-subproduct density gives an h_p∈K matching these opens. It is nonidentity and elliptic at every r≠p, so it is hyperbolic at p: an element elliptic everywhere would have bounded powers in the entire product, contradicting discreteness and torsion-freeness. Thus h_p is split at every retained place. Its minset contains a full-dimensional flat, even though its translation vector is nonzero only at p.

The centralizer of h_p in SL2(Q) is a rational torus T. The intersection T∩K is finitely generated modulo finite torsion because all denominators in K lie in a fixed finite set and norm-one S-unit groups have finite rank. If the rank of its local translation action is smaller than |P|, this full-dimensional apartment has infinitely many centralizer vertex orbits. If maximal rank, it gives a periodic flat. Neither alternative, as yet, implies a rational unipotent. The first alternative supplies the repeated bounded-length loops described in research/springer-1979-finite-energy-obstruction.md.

## Exact commutator trace of powers

Let a,b∈K translate only at p and q respectively, p≠q in P. Both are non-torsion semisimple. In a common splitting extension, eigenvalues of a are λ, λ⁻¹ and of b are μ, μ⁻¹. Let P_a and P_b be their rank-one spectral projectors for λ and μ. Then for nonzero integers m,n,

tr([a^m,b^n])−2 = C (λ^m−λ⁻ᵐ)² (μ^n−μ⁻ⁿ)²,

where C=−det([P_a,P_b]) is a fixed algebraic number, independent of m,n. To check this, tr([A,B])−2 = −det(AB−BA) for A,B∈SL2, since (AB−BA)A⁻¹B⁻¹=[A,B]−I and det(g−I)=2−tr(g). Also A=a^m = λ⁻ᵐ I+(λ^m−λ⁻ᵐ)P_a, and similarly for B. In the a eigenbasis, det([P_a,P_b]) is the product of the two off-diagonal entries of P_b. Consequently C=0 exactly when a,b share an eigenline over the splitting field. In that case their group is triangular; a nontrivial commutator is a unipotent already. If all commutators trivial, they commute.

Suppose C≠0. At p choose the eigenvalue λ of negative valuation −d_a<0, and either unit μ of b. Since b hyperbolic at q, μ is not a root of unity. For local valuation normalized v_p(p)=1, the elementary lifting-the-exponent estimate for the unit μ² in a finite extension yields a computable constant c_p with

v_p(μ^n−μ⁻ⁿ)=v_p(μ^{2n}−1) ≤ c_p+v_p(n).

Proof: take a positive integer N such that μ^{2N} is in a principal-unit subgroup where the p-adic logarithm is an isometry. If the valuation of μ^{2n}−1 is above the corresponding threshold, then μ^{2Nn} is also there and v_p(μ^{2n}−1) ≤ v_p(μ^{2Nn}−1)=v_p(n)+v_p(log μ^{2N}); otherwise bound by the threshold. Since μ not a root of unity, its indicated logarithm is nonzero. The same argument applies at q exchanging a and b.

The hyperbolic factor has v_p(λ^m−λ⁻ᵐ)=−|m|d_a. Thus if the commutator trace is integral at both p and q, there exist computable constants A_p,A_q (depending on a,b) such that

d_a |m| ≤ A_p+v_p(n) ≤ A_p+log_p |n|,
d_b |n| ≤ A_q+v_q(m) ≤ A_q+log_q |m|.

These bounds have only finitely many integer solutions (substitute one inequality into the other to majorize |m| by O(log log |m|), then bound |n|). They permit an effective finite test for integral commutator traces of powers of this specific orthogonal pair. They do not guarantee even one successful pair. In the torsion-free proper-action branch, no such pair can succeed at every retained place unless the commutator is identity, since an integral trace means ellipticity on the corresponding tree. The orthogonal assumption therefore does not make the circular-power congruence idea automatic.

Conjugating b by k changes C; making its valuations large at p and q would be a promising different strategy. But simultaneous approximation in those two retained factors is not supplied by independent local density when P={p,q}: K is discrete in their product. Approximation using the full H can introduce extra denominators, so the enlarged subgroup need not be properly acting on the old retained set. In the finite-adelically dense branch, such approximation with a prescribed denominator set instead gives integral traces, already known there; it does not give an exact trace two or exact unipotent.

## Gap

The sharpened split orthogonal elements and finite power test yield no way to force a shared eigenline, a full rational torus intersection, or a nontrivial integral commutator. The additional local geometry must be combined with the representation uniqueness hypothesis in a genuinely new way.
