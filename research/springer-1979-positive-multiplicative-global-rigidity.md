# Global sign-preserving multiplicative Pluecker twists are projectively standard

Status: exact unconditional obstruction to a restricted global determinant-deformation ansatz. Unlike the six-ray modulus-power result, no archimedean power-growth assumption is made. It is not a finite-stage pinning theorem for arbitrary sign-preserving functions.

Let H <= SL2(Q) be real dense and perfect. Let v be a nonzero rational column vector. Suppose phi:Q* -> R* is multiplicative and sign-preserving (phi(q)>0 for q>0, phi(-1)=-1), extended by 0 at zero. Suppose the complete actual H determinant table

   K(x,y)=phi(det(xv,yv))

satisfies all rank-two Pluecker relations. Then its reconstructed representation H -> SL2(R) is conjugate to the natural one. In particular no positive-real multiplicative twist, even with arbitrarily wild/unbounded prime magnitudes, produces a global nonstandard trace witness.

## 1. Exact order embedding

Use three actual orbit rays as affine infinity, zero and unit anchors, as in fc968b09. The natural affine coordinates S form a dense subset of R, and the reconstructed ones give f:S->R with

   f(t)=phi(t),  f(t)-f(s)=phi(t-s).

Odd sign-preservation therefore makes f strictly increasing. Both the natural and reconstructed projective actions preserve the orbit lines, and f intertwines them: for any h in H and t in S for which ht is finite, the projective image of f(t) under the reconstructed matrix is f(ht). The infinity ray has the prescribed image infinity. Reconstruction uses real brackets, so all matrices can be taken in SL2(R).

## 2. Continuity of the projective representation, despite possible jumps of f

For x in R define left and right limits from S,

   L(x)=sup{f(s): s in S,s<x},
   R(x)=inf{f(s): s in S,s>x}.

These are finite by monotonicity and density, and L(x)<=R(x). For x<y, choose two distinct s,t in S between them; then R(x)<=f(s)<f(t)<=L(y). Hence if L<R at two distinct points, their open jump intervals are disjoint. Each jump interval contains a rational number, so there are at most countably many discontinuity points. At every other point x write F(x)=L(x)=R(x). For any s_j in S tending to x, the squeeze by fixed s_-<x<s_+ in S proves f(s_j)->F(x). Values of F at distinct continuity points are distinct.

Write the natural action in normalized affine coordinates, and let rho projectively act on reconstructed coordinates. If h_j in H tends to I in SL2(R), choose three distinct finite continuity points x1,x2,x3. For each x_i choose s_ij in S tending to x_i. Then h_j s_ij -> x_i; the coordinates remain finite for all sufficiently large j, and belong to S. Thus the ordered triples f(s_ij) and f(h_j s_ij) converge to the SAME ordered triple of distinct finite numbers. The projective matrix mapping an ordered triple of distinct real projective points to another depends continuously on both triples (explicitly normalize each to infinity, zero, unit). Since rho(h_j) maps these triples, rho(h_j)->I in PSL2(R).

Consequently the projective representation extends continuously from real-dense H to the ambient SL2(R). To see this without an extra algebraic theorem, approximate g by h_j in H. For large j,k, h_j^-1 h_k is close to I, so rho(h_j)^-1 rho(h_k) is close to I; eventually the images lie in a translate of a compact neighborhood in PSL2(R). A convergent subsequence and the Cauchy property yield a unique limit. Interleaving approximating sequences proves independence of approximation; multiplication, inversion and continuity follow from the same construction. The extension respects multiplication and is continuous. For any g in the ambient group and finite continuity points x and gx, approximate g by h_j and x by s_j in S. Then

   rho(g) F(x) = F(gx)

in RP1 by the squeeze and continuity.

## 3. Elementary proof the extended map is standard

In the chosen natural affine coordinates let T_b be the translation x->x+b (represented by determinant-one real matrices), and let D be the dilation x->4x. They satisfy D T_1 D^-1 = T_1^4.

The projective element rho(T_1) has infinite order: choose a real x such that all x+n (n integer) are continuity points (avoid the countable union of integer translates of the jump set). Then rho(T_1)^n F(x)=F(x+n) are all distinct. On the other hand rho(T_1) is conjugate to its fourth power. A real hyperbolic projective matrix cannot have this property since its eigenvalue magnitude ratio differs from its fourth power. An elliptic real projective element conjugate to its fourth power has eigenangle theta satisfying 4 theta = +/- theta modulo pi (allow both projective signs), so has finite order. Thus the nontrivial infinite-order element rho(T_1) must be parabolic.

Conjugate the reconstructed projective coordinates so its unique fixed point becomes infinity. Every rho(T_b) commutes with rho(T_1), hence preserves that unique point; a matrix fixing infinity has affine form z->a z+c, and commutation with a nonzero translation forces a=1. Thus after conjugation these elements act by translations z->z+k(b), with k continuous and additive, so k(b)=k b for a fixed nonzero k.

Write F'(x) for the corresponding transformed F(x) at continuity points. No such F'(x) equals infinity: if one did, translation by b=y-x between any continuity points would give F'(y)=infinity, contradicting injectivity. Therefore for any two continuity points x,y,

   F'(y)=F'(x)+k(y-x).

This makes F' affine on the dense set of continuity points, and F is the restriction of one projective linear map P. At any finite s in S, squeeze its f(s) between values at nearby continuity points. The resulting P has no pole at finite s: f and its monotone bounds are finite locally. Hence f(s)=P(s). The same monotonicity shows no finite pole anywhere on the real line. The infinity value also agrees: a nonconstant affine order map on the real line has the projective infinity limit, and the prescribed f on the infinity anchor equals infinity. Alternatively apply equivariance at any actual group element sending a finite orbit ray to the infinity anchor, once the finite coordinate formula has been established on the dense finite domain.

Now rho(h) and P h P^-1 agree on infinitely many distinct orbit points for every h in H, hence are identical projective matrices. At determinant-one matrix level the reconstructed representation differs from the conjugated natural representation by a homomorphism H->{+1,-1}. Perfectness kills this sign homomorphism. This proves equality of all traces.

## 4. Limitation

No archimedean boundedness or power law is needed for this global proof. The decisive new input is sign-preservation of the entire multiplicative map, which makes the normalized orbit order monotone. Complex-valued phase twists, or real multiplicative maps taking negative values on some positive rationals, are not covered. Also, the proof uses the entire dense orbit and continuity of real Lie groups; finite tables impose only finitely many inequalities and can admit infinitesimal order-preserving deformations. It therefore does not prove that a finite-stage positive twist with varying parameters cannot produce arbitrarily small nonstandard trace deviations. The arbitrary wild all-relator deformation and full Springer gap remain open.
