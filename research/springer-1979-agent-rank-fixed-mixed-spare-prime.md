# Fixed mixed determinant ratio independent of every cyclic Lucas value

Status: rigorous single-mixed-coordinate result; no common finite Plücker table or Springer resolution.

Let \(h,g\in SL_2(\mathbb Q)\), with \(h\) real hyperbolic and \(\Delta_h=(\operatorname{tr}h)^2-4\) positive nonsquare, \(g\) also nonsplit over \(\mathbb Q\), and \([h,g]\ne1\). These choices are available inside hypothetical H by strong approximation/local density. Write \(t=A/B\) in reduced form (B>0), \(U_n=(\lambda^n-\lambda^{-n})/(\lambda-\lambda^{-1})\), \(\lambda+\lambda^{-1}=t\), \(d_a(v)=\det(v,av)\).

**Theorem.** There is a nonzero integral vector v such that the valuation vector of \(d_g(v)/d_h(v)\) is outside the rational linear span of all valuation vectors \(U_n\), n≥1. In fact there are infinitely many such primitive v. Thus a logarithmic valuation functional killing the entire cyclic Lucas sequence can change this one genuine fixed mixed determinant relative to the cyclic anchor, and if the fixed h was chosen as in modular2's private-prime Lucas independence lemma, the entire cyclic sequence and this one ratio can be independently prescribed by a multiplicative odd map on Q*. This does not assert compatibility with other mixed determinants.

## Odd-rank primitive pair

Set \(\alpha=B\lambda,\beta=B\lambda^{-1}\); these are algebraic integers, sum A and product B². The Lucas integers \(L_n=B^{n-1}U_n\) obey the recurrence with coefficients A and B². Exclude finitely many bad primes dividing 2B(A²−4B²), and all denominators/contents of the fixed determinant forms. For a good prime q, rank m(q) is the multiplicative order of \(\lambda^2\) in the split or nonsplit residue torus; q divides L_n iff m(q)|n.

For every odd n>30, there are **two distinct good primitive primes of rank n**, except that finitely many additional fixed bad primes may have to be omitted by taking n larger than their ranks. Indeed, take square roots \(a=\sqrt\alpha,b=\sqrt\beta\) with ab=B. The pairs (a,b),(a,−b) are Lehmer pairs: squared sums A±2B are coprime to products ±B, and nondegenerate. For odd n their Lehmer values multiply to L_n. The Bilu–Hanrot–Voutier primitive divisor theorem for each pair gives distinct odd prime divisors of respective ratio orders n and 2n for a/b; both have order n for (a/b)²=λ². Primes dividing B, discriminant or 2 cannot be primitive at n>30; orders modulo the small residue fields explicitly exclude 2. Each primitive prime has size at least n−1 since rank divides q±1. References: BHV, *Existence of primitive divisors of Lucas and Lehmer numbers*, J. reine angew. Math. 539 (2001).

## Fixed g split at many good odd-rank primes

There is a positive-density Chebotarev set of primes q splitting the quadratic eigenfield of g and with odd m(q). If compatible, take q≡3 mod4 and h,g both split. Then m(q) divides (q−1)/2. Compatibility fails precisely if Q(i) lies in the compositum of the two eigenfields; since h's field is real, either g's field is Q(i) or the quadratic product field is Q(i). In those cases take q≡1 mod4, g split and h inert. This Frobenius specification is compatible; m(q) divides (q+1)/2. Thus odd m(q) occurs at arbitrarily large primes where g splits. No Artin primitive-root assumption needed.

## Large order in that Chebotarev set

For each fixed C>0, outside a density-zero set of primes, m(q)>C√q. Here are the details for this particular rational trace. For q∈[X/2,X], the primes with m(q)≤√X/log X divide the product of nonzero L_n for n≤√X/log X. Its logarithm is O(X/log²X), by exponential growth of L_n, so there are O(X/log³X) such primes in the interval. Any remaining q with m(q)≤C√q has q±1 with a divisor in [√X/log X,C√X]. By Kevin Ford, *The distribution of integers with a divisor in a given interval*, Ann. Math. 168 (2008), Theorems 1 and 6, the number of such shifted primes is o(X/log X): in this range H(X+1,y,z)=o(X) as z/y is polylogarithmic and y≈√X/log X, and Theorem 6 gives the shifted-prime upper bound H/log X. Both signs are covered by the fixed shift ±1. Primary source: https://ford126.web.illinois.edu/wwwpapers/hxyz.pdf . Therefore these exclusions leave positive-density eligible q.

