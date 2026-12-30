# Dual determinant twists: finite-order pinning and cyclic arithmetic

This follows topology2's rows B_r=r ν(r)+(1−r)ν(1−r) for cross ratios, where ν(x) is the prime-valuation vector of a nonzero rational x (sign ignored). It gives exact integrability constraints and two contrasting cyclic-orbit cases. No twist on all of the hypothetical H has been constructed.

## 1. finite order is sufficient against a pinned trace

Use the finite Laurent system from springer-1979-agent-construct3-finite-plucker-reconstruction.md. For a fixed noncentral witness g of trace t≠0,2, the finite pinning table forces the reconstructed trace u=φ(t) into the finite set {t,2} at every complex point of the nonzero-anchor chart. By Nullstellensatz, some fixed power [(u−t)(u−2)]^N lies in the localized Laurent ideal of that finite system. This exponent is independent of the slope n because the reduced coefficient/torus-variable equations are independent of n.

The anchored vector reconstruction proof works over any commutative coefficient ring with unit anchor determinant, not only C. Thus a multiplicative deformation φ into C[ε]/(ε^{N+1}) preserving those finite Plücker equations must satisfy the same nilpotent identity. If u=t+aε+… with a≠0, the leading coefficient of its Nth power is a^N(t−2)^N ε^N, nonzero modulo ε^{N+1}. Contradiction.

Therefore one does not need full formal integration of a proposed dual trace-changing deformation: integration through this finite order N would already refute the hypothetical pinning. Conversely a first-order solution alone is not enough when N>1 (nonreduced representation schemes are possible).

Write

  φ_ε(x)=x exp(εℓ₁(νx)+ε²ℓ₂(νx)+…),

with odd sign convention. Preservation of φ(r)+φ(1−r)=1 gives

  ℓ₁(B_r)=0,
  ℓ₂(B_r)=−[rℓ₁(νr)²+(1−r)ℓ₁(ν(1−r))²]/2
          =−rℓ₁(νr)²/[2(1−r)].

Hence every finite linear dependence among the B_r must also annihilate the displayed quadratic right-hand sides. At every higher order the same linear row operator appears, with polynomial right-hand side from previously chosen coefficients. Private primes can change the coordinate description of these rows but do not remove the actual finite polynomial constraints.

In particular a straight exponential with all higher ℓ_j=0 cannot work with any nonzero first-order value on a cross ratio: the first and second equations force ℓ₁(νr)=ℓ₁(ν(1−r))=0. This follows directly by eliminating the second value, since r,1−r are nonzero.

## 2. A concrete cyclic obstruction at trace 3

Let g have trace 3 and choose v with δ=det(v,gv)≠0. Put u₀(t)=0, u₁(t)=1 and u_{m+1}(t)=t u_m(t)−u_{m−1}(t), so det(v,g^m v)=u_m(3)δ.

