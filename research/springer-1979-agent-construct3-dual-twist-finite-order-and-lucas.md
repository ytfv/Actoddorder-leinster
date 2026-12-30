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


## 6. Removing joint-density assumption for finite support

The actual cross-prime unboundedness result gives a stronger conclusion than §5: finite support is impossible even if some mixed local closures are discrete.

Assume ℓ annihilates all actual orbit cross-ratio rows and has finite prime support S. Write c_p=ℓ(e_p) and L_p(h)=max(0,−2v_p(tr h)), the p-tree translation length of a nonparabolic determinant-one rational matrix.

### 6a. Cyclic cross ratios force a linear length relation

For any infinite-order h∈H, conjugate it within H if necessary so the fixed rational base vector is not an eigenvector (Zariski density avoids its at most two eigenlines). NIU makes h semisimple, and the four cyclic orbit points with exponents 0,m,2m,3m are distinct. Their cross ratio in one ordering is

  r_m = u_m(tr h)^2/u_{2m}(tr h)^2 = 1/(tr(h^m))².

Avoid the finitely many m at which the denominator or 1−r_m could vanish. Put t_m=tr(h^m). At p where h is hyperbolic, v_p(t_m) = m v_p(tr h) <0, so v_p(r_m)=m L_p(h), v_p(1−r_m)=0.

At every remaining p∈S the cyclic closure of h is compact. Choose arbitrarily large m divisible by a common integer so all these local powers lie sufficiently near identity. Then v_p(t_m)=v_p(2) and v_p(t_m²−1)=v_p(3); this uses only fixed sufficiently small neighborhoods, not an exact limit. The row equation becomes

  m A + (B+C)t_m² − C = 0,

after multiplying by t_m², where A=Σ_{p∈S} c_p L_p(h), B=−2 Σ_{p bounded} c_p v_p(2), C=Σ_{p bounded} c_p v_p(3).

If h is real hyperbolic, t_m² grows exponentially, forcing B+C=0 and then A=C=0. If h is real elliptic of infinite order, t_m² is bounded, so A=0; its infinitely many distinct squared traces also force B=C=0. Thus in all cases

  Σ_{p∈S} c_p L_p(h)=0

for every h∈H (finite-order elements have zero lengths).

### 6b. The length relation forces every c_p=0