## Minkowski and independence

Clear denominators with fixed integers D_g,D_h, so P_g(v)=D_g d_g(v), P_h(v)=D_h d_h(v) integral binary quadratic forms. Both have no nonzero rational zero. The forms have no common projective zero over Qbar: h nonsplit implies a shared eigenline of rational g,h gives the other by Galois and hence commutation. Exclude their resultant primes.

At an eligible q choose one eigenline of g mod q. Its inverse image lattice in Z² has covolume q. Minkowski gives nonzero integral v of squared length ≤C_0 q. Consequently 0<|P_g(v)|≤C_g q, q|P_g(v), and q∤P_h(v) (v mod q nonzero because its norm is O(√q)). Also 0<|P_h(v)|≤C_h q. For q>C_g we have exactly v_q(P_g(v))=1 and P_g(v)=q a with 0<|a|≤C_g. Replacing v by its primitive scalar representative does not change the ratio; the chosen q is too large to divide that scalar.

Choose C large enough that (m(q)−1)²>C_h q, and m(q) exceeds all ranks of fixed primes in the denominators and prime factors of the bounded a. Project the rational valuation vector space to good primes of **odd** rank; all denominator primes may be excluded. For every n and good odd-rank prime r, v_r(U_n)=v_r(U_{oddpart(n)}): divisibility condition and standard Lucas LTE v_r(L_n)=v_r(L_m)+v_r(n/m), m=m(r), give this exact identity. Thus projected cyclic span is generated by odd n.

Suppose projected ν(d_g(v)/d_h(v)) were a finite linear combination of projected ν(U_n) with odd n. If the greatest nonzero n=N exceeds m(q), the combination has nonzero equal-sign coordinates at BOTH primitive rank-N primes (all smaller terms vanish there). Neither prime can divide P_g(v), since its only potentially large-rank prime is q. Both must divide P_h(v). Their product ≥(N−1)²>C_h q is impossible. Hence greatest N≤m(q). Coordinate q forces N=m(q) and a positive coefficient of U_m. But another primitive rank-m prime q' (different from q) has nonpositive coordinate in the mixed ratio: q' does not divide P_g(v), though it may divide P_h(v). Its coordinate in that linear combination is strictly positive. Contradiction. Projection independence implies full valuation independence.

The same argument with d_g(v) alone needs no large-order estimate, since the bounded cofactor already limits the ranks. The ratio is the more useful gauge-invariant version.

