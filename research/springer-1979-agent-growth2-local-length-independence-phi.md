# Actual independence of local spectral lengths; finite-support determinant twists

This note uses the full hypothetical subgroup's local density and the established exterior unboundedness of every compact p-open slice. It gives a necessary rigidity result for the determinant-Plücker method, not a new irreducible representation.

For a local place v (real or rational prime) and h∈H let
```
ℓ_v(h)=2 log max(1, |largest eigenvalue of h|_v).
```
Use natural logarithms; at a finite prime this is the usual tree translation length times log p.

## 1. Actual linear independence

**Theorem.** For any finite set S of rational primes, the functions ℓ_p (p∈S) and ℓ_∞ on H are linearly independent over R.

Proof. Suppose Σ c_v ℓ_v(h)=0 for all h∈H, where v ranges over S and possibly infinity. Fix p∈S.

Choose a∈H hyperbolic at all selected places and globally rationally nonsplit. The latter can be ensured by prescribing regular nonsplit local eigenvalues in a compact open subgroup at a spare prime r∉S, then applying the simultaneous-hyperbolicity construction of the [p-open note](springer-1979-agent-growth2-p-open-cofinite-joint-density.md) to the r-open slice at all S and infinity. Choose h in a compact p-open slice, hyperbolic at all other selected places (including infinity if present). Choose its conjugate in that slice in generic position so its eigenlines at every other place are disjoint from those of a, and h does not commute with a. This uses finite algebraic avoidance in the Zariski-dense slice. If p is the only selected site, merely choose a noncentral, noncommuting infinite-order h from a torsionfree p-open neighborhood.

There are positive n_j→∞ with h^(n_j)→I at p by compact recurrence. Since a is rationally nonsplit, any rational matrix sharing one eigenline of a shares its Galois conjugate. If a nonzero power of h normalized the pair, it would either be a projective involution (impossible for infinite-order h) or commute with a; the latter would imply h commutes with a because centralizers of its noncentral powers are the same. Thus h^n has neither off-diagonal entry zero in the local eigenbasis of a, for n>0 at every selected place.

For fixed n let the matrix h^n in the local a-eigenbasis be [[A_n,B_n],[C_n,D_n]]. If α_v is the dominant eigenvalue of a, normalize a^m h^n a^(−m) h^(−n) by α_v^(2m). Its trace tends as m→∞ to −B_n C_n, which is nonzero. This is direct multiplication of the two rank-one spectral projections (or the standard commutator trace formula). Consequently
```
lim_(m→∞) [ℓ_v(a^m h^n a^(−m) h^(−n)) − 2m ℓ_v(a)]
 = 2 log |B_n C_n|_v.
```
At a finite place the difference is exactly the right side for sufficiently large m; at the real place the trace/eigenvalue asymptotic gives the limit.

At p, along n_j both B_n,C_n approach zero, so this right side tends to −∞. At any other selected place h is hyperbolic and its two eigenlines avoid a's two eigenlines. Its dominant rank-one projection therefore has both off-diagonal entries nonzero in this basis. Thus
```
2 log |B_n C_n|_v = 2 n ℓ_v(h) + O_v(1)   (v≠p).
```
Apply the presumed linear relation to the commutator word and to a, take m→∞ for fixed n_j, and then use the linear relation on h. The 2mℓ(a) terms cancel; the other-site 2n_jℓ(h) terms cancel since ℓ_p(h)=0. What remains forces c_p log|B_n C_n|_p=O(1), hence c_p=0. Repeat for all finite primes. If the real place was included, its coefficient also vanishes since H contains real hyperbolics.

No joint density of H at the selected places is assumed. The simultaneous hyperbolicity and compact p-open unboundedness are essential in choosing h.

## 2. Consequence for the determinant character

Let O={h v₀:h∈H} and d(y,z)=det(y,z). In topology2's determinant-Plücker reduction, an odd multiplicative φ:Q*→C* with φ(r)+φ(1−r)=1 on every orbit cross ratio yields an invariant rank-two kernel; under the full uniqueness assumption the trace values are fixed, φ(tr h)=tr h whenever tr h≠0.

Consider the entire family of finite-support modulus twists
```
φ(x) = sgn(x) |x|^s ∏_{q∈S} a_q^(v_q(x)),
```
where s and the nonzero a_q may be complex, and S is finite. Write ν(x)=φ(x)/x. The fixed trace values give log|ν(tr h)|=0.

For each h∈H take positive powers tending to I simultaneously at the selected places where h has bounded cyclic powers. Such a common subsequence exists by compact recurrence (NIU excludes nontrivial real parabolics). On these places the trace remains near 2 and its valuation/logarithm divided by the exponent tends to zero. At each hyperbolic place, log|tr h^m|/m tends to ℓ_v(h)/2, with v_q(tr h^m)/m=−ℓ_q(h)/(2log q) at a finite prime. Taking the logarithmic trace identity divided by m yields
```
(Re(s)−1)ℓ_∞(h) − Σ_{q∈S} [log|a_q|/log q] ℓ_q(h)=0.
```
By the theorem Re(s)=1 and |a_q|=1. Thus |φ(x)|=|x| for every rational x.

For any orbit cross ratio 0<r<1, the equality φ(r)+φ(1−r)=1 and prescribed moduli r and 1−r imply equality in the triangle inequality: both values are positive real and equal to r and 1−r. The six cross-ratio transforms and odd multiplicativity extend this to every nontrivial orbit cross ratio. Therefore φ changes no cross ratios. Topology2's diagonal phase factorization (and absence of nontrivial characters of H) then makes the resulting kernel equivalent to the standard one.

Hence no finite-support valuation/archimedean multiplicative modulus twist can produce a new irreducible representation. This holds even in the mixed discrete branches, without finite-coordinate density at all selected primes.

## Scope

A general multiplicative φ assigns a value independently to every rational prime, and its modulus may involve infinitely many nonzero coefficients. The theorem does not permit discarding the newly appearing numerator primes in traces of powers for such a φ, so it does not establish triviality of the general infinite-support case. Nor does linear independence itself force a unipotent. It identifies a genuinely globally discontinuous arithmetic assignment as necessary for the determinant approach to produce a new representation.