We use two actual earlier facts: H is dense at every prime, and for a fixed small torsionfree compact open U_p the subgroup H∩U_p is Zariski-dense and unbounded at every q≠p (rank's mixed-closure theorem). These imply existence of a∈H hyperbolic at every prime of S, and b∈H∩U_p hyperbolic at every q∈S−{p}, for any chosen p∈S, provided S has at least two elements (single-prime support was already handled). To combine finitely many desired local hyperbolic conditions, conjugate one selected element generically within the Zariski-dense group to avoid the finitely many algebraic eigenline alignments at places where both are hyperbolic, then take a product of two sufficiently large powers. At places where one element is bounded choose its powers near identity simultaneously in the finite product of compact cyclic closures. At places where both are hyperbolic the unique double-expanding eigenprojection term in the trace dominates with nonzero coefficient. This combines their sets of hyperbolic places. Finite algebraic avoidance is valid because rational eigenlines are defined over algebraic extensions and the rational group is absolutely Zariski-dense.

Conjugate b further within H∩U_p, avoiding finitely many algebraic conditions, so its expanding eigenline at each q∈S−{p} is not the repelling eigenline of a there, and at p it does not preserve the repelling eigenline of a. Choose M>0 with b^M in the domain of the p-adic logarithm and exponential; let B=log(b^M). In the a-eigenbasis at p, B₁₂≠0: b is noncentral semisimple of infinite order, and a sufficiently deep logarithm has distinct eigenvalues and the same eigenlines as b.

For a matrix c∈SL₂(Q_p) consider the analytic function

  f_c(z)=(b^{Mz} c)₁₁,  z∈Z_p,

in that same a-eigenbasis. At a matrix c₀ with c₀,₁₁=0 and c₀,₂₁≠0, one has f_{c₀}(0)=0 and f'_{c₀}(0)=B₁₂ c₀,₂₁≠0. Hence for c sufficiently close to c₀, the p-adic implicit function theorem gives a zero z*∈Z_p of f_c near zero, with f_c not identically zero. Choose such a c in H by p-density, additionally avoiding, at each q∈S−{p}, the proper algebraic condition that the expanding-projector coefficient of (b^{Mm} c)₁₁ in the a-eigenbasis at q vanishes. These avoidances are possible simultaneously within the p-open set: the rational H intersection of any nonempty p-open set is Zariski-dense (by local density and continuity for polynomial coefficients after embedding their finite algebraic field into an algebraic closure of Q_p).

Choose positive integers m_j→∞ tending p-adically to z*, not actual zeros of f_c (the simple zero is isolated). At p the valuation of α_p(m_j)=(b^{Mm_j} c)₁₁ tends to +∞. At each other q the expanding projection gives, for large m,

  v_q(α_q(m)) = M m v_q(λ_{b,q}) + d_q,

where λ_{b,q} is the expanding eigenvalue and d_q is a fixed constant.

For each m_j, take n sufficiently large so the trace of a^n b^{Mm_j}c at every place of S is dominated by the first diagonal entry in the a-eigenbasis times the expanding eigenvalue to the nth power. The resulting L_q equals n L_q(a)−2v_q(α_q(m_j)). Apply the length relation in §6a, subtract the relation for a, and then the linear-in-m part using the relation for b (which has L_p(b)=0). What remains is

  c_p v_p(α_p(m_j)) + constant = 0.

Since this valuation tends to infinity, c_p=0. Repeat for every p∈S.

Consequently **every finitely supported valuation functional satisfying all actual dual cross-ratio rows vanishes**, without a joint-density hypothesis. This uses the actual H cross-prime local structure. It still leaves infinite-support functionals: exterior prime valuations in the cyclic row equations then cannot be controlled by the finite-prime argument. No global trace-vector separation or actual nonstandard representation follows.


## 7. Stronger infinite-support restriction: local boundedness forces an inner twist

Fix any prime q and finite extension K_q of Q_q. Suppose a valuation functional ℓ has values in K_q, annihilates all actual cross-ratio rows, and is uniformly q-adically bounded on the prime basis:

  sup_p |ℓ(e_p)|_q < ∞.

This does not require finite support. Then the dual determinant twist has zero trace derivative on every h∈H.

### 7a. Relative determinant bounds imply continuity

By the ultrametric triangle inequality, |ℓ(νx)|_q is bounded uniformly for every nonzero rational x: its valuation coefficients are integers, hence have q-adic norm≤1. Thus the first-order kernel

  K_ε(x,y)=d(x,y)(1+εℓ(ν d(x,y)))

has infinitesimal coefficient bounded in norm by a fixed constant times |d(x,y)|_q (interpret it as zero when d=0).

Use a fixed nonzero anchor determinant and the rank-two reconstruction over K_q[ε]/ε². In an anchored basis the orbit vectors are v_x^ε=v_x+ε w_x. Their two coordinates are kernel entries and ratios with the fixed anchor entry, so the relative bound implies

  ||w_x||_q ≤ C ||v_x||_q

with a constant independent of x. The resulting representation has matrices

  M_h=M_h⁰+εD_h,

where M_h⁰ is the original rational inclusion in a fixed basis. The image of the two anchor vectors determines M_h. Hence D_h is uniformly bounded for h in a q-adic neighborhood of identity: both natural image anchor vectors are bounded there, so their infinitesimal parts are bounded, and the inverse anchor basis over dual numbers is fixed.

Now let h_j∈H tend to identity in SL₂(Q_q), and pass to any convergent subsequence of the bounded D_{h_j}, say with limit D. For each fixed orbit label x,

  K_ε(x,h_jx)=det(v_x^ε,M_{h_j} v_x^ε).

Its natural determinant tends to zero, and so does its infinitesimal coefficient by the relative bound. Expanding that coefficient and taking the limit gives

  det(w_x,v_x)+det(v_x,Dv_x+w_x)=det(v_x,Dv_x)=0.

Thus D preserves every fixed orbit line. Three distinct such lines suffice to make D scalar. The first-order determinant-one condition is tr((M_h⁰)⁻¹D_h)=0, so in the limit tr D=0; hence D=0.

All convergent subsequences of the bounded infinitesimal matrices have limit zero, therefore D_h→0 as h→1. This proves q-adic continuity of the dual representation on H, for its natural local topology.

### 7b. Continuous local deformations are inner

The continuous homomorphism extends uniquely from the dense H to SL₂(Q_q), with target the complete local matrix group SL₂(K_q[ε]/ε²). Continuous homomorphisms of q-adic analytic groups are analytic. The derivative of this extended dual representation is the natural Lie inclusion plus a first-order derivation

  sl₂(Q_q) → sl₂(K_q)

into its finite-dimensional adjoint module. Whitehead's first lemma makes the derivation inner. Conjugate the dual representation by a matrix I+εX to subtract that inner derivation. The remaining derivative is exactly the natural one, so the two representations agree on a sufficiently deep open exponential subgroup U'.

Equivalently the remaining first-order cocycle c(h)=D_h(M_h⁰)⁻¹ vanishes on U'. For arbitrary g, apply the cocycle equation to g u g⁻¹ with u∈U'∩g⁻¹U'g. It gives

  0=c(g)−Ad(gug⁻¹)c(g).

This forces c(g) invariant under an open subgroup, which is Zariski-dense; the adjoint module has no such invariants. Hence c(g)=0. The original deformation was inner and all its trace derivatives are zero.

### Consequence and limitation

Any rational-valued valuation functional changing some trace must be q-adically unbounded on the prime basis for **every** rational prime q. It cannot have bounded values in any fixed q-adic coefficient lattice, even with infinite support. This is independent of the finite-support argument in §6 and uses only density and the exact dual kernel.

It does not show there is no algebraic (wild unbounded) row annihilator. Algebraic separation of a trace vector from the rational row span need not produce a bounded functional in any local topology. The finite-table private-prime construction likewise gives no global uniform bound. Hence this local continuity theorem does not supply the desired nonstandard representation or solve Problem 19.79.


## 8. Exact nonreduced complete Plücker configuration

Even with all evaluated rational lines distinct and a full finite alternating rank-two configuration, dual multiplicative twists need not integrate. This can be seen without using any group relations.

Take the seven rational projective points

  X={∞,0,1,10,20,34,43},

with vectors (1,x)ᵗ for finite x and (0,1)ᵗ for ∞. The determinant values between finite points are differences, and between ∞ and finite points signs of 1. For any odd multiplicative map φ reducing to the identity on the rationals, the complete rank-two Plücker condition with anchors 0,∞ is exactly

  φ(b)−φ(a)=φ(b−a) for every finite pair 0≤a<b in X.

Indeed anchored reconstruction gives (1,φ(x))ᵗ and the fixed infinity vector, so all other determinant identities are these pair equations.

Write x=φ(3), y=φ(10), z=φ(34), w=φ(43). The following actual pair constraints suffice to derive a double-root equation:

* (10,20): φ(20)−φ(10)=φ(10), so φ(2)=2 (since y is a unit).
* (1,10): y=1+φ(9)=1+x².
* (10,34): z−y=φ(24)=8x, hence z=y+8x.
* (34,43): w−z=φ(9)=x².
* (20,34): z−2y=φ(14)=2φ(7).
* (1,43): w−1=φ(42)=2xφ(7).

Substitution yields

  2x²+8x = x(−1−x²+8x),

and since x is a unit this is precisely (x−3)²=0.

Conversely put x=3+ε in C[ε]/ε², set φ(2)=2, y=1+x², z=y+8x, w=z+x², and assign

  φ(5)=y/2,
  φ(7)=(z−2y)/2,
  φ(11)=(z−1)/x,
  φ(17)=z/2,
  φ(19)=2y−1,
  φ(23)=w−2y,
  φ(43)=w.

All these are units reducing to their natural prime values. Extend multiplicatively on Q×, assigning every other prime its natural value and φ(−1)=−1. The remaining finite pair equations are immediate:

  φ(20)−1=φ(19), φ(34)−1=φ(33),
  φ(43)−φ(10)=φ(33)=z−1, φ(43)−φ(20)=φ(23).

Together with the displayed six equations and pairs involving zero or infinity, these exhaust the full table. Hence this is an exact dual-number Plücker twist with a nonzero coefficient on φ(3). It cannot extend to order two, i.e. C[ε]/ε³, because (x−3)² would then have nonzero ε² coefficient.

This is stronger than an arbitrary selection of conflicting unit equations: every determinant of the complete rational point configuration is included, and every offdiagonal determinant is nonzero. It is not asserted that these seven points constitute an actual H multiplication-path table. Its role is to disprove an automatic smoothness/integrability claim for finite multiplicative Plücker constraints. The finite-order pinning argument of §1 therefore needs a genuinely group-specific higher-order construction, not just generic nondegeneracy of the projective orbit.