The desired separating rational linear functional on the countably generated prime-coordinate space exists by extending a basis, and its evaluation on any rational uses only finitely many coordinates. Exponentiating yields multiplicative twists fixing every U_n and changing the ratio arbitrarily in C*. Combining with the previously constructed multiplicative map sending U_n(t) to U_n(t') realizes both independent prescriptions. Oddness comes from mapping −1 to −1.

There are infinitely many v directions: each fixed primitive v has only finitely many prime divisors of its nonzero P_g(v), whereas eligible q are infinite.

## Scope

This gives a fixed actual g, fixed actual h, same actual base vector for the cyclic anchor and one mixed ratio, not a freely chosen g depending on prescriptions. It does NOT prove simultaneous independence for finitely many fixed g_i at a common v. Enforcing multiple private primes in one basepoint lattice multiplies its covolume and loses the decisive O(q) bound; independently taking v_i does not respect shared relator paths. Even this one ratio prescription does not by itself yield a switched H representation, since all finite Plücker constraints remain. The main one-unipotent/short-alternation gap therefore persists.


## One genuine fixed mixed Plücker equation can also be solved analytically

There is a useful choice of the fixed witnesses h,g in actual H. Choose h close to the identity, real hyperbolic with t>2 and nonsquare positive discriminant, also satisfying modular2's finite private prime conditions for full Lucas independence (strong approximation at finitely many primes followed by real density of the relevant finite-index coset in the chosen real-dense core). Next choose g near the quarter-turn matrix so that g,h^{-1}g,h^{-2}g are all real elliptic and their binary determinant forms definite of the same sign. These are open real conditions. They are automatically nonsplit over Q. The three forms are pairwise nonproportional and without common projective zero over Qbar: a shared eigenline gives the Galois-conjugate second line, hence commuting matrices. Commutation of h^{-i}g,h^{-j}g for i≠j would force commutation with a noncentral power of h, and therefore h itself; a real hyperbolic and elliptic matrix do not commute. Likewise none shares an eigenline with h. Exclude finitely many resultant/denominator primes.

Choose q as above splitting g, odd rank m>C√q. Let
- x=d_g(v)/d_h(v);
- y=d_{h^{-1}g}(v)/d_h(v);
- z=d_{h^{-2}g}(v)/d_h(v).

These satisfy z=ty−x by Cayley–Hamilton. They are exactly the three mixed brackets of gv with v,hv,h²v, normalized by the common cyclic anchor d_h(v). We claim that v can be chosen so the linearized Plücker row
\[
R=z\nu(z)-ty\nu(y)+x\nu(x)
\]
is **outside the real linear span of the cyclic valuation vectors ν(U_n)**. In particular choose a real linear functional ℓ killing all cyclic vectors with ℓ(R)≠0.

Use the q-eigenline lattice of g again, but now choose among three projectively distinct short vectors. Every nonzero vector u of the lattice has cleared nonzero |P_g(u)|≥q, hence norm ≥c√q. Minkowski's second theorem and covolume q give two independent u,w of norm ≤C_0√q. Thus u,w,u+w supply three projective choices with all four cleared determinant values O(q), uniformly. Choose the fixed large rank constant C accordingly; the q-coordinate of R is x, since q divides only P_g(v) and to power one, and all fixed denominator primes have been omitted. The common d_h valuation cancels out of R exactly, as z−ty+x=0. Good odd-rank projection again suffices.

Suppose projected R were a finite real combination of projected ν(U_n), n odd. Take the largest index N with nonzero coefficient. Coordinate q implies N≥m. If N>m, its two primitive rank-N primes must both be nonzero coordinates of R with the same sign (and each >N−1 in size). They cannot divide P_g(v), whose only potentially high-rank prime is q. The other two forms have disjoint prime support at good primes (v primitive, resultants excluded), and neither can contain both of these large primes, because each absolute value is O(q)<(m−1)². But the coefficients of their valuations, −ty and z, have opposite signs by definiteness. Impossible. If N=m, let q'≠q be a fixed second primitive rank-m prime, supplied by BHV before choosing v. Its coordinate must match the sign of x. This is possible only if q' divides P_{h^{-2}g}(v), and then only to exponent one by q'^2>max|P_i(v)|. Matching the two primitive coordinates requires
\[
x/z=v_q(U_m)/v_{q'}(U_m).
\]
The function x/z=P_g(v)D_{h^{-2}g}/(P_{h^{-2}g}(v)D_g) is nonconstant on P¹, so this fixed-value equation has at most two projective solutions. Select one of the three short directions avoiding it. Then R is outside the projected cyclic span as claimed. Dividing a short v by its gcd to make it primitive changes none of x,y,z; the q coordinate remains since q∤gcd(v).

This permits solving an actual finite equation, not just prescribing a mixed scalar. For t' in a small complex disk about t>2, all U_n(t') are nonzero (their roots lie in [−2,2]). Full cyclic valuation independence permits define analytic logarithms log(U_n(t')/U_n(t)) on the disk and extend the assignment Q-linearly to a basis of the rational prime-coordinate vector space; on the added basis elements put zero. For each rational argument the resulting value involves only finitely many basis elements and is analytic. Exponentiating defines an odd multiplicative map φ_{t'} on Q*, with φ_t the identity and φ_{t'}(U_n(t))=U_n(t') for every n. Twist this map by exp(sℓ(ν(·))). The three-bracket equation
\[
E(s,t')=\phi_{s,t'}(z)-t'\phi_{s,t'}(y)+\phi_{s,t'}(x)=0
\]
has E(0,t)=0 and derivative ∂E/∂s(0,t)=ℓ(R)≠0. The complex implicit function theorem gives s=s(t') locally. Thus φ_{s(t'),t'} preserves the actual Plücker relation for the four vectors v,hv,h²v,gv, with the cyclic trace changed to t'. The common anchor can be reconstructed in rank two using φ(d_h(v)) as nonzero determinant. This is genuine compatibility for one fixed mixed point and one recurrence relation. It does NOT establish the infinitely many other mixed equations with h^k v, nor a finite relator path involving several arbitrary group elements, so it is not a Springer proof.


## Simultaneous common-vector independence for bounded M using a high-power cyclic witness

A larger primitive prime reservoir resolves the *arithmetic independence* difficulty for any prescribed finite size, at the cost of choosing the cyclic witness as a sufficiently high power. Let μ be real hyperbolic nonsplit, λ_μ its eigenvalue, and let g_1,...,g_M have nonsplit determinant forms, pairwise nonproportional and not proportional to d_μ. Choose a prime r>30 outside the ramification of their quadratic eigenfields and of μ, and choose L so L+1>4M(M+1). Put h=μ^{r^L}, thus d_h is proportional to d_μ, and h has the same eigenfield.

For every sufficiently large integer N coprime to r, the normalized μ-Lucas sequence has a primitive prime p_j at each index N r^j, j=0,...,L (Bilu–Hanrot–Voutier). These primes are distinct. All are good after omitting any fixed finite bad set by taking N large. Their rank for the h-Lucas sequence is exactly N:
\[
\operatorname{ord}_{p_j}(\lambda_h^2)
=\operatorname{ord}_{p_j}((\lambda_\mu^2)^{r^L})
=(Nr^j)/\gcd(Nr^j,r^L)=N.
\]
Thus **at least L+1 distinct primitive rank-N primes** for h, all ≥N−1. Project to good primes (excluding r) whose ranks for h are coprime to r. LTE implies the projected valuation vectors of U_n(h) and U_{n/r^{v_r(n)}}(h) coincide. The projected cyclic span is therefore generated by indices coprime to r.

For each i, choose a distinct prime q_i∈[X/2,X] splitting g_i, with q_i≠±1 mod r. This splitting/congruence set has positive density by Chebotarev: the relevant eigenfield compositum is unramified at r, so has trivial intersection with Q(ζ_r). The μ-Lucas rank of q_i divides q_i±1, hence coprime to r, unchanged upon passing to h. We may further ensure m(q_i)>√X/log X using the elementary small-rank product estimate above, without the stronger Ford bound. Exclude all resultant and denominator primes. In particular the determinant d_{g_i} has two distinct eigenlines over F_{q_i}, and neither is shared by any other form (including d_h).

Choose one nonvertical eigenline of g_i mod q_i with slope n_i. Solve the simultaneous congruences n=n_i mod q_i by CRT, 0≤n<Q=∏q_i. The common primitive vector v=(1,n) has the exact private-prime property: q_i divides cleared P_i(v), not any other P_j(v) nor P_h(v). All M+1 nonzero integral values are O(X^{2M}) (no Minkowski estimate needed).

We claim that the M valuation vectors ν(d_{g_i}(v)/d_h(v)) have independent images modulo the span of ALL h-Lucas valuation vectors. Suppose a nonzero linear combination belonged to the cyclic span. Its q_i coordinate for any nonzero coefficient is nonzero, even after projecting to the ranks coprime to r. Therefore some index ≥√X/log X appears in the projected cyclic combination. Let N be its greatest index (coprime r). Each of the L+1 primitive rank-N primes gives a nonzero coordinate, since all smaller indices vanish on them. Thus every one of these distinct primes must divide at least one of the M+1 cleared determinant values. Their product is ≥(N−1)^{L+1}, which for X large exceeds the entire product O(X^{2M(M+1)}), by the choice L+1>4M(M+1). Contradiction.

Hence there is genuine **simultaneous common-basepoint gauge-invariant independence** for any prescribed finite number M of distinct nonsplit torus determinant forms, modulo the full infinite h-cycle, when h is chosen as this large power. If μ already has independent Lucas values at the small indices via the finite private-prime congruences (choose their primes ≠r), h inherits small-rank private primes since r>30, and its large-index ordinary independence follows BHV. One can assign arbitrary target values to these M ratios while changing the entire h-Lucas sequence.

This does not establish the target representation. In particular:

1. h depends on M. In Springer, the finite pinning stage and its number of distinct determinant forms may depend on the chosen trace witness h. No uniform bound in the other direction has been proved.
2. If μ is the fixed pinning witness, choosing h=μ^{r^L} after pinning could still be useful, but assigning arbitrary multiplicative values to h-Lucas numbers does not ensure the additive matrix identity h=μ^{r^L} is respected by a reconstructed representation. For that we need actual relator-path compatibility.
3. Proportional determinant forms (same eigenline pair) contribute rational scalar constants, not independent new coordinates. Full Plücker constraints include precisely these repetitions and group relations. Arithmetic independence for distinct torus labels is no substitute for a solution of that constrained table.

