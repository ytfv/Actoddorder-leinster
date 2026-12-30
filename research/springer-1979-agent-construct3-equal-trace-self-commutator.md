# Exact equal-trace self-commutator obstruction in SL₂(Q)

**Theorem.** If A,B∈SL₂(Q) satisfy tr A=tr B=tr([A,B])=t, then t=2. In particular, in a rational NIU subgroup no nonidentity projective element can be a commutator of two projective conjugates of itself. Perfectness or ordinary commutator width one does NOT imply such a self-conjugate equation.

## Fricke quartic and the rank-zero curve

Put z=tr(AB). The Fricke identity gives

 z²-t²z+2t²-t-2=0,

whose discriminant w²=(2z-t²)² is

 w²=t⁴-8t²+4t+8.

If t≠2, set u=1/(t-2), v=w u². Direct expansion gives

 v²=4u³+16u²+8u+1.

Set X=u+1, Y=(v-1)/2. Then (X,Y) is a rational affine point of

 E: Y²+Y=X³+X²-3X+1.

This is minimal elliptic curve 37b3 (LMFDB 37.b3, https://www.lmfdb.org/EllipticCurve/Q/37/b/3). The known rational points are exactly infinity,(1,0),(1,-1), hence X=1, contradicting u≠0. The database records exact Mordell-Weil group Z/3, but an independent proof of the rank and torsion is given next.

### Exact rank zero without relying on numerical L-values

For E's displayed integral model the Weierstrass invariants are

 Δ=37, c4=160, c6=-2008.

Thus reduction is good away from 37, and at 37 multiplicative (c4 unit). It is split because -c6≡10=11² mod37. The conductor is 37, the global root number +1 (split multiplicative and real local root numbers both -1), and modularity gives the weight-two L-series with Fourier coefficients a_n. Counting E(F₂) directly gives three points, so a₂=0, a₁=1.

The symmetric approximate functional equation at s=1 is exact:

 L(E,1)=2 Σ_(n≥1) (a_n/n) q^n,   q=exp(-2π/√37).

Hasse and the Euler-product coefficient recurrence give |a_n|≤d(n)√n≤2n (including the multiplicative bad prime). Since q<1/2 (π>3,√37<7 and exp(6/7)>2),

 L(E,1)≥2(q-2q³/(1-q))>0,

the last strict inequality being equivalent to (1-2q)(1+q)>0. Thus no numerical tail uncertainty arises. By modularity and Kolyvagin's rank-zero theorem, E(Q) has rank zero.

Direct counting also gives #E(F₃)=3. The prime-to-reduction-characteristic injection of torsion at these distinct good primes 2,3 bounds the torsion order by 3. The three known points O,(1,0),(1,-1) therefore exhaust E(Q). This proves the needed rational-point classification using standard deep theorems but elementary explicit nonvanishing and point counts.

## Projective interpretation

If A,B are projective conjugates of g, change scalar signs on A,B if necessary so both have trace t=tr g. Their commutator is unchanged. If their commutator is projectively conjugate to g, its trace is ±t. The positive case above forces t=2; the negative case follows by changing the trace variable to -t and multiplying both A,B by -I, forcing t=-2. In an NIU rational group such a g must be scalar (otherwise g or its square gives a nonidentity unipotent). Hence no nonidentity projective element is a commutator of two of its own projective conjugates.

The stronger equal-trace trace statement applies even when the matrices are not actually conjugate.

## Extension to the square: still impossible for an infinite-order projective self-power commutator in NIU

Now suppose tr A=tr B=t and tr([A,B])=±P₂(t)=±(t²-2).

**Positive sign.** The Fricke discriminant is t²(t²-4). For infinite-order elements in NIU, t≠0,±2; rationality forces t²-4 to be a rational square. Hence A has distinct rational reciprocal eigenvalues λ,λ^-1. Diagonalize it rationally and write B=[[a,b],[c,d]]. The exact commutator formula gives

 tr([A,B])-2=-(λ-λ^-1)²bc=t²-4=(λ-λ^-1)²,

so bc=-1 and det B=1 implies ad=0. Since trace t≠0, exactly one diagonal entry is zero. Consequently B maps one of the rational eigenlines of A to the other, but does not preserve their unordered pair. The two split elements A and BAB^-1 share exactly one eigenline; in a basis containing that line both triangularize, so their commutator is unipotent. It is nonidentity because their eigenline pairs differ and A is regular semisimple. Thus NIU impossible.

For completeness t=0 would give commutator trace -2, so under NIU [A,B]=-I, implying AB=-BA. But after rational conjugacy A=[[0,-1],[1,0]], any anticommuting B is symmetric traceless [[a,b],[b,-a]], of determinant -a²-b², impossible to equal one over Q. Traces ±2 already give scalar or unipotent.

**Negative sign.** The discriminant is t⁴-12t²+16. Set x=t/2,v=w/4, giving v²=x⁴-3x²+1. Map X=x²,Y=xv to

 E₂: Y²=X³-3X²+X.

This is an exact rank-zero curve (Cremona 80a2 after X-coordinate shift), but an elementary 2-isogeny descent verifies it without a database. For the standard descent on y²=x³+a x²+b x with rational 2-torsion (0,0), the squareclass map α sends a nonzero x-coordinate to its class, infinity to 1, and (0,0) to b; its image is supported on signed squarefree divisors of b. Here b=1, so the possibilities ±1 reduce to +1 because there are no negative real X with nonnegative RHS. The 2-isogenous curve is

 E₂': Y²=X³+6X²+5X=X(X+1)(X+5),

whose image is contained in {1,-1,5,-5}, and all four occur via infinity,(−1,0),(0,0),(−5,0). The standard rank formula 2^r=|α(E₂)||α(E₂')|/4 gives rank zero.

Counting #E₂(F₃)=#E₂(F₇)=4 bounds the torsion order by 4. The only nontrivial rational 2-torsion is (0,0). An order-four point doubling to it would have X²=1 by the duplication formula x(2P)=(X²-1)²/(4Y²), but neither X=1 nor X=-1 gives a real point. Thus E₂(Q)={O,(0,0)}. It follows x=0, t=0, not an infinite-order semisimple trace.

Consequently an infinite-order element of a rational NIU group cannot have its square projectively equal (or projectively conjugate) to a commutator of two conjugates of itself, whichever trace sign occurs.

## The trace strategy alone already fails for power three

There are rational determinant-one matrices

 A=[[-1/2,3/2],[3/2,-13/2]],
 B=[[-29/10,33/10],[33/10,-41/10]]

with equal trace t=-7 and product trace 38. Fricke gives tr([A,B])=-322=P₃(-7). Thus the necessary same-trace power-three equation has rational solutions and cannot by itself give the preceding rank-zero obstruction. This is not asserted to be an actual projective self-conjugate relation (only equal trace).

The general statement that a perfect H supplies the self-conjugate commutator relation, for even one nontrivial element, is unknown here and not assumed. The result is an exact restricted width-one arithmetic obstruction.

The companion Lean file Springer/SelfCommutatorArithmetic.lean verifies the elementary Fricke/discriminant substitution and final reduction with the rational-point classification of 37b3 as an explicit hypothesis, not an axiomatization of Kolyvagin. Its CI result is recorded separately after completion.