A rank-two alternating invariant determinant twist on the cyclic orbit has reconstructed trace t'=φ(3). It must satisfy

  φ(u_m(3))=u_m(t')

by Cayley–Hamilton, since the same anchor pairing δ' cancels.

The exact values u₂(3)=3, u₃(3)=8 and u₆(3)=144 already impose a dual obstruction. Set a=ℓ₁(ν2), b=ℓ₁(ν3), so t'=3+3bε at first order. Using u₃(t)=t²−1 gives

  24a=18b, or 4a=3b.

Using u₆(t)=t⁵−4t³+3t, whose derivative at 3 is 300, gives

  576a+288b=900b, or 16a=17b.

Consequently 12b=17b, so b=a=0. The trace derivative vanishes even though the abstract infinite cyclic group has completely flexible SL₂ representations. The restrictive arithmetic multiplicativity of φ is already responsible for this pinning. It is not a general representation-rigidity theorem for the cyclic group.

## 3. A contrasting exact cyclic integration at trace 4

Now take g of trace 4 and δ≠0 as above. Every term u_m(4), m≥2, has a prime divisor not dividing any earlier term. For 2≤m≤30 this is directly checked by the recurrence and repeated gcd stripping against the product of earlier terms. Here is the resulting leftover new-prime part for each m in order:

  4, 15, 7, 209, 13, 2911, 97, 901, 181, 564719,
  193, 7865521, 2521, 6989, 18817, 1525870529, 2701,
  21252634831, 37441, 6779137, 489061, 4122901604639,
  37633, 274758906449, 6811741, 6575588101, 1037623,
  11140078609864049, 40321.

An exact reproducible algorithm is: begin previous=1,u₀=0,u₁=1. At each step compute u=4u₁−u₀, set w=u, repeatedly divide w by gcd(w,previous) until that gcd is 1, record w, and then set previous←previous·u and shift the recurrence. Every recorded integer exceeds 1. For m>30 apply Bilu–Hanrot–Voutier's [primitive divisor theorem](https://oskar-bordeaux.fr/handle/20.500.12278/165491) to the Lucas pair α=2+√3, β=2−√3 (sum 4, product 1, ratio not a root of unity).

Choose any complex t' for which every u_m(t') (m≥1) is nonzero, for example a transcendental t'. Recursively prescribe φ on primes: at step m assign values to previously unseen prime factors of u_m(4), setting all but one new prime to 1 and choosing the remaining nonzero complex root so that

  φ(u_m(4))=u_m(t').

Such a root exists and does not disturb earlier equations, by the new-prime property. Assign arbitrary nonzero values, say 1, to unused primes; extend multiplicatively to Q× and oddly to negative numbers. This gives an *exact* odd multiplicative twist, with φ(4)=t'.

The cyclic orbit kernel is realized by the single matrix

  M=[[0,−1/δ'],[δ',t']],   δ'=φ(δ)≠0,

and basepoint e₁. Indeed det M=1, and det(M^i e₁,M^j e₁)=u_{j−i}(t')δ', exactly the twisted original cyclic kernel (negative indices follow by oddness). Thus all cyclic Plücker equations hold and the trace is genuinely different if t'≠4.

More generally for rational trace t=a/b in lowest terms, α',β'=b times the natural eigenvalues form a Lucas pair with sum a and product b² when the eigenvalue ratio is not a root of unity. The integer Lucas terms are U_m=b^{m−1}u_m(t); prime divisors of b never divide U_m, by the recurrence. If every early term m=2,…,30 has a prime new relative to earlier terms, the same recursion works for any t' with no zero u_m(t'), after fixing φ(b) and requiring φ(U_m)=φ(b)^{m−1}u_m(t'). For later terms BHV supplies the new primes.

These examples distinguish arithmetic obstructions in the *multiplicative determinant-twist method* from representation flexibility of the underlying group.

## 4. Limitation for actual H

Nothing in the above ensures that H contains an element of either specified trace, nor that its noncommuting orbit configurations allow extension of the cyclic twist. For finite tables involving several centralizers, the coefficient primes of their Lucas terms may overlap and the inhomogeneous Plücker equations encode actual multiplication relations. Private slope primes cannot alter those dependencies.

The finite-order criterion of §1 gives a precise sufficient goal, but neither a trace vector outside the full row span nor compatible higher-order corrections have been established for actual H. No proof of Problem 19.79 follows.


## 5. Local-density restriction on finite prime support

There is an actual H-specific row-span restriction. Suppose ℓ vanishes on all prime basis vectors except a finite set S, and the diagonal image of H is dense in ∏_{p∈S}SL₂(Q_p). Then if ℓ(B_r)=0 for every cross ratio of the H-orbit of a fixed nonzero rational v, necessarily ℓ=0.

Indeed choose any positive integers k_p, p∈S. In the local projective line at each p, choose a quadruple of distinct points with cross ratio p^{k_p}; for example after choosing the cross-ratio convention, suitable ordering of ∞,0,1,p^{k_p} gives that value. SL₂(Q_p) acts transitively on nonzero vectors, and joint density permits four elements of H to approximate these chosen local orbit vectors simultaneously. Cross ratio is continuous on the set of distinct configurations, so the resulting rational cross ratio r has

  v_p(r)=k_p,   v_p(1−r)=0  for every p∈S.

The row equation then reads

  0=ℓ(B_r)=r Σ_{p∈S} k_p ℓ(e_p).

Varying just one positive integer k_p gives ℓ(e_p)=0 for each p. This includes the unconditional single-prime-support case, since H is dense in each local factor individually.

Consequently in a jointly dense finite-coordinate branch, any nontrivial global dual twist must use infinitely many primes. Finite-window private-prime assignments cannot simply stabilize to a finitely supported valuation functional. This does not handle infinite support (where uncontrolled exterior valuations may contribute), or a finite support spanning a mixed-discrete closure. It is a vanishing restriction rather than a trace-vector separation result.
