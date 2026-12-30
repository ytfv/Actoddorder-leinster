# Simultaneous denominator primes for real elliptic rational elements

This result applies even in the finite-adelically discrete branch, where weak joint density in every finite subproduct cannot be assumed. It is a structural strengthening, not a resolution of Springer 19.79.

**Theorem.** Let H≤SL₂(Q) have dense projections in SL₂(R) and in each SL₂(Q_p). For every finite set S of primes there is an h∈H of infinite order which is strictly elliptic over R and hyperbolic in every SL₂(Q_p), p∈S. Equivalently its rational trace lies in (−2,2) with any chosen avoidance of the finitely many torsion trace values, and v_p(tr h)<0 at every p∈S.

## 1. One prime

For fixed p consider the closure L of H's image in SL₂(R)×SL₂(Q_p). This is either discrete or the entire product.

To see this, the identity component L⁰ lies in the real supported factor and is normal under the dense real projection. If nontrivial, it is a nontrivial connected closed normal subgroup of SL₂(R), hence all of it. Then L contains the real factor and by density of the other projection and closedness the whole product.

Otherwise L is totally disconnected, hence has a compact open subgroup U. Its projection in the real group is a compact profinite subgroup of a Lie group, therefore finite (closed compact Lie subgroups are Lie groups and a profinite Lie group is zero-dimensional). Pass to its open kernel. If L is nondiscrete this kernel is infinite and lies in the p-supported factor. Its intersection with a sufficiently deep congruence subgroup contains a noncentral element, since restriction to this open subgroup preserves nondiscreteness and the center is finite. Thus L intersects the p-factor in a noncentral closed subgroup normal under the dense p-projection. Topological simplicity modulo center implies it contains the full factor (if its image in PSL₂(Q_p) is all, SL₂(Q_p) is its product with the center and has no proper finite-index subgroup). Closedness and density of the real projection now give the whole product.

If L is the whole product, simultaneous local approximation supplies h with tr(h)∈(1,2) real and |tr(h)|_p>1. If L is discrete, choose h with real trace in (1,2) using real density. Such a rational trace cannot be the trace of a finite-order matrix (a rational algebraic integer in this interval does not exist). Its powers are bounded over R. If they were elliptic/bounded at p too, their infinite cyclic subgroup would lie in a compact set of the discrete product, impossible. Hence h is hyperbolic at p. This proves the theorem for one prime (and the empty set is immediate).

## 2. Combining a finite number of primes

Suppose a,b∈H are real elliptic of infinite order and hyperbolic on finite prime sets S_a,S_b respectively. First conjugate b by an element g∈H to avoid finitely many eigenspace coincidences at the primes where both a and b are hyperbolic. Specifically if P_a,P_b are the local rank-one projectors to their expanding eigenspaces along their contracting eigenspaces, require tr(P_a P_b)≠0. This excludes coincidences between the expanding line of either element and the contracting line of the other. Each failure condition is a proper algebraic subset of SL₂ over a finite extension of Q (eigenlines of rational matrices are algebraic); rational Zariski density of H permits avoiding their finite union. Conjugation changes neither local trace nor real ellipticity, and preserves the positive orientation of a real elliptic complex structure.

At a retained prime where one element is local elliptic and the other hyperbolic, powers of the elliptic element have compact closure. Hence a positive integer multiple of its exponent makes all subsequent powers lie in a prescribed small neighborhood of identity, in particular close enough that the two diagonal entries in the hyperbolic element's eigenbasis are units. (The cyclic closure is profinite; use an open subgroup inside that neighborhood.) Taking such multiples simultaneously at all relevant primes imposes only divisibility conditions n≡0 mod N_a, m≡0 mod N_b on the exponents for a^n,b^m.

At a prime where both elements are hyperbolic, choose local expanding eigenvalues λ, μ of negative valuation. The expansion

tr(a^n b^m)= λ^n μ^m tr(P_a P_b) + three terms involving at least one inverse eigenvalue

shows negative valuation for all sufficiently large positive n,m, since the leading coefficient is fixed nonzero and its term strictly dominates the other three asymptotically in p-adic valuation. At a prime where only a is hyperbolic, b^m is close to identity in its eigenbasis by the chosen divisibility, so tr(a^n b^m) is the sum of λ^n times a unit and λ^−n times a unit and has negative valuation. Similarly if only b is hyperbolic.

It remains to preserve real ellipticity. Write a=cos θ_a I+sin θ_a J_a, b=cos θ_b I+sin θ_b J_b, with J_a²=J_b²=−I and choose both complex structures positive, i.e. det(v,Jv)>0 for nonzero real v. Because a,b have infinite order, θ_a/(2π), θ_b/(2π) are irrational. Thus even under the imposed exponent divisibility, arbitrarily large positive n,m can be chosen with real rotation angles α=nθ_a mod 2π and β=mθ_b mod 2π both sufficiently small and positive. For positive complex structures tr(J_a J_b)≤−2: conjugate J_a to the standard J and write J_b=gJg⁻¹ with g∈SL₂(R), so tr(J J_b) is the negative sum of squares of g's four entries, at most −2. Therefore

tr(a^n b^m) = 2cos α cos β + sin α sin β tr(J_a J_b)
             ≤ 2cos(α+β) < 2.

By taking the angle intervals sufficiently small, the trace is also >1 (continuity for the two fixed complex structures). Thus a^n b^m is strictly real elliptic, and has infinite order because its rational trace lies in (1,2). Its local trace is nonintegral in every prime of S_a∪S_b. Inductively combine the one-prime elements to finish. QED.

## 3. Independent imaginary quadratic eigenfields without weak joint density

The eigenfield of a real elliptic h of infinite order is imaginary quadratic, Q(sqrt(tr(h)²−4)). If h is hyperbolic at p then this discriminant has a square root in Q_p (the eigenvalues have different p-adic valuations), so its quadratic eigenfield splits at p.

It follows that H contains real elliptic infinite-order elements with infinitely many independent imaginary quadratic eigenfields. Inductively let F be the multiquadratic compositum of previously chosen fields. By Chebotarev choose a prime unramified in F with Frobenius equal to complex conjugation on F. Every imaginary quadratic subfield of F is inert at that prime. The one-prime theorem produces a real elliptic element hyperbolic there, with imaginary eigenfield split there, hence not a subfield of F. Its square class is outside the previously generated square classes.

Thus the earlier independent-field construction does not need weak joint density over all finite products. Also there is no uniform bound on the number of distinct denominator primes of single traces: the theorem makes any prescribed finite set occur simultaneously.

## Limitation

The theorem obtains simultaneous *nonintegrality* (and archimedean ellipticity), not the integral hyperbolic traces needed to leave the finite-adelically discrete branch. Its long-power dominance argument works precisely because there is no cancellation of the leading local trace terms. Reversing it to force exact simultaneous trace integrality would require controlled eigenline alignment and denominator cancellation, not supplied by these local density assumptions. Neither the independent eigenfields nor the arbitrarily large supports have yet produced a uniformly bounded-degree alternative finite-dimensional representation or a nontrivial quotient of H.
