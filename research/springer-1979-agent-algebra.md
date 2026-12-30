# Exact split-torus criterion for a nonidentity unipotent

Partial progress on Springer 19.79; no unconditional solution is claimed.

Let H ≤ SL₂(Q) be Zariski dense. Write T(t)=diag(t,t⁻¹) for t∈Q×.

**Proposition.** If T(Q×)⊂H, then H=SL₂(Q). The proof is purely rational algebra, with no arithmeticity or commensurator assumption.

Choose A=(Aij)∈H with all four entries nonzero, and put
a=A11 A22, b=A12 A21. Then a−b=1. By Zariski density choose A with a not in {0,1,1/4,1/2,3/4}; these are finitely many proper algebraic exclusions. Define S(s)=A T(s) A⁻¹. Its entries are

    α(s) = a s − b/s
    β(s) = A11 A12(1/s−s)
    γ(s) = A21 A22(s−1/s)
    δ(s) = a/s − b s.

We construct an upper triangular, nondiagonal product S(s)T(t)S(u) with rational nonzero s,t,u. Its lower-left entry equals γ(s)tα(u)+δ(s)γ(u)/t. Thus it vanishes precisely when

    (s²−1)t²(a u²−b)+(a−b s²)(u²−1)=0.

Put q=t², N(X)=1+b(q−1)(X²−1), D(X)=1+(a q−b)(X²−1). We need u²=N(s)/D(s).

Here is an explicit rational point on this quartic. Set

    k=(a+b)(q−1)/2,
    s=−(q+4a−1)/(q−4b−1),
    u=(s+k(s²−1))/D(s).

Indeed the polynomial P(X)=(X+k(X²−1))²−N(X)D(X) vanishes at 1 and −1. At 1 its derivative is zero. Its leading coefficient is
L=(q−1)(q−1−4b)/4, and its cubic coefficient is 2k. As long as L≠0, the fourth root is −1−2k/L=s. This proves P(s)=0, so u²=N(s)/D(s).

Choose t a sufficiently large positive integer. Then

    s→−1,  q(s²−1)→8(a+b),
    D(s)→(4a−1)²,  N(s)→(4a−3)².

Hence s,t,u are nonzero and defined. Also s²≠1 for all sufficiently large t, since a+b≠0 and the expression for s is not identically ±1. We have u²≠s²: otherwise the equation N(s)−s²D(s)=0 and s²≠1 give
s²=(bq−a)/(a q−b). As q→∞, the right side tends to b/a≠1 while the left side tends to 1. In particular u²≠1 as well, because the defining lower-left equation would then force s²=1.

Now suppose the upper-right entry of S(s)T(t)S(u) also vanishes. Since β(v)/γ(v)=−A11 A12/(A21 A22) is constant when v²≠1, the two zero entries imply

    α(s)δ(s)γ(u)²=γ(s)²α(u)δ(u).

Using α(v)δ(v)=1+β(v)γ(v) and the constant ratio, this reduces to γ(u)²=γ(s)². Thus (u−1/u)²=(s−1/s)², whence u²=s² or u²=s⁻². The first possibility was excluded. In the latter, substitution into the lower-left equation factors it as (q−1)(s²−1)(a−b s²)/s²=0. For large q the factors are nonzero because q≠1, s²≠1, and a−b s²→1. So the upper-right entry is nonzero.

The product B=S(s)T(t)S(u) lies in H by hypothesis and is upper triangular but not diagonal. Its commutator with T(2) is a nonidentity upper unipotent: conjugation by T(2) multiplies the nonzero upper-right entry by four. Denote its additive parameter by c≠0.

For every r∈Q×, conjugation by T(r) gives U(c r²). Since every rational is a difference of two rational squares (x=((x+1)/2)²−((x−1)/2)²), and U(0) is the identity, H contains U(Q). By Zariski density take A'∈H with nonzero lower-left entry. The groups U(Q) and A' U(Q)(A')⁻¹ then generate SL₂(Q): conjugate the second root subgroup by a suitable element of U(Q) to move its fixed line to the second coordinate line, and use elementary matrix generation. This proves the proposition.

## Consequence for a prospective unipotent-free counterexample

If H acts transitively on Q²\{0}, then H=SL₂(Q). First we show existence of a nonidentity unipotent. Indeed, assume H contains no nonidentity unipotent. Its action on nonzero vectors is free, because fixing a nonzero vector means trace two. For each r∈Q×, choose the unique A_r∈H taking e₁ to r e₁. These are upper triangular with diagonal entries r,r⁻¹. Their commutators are upper unipotent and therefore trivial. In particular each A_r commutes with A_2, which has distinct rational eigenvalues 2,1/2. In a rational eigenbasis of A_2 with first vector e₁, all A_r are T(r). The proposition gives a contradiction.

Thus a counterexample must have more than one orbit on nonzero rational vectors. Local density, additive generation of M₂(Q), and the existing representation rigidity do not currently prove this transitivity or full split-torus inclusion. The result is an explicit sufficient condition, not the missing unconditional step.

### Upgrading the transitivity criterion and a finite-orbit variant

Assume H contains a nonidentity unipotent and has only finitely many orbits on Q² outside zero. Rational conjugation allows us to assume U(c)∈H for c≠0. Scalar multiplication by Q× commutes with the H-action on vectors and permutes its finitely many orbits. The kernel W of this permutation action has finite index, and for some m>0 contains every r^m for r∈Q×. Consequently for every nonzero r there is B_r∈H taking e₁ to r^m e₁. Each B_r is upper triangular, so B_r U(c) B_r⁻¹=U(c r^{2m}) belongs to H. Taking r=1/n for positive integers n and then the n^{2m−1}-th power produces U(c/n). Integer powers now give every U(x), x∈Q. As above, Zariski density and a conjugate lower root group imply H=SL₂(Q).

In particular, the transitivity hypothesis forces H=SL₂(Q) unconditionally, without Wang's theorem: if H were unipotent-free the preceding argument would contradict the split-torus proposition, and once a unipotent exists this finite-orbit argument applies. The weaker hypothesis of finitely many orbits still leaves the unipotent-existence step open, since in the unipotent-free case it only gives a torus subgroup containing all m-th powers of rational parameters rather than the full torus required by our explicit quartic construction.

## Polynomial-avoidance refinement and literature context

The large-t argument above can be replaced by exact finite polynomial avoidance, and only a+b≠0 is needed (besides a−b=1). Put q=t², d=q−4b−1, n=q+4a−1 and L=8(a+b). Then s=−n/d, and

    (s²−1)d² = L(q+1).
    D(s)d² = d²+(a q−b)L(q+1) = P_D(q).
    N(s)d² = d²+b(q−1)L(q+1) = P_N(q).
    (a−b s²)d² = a d²−b n² = P_H(q).
    ((a q−b)s²+(a−b q))d²
      = (a q−b)n²+(a−b q)d² = P_K(q).

All four polynomials are nonzero: at q=−1, P_D,P_N,P_H each evaluate to 4(a+b)²; at q=4b+1, P_K evaluates to 16(a+b)^4. Choose t∈Q such that q=t² avoids all their roots and also 0,1,4b+1,1−4a. This is possible because infinitely many rational squares exist and a nonzero polynomial has finitely many roots. Then s≠0 and s²≠1 (q+1 is positive), D,N,a−b s² and the last displayed factor are nonzero. The quartic formula gives u²D=N; u≠0 follows. The factorization

    N(s)−s²D(s) = (1−s²)((a q−b)s²+(a−b q))

implies u²≠s². The reciprocal possibility u²=s⁻² is impossible because the lower-left equation reduces after multiplying by s² to (s²−1)(q−1)(a−b s²)=0. This proves the nondegenerate pivot without limiting estimates.

The full diagonal overgroup conclusion is consistent with the more general classification in R. H. King, *Subgroups of the special linear group containing the diagonal subgroup*, Journal of Algebra 132 (1990), 198–204, DOI [10.1016/0021-8693(90)90263-N](https://doi.org/10.1016/0021-8693(90)90263-N). The value of the present proof is a direct explicit rational pivot suitable for Lean, not a claim of a new classification. Its finite-index-torus variant remains unproved here.

# Stronger theorem: every finite-index split torus forces the entire group

The earlier finite-index-torus obstacle is resolved by an elliptic-curve argument. The original Springer problem remains unresolved because we do not know that its hypotheses force such a torus.

**Theorem.** Let H≤SL₂(Q) be Zariski dense. Suppose there is a finite-index subgroup W≤Q× such that H contains T(t)=diag(t,t⁻¹) for every t∈W. Then H=SL₂(Q). No arithmeticity hypothesis or theorem about dense commensurators is used.

## 1. Coordinates and two tori

Write the projective coordinate of (z,1) as z, so T(t) acts by z↦t²z. By Zariski density choose A∈H with every matrix entry nonzero. Its images of 0,∞ are distinct finite nonzero rational points. Rational diagonal GL₂(Q) conjugation can scale one endpoint to 1 without changing T(W). Thus assume A(∞)=1 and A(0)=K, where K∈Q× and K≠1.

Let f(z)=(z−1)/(z−K), and define F(x)=f(x²). The conjugate h(t)=A T(t⁻¹) A⁻¹ lies in H for t∈W; in the projective coordinate f it acts by multiplication by t². Indeed h(t) has eigenvalue t⁻¹ on the line 1 and t on the line K, and f is minus the ratio of the coefficients in the basis ((1,1),(K,1)).

## 2. A quadratic twist with infinitely many points approaching its identity at every finite place

For d∈Q× consider the smooth projective genus-one curve E_d given in an affine chart by

    w²=d(x²−1)(x²−K).

Its four branch roots are distinct since K≠0,1, and O=(1,0) is rational, so choose O as the identity of the elliptic curve. In another rational coordinate η=w/(x²−K) we have

    η²=d F(x).

There exists d for which E_d(Q) has an infinite-order point. One standard proof uses Mazur's theorem: for every nonexceptional rational x₀ take d=F(x₀), and the rational point P_d with coordinates x=x₀, η=d. Over C every E_d is isomorphic to E_1 by w↦w/√d, preserving O and the x-coordinate. If every P_d were torsion, Mazur's theorem bounds its order by 12 (each cyclic subgroup of the rational torsion group has order at most 12). The fixed complex elliptic curve E_1 has only finitely many points of order at most 12, contradicting infinitely many possible x₀.

Alternatively one may avoid Mazur using the elementary local structure of elliptic curves. Choose an odd prime p for which K and 1−K are p-adic units. Put x₀=1+(1−K)p^{2n}/2, and d=F(x₀). For sufficiently large n, d/p^{2n}≡1 mod p, so d is a square in Q_p by Hensel's lemma. The point P_d has w=x₀²−1, and under the Q_p-isomorphism E_d→E_1 given by w↦w/√d, it tends to O as n tends to infinity. A sufficiently small p-adic neighborhood of the identity in E_1(Q_p) is a torsion-free open subgroup (for example via the elliptic formal logarithm). Thus for large n this nonidentity point has infinite order.

Fix d and an infinite-order P∈E_d(Q). The points n!P (n≥2) are distinct. For every prime p they converge to O in E_d(Q_p): the latter is a compact p-adic Lie group (properness gives compactness), every identity neighborhood contains an open subgroup, and every such subgroup has finite index. For large n the factorial n! is divisible by that index, so n!P belongs to the subgroup. In particular the x-coordinates converge p-adically to 1.

Discard the finitely many points having a zero or pole in x or η, or x²∈{0,1,K}. Each excluded condition is on a nonconstant rational function and has finitely many solutions. The remaining coordinates x,η are in Q×, and there are finitely many pairs of cosets (xW,ηW). By the infinite pigeonhole principle select a subsequence with both cosets fixed. Fix one point (x,η_x) of this subsequence and let (y,η_y) range over infinitely many subsequent points having y² distinct from x² and from one another; finite fibers of the coordinate x guarantee this is possible. Put

    X=x², Y=y², s=y/x∈W, t=η_y/η_x∈W, r=s²=Y/X≠1.

Then Y→1 p-adically for every p, and

    t² = f(Y)/f(X).

Consequently h(t)(X)=Y, whereas T(s)(X)=Y as well.

## 3. Extract a nontrivial unipotent fixing the single rational line X

For each selected y the element

    B_y=T(s)⁻¹ h(t) ∈ H

fixes X. It is projectively nonidentity: otherwise h(t) and T(s) would agree projectively and fix the four distinct points 0,∞,1,K. A nonidentity projective transformation has at most two fixed points; T(s) is nonidentity since r≠1.

Suppose there is no nonidentity unipotent in H fixing X. In a rational basis with first vector on X the line stabilizer is upper triangular, so its commutators are upper triangular unipotents. Therefore all elements of that stabilizer commute. Each B_y is noncentral and has a rational eigenvalue on X; if the two eigenvalues were equal, they would be ±1. A noncentral trace-two such element is unipotent; a noncentral trace-minus-two such element has a nonidentity unipotent square. Thus under the supposition a selected B_y has two distinct rational eigenlines, X and some Z≠X. Every B_y commutes with this chosen B_y and hence fixes Z.

We must have Z distinct from 0 and ∞. If Z were one of those points, h(t)(Z)=T(s)(Z)=Z and h(t) would fix a third projective point besides 1,K, forcing h(t) projectively trivial and Y=X. We must also have Z distinct from 1 and K: h(t) fixes both but T(s) multiplies finite nonzero points by r≠1. Thus X,Z are both finite nonzero rationals avoiding 1,K, and Z≠X.

Since B_y fixes Z, h(t)(Z)=rZ. Hence

    f(rZ)/f(Z) = t² = f(rX)/f(X),

for infinitely many distinct rational r. All displayed denominators are nonzero, since a projective bijection fixing 1,K cannot send a different point to 1 or K. Cross multiplication gives

    (rZ−1)(Z−K)(rX−K)(X−1)
      = (rX−1)(X−K)(rZ−K)(Z−1).

This is a polynomial identity in r, since it holds at infinitely many r. Evaluating at r=1/X, the right side is zero while the left side equals

    (Z/X−1)(Z−K)(1−K)(X−1),

which is nonzero. Contradiction.

Therefore H contains a nonidentity unipotent fixing X.

## 4. Fill the entire root group, without arithmeticity

In the basis v₁=(1,1), v_K=(K,1), the first coefficient of the vector v_X=(X,1) is (X−K)/(1−K). Comparing first coefficients in h(t)v_X=μv_Y gives

    μ=t⁻¹ (X−K)/(Y−K).

Also T(s)⁻¹v_Y=s v_X. Thus B_y has eigenvalue on v_X

    λ_y = (s/t)(X−K)/(Y−K),

and using s²=Y/X and t²=f(Y)/f(X) we obtain

    λ_y² = [Y (X−1)(X−K)]/[X (Y−1)(Y−K)].

For each prime p, Y→1 in Q_p along the factorial subsequence, while X≠0,1,K and K≠1. Therefore the numerator stays p-adically nonzero in the limit, Y−K tends to the nonzero 1−K, and Y−1 tends to zero. Thus |λ_y²|_p→∞ for EVERY prime p.

Choose a rational basis with first vector v_X. In this basis H contains upper shear U(c) for some nonzero rational c. Each B_y is upper triangular with diagonal λ_y,λ_y⁻¹, and conjugation gives U(c λ_y²)∈H. The additive subgroup R={a∈Q:U(a)∈H} contains c, so R/c contains 1 and all λ_y². For each prime p and positive power p^k, there is a λ_y² with reduced denominator divisible by p^k. Bézout with 1 then puts the reciprocal of that denominator in R/c, and consequently 1/p^k∈R/c. Combining distinct prime powers by Bézout gives every 1/N and then every rational; hence R=Q.

Thus H contains the entire rational root group fixing X. By Zariski density H contains an element taking X to a different rational line, and conjugation supplies the entire root group at that second line. The two root groups generate SL₂(Q) by ordinary elementary elimination in the basis of their fixed lines. This proves the theorem. □

## 5. Orbit corollaries and precise surviving obstruction

For a fixed nonzero rational vector v define the scalar stabilizer of its H-orbit:

    W_v={r∈Q× : rv∈Hv}.

This is a subgroup: transformations carrying v to rv compose multiplicatively on that vector. If W_v has finite index, then H=SL₂(Q). Indeed if the stabilizer of the line Qv contains a nonidentity unipotent, the elements mapping v to r v for r∈W_v scale its root parameters by r². Since W_v contains every m-th power for some m, taking r=n⁻ᵐ fills all rational parameters by integer powers, and the previous elementary generation argument applies. If there is no nonidentity unipotent in the line stabilizer, the stabilizer is abelian because the commutators are unipotent. Choose r₀∈W_v with r₀≠±1, diagonalize a transporter for r₀ over Q, and every transporter commutes with it and becomes T(r). Now apply the theorem.

In particular if H has only finitely many orbits on Q² outside zero, scalar multiplication by Q× induces permutations of these finitely many orbits (it commutes with H); the kernel has finite index and lies in W_v. Therefore H=SL₂(Q).

For a prospective Springer counterexample this proves the new necessary condition that every scalar orbit stabilizer W_v has INFINITE index in Q×. The original uniqueness hypothesis has not been shown to imply finite index for any W_v, so this still is not a solution of 19.79.

## 6. Cofinite localization variant

This strengthens the target from a finite-index subgroup of Q× to a subgroup of finite index in the units of a cofinite localization.

Let S be a nonempty set of finite primes with finite complement M, and R=Z[1/p:p∈S]. Suppose the Zariski-dense H contains T(W₀) for a finite-index subgroup W₀≤R×. Then, after rational conjugation, H contains a finite-index subgroup of SL₂(Z[1/p]) for any one chosen p∈S. Under Springer's hypotheses (no nontrivial finite quotients and local density at all places), this already gives H=SL₂(Q).

Use the same two distinct tori and a twist E_d with infinite-order P above. Fix **one** p∈S. For each q∈M, η is a local parameter at O=(x,η)=(1,0): the branch point is smooth and in the affine equation w²=d(x²−1)(x²−K), the derivative of the right side in x at 1 is nonzero. The function η=w/(x²−K) thus has simple zero at O. The local p-adic formal logarithm ℓ_q is another local coordinate at O with nonzero linear coefficient in η. In a sufficiently small formal subgroup, η=c_q ℓ_q+O(ℓ_q²) with c_q≠0, so v_q(η)=v_q(c_q)+v_q(ℓ_q), and x is a q-adic unit (x→1 at O). Choose a positive integer N so that NP belongs to these small open subgroups for every omitted q and also to a small formal subgroup at p; this is possible because each local elliptic group is compact and these subgroups have finite index.

Instead of n!P, now use points N p^k P. They converge to O at p. At each omitted q≠p they remain in the chosen formal subgroup, and ℓ_q(Np^kP)=p^kℓ_q(NP) has valuation independent of k. Since P has infinite order and the formal logarithm is injective there, these logarithms do not vanish. Thus x_k are q-adic units and η_k have the same finite q-valuation for every k. After deleting the finitely many exceptional coordinate values, all pairwise ratios of the x-coordinates, and separately of the η-coordinates, are in R×. Since W₀ has finite index in R×, choose an infinite subsequence such that both ratios from a fixed base point lie in W₀.

The same elements B_y then fix the single rational line X. The cross-ratio argument forces a nonidentity unipotent U_X(c)∈H. The same eigenvalue formula, together with Y→1 at p, gives |λ_y²|_p→∞. The root parameter group divided by c contains 1 and λ_y² with unbounded reduced p-denominators, so Bézout gives every p⁻ᵏ. Thus U_X(c Z[1/p])⊂H. This reasoning uses convergence at the one selected p only: trying to use a product of included primes to enforce convergence simultaneously at all included places may fail because the required local reduction orders have omitted prime factors of unbounded valuation.

By a rational change of basis and a rational diagonal scaling, assume U(Z[1/p])⊂H. Pick g∈H carrying its fixed line ∞ to a finite rational point l. Conjugate the entire group by U(−l), which preserves the upper root group and moves the other fixed line to 0. The conjugate root subgroup is now L(c' Z[1/p]) for c'∈Q×. Choose nonzero integer m with mZ[1/p]⊂c' Z[1/p], and hence the conjugated H contains U(mZ[1/p]) and L(mZ[1/p]).

Vaserstein's theorem in *On the group SL₂ over Dedekind rings of arithmetic type*, Math. USSR Sbornik 18 (1972), 321–332, [primary PDF](https://www.mathnet.ru/links/b9c576f92e0fb0a4980bb12e6066c0d9/sm3234_eng.pdf), p.321, states that the subgroup E(I,I) actually generated by the two root subgroups with parameters in a nonzero ideal I has finite index in SL₂(A) when A is the ring of S-integers with infinitely many units. Apply it to A=Z[1/p] and I=mA. This applies to the generated subgroup itself, not merely its normal closure.

The intersection of H with SL₂(Z) (in the final rational basis) consequently has finite index in SL₂(Z). Under Springer, H is dense at every finite place and has no finite quotients. For completeness, if C is the finite adelic closure of H, the finite-index integral section contains U(MZ) and L(MZ) for some positive integer M. By Chinese remainder, C contains the two one-place root subgroups with parameters MZ_q for each q. The one-place subgroup C∩SL₂(Q_q) is normalized by the dense local projection of H, so conjugation by arbitrary local diagonals expands those root groups to all Q_q. Hence C contains every one-place factor and is the full finite adelic group. Intersecting H with open cosets of ∏_q SL₂(Z_q) shows SL₂(Q)=H SL₂(Z), and the index is finite. The coset action and absence of finite quotients in SL₂(Q) (generated by divisible shear groups) imply H=SL₂(Q).

In particular, if some scalar stabilizer W_v contains a finite-index subgroup of the units of any cofinite localization of Z, Springer has an affirmative answer for H. This includes W_v containing a finite-local neighborhood of 1 in Q×: the subgroup of cofinite units congruent to 1 to prescribed depth at finitely many omitted primes has finite index in the cofinite unit group. The initial line-stabilizer argument from §5 supplies the torus when no unipotent already fixes that line, and if a unipotent fixes the line, direct scaling by W₀ yields U(c Z[1/p]) for any p∈S, after which the same Vaserstein argument applies.

The general hypothesis has not been shown to imply this cofinite-unit property either. A counterexample must therefore have every rational-vector scalar stabilizer W_v deficient by infinite index within the units of every cofinite localization. This is a stricter necessary condition than merely W_v having infinite index in Q×.

# Finite-adelic discrete branch: an explicit obstruction to trace-only arguments

A concrete example shows that rationality, real density, finite-adelic discreteness and the entire universal trace calculus are insufficient to produce a non-torsion integral trace. The example fails the original representation hypothesis and is bounded at every prime except one, so it is not a counterexample to Springer.

Fix a prime p≥5 and set

    A=[[0,−1],[1,1/p]], P=[[2,1],[1,1]], B=PAP⁻¹,
    F=⟨A,B⟩≤SL₂(Z[1/p]).

In the projective coordinate z, A(z)=−1/(z+1/p), A⁻¹(z)=−1/z−1/p. For the reduction P¹(Q_p)→P¹(F_p), denote the residue balls by their labels. If z is outside the ball ∞, then |z|_p≤1, and A(z) has |A(z)|_p=p⁻¹, so lies in ball 0. If z is outside ball 0, then |z|_p≥1 (or z=∞), and A⁻¹(z) lies in ball ∞. Conjugation by P∈SL₂(Z_p) sends the two balls ∞ and 0 to 2 and 1. Thus A,A⁻¹,B,B⁻¹ satisfy ping-pong on four disjoint residue balls 0,∞,1,2.

Take a basepoint with residue outside these four balls. Every nonempty reduced word sends it into the attracting residue ball of its leftmost letter, by induction through the letters. Consequently F is free of rank two and the identity is isolated in F at the prime p (the open stabilizer of the basepoint residue contains no other F element). It follows that F is finite-adelically discrete.

Every trace is in Z[1/p]. If an element has integral trace, its characteristic polynomial has p-integral coefficients and constant term 1, so its powers form a bounded subset of SL₂(Q_p), by Cayley–Hamilton (or a preserved lattice). A discrete subgroup has finite intersection with a compact set; bounded powers therefore imply finite order. Since F is free, the only integral-trace element of F is the identity.

Nevertheless F is dense in SL₂(R). A is an infinite-order elliptic element, since its trace 1/p is nonintegral and lies in (−2,2). Its powers are dense in its rotation circle. The corresponding circle for B is conjugate by P, and distinct: P is hyperbolic of trace 3 and cannot normalize a maximal compact rotation circle (it would fix that circle's unique fixed point in the hyperbolic upper half-plane). A proper real Lie subalgebra of sl₂(R) cannot contain two distinct elliptic toral directions (the proper nonsolvable possibility is excluded by dimension, and a two-dimensional solvable subalgebra is a Borel, which has no elliptic direction). Hence the closure has full Lie algebra and is SL₂(R).

This rules out attempting integral-trace existence merely from dense real image or from the Fricke/Cayley–Hamilton identities. The genuinely stronger input still needed is the no-finite-quotient and finite-stage rigidity property, or simultaneous control of the other finite places.

## A denominator amplification observation

Conversely, for a rational Zariski-dense H that has traces unbounded at every finite prime, any finite set of primes occurs simultaneously in the reduced denominator of one trace.

For two elements a,b, let S_a,S_b be their sets of primes at which their traces have negative valuation. At a p∈S_a∩S_b, both matrices are diagonalizable over Q_p, with a unique expanding eigenvalue λ and contracting inverse. Replace b by a generic H-conjugate so the trace of the product of the two expanding rank-one projectors is nonzero at every common prime. These are finitely many proper algebraic exclusions on the conjugating matrix (over each Q_p), compatible with rational Zariski density: a finite list of polynomials over Q_p nonvanishing can be achieved on a rational Zariski-dense set since each Q_p coefficient space in a polynomial of bounded degree is finite-dimensional over Q and the rational evaluation matrix witnesses full rank. Equivalently one can avoid each exclusion by its finite set of rational coefficient equations.

At p∈S_a\S_b, the powers of b are bounded. Choose a positive period m₀ so b^m is sufficiently close to the identity in every such p whenever m is a multiple of m₀. At q∈S_b\S_a choose similarly n₀ for a^n. For n,m sufficiently large multiples of n₀,m₀, tr(a^n b^m) is unbounded at every common prime by dominance of the nonzero leading expanding-projector coefficient, and is unbounded at every one-sided prime because the bounded factor is near the identity and the unique expanding term dominates. Thus S_a∪S_b⊂S_{a^n b^m}. Induction proves the observation.

The observation gives no integral-trace element: it only amplifies denominators, and reversing it requires exact simultaneous cancellations. In particular, no fixed finite list of denominator primes can describe all traces of a prospective Springer counterexample.

# Torsion-generated Fuchsian and short-relator subclasses

This is a uniform finite-dimensional detection result, not a resolution for arbitrary singular coupled relations. The existing projective-discreteness argument already excludes cofinal faithful discrete embeddings in PSL₂(C) using a fixed infinite-order elliptic witness. The result below also covers abstract orbifold stages and bounded-index groups containing such stages.

## Uniform torsion-free index for rational Fuchsian signatures

A finite-order projective element of PSL₂(Q) has order 1,2 or 3. Indeed a lift to SL₂(Q) has finite order, rational integral trace and real eigenvalues on the unit circle, hence trace in {−2,−1,0,1,2}; semisimplicity gives projective orders 1,2,3.

Let G be a finitely generated orientable Fuchsian orbifold group whose finite cone orders are 2 or 3 only. For compact base genus g with cone generators c_i the standard presentation is

    <a_1,b_1,...,a_g,b_g,c_1,...,c_n |
      c_i^{m_i}=1, [a_1,b_1]...[a_g,b_g] c_1...c_n=1>.

For a noncompact surface or a surface with boundary, the presentation either becomes a free product of a free group and the cyclic cone groups (eliminating one peripheral/boundary generator), or equivalently contains unrestricted peripheral generators whose product can absorb the relation. Thus no additional cone-product constraint is needed in those cases.

In all cases there is a homomorphism to A₅ that sends each nonidentity cone generator to an element of full order. Here are exact product choices for the compact relation (permutation composition right to left; reorder cone labels as needed by changing the usual presentation).

* If both counts of cone types are either zero or at least two, group the involutions into pairs (a,a) and, if the count is odd, one triple of the three nonidentity elements of the Klein four group V={(1),(12)(34),(13)(24),(14)(23)}. Each block has product 1. Group 3-cycles into inverse pairs (b,b⁻¹) and, if the count is odd, one triple (b,b,b), also product 1.
* If there is exactly one involution and at least two 3-cycles, use (123)(124)=(13)(24), obtaining a product-one block of the two 3-cycles and that involution. If exactly one 3-cycle is left over, replace one of the two cycles in this block by its inverse twice, since b⁻¹b⁻¹=b for b³=1. All other leftovers can be paired or tripled.
* If there is exactly one 3-cycle and at least two involutions, use (12)(34)·(12)(35)=(34)(35), a 3-cycle. Include its inverse for the product-one block. If exactly one involution is left, replace one involution in the block by the other two nonidentity elements of a Klein four group containing it. All other involutions can be paired or tripled.
* If exactly one cone of either type is present and there is a handle, absorb its inverse as one commutator. For a 3-cycle, the commutator of the involutions (12)(34) and (12)(35) is the square of their product, a 3-cycle. For an involution, the commutator of (123) and (12)(34) is the product of two distinct Klein-four involutions, hence a nonidentity involution. Send remaining handles to the identity. If exactly one cone of each type is present, one may choose arbitrary such elements and use a handle to absorb their product; every element of A₅ is a commutator, or choose the involution from (123)(124) so that the product with one inverse 3-cycle is the other 3-cycle, and use the explicit 3-cycle commutator. Compact genus-zero signatures with only one cone, or one cone of each type, are trivial/spherical and do not give an infinite non-elementary Fuchsian group.

For noncompact or boundary signatures, send the unrestricted free generators to identity, or assign one peripheral generator to the inverse of the cone-product and others to identity. Thus every cone retains full order.

Every finite-order element of an orientable Fuchsian orbifold group is conjugate to a power of a cone generator (it fixes a point in the hyperbolic plane, whose isotropy is the associated cone group). Therefore the kernel G₀ of the map to A₅ is torsion-free and has index m≤60. It is a surface group (closed or open), or a free group in the boundary/noncompact cases; each such group is residually free, including the elementary abelian cases (closed orientable surface groups of genus ≥2 are fully residually free). If h is any nonidentity element of G, either the finite quotient G/G₀ detects h, in dimension ≤60 by the regular permutation representation, or h∈G₀ and there is a homomorphism G₀→F₂ detecting h. Composing with a faithful free subgroup of SU₂ gives a 2-dimensional unitary representation of G₀ detecting h. Inducing this representation to G gives a unitary representation of dimension 2m≤120; its restriction contains the original representation on the identity-coset block and detects h. Thus the detection dimension is uniform in the number of cones and handles.

For a rational subgroup K≤SL₂(Q) whose projective image is abstractly such an orbifold group, any hyperbolic element has nontrivial projective image, and pulling back the above representations detects that element. A cofinal exhaustion by such abstract orbifold stages, or by groups with uniformly bounded index subgroups of such type, contradicts the finite-stage spectral rigidity established earlier. This does not cover arbitrary extra relators among elliptic generators.

## Short torsion syllables

Two noncommuting finite-order elements of PSL₂(Q) cannot have a finite-order product. The geometric proof uses rotation half-angles: normalized lifts of projective orders 2 and 3 have half-angles ±π/2 and ±π/3, up to central sign. For distinct centers at distance d>0, half the product trace is

    cos α cos β − cosh(d) sin α sin β.

For two order-2 elements its absolute value exceeds 1. For an order-2 and order-3 element its absolute value exceeds √3/2. For two order-3 elements with opposite rotation signs it exceeds 1, and with the same signs it is strictly below −1/2 (up to lift sign). None can have trace 0 or ±1, the possible noncentral rational elliptic traces of finite order. The possible parabolic trace ±2 is excluded if the subgroup is unipotent-free. At equal centers the rotations commute; their rational finite subgroup is cyclic.

Hence a relator of at most three nontrivial torsion syllables forces all those involved torsion elements to share a center (unless it reduces by immediate cancellations). If a presentation of the actual projective image uses only such short relators and the finite-order relations, partition its generators by common center. Every relator lies in one class, so the image is a free product of the finite cyclic subgroups at each center. It has a torsion-free free subgroup of index at most 6 via the homomorphism to C₆ that is injective on every factor. In particular this class cannot yield finite-stage spectral rigidity.

For projective involutions, a reduced four-syllable relator abcd=1 gives ab=(cd)⁻¹. When neither product is the identity, each is a nontrivial hyperbolic translation (product of two half-turns); its unique axis passes through the centers of its two half-turns. Thus all four centers are collinear. If one product is the identity both are, giving only immediate identifications/cancellations. A subgroup generated by half-turns around finitely many points on one geodesic is generalized dihedral: a free abelian group of finite rank of translations, extended by an involution acting by inversion.

This proves a further explicit subclass exclusion. Suppose a presentation of a group generated by projective half-turns has only the involution relations and four-syllable relations local to collinear clusters, and that these cluster groups (with their complete internal presentations) are glued in a forest along shared involutions, each edge identifying precisely its order-two subgroup. Then the whole group is the corresponding tree of generalized dihedral groups. The sign map sending every generating half-turn to the nonidentity element of C₂ restricts on each cluster to its reflection/translation quotient. Its index-two kernel acts on the Bass–Serre tree with trivial edge stabilizers and free abelian vertex stabilizers; hence it is a free product of free abelian groups and a free group. It is residually free, and induction as above gives unitary detection in dimension at most 4. Cycles in the cluster incidence graph, additional cross-cluster relators, and longer relations are not covered by this argument.

Thus a rational torsion-generated stage exhibiting pinned hyperbolic trace must evade these explicit families. No such unipotent-free rational rigid stage has yet been constructed here, and no theorem excluding all coupled-relator configurations has been proved.

# A singular rational three-torsion-generator system: complete nonexceptional elimination

The preceding simple-relator classes do not justify asserting that all rational torsion-generated groups deform. An exact coupled example exhibits real local rigidity, but it contains an explicit unipotent. More strongly, the entire rational character system of the three exhibited torsion-word couplings can be solved.

Choose projective order-three generators and lifts of trace one. Let

    A=[[1/2,−3/2],[1/2,1/2]],
    B=[[1/2,−15/2],[1/10,1/2]],
    C=[[2,−3],[1,−1]].

All determinants are one. The pair product AB has trace −17/5, so it is hyperbolic. Encode words by 0=A,1=A⁻¹,2=B,3=B⁻¹,4=C,5=C⁻¹. The three words

    w₁=020504 = A B A C⁻¹ A C,
    w₂=02512514 = A B C⁻¹ A⁻¹ B C⁻¹ A⁻¹ C,
    w₃=03404 = A B⁻¹ C A C

have traces −1,−1,+1 and hence projective order three. In the normalized three-real-parameter chart

    A as above,
    B(b)=[[1/2,−3b/2],[1/(2b),1/2]],
    C(u,v)=[[(1+u/v)/2,−(u²+3v²)/(2v)],[1/(2v),(1−u/v)/2]],

the example is (b,u,v)=(5,3/2,1/2). The exact Jacobian rows of the three word traces at this point are

    (9/20, 72/5, 0),
    (−1107/80, −1791/20, −5283/100),
    (9/40, 117/10, −171/10),

with determinant −1305639/500≠0. Thus the three trace equations really do isolate the example in the local character chart (the chart is transverse to global conjugation at distinct elliptic centers). The universal torsion relations alone don't guarantee deformation.

But the group is unsuitable for our problem: the length-nine word

    U_word=021414034 = A B A⁻¹ C A⁻¹ C A B⁻¹ C
          = (1/4)[[-85,81],[-81,77]]

has trace −2 and is noncentral. Its square is a nonidentity unipotent. This is exact, not a probabilistic search assertion.

## Exhausting the rational character system

Now let A,B,C be arbitrary trace-one lifts of projective order-three rational matrices subject to the three torsion-word constraints tr(w_i)∈{−1,1}. Define

    x=tr(AB), y=tr(AC), z=tr(BC), t=tr(ABC).

The Fricke relation is

    t²−(x+y+z−1)t+x²+y²+z²+xyz−x−y−z−1=0.

The three word trace polynomials, obtained exactly from the Cayley–Hamilton and anticommutation identities, are

    tr(w₁) = −xy²+xy+x−yz+y+z−t−1,
    tr(w₂) = −x²−xy²z+xyz−xyt+xt+x−y³+y²t+y²−yz²+yz+z²−zt−z,
    tr(w₃) = y²−yt−1.

The same exact calculus gives

    tr(U_word) = −x²y+x²+xy³−xy²z−xy²t−xy²
                 +xyz+2xyt−xy−y³+y²z+y²−yz²+y+z²−2z−1.

The real geometry of trace-one elliptics implies y≤−1 for equal rotation sign, y≥2 for opposite signs, with equality precisely at a common center. Thus y=0,1 are impossible; y=−1 gives C=A, and y=2 gives C=A⁻¹. Those exceptional cases are already two-generator projective subgroups. More explicitly C=A implies tr(w₃)=x−1=±1 and x=0 or2; the real trace-one elliptic range leaves only x=2, hence A,B commute. For C=A⁻¹ all three constraints are automatic but again there are only two torsion generators, a previously excluded class.

Assume y outside {0,1,−1,2}. For each of the eight sign choices e_i∈{−1,1}, solve

    t=y−(1+e₃)/y,
    z=(e₁−x(1+y−y²)−y+t+1)/(1−y).

Substitute into the Fricke relation and tr(w₂)=e₂, clear denominators, and eliminate x by their polynomial resultant. The exact resultants and rational-root certificates are implemented in [springer-1979-singular-torsion.py](springer-1979-singular-torsion.py); CI run 52688297644 verified all eight cases. All resultants are nonzero, and their only rational roots outside the excluded y-set occur for (e₁,e₂,e₃)=(−1,−1,+1) at y=−5/2. The gcd of the two polynomials specialized to this y gives just x=−17/5. Substitution then gives the unique nonexceptional character

    (x,y,z,t)=(−17/5,−5/2,−73/10,−17/10).

For this character, the universal word-trace identity yields tr(U_word)=−2 and tr(U_word A)=79/2. If U_word were the scalar −I, its product with A would have trace −1, contradiction. Thus every realization of this unique nonexceptional rational character has a nonidentity unipotent, independent of matrix conjugacy or of any search bound. The exact verification script also reconstructs the word polynomials by universal identities, validates the Jacobian and explicit matrix above, and checks rational roots by the rational-root theorem.

This excludes all nonvirtually-free unipotent-free rational realizations of this particular coupled system. It does not establish that every other possible finite system of longer coupled torsion relators has the same behavior.

## A clean obstruction to perfect three-syllable torsion-coupled presentations

For three projective order-three generators with trace-one lifts A,B,C, consider all eight words A^{±1} B^{±1} C^{±1} with the fixed order of generator names. At most two have trace zero.

Indeed if two sign patterns differ in one position, the sum of traces of the corresponding two words is the trace of the product of the remaining two torsion elements, by Cayley–Hamilton (trace one). Such a pair product cannot have trace zero, as shown by the elliptic trace formula above. Three zero patterns would therefore have pairwise Hamming distance at least two. A distance-three pair precludes a third point at distance at least two from both, so all three distances must be two. Invert generators to make one sign pattern +++; the traces of the three distance-two alternatives are

    1−x−y+t, 1−x−z+t, 1−y−z+t.

With t=0 and two of these zero, symmetry of the Fricke equation permits writing x+y=x+z=1. Substitution into Fricke gives

    x³+x²−2x−1=0.

There is no rational root (monic polynomial with constant −1, candidates ±1 both fail; alternatively a 2-adically nonintegral x is excluded by the leading term, and integral x contradicts reduction mod 2). This proves the claimed bound.

Consequently a projective group on three generators of order three, with a presentation using only their cubic relations and finite-order constraints on words containing each generator exactly once, cannot have trivial abelianization. Order-three relators vanish mod 3, and at most two order-two relators impose at most two independent constraints on (Z/3)^3. Words written in another cyclic ordering give no new cases: cyclic shifts preserve trace, and reversal of order equals inversion of the full word after inverting generator signs, again preserving trace.

The corresponding mixed-order statements are also direct:

* One involution A (lift trace 0), two order-three generators B,C (trace 1): the four relevant traces, up to signs from inverting A, are t, x−t, y−t, t−x−y. Here x=tr(AB), y=tr(AC), each nonzero by the elliptic trace formula. Two order-two relators differing in exactly one B/C sign cannot both have trace zero. Thus their exponent vectors on the two order-three generators are at most rank one mod 3 (opposite patterns are proportional). Order-three relators impose no mod-3 condition there, leaving a nonzero mod-3 character.
* Two involutions and one order-three generator: every three-syllable cubic relator induces the same vector (1,1) on the two involution generators mod 2, while quadratic relators impose zero mod 2. Hence mod-2 abelianization is nontrivial.
* Three involutions: every three-syllable cubic relator induces (1,1,1) mod 2, and quadratic relators vanish, again leaving nontrivial abelianization.

These results assume the actual group's presentation contains no additional cross-relations of longer syllable length or other forms. Additional relators may kill these characters; the conclusion is not that all three-generator rational subgroups have nontrivial abelianization. The short coupling class, however, cannot itself provide a perfect stage. In particular the locally rigid all-cubic example in the previous section does not prove global trace pinning or absence of compact alternatives: its displayed presentation has mod-3 characters, including one detecting AB, besides the exact unipotent in its matrix image.

# Further exact torsion-coupling exclusions

## Finite exact sweep

The script [springer-1979-singular-torsion-sweep.py](springer-1979-singular-torsion-sweep.py) retains the first and third word constraints w₁,w₃ from the singular system above, and replaces the second by each canonical primitive word of syllable length at most six involving all three generators, with trace-polynomial degree ≤4. It solves the resultant for trace targets 0,±1, excludes y∈{0,1,−1,2}, and filters rational points by the real product trace ranges and the split-quaternion necessary criterion: for trace-one A,C the generated quaternion algebra is (-3,4(y−2)(y+1)/3), so at inert primes p≡2 mod3 the second parameter must have even valuation (a norm from Q(√−3)). This filter is valid for rational matrices.

CI run 52688869912 succeeded: 444 trace polynomials, 5,314 exact cases with nontrivial eliminated equations, one surviving rational point

    (x,y,z,t)=(−3/2,−2,−5/2,−2),

with w₁=w₃ traces −1 and the word 020205 (A B A B A C⁻¹) trace 0. Here AC has trace −2, but AC=−I would force C=−A⁻¹ of trace −1, contradicting the trace-one lift. Thus (AC)² is a nonidentity unipotent. This eliminates all nonexceptional rational points found in the finite sweep; resultant-zero (positive-dimensional/shared-component) cases and longer relators were not classified.

## Four-generator Hadamard order-two couplings are impossible

One might try to kill the mod-three abelianization of four order-three generators by imposing four quadratic word-relators whose exponent vectors form a Hadamard matrix (determinant ±16, nonzero mod 3). The following particular pattern is impossible even over the reals with distinct middle centers.

**Proposition.** Let A,B,C,D∈SL₂(R) have trace one, and suppose B,C have distinct elliptic fixed points. They cannot satisfy

    tr(ABCD)=tr(AB C⁻¹D⁻¹)
             =tr(A B⁻¹ C D⁻¹)
             =tr(A B⁻¹ C⁻¹ D)=0.

Proof. Put x=tr(AB), y=tr(AC), z=tr(BC), t=tr(ABC), r=x+y−2t, δ=x−y, and E=DA. Since all four original matrices have trace one, every inverse equals I minus that matrix. Expanding the four displayed trace equations gives

    tr E=r, tr(EB)=x−t, tr(EC)=y−t, tr(EBC)=0.

Define S=B+C−I, U=B−C, W=BC−CB. The four matrices I,S,U,W are orthogonal for the trace pairing tr(PQ), with respective squared norms

    2, 2(z−2), −2(z+1), 2(z+1)(z−2).

These follow from Cayley–Hamilton and the pair anticommutator identity; in particular the traceless parts B−I/2,C−I/2 square to −3I/4, and W²=(z+1)(z−2)I. Also

    BC=(zI+S+W)/2.

Because B,C have distinct centers, their trace-one product satisfies z<−1 or z>2, so these norms are nonzero and form a basis of M₂(R). The pairings of A and E in this basis are respectively

    (1,x+y−1,δ,1−z−r),   (r,0,δ,−zr).

Determinant one for E means tr(E²)=r²−2. Computing this trace from the orthogonal basis and clearing denominators gives

    δ²(z−2)=(z+2)r²+4(z+1)(z−2).

Meanwhile D=EA⁻¹=E(I−A) has trace one. Thus tr(EA)=r−1, and the corresponding orthogonal pairing gives

    −2r−zr²+δ²(z−2)=2(z+1)(z−2).

Combining the two yields

    r²−r+(z+1)(z−2)=0.

The last term is positive since z<−1 or z>2. Hence r(1−r)>0 and 0<r<1. But r=tr(DA) is the trace of a product of trace-one real elliptic matrices, which is necessarily ≤−1 or ≥2 by the elliptic half-angle formula. Contradiction. □

This excludes that entire four-relator pattern, beyond merely a sample numerical grid. Other sign patterns, longer constraints and additional generators have not been classified.

## Exact full-rank exclusion through four torsion syllables (three order-three generators)

There is a stronger finite classification of the perfect-presentation skeleton for three projective order-three generators. Choose trace-one lifts and Fricke coordinates x=tr(AB), y=tr(AC), z=tr(BC), t=tr(ABC). Assume at least three independent mod-3 exponent vectors are imposed by projective involution constraints on cyclically reduced words of syllable length three or four. These are exactly the quadratic torsion relators that could kill the three-generator C₃-abelianization using only such short torsion constraints; cubic (order-three) word relators contribute no mod-3 relation.

Relations involving only two noncommuting torsion generators cannot help in this length range: length two is excluded by the elliptic product formula; a reduced length-four word either is the square of such a pair product or is a product of two conjugate torsion elements. A projective order-two product of distinct order-three centers is impossible. For length four with all three generators, one generator repeats; opposite signs of the repeated generator make the word a product of two conjugate order-three elements, again impossible for projective order two. Repeated same signs give exactly 12 canonical cyclic/inverse classes; length-three words give 8, so there are 20 trace-zero polynomials in all.

For a transparent analytic subcase, normalize one order-two word to tr(ABC)=t=0. A four-syllable trace-zero relation with repeated A, same sign, and signs of B,C respectively ++, +−, −+, −− gives the equations

    z=1−xy,  z=x(1−y),  z=y(1−x),  z=x+y−xy.

The first substituted in Fricke at t=0 yields x²+y²−x−y−1=0, impossible over the real trace ranges. The last exponent vector is proportional to that of ABC modulo 3, so cannot contribute independent rank. In the second case Fricke becomes

    (2−y)(x²−x)+y²−y−1=0,

forcing y>2 (otherwise y≤−1 or y=2 and the expression is positive). Thus each mixed sign relation identifies an opposite-orientation pair given by the repeated generator and the inverse single generator. Its mod-3 exponent vector has just one positive position, the other single generator.

Two independent mixed constraints with the ABC constraint therefore require distinct such positive positions and two distinct positive trace pairs sharing the minority-oriented generator. Relabel the majority pair trace x≤−1, other two y,z>2. The constraints are one from each pair

    y=x(1−z) or x=y(1−z),
    z=x(1−y) or x=z(1−y).

Both first choices give y=z=x/(1+x), and Fricke yields x⁴+2x³−2x²−5x−1=0, impossible rationally by the monic rational-root test (±1 both fail). Mixed first/second choices give y=z(1−z)/(1+z(1−z))∈(1,2), impossible when z>2 (or the symmetric contradiction). Both second choices give y=z, x=y(1−y), and Fricke yields −y³+4y²−3y−1=0, likewise with no rational root. Thus a single length-three involution word plus two independent length-four involution words is impossible rationally. (Two length-three plus one length-four can similarly be reduced to x³+x²−2x−1=0.)

For the entire 20-word list, the script [springer-1979-perfect-torsion-full.py](springer-1979-perfect-torsion-full.py) enumerates every triple whose exponent vectors have rank three modulo 3, computes the exact Fricke-constrained Gröbner basis, and recursively enumerates rational roots in zero-dimensional lexicographic bases. It excludes nonreal pair trace ranges and characters with a nonsplit rational quaternion algebra; for the latter criterion, a noncommuting trace-one pair A,C has algebra (-3,4(y−2)(y+1)/3), so any odd valuation at an inert prime modulo 3 precludes splitting. The commuting pair exceptional values are retained in the filter.

**Verified CI run 52690719638:** all 500 rank-three combinations, no positive-dimensional branches, and ZERO real rational split character points. The simpler subcase script [springer-1979-perfect-torsion-short.py](springer-1979-perfect-torsion-short.py) likewise returns zero points.

Therefore no three rational projective order-three generators can acquire full mod-3 rank from order-two torsion constraints of syllable length at most four. Any perfect group on such generators must use longer or qualitatively different relations. This is a finite short-relator classification, not a claim that every three-generated rational subgroup with longer coupled relations is nonrigid.

## Five-or-more short quadratic torsion couplings on four order-three generators

The remaining rank-four sign-pattern obstruction can also be extended. Suppose four rational projective order-three elements (trace-one lifts) have at least five trace-zero words using each generator once, with four independent exponent vectors modulo 3. We show this short-relator pattern is impossible.

### Binary code reduction

Two trace-zero sign words cannot differ in exactly one sign: their quotient is conjugate to a nontrivial power of that order-three generator, whereas the product of two distinct projective involutions in PSL₂(R) is hyperbolic, and identical involutions multiply to identity. Thus their sign masks in the four-cube have minimum Hamming distance at least two.

The finite code enumeration in [springer-1979-five-torsion-couplings.py](springer-1979-five-torsion-couplings.py) checks all five-subsets: 64 such sets of mod-3 rank four contain the four-word Hadamard triangle pattern from the preceding proposition (after inverting chosen generators and cycling names); 16 rank-four sets are odd-star-five, meaning one base mask has distance three from all four other masks; the remaining 48 sets have rank three. These counts cover all five-point codes with the required distance condition.

It suffices to classify odd-star-five. Normalize the base mask to ++++, so the other four words have exactly one positive sign. Invert every generator, and rename the resulting trace-one lifts A,B,C,D. The old base relation says the product of all four inverses has trace zero; each other relation says the word obtained from ABCD by inverting exactly one generator has trace zero. Hence, writing t=tr(ABCD), all four triple-omission traces are equal to t. Expanding tr(A⁻¹B⁻¹C⁻¹D⁻¹)=0 via X⁻¹=I−X gives

    P = sum of the six pair traces = 3t+2.

Let x=tr(AB), y=tr(AC), z=tr(BC), r=tr(DA), and E=DA. Then the four trace pairings of E in the basis I,B+C−I,B−C,BC−CB used above are

    (r, 2t−r, 0, −(z−1)r),

since tr(EB)=tr(EC)=tr(EBC)=t (the last is the full product trace, not zero). If the centers are pairwise distinct, the orthogonal basis is nondegenerate. Determinant one of E gives

    r²−(z+1) t r+(z+1)t²+(z+1)(z−2)=0.

Cyclically shift the generators to swap r,z and subtract the two equations. The result is (r−z)(1−t−t²)=0. Since t is rational and t²+t−1 has irrational roots, we get r=z. Likewise tr(CD)=tr(AB)=x. Let w=tr(BD). Thus

    R(x)=R(z)=0,  2x+2z+y+w=3t+2,

where R(q)=(2−t)q²+(t²−t−1)q+t²−2. The two triple Fricke identities for ABC and ABD are the same polynomial with y,w, respectively:

    F(k)=t²−(x+z+k−1)t+x²+z²+k²+xzk−x−z−k−1=0.

Subtracting yields (y−w)(y+w−t+xz−1)=0. Four cases exhaust the rational possibilities:

1. x=z,y=w. Set y=(3t+2−4x)/2. The resultant of R(x) and 4F(y) in t has, apart from possible leading-coefficient degeneracies, primitive polynomial with ascending coefficients [28,128,−33,−467,−172,376,130,−124,−24,16]. The only rational root is x=−1, excluded by distinct centers.
2. x=z,y≠w. The sum relation gives t=(4x−x²−1)/2. Substituting into 4R(x) gives a polynomial with ascending coefficients [−7,−9,12,4,−5,1], which has no rational root.
3. x≠z,y=w. Here t≠2, sum S=x+z=(t²−t−1)/(t−2) and product Q=xz=(t²−2)/(2−t), because x,z are distinct roots of R. Put y=t/2−1/(t−2). Substitution into 4(t−2)²F(y) gives t²(t²+2t−4)=0. The only rational t is 0, then the discriminant S²−4Q=17/4 is not a rational square.
4. x≠z,y≠w. The second factor of the Fricke difference gives y+w=t+1−Q. Combining with P equations yields t²+t−2=0, so t=1 or −2. In these cases the discriminant S²−4Q is respectively 5 or −7/16, again not a rational square.

These elementary rational-root eliminations are reproduced in the same five-torsion verification script. Thus no odd-star-five pattern with pairwise distinct real centers has rational traces.

Finally if some four-generator elliptic centers coincide, then the trace-one lifts at that center represent equal or inverse projective elements. Merge their variables. The images of a rank-four mod-3 set of exponent relations span all the coordinates of the remaining distinct generators. Any trace-zero word after merging cyclically reduces to a nontrivial word of length at most four. With three distinct centers it is covered by the exact full-rank short-relator classification above (a two-generator word of length ≤4 cannot be a projective involution when the two order-three generators don't commute). With two or fewer distinct centers no such short order-two constraint can survive at all. Thus this exceptional case cannot supply the pattern either.

Exactly four independent zero words can form other rank-four patterns (star Hadamard or odd-distance star) for which real solutions exist; no rational classification of their positive-dimensional loci is asserted here. Additional longer relators, or additional finite-order words not of this sign form, remain completely possible.


### Four-relator STAR rational branch: actual perfect subgroups, not a counterexample

The four independent trace-zero relators ABCD, A⁻¹BCD⁻¹, AB⁻¹CD⁻¹, ABC⁻¹D⁻¹ have rational points. For example, take

    A = [[1/2,-3/2],[1/2,1/2]],
    B = [[1/4,-13/12],[3/4,3/4]],
    C = [[13/4,95/12],[-21/20,-9/4]],
    D = [[-5/2,-15/2],[13/10,7/2]].

All four generators have trace one and determinant one, so their cubes are -I. All four specified relators square to -I. In the projective abelianization generator orders divide three, and the four sign rows are independent over F3, so the projective image is perfect. In the abelianization of the lifted group, 3 times each generator equals the class of -I. The sum of the four corresponding order-six constraints with any trace-zero word squared supplies the class of -I as a multiple of three generators; alternatively the abelianization is at once generated by the central class of order at most two (the projective image is perfect), and every generator must equal that central class since its cube is -I. An even-length trace-zero word maps to zero in this quotient, while its square is -I; hence the class is zero. Thus the lifted group itself is perfect.

However the explicit word A B A B⁻¹ A D C⁻¹ B D equals

    (1/90) [[-1450,-4400],[539,1630]],

a nonidentity unipotent. So this example does not satisfy the unipotent-free target.

A larger rational search used the invariants (x,y,z,t,r)=(tr AB,tr AC,tr BC,tr ABC,tr DA). For the STAR couplings set a=z−2, b=z+1, c=z−1, R=r−1, q=x+y−2t, L=R+2t, Δ=bL−cR. The determinant equations in the trace-pairing basis reduce to

    Δ²+2cRΔ+4R²+4ab²=0,
    (R+z)[(R−1)Δ+2(R+z²−1)]=0.

On the branch R=−z, a necessary quartic square is

    d²=(z+1)(z³−7z²+4z+8).

The parameter formulas are Δ=cz±d, L=(Δ+cR)/b, t=(L+z)/2, q=r+2(Rr+ab)/Δ, δ=x−y=−z−1, s=q+2t, x=(s+δ)/2 and y=(s−δ)/2. Exclude zero denominators. The formulas allow an exact rational point search, followed by checking the determinant and trace equations and the split quaternion condition, rather than assuming all points map to rational matrices.

Three additional split rational trace tuples found were

    (-271/246, 7501/1230, 31/5, 101/30, -26/5);
    (-2786/1105, -712981/271830, -271/246, -916/205, 517/246);
    (31/5, 7501/1230, -271/246, 101/30, 517/246).

These survived a modular-filtered exact search through reduced syllable words of length 10 for a noncentral trace ±2 result. This is a finite negative search only; it says nothing about longer words. Other points in the search yielded explicit parabolics. In particular these perfect finitely generated groups cannot have no finite quotient (they are finitely generated linear groups in characteristic zero), so even a certified non-unipotence result would not yet solve Springer. The STAR relator locus is positive-dimensional, and rigidity of the actual image groups is not established.


### Smallest-support survivor: exact local subgroup certificate

For the survivor tuple (-271/246,7501/1230,31/5,101/30,-26/5), exact generators are

    A=[[1/2,-3/2],[1/2,1/2]],
    B=[[101/492,-301/164],[673/1476,391/492]],
    C=[[-971/2460,8827/820],[-1063/7380,3431/2460]],
    D=[[11/10,-111/10],[1/10,-1/10]].

Their denominator support is exactly {2,3,5,41}, forced by their pair traces. In the projective image, G0=<A,D> and G1=<B,C> are each C3*C3: at p=5 the two order-three generators have distinct adjacent fixed vertices, and at p≡2 mod3 a projective order-three element fixes only one vertex. Standard tree ping-pong yields the free product. At p=41 the pair G0 fixes the standard vertex and G1 fixes the adjacent vertex given by the direction (5:13). At p=2,3 after conjugating by P2=[[1,0],[1,2]], P3=diag(3,1), G0 fixes the standard vertices, G1 the respective adjacent directions (1:1),(1:2). These statements are directly verifiable by integrality and rank-one reduction in the supplied bases. At p=3 uniqueness of individual torsion fixed vertices is not needed.

Let K0≤G0 be the stabilizer of the three joint directions from its fixed vertex tuple toward the G1 tuple. Define K1 symmetrically using the three reverse directions, and L=<K0,K1>. In the exact finite local action both joint direction orbits have size126. Hence K0,K1 are free of rank43 by the index formula. The Schreier procedure produces 142 noncentral generator words for each subgroup (the list is redundant). Both groups fix both endpoint tuples.

The exact script research/springer-1979-star-folding.js constructs a finite folded graph mapping to the p=5 Bruhat–Tits tree, with initial 2977 vertices and 3260 edges from the 284 Schreier generator paths, reduced to 158 vertices and 243 edges by 3017 folds. It carries the rational group transporter on each directed edge. Fold two edges with the same source and actual neighbor, identifying their endpoints via the transporter; if endpoints already agree this detects a stabilizer element. Every such element in this initial computation is central (i.e. trivial projectively). All final outgoing directions at each vertex are distinct, so the labeled graph has universally covering tree locally embedded in the Bruhat–Tits tree. Tree local embedding is injective, and the loop label subgroup is exactly L. Therefore L acts freely on that tree, projectively free of rank86. This is also the free product of K0 and K1 (same free rank, surjective map between free groups of equal finite rank, hence Hopfian). The finite certificate establishes this particular edge-group join only; it does not establish discreteness or non-unipotence of H.

Indeed the obvious single-edge amalgamation fails: using only the prime41 direction, each initial stabilizer has index42, and the two stabilizers do not agree. Even using the combined directions, the joint local orbits enlarge under transfers by L (so initial index126 isn't stable), and many transfer words are not in the initially folded L. The first five additional transfer elements can nevertheless be adjoined and folded freely, expanding the graph to 167 vertices and 257 edges. Iterative closure or a finite cube-complex of groups certificate would be needed for H itself. No such certificate is asserted.


### Product-tree properness disproved for the surviving STAR point

At mixed corner mask3 (the G1 endpoint in primes 2,3 and G0 endpoint at41) the direct joins of the finite direction stabilizers from G0 and G1 contain two distinct projective involutions fixing the same standard p=5 vertex. The exact torsion-aware graph folding produces their matrices, and label tracking yields a concise independent certificate. Encode 0=A,1=A⁻¹,2=B,3=B⁻¹,4=C,5=C⁻¹,6=D,7=D⁻¹. Then the words

    w = 1753
    v = 5306246060353425342171753603524352421717537124

give, up to independent central signs, the matrices

    X = [[11/12,5/4],[-53/36,-11/12]],
    Y = [[-25674874541/12,111975641581/4],[-5886987325/36,25674874541/12]].

Their product has trace −45340216530 (with the displayed signs), a non-torsion integer. Thus this candidate group is NOT discrete in the product of its four finite local tree actions: both involutions and their infinite-order product fix the indicated tuple. This does not imply that the group has a nonidentity unipotent. It simply rules out the proposed route of proving non-unipotence by proper action on those trees. A second mixed corner has an independent such obstruction.

The rational basis P=[[3,0],[5,12]] simultaneously represents the fixed tuple lattice for the first two matrices, and conjugates X,Y into integer determinant-one matrices

    [[3,5],[-2,-3]], [[44516944447,111975641581],[-17698120010,-44516944447]].

Their projective subgroup, being generated by two involutions with hyperbolic product, is infinite dihedral and contains no parabolic. The next step would be to enlarge the modular vertex stabilizer and check whether it contains a conjugate of a nonzero power of the standard parabolic. The two-involution certificate does not itself establish that.


### Smallest survivor eliminated by exact rational endpoint collision; third survivor

The earlier smallest-support survivor and its swapped counterpart are now eliminated by an exact nonidentity unipotent. This witness was found independently by the counterexample agent and reevaluated here. In the same generator encoding put h=AD, g1=D A D⁻¹ A D⁻¹ A, g2=B A⁻¹ D⁻¹ A⁻¹ B⁻¹ A. Let X=g1 h g1⁻¹, Y=g2 h g2⁻¹. Their rational projective eigenline (236391:781) is common, and the other eigenlines differ. Direct matrix evaluation gives

    [X,Y] = [[23161020362751451/3311438671875,
               -2336437887440074712/1103812890625],
              [229528670757848/9934316015625,
               -23154397485407701/3311438671875]].

Its determinant is 1, trace is 2, and it is noncentral. The tuple obtained by swapping x,z is the same character under generator relabeling (A,B,C,D)↦(C⁻¹,B⁻¹,A⁻¹,D⁻¹), so it is eliminated too.

The third distinct rational STAR point has trace tuple (−2786/1105,−712981/271830,−271/246,−916/205,517/246). Its minimal-support matrix realization is

    A=[[1/2,-3/2],[1/2,1/2]],
    B=[[-1109/2210,-11023/2210],[777/2210,3319/2210]],
    C=[[-104116/135915,-647527/135915],[67123/135915,240031/135915]],
    D=[[94/123,157/123],[-79/123,29/123]].

The denominator primes are exactly {2,3,5,13,17,41}. The prior commutator word does NOT have trace2 at this point; it is not a universal identity along the quartic. An exact cyclic-word search through length10 (9304108 candidates, 332 modular square survivors) found 10 split traces, all ±4529314/248625 with square discriminant (4501936/248625)². In particular the word 0216420753 has matrix

    [[-113461/16575,-562742/16575],
     [-562742/248625,-2827399/248625]],

with eigenvalues −117/2125 and −2125/117 on rational projective points −5 and 3. Endpoint collision and additional split-word searches are ongoing; no unipotent-free assertion is made.


### Third STAR: larger exact finite word and all-exponent torus searches

The modular-sieved C++ enumeration with exact Python verification (GitHub Actions run 52696353989) checked 330250284 cyclic reduced syllable-word representatives through length12. The three successively independent sets of good-prime square-discriminant sieves retained 6457908, 23854, and 987 candidates, and exact verification found 44 noncentral split matrices, all with trace ±4529314/248625. There were ten distinct rational endpoint pairs, and no direct shared-one-endpoint collision or new eigenvalue. This establishes no trace±2 noncentral word of these lengths, since zero discriminant passes every square sieve. It is only a finite search.

The oriented endpoint pair of the seed h was also translated by every reduced word through length8 using modular projective signatures (5374770 words, 4818036 distinct signatures, six false modular collisions and no exact collision). A separate exact search canonically normalized each endpoint modulo arbitrary powers of h: in the eigenbasis projective ratio r=(x+5)/(3−x), h scales by (2125/117)², so choose the exponent making v13(r) either zero or one. Apply the same exponent to the partner endpoint. Through seven ordinary-generator steps this produced 1098350 endpoints with no collision. Allowing the additional offset powers −1,0,1 before each step produced a further 1500006 endpoints with no collision. Again none is a non-unipotence proof.

A useful finite-family exact all-exponent test is implemented in research/springer-1979-star-two-power.js. In the rational eigenbasis h is projectively diag(λ,λ⁻¹), λ=117/2125. For matrices g,k in that basis, put x=n+m,y=n−m. The trace condition is

    A λ^x + B λ^y + C λ^(-y) + D λ^(-x) = ±2,

where A=g11 k11, B=g12 k21, C=g21 k12, D=g22 k22. At each prime p=3,5,13,17, one of the five terms including the constant ∓2 cannot be uniquely smallest in valuation. Equality of any two of those affine valuation forms restricts (x,y) to a finite union of lines of slopes corresponding to x,y,x+y,x−y constant. Intersect the four line unions: isolated integer points are evaluated directly; on a common line the expression reduces to a rational quadratic in λ^e, whose roots must be positive exact integral powers of λ. This treats every nonzero integer pair (n,m) with x,y of the same parity, not merely bounded exponents. It found no noncentral trace±2 product for the 59340 unordered pairs of reduced words g,k through syllable length3 (344 words).

There is also a useful reduction for three torus powers. If the eight monomial coefficients are all nonzero, use p13 (where v13(λ)=1), with smallest and largest coefficient valuations lo,hi. If all three exponents have absolute value exceeding max((hi−lo)/2,hi/3), the unique extreme exponent vector supplies a uniquely smallest, negative valuation term. It cannot give trace±2. Hence one exponent is bounded by that number. For each choice of bounded exponent and its exact integer value, absorb that power into the two adjacent matrices, then apply the two-power test. With g,k,l through length2 every coefficient was nonzero, the bound was at most one, and 60116 cyclic representative triples reduced to 105690 two-power subcases, all negative. This is a genuine all-exponent exclusion for these finite syllable skeletons, but not for arbitrary skeletons or arbitrarily many powers.


### General exact alternating-skeleton unipotent test

The two-power tropical test admits a simpler terminating recursion for an arbitrary *fixed* skeleton, with no assumed finite bound on its integer exponents. This is potentially useful in computational cusp searches beyond the third STAR point.

Let H≤SL₂(Q) contain a rational split semisimple h=diag(λ,λ⁻¹), λ∈Q× not ±1 (conjugate to this form). Fix g₁,...,gᵣ∈H and consider all h^{n₁}g₁⋯h^{nᵣ}gᵣ with n_i∈Z. The following algorithm either finds a nonidentity unipotent in H, or excludes one from this entire prescribed family.

1. If any g_i has a zero entry in this eigenbasis but is not monomial (diagonal or antidiagonal), it maps one h-eigenline to an h-eigenline, but not both. Hence h and g_i h g_i⁻¹ share exactly one eigenline. Both lie in a common rational Borel; their commutator is unipotent, and is nonidentity because the centralizer of h consists of diagonal matrices in this basis. This gives a cusp immediately, even if the word lies outside the prescribed family.
2. If some g_i is monomial, commute g_i through the subsequent h power, conjugating h to h or h⁻¹, and merge the adjacent powers and matrices. This strictly decreases r (cyclically rotate if necessary, which preserves trace and centrality). For r=1, a monomial g₁ gives only diagonal or antidiagonal products, none a noncentral trace±2 matrix.
3. Thus suppose all entries of all g_i are nonzero. Choose a prime p with s=v_p(λ)≠0, possible since λ is rational and not ±1. Write δ=v_p(2). The trace of the alternating product is the sum of 2^r terms indexed by signs ε_i∈{±1}. Each term is a nonzero coefficient c_ε, consisting of a product of r matrix entries, times λ^{Σ ε_i n_i}. Let lo,hi bound the coefficient valuations below and above; one can take sums of the smallest and largest entry valuations of each g_i. Put

    B = max(0, floor(max((hi−lo)/(2|s|), (hi−δ)/(r|s|)))).

If every |n_i|>B, then among the 2^r terms the unique choice ε_i=−sign(s n_i) minimizes the exponent valuation. The gap in exponent valuations to any other choice is at least 2|s|min |n_i| > hi−lo. Thus the corresponding term is also uniquely smallest after accounting for coefficient valuations. Its valuation is at most hi−|s|Σ|n_i| < δ. The total trace has precisely this smallest valuation, impossible for trace±2. Hence at least one exponent has |n_i|≤B.
4. Enumerate that index and integer exponent e∈[−B,B], absorbing h^e into the adjacent matrices to merge them. Again r strictly decreases, and step 1 detects a cusp if the merged matrix has exactly one zero-pattern eigenline. Step 2 handles merged monomial matrices, and step 3 applies otherwise.
5. The base case r=1 has tr(h^n g)=aλ^n+dλ^(−n). Testing trace±2 reduces to a rational quadratic in T=λ^n. A nonzero rational root is an exact integer power of λ iff its p-valuation is an integer multiple n of s and direct equality T=λ^n holds. Check the resulting matrix for noncentrality; trace−2 yields a nonidentity unipotent after squaring.

Each recursive call decreases r, so the procedure terminates; it is exhaustive for the specified finite skeleton with all integer exponents unrestricted. Its finite branches may output a cusp from the special zero-entry observation, which is valid in H even outside the family. It is not a proof of global non-unipotence because infinitely many skeletons remain, and it requires an actual rational split h.

This recursion is implemented in research/springer-1979-star-arbitrary-powers.js, using exact BigInt rational arithmetic and the third STAR split seed. Separately the more efficient two-power tropical line algorithm completed all 2147628 unordered pairs of reduced words g,k through length4 (2072 words), and found no noncentral trace±2 product for any nonzero integer exponent pair. The length13 cyclic word search (CI run 52696631753) also succeeded: 1974016044 reduced representatives, 38614906/139396/5648 successive modular survivors, and 109 exact split results all of the same trace magnitude as h, with 26 distinct endpoint pairs and no shared-one-endpoint collision. No length14 brute-force search was launched.


### Uniform valuation bound and a prospective finite normal-form certificate

The previous bound can be strengthened for a *finite* intervening alphabet S of full-support rational matrices in the eigenbasis. Fix a prime p with s=v_p(λ)≠0. Let M be the maximum, over S, of the spread (largest minus smallest) of the four entry valuations, and V the maximum entry valuation. If every |n_i| exceeds max(M,V,0)/|s|, no cyclic alternating product with letters from S can have trace±2, regardless of skeleton length.

Indeed compare any exponent sign vector with the unique exponent-minimizing sign vector. If they differ in k positions, at most 2k coefficient factors change (a factor g_i entry depends only on the two adjacent signs). Thus its coefficient valuation may decrease by at most 2kM, whereas the exponent valuation increases by at least 2k|s|min|n_i|. The dominant term remains uniquely smallest. Its valuation is at most rV−r|s|min|n_i|<0, impossible for trace±2 even at p=2. The bound B=floor(max(M,V,0)/|s|) is independent of r.

Consequently one genuine global NIU certificate would be a finite normal-form alphabet of h-double-coset representatives S, together with a known monomial subgroup D=<h,w> where w is an involution inverting h. Assume: (i) generators lie in D or <h>S<h>; (ii) multiplication by w on either side has representatives in <h>S<h>; (iii) every product s h^e t, s,t∈S and |e|≤B, is certified to lie in D or <h>S<h>; and (iv) the one-letter quadratic tests exclude noncentral trace±2. Then any element may be expressed in alternating powers and S, absorbing w into neighbors. A cyclic trace±2 word with at least two S letters has a bounded intermediate exponent by the uniform valuation lemma. Condition (iii) decreases the number of S letters, preserving trace and centrality under cyclic rotation. Induction gives a one-letter word or D, both excluded. This would be a proper global proof, unlike testing finitely many original words.

The naive exact closure attempt for the third STAR group did not work: in the h eigenbasis normalize a full-support matrix modulo h-left/right multiplication by setting v13(b)=0 and v13(a)=0 or1 (the two shifts must have equal parity). Use w=1753, which swaps h endpoints, and close under inversion/w products. The 8 initial generator representatives already became 24, with B=2. In the first bounded product sweep, just 1015 evaluated products yielded more than 1000 distinct double-coset representatives. No nonmonomial zero-entry cusp or new monomial torus eigenvalue appeared in that sweep. Thus this simple finite-representative certificate does not close at useful size; no conclusion is asserted about a more sophisticated normal form or the actual NIU property.


### Independent replay of the revised Wang Lean source (in progress)

The public repository [wingsyuyi-satori/math-research](https://github.com/wingsyuyi-satori/math-research/tree/ec286a58f6e6c3807c46d1524f4f7ac3c52c6a59/rational-arithmeticity/lean) at exact commit ec286a58f6e6c3807c46d1524f4f7ac3c52c6a59 contains a revised formalization of Wang's Theorem 1.2. Its Challenge.lean has four deliberate holes; the actual Solution.lean imports IVConcrete and the independent IVStatement/IVStandard definitions, not the Challenge. The precise entrywise theorem says real density and a nonidentity nilpotent difference u−I hold iff there is a nonempty prime set S, an invertible rational conjugating matrix P, and a positive integer m such that all conjugated entries have denominators supported on S and every matrix congruent to I modulo m over that localization lies in G. For every valid S, it is exactly the set of primes at which entry norms are unbounded. The group version also states commensurability for infinite S.

This immediately gives the promised bridge for a Zariski-dense rational subgroup H with no nontrivial finite quotient, provided real density is separately established: if H has one nonidentity unipotent, every prime is unbounded (otherwise the closure preserves a p-adic lattice and gives a finite congruence quotient). Hence S is all primes. For arbitrary g∈SL₂(Q), take the rational entries x_ij=((P⁻¹gP−I)_ij)/m. They automatically satisfy the allowed-denominator condition, so the congruence inclusion clause gives g∈H. Thus H=SL₂(Q). This argument uses the explicit theorem statement, avoiding any unsupported finite-index step.

The independent GitHub Actions workflow .github/workflows/springer-wang-replay.yml at commit 196883bb34490e3c1700aecf78cc7072be9d3c29 checks out only the exact public external snapshot, with read-only repository permissions and no persisted credentials. It checks the declarative Lake configuration, Lean v4.35.0, pinned Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679, all 166 reachable proof modules and the absence of a Challenge import. It doesn't run the author's Python audit or arbitrary scripts. It builds the actual Solution, regenerates the full Challenge definitions under a fresh namespace without its theorem holes, and directly checks all four independent types against the proven declarations, followed by exact axiom-set checks. Run 52698324153 has passed the checkout and source preflight and is downloading the pinned toolchain/library cache as of this note. Compilation and axiom validation are not yet claimed. The author reports local proof/export checks, not independent registration; those are not a substitute for the independent run.


### Why arbitrary finite-rank split tori do not immediately extend the earlier criterion

The previous elliptic-curve collision argument requires infinitely many pairs of points on a fixed genus-one curve with both x- and η-coordinate ratios in W. If W is a finitely generated subgroup of Q×, then these coordinates lie in fixed S-unit cosets for a finite prime set S. The corresponding points on the affine genus-one curve are S-integral after enlarging S by the finitely many fixed denominators. Siegel finiteness obstructs the particular infinite-pigeonhole step. This is not a proof that rank-two tori cannot force a cusp by another argument.

There is also an exact two-factor obstruction. Let a=A11 A22, b=A12 A21=a−1. For s,t not ±1,

    tr(T(s) A T(t) A⁻¹)=±2
    ⇔ a=−(s∓t)² / ((s²−1)(t²−1)).

Take an odd prime q, s,t∈W with W generated by two rational primes congruent to 1 mod q, and choose a∈Z_q such that a,a−1 are units and a(a−1) is nonsquare modulo q. For instance q=5, W=<11,31>, a=2, A=[[1,1],[1,2]]. Then no such two-factor trace±2 word exists. For the minus-two equation the numerator (s+t)² is a unit and the denominator has positive valuation, contradicting that a is a unit. For the plus-two equation, let i=v_q(s−1), j=v_q(t−1). If i≠j then v_q(a)=−|i−j|<0. If i=j, writing s=1+q^i x,t=1+q^i y with x,y units gives a≡−(x−y)²/(4xy) mod q. Consequently a(a−1)≡(x²−y²)²/(16x²y²) is square or zero, contradiction. Cases s=1 or t=1 merely give a single torus element, not a noncentral trace±2 element. W has rank two and its positive real image is dense, but this particular cusp recipe fails. Nothing here proves the full generated group unipotent-free.

A generic obstruction to any universal finite-word identity can be made rigorous over Q(z). Embed in the valued field Q((z)) with residue field Q. Let

    A = [[1,0],[1,z]] [[1,1],[0,1]]   (det A=z).

The standard constant T(W) fixes a vertex v0 of the Bruhat–Tits tree, and the adjacent vertex v1=A v0 has direction (1:1) at v0. The reverse direction in A-coordinates is (-1:1). Every projectively nonidentity constant diagonal element moves either non-eigen direction, because the residue field is Q (there is no finite residue-kernel issue). Thus T(W) and A T(W) A⁻¹ act fixing their respective endpoints of the edge, with neither nontrivial factor stabilizing that edge. The tree ping-pong lemma gives the projective free product of the two factors. A cyclically reduced alternating word is hyperbolic on the tree; a unipotent is elliptic, and the factors themselves have no nonidentity unipotents. Hence the generic two-torus subgroup over Q(z) is unipotent-free, even for W=Q× viewed as constants.

This gives a rigorous obstruction to a fixed universal finite-word formula: any finite list of nontrivial generic words has no noncentral unipotent specialization except possibly finitely many rational z (clear the rational-function denominators and solve the trace polynomials). It is not an actual rational unipotent-free example, since for a rational specialization infinitely many potential words must be excluded simultaneously and finite residue fields prevent the same ping-pong argument. Nor does it contradict the theorem about the full rational diagonal group.

The strengthened Springer hypothesis might supply additional control over conjugators or torus saturation, but none of the arguments above supplies that missing implication.


A simple sufficient criterion remains useful even when W is small: if for some A∈H with all four entries nonzero,

    (A12 A21)/(A11 A22) ∈ W²,

then choose s∈W whose square is that ratio. The matrix A T(s) A⁻¹ has upper-left entry zero. Its lower-right cannot also vanish: that would give a²=b², hence a+b=0, which gives b/a=−1 not a rational square. Thus it maps ∞ to 0 while not swapping the pair {0,∞}. Conjugating any noncentral T(w) by it yields two split semisimple elements sharing exactly one eigenline, whose nonidentity upper/lower-unipotent commutator supplies the required witness. Under the Wang theorem this forces fullness for the Springer subgroup. We do not know how to force the displayed exact square-coset condition.

In the NIU branch the H-translates of any given split eigenpair must be pairwise disjoint or identical: sharing exactly one line produces the preceding commutator. Therefore they form an H-equivariant matching on their union, with partner map J satisfying J(w²x)=w²J(x) for w∈W. For a rank-two positive W, each nonzero scalar coset is dense on its real half-axis. Nevertheless generic intersections between such dense cosets and their Möbius images are finite when W has finite rank. Indeed, for all entries of A nonzero and x,y∈Q×, the intersection A(xW²)∩yW² amounts to

    A11 x u + A12 − A21 x y u v − A22 y v = 0,  u,v∈W².

The nondegenerate solutions are finite by the S-unit equation theorem. A degenerate solution must split into two vanishing pairs (no term is zero); two of the three possible pairings violate determinant one immediately, and the remaining pairing fixes both uv and u/v, hence yields finitely many possibilities. Thus exact intersection is not obtained from real density of the cosets. Nor has continuity or other regularity of the H-equivariant matching been shown.

The ordinary elementary proof that nontrivial H without finite quotients is unbounded at each prime can also be phrased without p-adic Lie theory: if all entries have bounded p-valuation below, put R=Z_(p) and let L be the R-span of the H orbit columns in Q². Then R²⊂L⊂p^(-N)R². Choose a vector of minimal finite first-coordinate valuation and use R multiples of it to eliminate any first coordinate; among vertical vectors choose one with minimal finite second-coordinate valuation. This gives a rational R-basis of L. H preserves L, hence conjugates into SL₂(R). Reduction modulo p^n gives a finite quotient for every n, and the intersection of these congruence kernels is trivial. This contradicts nontriviality and the absence of finite quotients.


The short implication from the literal Wang entrywise proposition to fullness has now been independently formalized in [Springer/WangBridge.lean](../Springer/WangBridge.lean), using the user's Lean v4.38.0-rc2 toolchain. The proposition is an explicit theorem argument, not an axiom. GitHub Actions run [52699582196](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52699582196) passed; both `top_of_all_primes` and `top_of_wang` report exactly `propext, Classical.choice, Quot.sound`. The separate upstream 4.35 proof replay run 52698324153 is still compiling at the time of this update.


### Independent upstream Wang proof replay: SUCCESS

At 07:14 UTC on 2026-12-30, the independent standard Ubuntu GitHub Actions run [52698324153](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52698324153) (job 163091354567) completed successfully. It built the actual proof target from the pinned public source commit ec286a58f6e6c3807c46d1524f4f7ac3c52c6a59, on Lean 4.35.0 commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc, using the pinned Mathlib commit 56a005855ea17e0b0958f73ec801ae140b0a1679. The independent source preflight and cache checks passed. The log records at 07:14:08:

    ✔ [4382/4383] Built Solution (1.6s)
    Build completed successfully (4383 jobs).

The separately regenerated Challenge definitions, under a fresh namespace and with all four deliberate theorem holes omitted, then type-checked against the actual four proof declarations. At 07:14:11 the independent replay printed:

    'PaperIV.Registry.pair_entrywise' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PaperIV.Registry.pair_stabilizer' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PaperIV.Registry.dense_entrywise' depends on axioms: [propext, Classical.choice, Quot.sound]
    'PaperIV.Registry.dense_congruence' depends on axioms: [propext, Classical.choice, Quot.sound]
    PASS: four independently restated theorem types and exactly the three permitted standard axioms.

No external audit script was run, and the Challenge holes were not imported. This is an independent successful source compilation and theorem-type/axiom check, not a claim of independent human refereeing or Palomar registration.

The user-repository bridge check [52699582196](https://github.com/ytfv/Actoddorder-leinster/actions/runs/52699582196) independently proves that the literal entrywise Wang statement implies H=SL₂(Q) whenever the rational subgroup H is real-dense and contains one nonidentity unipotent and is unbounded at every prime. In the Springer setting the last condition follows from no nontrivial finite quotients. Therefore the second, arithmeticity step now has independent formal evidence; the first step (proving at least one actual nonidentity unipotent exists from the Springer representation hypothesis) remains unresolved. This is not a proof of all of Problem 19.79.


## Single-element Engel trace iteration: exact rational backward orbit

Fix noncentral A∈SL₂(Q), t=tr A. Let C₁=[B,A], C_{j+1}=[C_j,A] and d_j=tr C_j−2. Since C_j A is conjugate to A, tr(C_j A)=t. Fricke's commutator identity yields

    d_{j+1}=d_j(d_j+4−t²).

If A is nonsplit over Q (discriminant t²−4 nonsquare), tr[X,A]=2 forces the pair reducible over C; a rational X preserving one quadratic eigenline preserves its conjugate too. Hence [X,A]=I. No fixed-nonsplit-A Engel iteration can produce a nonidentity trace-two commutator.

For split A with rational eigenvalues λ,λ⁻¹, λ≠0,±1, put k=t²−4=(λ−λ⁻¹)². The map f(d)=d(d−k) has rational preimages of zero 0,k. The two preimages of k are λ²−1 and λ⁻²−1. If the initial commutator excess is one of these latter values, the next two iterates yield k and zero; if the last commutator were identity then C₂ would commute with A and the equality tr(C₂A)=t would give C₂=A⁻². Thus C₁ would conjugate A to A⁻¹ and have trace0, incompatible with trace C₁=1+λ^±2>0. So this condition supplies a nonidentity trace-two matrix. However it is exactly the earlier square-coset pivot: in the A eigenbasis, d₁=−k bc for B=[[a,b],[c,d]], so d₁=λ²−1 or λ⁻²−1 says bc/ad=λ² or λ⁻².

There are **no rational preimages at depth three** for such split λ. The discriminant of f(d)=λ²−1 is k²+4(λ²−1); multiplying by λ^4 gives the genus-three equation

    Y² = λ⁸ + 2λ⁴ − 4λ² + 1.

The other branch is the same equation after λ↦λ⁻¹. This exact curve is Example 3 of [Ezome–Moussolo–Babindamana, INTEGERS 25 (2025), A56](https://math.colgate.edu/~integers/z56/z56.pdf), pp. 8–9, which computes its complete rational point set (affine λ only 0,±1). The reduction to a classical elliptic curve is especially simple: let u=λ², y²=(u²+1)²−4u, X=(u²+1+y)/2, V=Xu. Then

    V²−V=X³−X².

Replacing V with −Y gives the standard rank-zero torsion-five elliptic curve [11.a3 = 11a3](https://www.lmfdb.org/EllipticCurve/Q/11/a/3), also X₁(11). Its rational points in the V model are infinity and (0,0),(0,1),(1,0),(1,1). If X=0 the defining equation forces u=0; otherwise X=1 and u=V/X=0 or1. Hence λ=0 or±1. An independent finite sieve through numerator/denominator height4000 likewise found only λ=1 in the positive search, but the published exact result is what proves exclusion.

Therefore for any rational split λ not ±1 the full rational backward orbit of zero is exactly {0,k,λ²−1,λ⁻²−1}. The case d₁=k is bc=−1, ad=0, so B is either the antidiagonal normalizer or a nonmonomial zero-entry pivot. Together with d₁=0 and the two depth-two cases, all arbitrarily long fixed-A Engel paths to zero reduce to elementary shared-eigenline/square-coset criteria. They do not force any new trace value under Springer.

There is also an exact integrality obstruction: if t=a/D is reduced, D>1, then for p|D the coefficient 4−t² has valuation −2v_p(D). Whenever d_j≠0 is integral, v_p(d_{j+1})=v_p(d_j)−2v_p(D). Thus N consecutive nonzero integral excesses force D^{2(N−1)}|d₁. For 2<|t|<√5 the attracting real neighborhood of zero has small |d₁|, which is incompatible with such integral divisibility except zero. Deep congruence intersections therefore do not supply a real contraction argument by themselves.

## Exact elliptic conjugate-commutator escape inequalities

Let A∈SL₂(Q) be real elliptic noncentral, t=tr A, Δ=t²−4<0. Let B=gAg⁻¹ for g∈SL₂(Q). In a conjugate eigenbasis over K=Q(√Δ) every rational g has form [[z,w],[\bar w,\bar z]], N(z)−N(w)=1. Put n=N(w)≥0. Then

    tr(AB)=t²−2+Δ n,
    m=tr[A,B]−2=Δ² n(n+1).

Equivalently if t=2cos θ and d is the hyperbolic distance between the centers of A and B, then cosh d=1+2n and m=4 sin⁴ θ sinh²d. In particular if the commutator trace is integral and the centers differ, m≥1, so sinh d≥2/(4−t²).

There is a stronger arithmetic gap for prime-power denominator. Write t=u/v reduced and a=u²−4v². If m is a positive integer, the formula gives

    b²=a²+4m v⁴

for an integer b>|a|, since b=|a|(2n+1) is rational with integral square. If v=p^j is an odd prime power, gcd(a,p)=1 forces b≡±a modulo v⁴. Thus b≥v⁴−|a| and m≥v⁴/4−|a|/2≥v⁴/4−2v². If v=2^j, a and b are odd, and v₂(b²−a²)≥4j+2 forces b≡±a modulo 2v⁴. Hence m≥v⁴−|a|≥v⁴−4v². These large gaps hold in all of SL₂(Q), not merely the NIU branch.

A related bound works for composite v if both z₀=tr(AB) and m are integers. By Fricke,

    m=(z₀−2)(z₀−t²+2).

Since gcd(u,v)=1, v² divides z₀−2. The real formula above gives z₀≤t²−2<2, so z₀≤2−v² and m≥v²(v²−(4−t²)). Local near-antidiagonal conditions at the bad primes can force both trace integrality tests, but real orientation of elliptic conjugates prevents global inversion, hence the necessary real escape.

These inequalities explain an obstruction rather than solve the problem: for nonsplit A a trace-two commutator is necessarily identity, independently of the NIU hypothesis. In particular any argument producing a noncommuting rational conjugate B with integral commutator trace strictly between 2 and3 using only density/local cosets would already contradict the full group SL₂(Q). Multiplying g on either side by elements of C(A) preserves the commutator trace and the center displacement, so elliptic centralizer powers cannot tune the local trace integrality condition.

Finally assume H is finite-adelically dense, L=SL₂(Z), Γ=H∩L. The rational factorization S=HL lets one choose h_c=cγ∈H for each c∈C_SL₂(Q)(A), γ∈L. Since c fixes the real center z, d(z,h_c z)=d(z,γ z). Distinct classes of c modulo C∩H force distinct right Γ-cosets γΓ: if γ_i⁻¹γ_j∈Γ then h_i(γ_i⁻¹γ_j)h_j⁻¹=c_i c_j⁻¹∈H. In particular bounded real displacement for infinitely many distinct centralizer classes is impossible, because L acts properly on the hyperbolic plane with finite point stabilizers, so only finitely many γ have d(z,γ z)≤R. If the torus quotient is infinite, these Hecke-type correction cosets must escape. No uniform real covering radius exists automatically when Γ has infinite index, and no contradictory joint real + full adelic density is asserted.


## Universal trace algebra and the finite-stage pinning obstacle

Let H be the rational image of a prospective Springer group. The two semisimple complex determinant-one degree-two characters are exactly the trivial character t_g=2 and the inclusion character t_g=χ(g). Reducible representations have trivial one-dimensional constituents (H perfect), hence only that semisimple character. Irreducible uniqueness supplies the other. Use the usual characteristic-zero universal SL₂ trace/pseudocharacter algebra over Q, generated by t_g with the Fricke skein identities t_g t_h=t_{gh}+t_{gh⁻¹}, t_1=2 (and equivalent character identities).

Because H is countable, this is a countably generated Q-algebra. Any element not in its nilradical survives after localizing at that element and choosing a maximal ideal. The resulting residue field, generated by countably many elements over Q, embeds in C. Thus evaluation on the two complex characters detects every element of the reduced algebra. Both characters have rational values and are distinct, so the reduced characteristic-zero trace algebra is exactly Q×Q. Under NIU each t_g−2 for nontrivial g is a nonzero scalar times the common idempotent (0,1). Since the integer span of H−I is all M₂(Q) under the hypotheses already proved, the integer span of χ(g)−2 is Q; consequently the image of the integral trace algebra under the two characteristic-zero evaluations is Z×Q. This statement is about that evaluated image; possible additional vertical characteristic-p components are not ruled out by the argument.

This explains precisely why ring interpolation is insufficient: the generic irreducible trace component is a copy of Q, with all rational denominators, but obtaining the idempotent or any particular rational scalar as an integer *linear combination* of trace differences does not obtain it as the difference of one actual group-element trace from 2. At a finite stage, if a nonintegral trace is pinned by a monic integral polynomial (or a monic integral Gröbner reduction), the rational root theorem would make it integral, a contradiction. The missing assertion is that NIU actual relations must have this monic/integral pinning property; no proof is known here. Arbitrary rational trace characters alone cannot imply it: norm-one quaternion division S-arithmetic lattices rational over Q in trace, split at several places but ramified at other finite primes, can be locally/superrigid and have nonintegral rational traces while having no unipotents. They are excluded here by rational *matrix* descent and absence of finite quotients, not just by trace polynomial arithmetic.

Likewise fixed-point-free action of H on Q² outside zero is equivalent to the rank-distance property det(g−h)≠0 for distinct g,h∈H. Infinite free rational Schottky groups already have this property; finite Frobenius-complement classifications do not extend to arbitrary infinite groups. No implication from the universal reduced trace algebra to a violating pair has been established.


## Critical-height multiplicative amplification across primes

The counterexample-agent global NIU sparsity theorem states that the number of matrices of primitive rational projective height at most T in a fixed NIU H≤SL₂(Q) is O_H(T²). It gives a further exact multiplicative consequence, independent of any unreviewed growth extension.

Use the equivalent height

    h(g)=D(g) ||g||_op,

where D(g)>0 is the least common denominator and ||·||_op is the ordinary real Euclidean operator norm. Since det g=1, ||g||_op≥1; equivalence to the prior projective height follows from norm equivalence. In addition this height is exactly submultiplicative: D(gh)≤D(g)D(h), and operator norm is submultiplicative. By dyadic summation of the quadratic count,

    Σ_{g∈H, h(g)≤R} h(g)^(-2) ≤ C_H (1+log R).

For each prime p choose a finite set X_p⊂H of representatives of pairwise distinct finite-adelic right cosets, each having denominator a positive power of p (not necessarily the same power). Put

    M_p=max(1,max_{x∈X_p} h(x)),    S_p=Σ_{x∈X_p} h(x)^(-2).

Choose also any finite F⊂Γ=H∩SL₂(Z), with M₀=max(1,max_{γ∈F}h(γ)) and S₀=Σ_{γ∈F}h(γ)^(-2).

For a fixed finite ordered set P of distinct primes, consider all products taking at most one representative from each X_p in this order, followed by any γ∈F. These products are distinct. First, different denominator exponents/supports give different finite-adelic right cosets: at each p at most one factor has nontrivial p-Cartan exponent, all others being integral there, so the exponent is preserved. If supports agree, compare the first chosen prime: later factors are integral there, so the product right coset determines the first choice from X_p. Remove that exact factor and proceed inductively. Thus all selections are distinguishable as right cosets even before the final γ; for a fixed selection distinct γ give distinct group elements.

All resulting heights are at most M₀∏ M_p, and submultiplicativity gives a reciprocal-square contribution at least the product of individual reciprocal-square weights. Therefore

    S₀ ∏_{p∈P} (1+S_p) ≤ C_H (1+log M₀ + Σ_{p∈P}log M_p).       (∗)

Taking F={I} gives a universal critical-mass constraint across primes. Finite-adelic density guarantees that every required local right coset has a representative in H, but does not bound its height.

Several consequences are worth isolating.

* Suppose for primes p_j there are at least ηp_j² distinct denominator-p_j cosets with H-representatives of height at most Cp_j, with fixed η,C>0. Then S_{p_j}≥η/C². Applying (∗) to the first n primes forces exponential growth in Σ log p_j. Consequently this is impossible for any sequence satisfying log p_n=exp(o(n)). This applies even to very sparse prime sequences as long as their logarithmic size is subexponential in sequence index.
* At a fixed finite set of r primes, take all chosen representatives with height≤R and define S_p(R) as the sum of reciprocal squares of their minimal heights. Then

      ∏_{p∈P} (1+S_p(R)) ≤ C_H (1+r log R).

  In particular S_p(R) S_q(R)=O_H(log R) for any two distinct primes. Positive lower logarithmic growth exponents of these critical masses have sum at most one. If one prime has S_p(R)≳log R for all sufficiently large R (for example, a positive density of exponent levels k with a fixed positive fraction of denominator-p^k cosets represented at height O(p^k)), then every other prime's total reciprocal-square coset mass must converge.
* More strongly include Γ's mass S₀(R). If this has a positive linear logarithmic lower limsup, then for any fixed finite prime collections and fixed representatives, let R→∞ in (∗) along that limsup; the products ∏(1+S_p) are bounded independently of the collection. Thus the sum of the total critical masses over all primes must converge. Mere divergence of Γ's critical Poincaré series is insufficient, because its growth may be arbitrarily sublogarithmic.

These are stronger joint constraints than a pointwise lower bound for representative height in each coset. The necessary missing step is a lower estimate on S_p(R) or Γ's critical mass, not just density or existence of elements at every denominator. No uniform such estimate follows from the established representation uniqueness. In particular, although divergence-type Γ with dense commensurator has critical exponent δ=1 by uniqueness of Patterson–Sullivan density and perfectness of H, that does not give a linear-log critical coset mass or lattice conclusion for an infinite-covolume Γ. The earlier growth-note α>1 criterion is an unverified extension of Wang counting results and is not used in this theorem.

## Maximal NIU overgroups, rational conjugation and exact extension criteria

Let S=SL₂(Q), and assume H≤S is the rational Springer image with no nontrivial finite quotients, real dense and unbounded at every prime, with no nonidentity unipotent (NIU). Use the independently replayed Wang theorem: any overgroup of H containing a nonidentity unipotent is S. This is a conditional investigation of the sole remaining obstruction, not a proof that H is NIU.

### Commensurators and normalizers

If L is any NIU overgroup of H, then C=Comm_S(L) is NIU. Otherwise Wang gives C=S; for every s∈S, L∩sLs⁻¹ has finite index in L. The action on its finite left coset set, restricted to H, is trivial, since H has no finite quotients. Hence H⊂L∩sLs⁻¹ for every s, so L contains the S-normal closure of H. This closure is S: PSL₂(Q) is simple, H is noncentral, and S is perfect (a normal subgroup surjecting onto PSL₂(Q) has abelian quotient). Contradiction. In particular Comm(H)=N_S(H), since each finite-index subgroup of H is H itself.

More generally if K is any noncentral NIU subgroup normalized by H, then N_S(K) is NIU. Otherwise Wang makes that normalizer S; then K is a noncentral normal subgroup of S, impossible. H cannot normalize a noncentral finitely generated subgroup K of S: K is residually finite by Malcev and Aut(K) is residually finite (characteristic finite-index subgroups separate automorphisms of finitely generated residually finite groups). Thus the conjugation action of H on K would be trivial, and K must centralize the Zariski-dense H.

**One-sided extension:** if gHg⁻¹⊂H (or the reverse), the ascending union K=∪_{n≥0}g⁻ⁿHgⁿ (or the reverse) is NIU, contains H, and is normalized by g. Consequently ⟨H,g⟩⊂N_S(K) is NIU. The same applies if H∩gHg⁻¹ has finite index in H (or in gHg⁻¹), as one-sided inclusion follows. Consistently oriented commuting one-sided conjugators also work using a directed union. This is a genuine infinite-word certificate, not a finite word sweep. Similarly two conjugates of H with a common noncentral normal subgroup K generate an NIU subgroup by the normalizer criterion.

### Maximal overgroups and one-sided finite index

Zorn gives a maximal NIU overgroup M of H; chain unions preserve NIU. Every proper enlargement is S by Wang, so M is a maximal proper subgroup of S, contains −I (adjunction preserves NIU), and Comm_S(M)=N_S(M)=M. A conjugate of M is also maximal NIU, so one-sided inclusion between conjugates implies equality. The primitive coset action of PSL₂(Q) on S/M has every nonidentity unipotent fixed-point-free.

Let N be the subgroup generated by all subgroups of M having no finite quotients. It is characteristic in M, itself has no finite quotients, contains H, and is NIU. Hence M=N_S(N)=Comm_S(N) by maximality. Let P={g∈S:[M:M∩gMg⁻¹]<∞}; this is the usual one-sided commensurating semigroup. For g∈P, each no-finite-quotient subgroup A of M lies in gMg⁻¹ by the finite coset action. Thus g⁻¹Ag⊂M is again a no-finite-quotient subgroup and g⁻¹Ng⊂N. The ascending-union argument applied to N proves ⟨N,g⟩ NIU. In particular P contains no nonidentity unipotent. Its group of units is Comm(M)=M. If g∈P has g^k∈M for positive k, then g⁻¹=g^{k−1}g⁻ᵏ∈P, so g∈M. This does not force P=M: the associated finite-suborbit partial order on a primitive coset space need not be symmetric in an infinite primitive action. Nor does it prove that maximal M normalizes H.

For comparison, if H is normal in L≤S and has Springer uniqueness in every dimension, an irreducible finite-dimensional L-representation restricts isotypically to H: take a simple H-submodule, translate it by L, and use uniqueness in that dimension. Their sum is semisimple and spans the irreducible L-module. Each type Symⁿ(std_H) extends to L, so the representation of L is Symⁿ(std_L)⊗τ where τ is an irreducible representation of L/H on the multiplicity space. Thus uniqueness for H does not pass automatically to L. If L/H has only trivial finite-dimensional irreducibles, the property does pass, and conversely. Automorphisms of H are induced by rational conjugators: uniqueness in degree two gives a complex intertwiner, and the defining linear equations have rational coefficients and admit an invertible rational solution (nonzero determinant polynomial over an infinite field).

For a family of rational conjugates H_i of H with a connected overlap graph (edge if H_i∩H_j is Zariski-dense), ⟨H_i⟩ has no finite quotients and unique nontrivial irreducible representation of dimension two. Indeed any 2D restriction to H_i is trivial or irreducible: an upper triangular restriction has trivial diagonal by perfectness, then trivial upper entry by perfectness. Density of overlaps propagates the nontrivial restriction and forces all intertwiners to agree up to scalar. This property still does not preclude S, nor does it give uniqueness in all higher dimensions.

### Exact matching combination criterion

Write projective groups on P¹(Q). For any NIU subgroup L, if a rational line x has nontrivial projective stabilizer, every element of that stabilizer fixes a second common rational line y. Indeed a nonidentity semisimple rational matrix with one rational eigenline has two distinct rational eigenlines. The commutator of any two elements of the stabilizer is upper triangular with diagonal entries 1, hence identity by NIU. Thus all noncentral stabilizer elements share both eigenlines. The partner relation x↔y is well-defined, symmetric and L-equivariant; different unordered eigenpairs are disjoint. The remaining rational lines have free projective action.

If L has a projective involution, or the number of remaining regular orbits is even finite or infinite, extend the partner relation to an L-equivariant perfect matching J of P¹(Q). Pair two regular orbits by equivariant bijections, or use right multiplication by a fixed projective involution on each regular orbit. Any rational projective Möbius transformation preserving J is NIU: a nonidentity unipotent fixes exactly one rational line, but preserving the matching would force it to fix that line's partner as well. Thus a common invariant full matching is an exact sufficient criterion for adjoining arbitrary rational Möbius transformations while preserving NIU. For a maximal NIU M for which J exists, M is precisely the full determinant-one rational Möbius stabilizer of J. Conversely the only equivariant matching obstruction on the regular part is an odd finite number of orbits with no projective involution. A maximal M can therefore be studied via its invariant matching whenever that obstruction is absent.

This gives no new symmetry of J from real or local density. A rational matching need not have any regularity, so dense rational Möbius symmetry does not extend by continuity to all real Möbius transformations. The overlap of two different matchings likewise need not be controlled by local density. No contradiction to maximality has been proved.

### Literature boundary

Gelander–Glasner–Soifer, survey arXiv:1909.09361 (Theorem 1.8, Example 1.17, Theorem 3.17 and §5), gives many primitive actions and maximal core-free overgroups of finitely generated spacious Schottky groups. Its Schottky stabilizers are not candidates for the locally dense H. Shalom–Willis arXiv:0911.1966, Theorem 1.3, explicitly excludes SL₂ over Q; the newer Shalom–Venkataramana–Willis arXiv:2607.17078 also explicitly notes the SL₂(Z[1/p]) exclusion at Theorem 4. These results do not classify the hypothetical maximal dense NIU subgroup M.

Remaining gap: no argument forces a nontrivial one-sided conjugator, a larger matching stabilizer, or a noncentral normal overlap. Maximality alone provides a primitive action and rigid normalizer/commensurator constraints but does not produce the desired unipotent.

**Stronger result, without the matching parity exception.** Replace the matching involution by an arbitrary fixed-point-free bijection J of P¹(Q). On the nonfree lines use the canonical partner involution. On every regular orbit choose a basepoint and identify it equivariantly with the projective group acting by left multiplication; right multiplication by any fixed nonidentity member defines a fixed-point-free equivariant bijection there. Hence *every* nontrivial NIU projective subgroup admits such a commuting bijection J. Conversely every group commuting with such J is NIU, because a nonidentity unipotent's unique rational fixed line x would also force J(x)≠x to be fixed. Thus NIU is equivalent (for nontrivial projective subgroups) to containment in a rational Möbius centralizer of some fixed-point-free permutation, and *every* maximal NIU overgroup M is exactly such a centralizer. In particular arbitrary subgroup joins are NIU iff they admit a common commuting fixed-point-free bijection (provided their generated projective group is nontrivial). There is no parity or torsion condition for this stronger formulation. This is a permutation-theoretic reformulation, not a construction of a nontrivial extra rational Möbius symmetry.

If H is real dense, any such J has graph dense in P¹(R)×P¹(R): start with (x,Jx) with distinct coordinates and take its H-orbit, whose closure is the full ordered-distinct-pair orbit under PSL₂(R) and hence all of the product. Thus no continuous extension or algebraic graph is possible. In particular rational equivariance alone cannot justify a continuity argument or produce an extra rational symmetry.
