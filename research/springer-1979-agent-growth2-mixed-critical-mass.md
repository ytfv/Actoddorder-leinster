# Exponential commensurator-depth obstruction and uniform mixed critical mass

2026-12-30. This is additional necessary structure for the finite-adelically-discrete Springer NIU branch, not a proof of unipotent existence.

Use the setting of the complementary-depth note and the tree-recurrence note (commits 3c7bd91 and f2c2108). Work in determinant-one groups (finite central kernels do not affect any estimate). Let A=H∩SL₂(Z[1/S]) for a finite minimal infinite denominator support S, let p∈S, and let D_out(h) denote the denominator of h supported outside S. Thus A is Zariski dense and commensurated by H, is discrete in every G_p with p∈S, and its complementary adelic closure is exactly the integral compact K^S. The complementary index is exact:

I(h)=[A:A∩h⁻¹Ah]=D_out(h)²∏_{q|D_out(h)}(1+1/q).

Write ||·||_p for matrix max norm. The preceding convergence theorem gives

C_p=∑_{a∈A} ||a||_p⁻²<∞

for every p∈S.

## 1. Exponential, rather than polynomial, denominator escape

Fix r such that A∩K_p(r)={1}, where K_p(r) is principal congruence depth r. Choose a rank-two free subgroup B=<b₁,b₂>≤A. Such a subgroup exists because the discrete tree group A is virtually free and Zariski dense, hence not virtually cyclic. Put M=max_i log_p ||b_i||_p>0.

Let g∈H be noncentral and g∈K_p(N). Put J=A∩g⁻¹Ag and L=floor((N−r)/(4M)), assuming N≥r. A word of free B-length ≤L has p-norm ≤p^(ML), because matrix norm is submultiplicative and determinant-one inverse has the same norm.

Among the free ball W_L of cardinal 2·3^L−1, suppose Jx=Jy. Then c=xy⁻¹∈J, so [g,c]∈A. We have ||c||_p≤p^(2ML) and

||[g,c]−1||_p
 =||(gc−cg)g⁻¹c⁻¹||_p
 ≤||g−1||_p ||c||_p²
 ≤p^(4ML−N)≤p^(−r).

Hence [g,c]=1. The centralizer in SL₂(Q) of a noncentral g is abelian (the commuting matrix algebra of a nonscalar two-by-two matrix has basis 1,g). Its intersection with B is therefore cyclic or trivial.

For any particular J-coset that meets W_L, fix one member y. The map x→xy⁻¹ sends the W_L intersection injectively into that cyclic subgroup, within its B-word ball of radius 2L. There are at most 4L+1 such elements: every generator of a nontrivial cyclic subgroup of a free group has cyclically reduced length at least 1, so distinct powers in the ball have exponents between −2L and 2L. Thus

**I(g) ≥ (2·3^L−1)/(4L+1).**

In particular, since I(g)≤D_out(g)^3, there are constants c>0 and C≥1 depending only on the fixed A,p,B,r such that

**D_out(g) ≥ C⁻¹ exp(cN), for every noncentral g∈H∩K_p(N).**

For example one can take any c<log(3)/(12M), and absorb a finite initial interval. Using the sharper I≤D_out²(1+log D_out) improves the asymptotic coefficient to any c<log(3)/(8M). This strengthens the prior two-axis bound N=O(I) to N=O(log I), without bounding real height or other primes in S.

More intrinsically, let B_A(m)={a∈A:||a||_p≤p^m}. Repeat the coset argument with W_L replaced by B_A(m), for m=floor((N−r)/4). Within each J-coset, differences lie in A∩C(g) and have p-norm ≤p^(2m). In a split torus, the valuation homomorphism has cyclic image and compact kernel, whose intersection with the discrete A has bounded order (rational finite subgroups of SL₂ have order ≤6). Each such element has eigenvalue valuations between −2m and 2m because eigenvalues are bounded by matrix norm. Thus at most 6(4m+1) elements occur. In a nonsplit p-adic torus the whole torus is compact; the nonsemisimple centralizer also meets A in a finite group (its unipotent part has bounded cyclic powers). Consequently

**I(g) ≥ |B_A(m)|/[6(4m+1)].**

The first inequality is a concrete exponential lower bound since a fixed free subgroup gives exponential p-orbit growth. The second can be sharpened where the actual critical exponent of A is known. Convergence C_p only supplies an upper bound |B_A(m)|=o(p^(2m)); it cannot furnish the missing index upper bound.

## 2. Green-function uniformization of critical summability

The recurrence note proved C_p finite at the identity. In fact its constant controls *all translated cosets*, not merely the identity. Set T=T_p, o the standard vertex, Y=A\T; put y=h⁻¹o. Let G_Y be the Green function of simple random walk on the quotient graph, let bar denote projection to Y, and let s=|Stab_A(o)|. The exact Green kernel on T is p/(p−1)·p^(−d(v,w)). Projecting the walk to Y therefore gives

∑_{a∈A} ||ha||_p⁻²
 =∑_{a∈A} p^(−d(y,ao))
 =s(p−1)/p · G_Y(bar(y),bar(o)).

The Markov chain hitting identity gives

G_Y(bar(y),bar(o))=Pr_{bar(y)}(ever hit bar(o))·G_Y(bar(o),bar(o)).

This follows directly from strong Markov at the first hitting time, counting visits afterward, and is valid since the diagonal is finite by convergence. In particular,

**∑_{a∈A} ||ha||_p⁻² ≤ C_p, uniformly for every h∈G_p.**

Equality holds precisely when the quotient walk from bar(y) hits bar(o) almost surely. In particular equality holds for all h∈K_p (or for h⁻¹o∈Ao). This is stronger than a uniform pointwise bound on the count of a given sphere: it controls an entire weighted sum.

It does **not** say that the tails of this series are uniformly small as h ranges over the full group. Transience and the identity above only bound total mass; long delays before hitting a given orbit can defeat uniform summability in distance from a moving starting point. Therefore no uniform little-o in the moving center is claimed.

## 3. Mixed support mass and compact boxes

Write k=|S|, D_S(g)=∏_{p∈S}||g||_p. For arbitrary nonnegative weights α_p summing to one, Hölder's inequality applied to the preceding uniform sums gives

**∑_{a∈A} ∏_{p∈S} ||ha||_p^(−2α_p) ≤ ∏_{p∈S} C_p^(α_p).**

This is uniform in h∈∏_{p∈S}G_p, not just diagonal rational h. In particular α_p=1/k gives mixed critical mass

∑_{a∈A} D_S(ha)^(−2/k) ≤ C =∏ C_p^(1/k).

For rational h, the denominator factor D_S is integral. Thus every complementary coset hA has at most C R^(2/k) elements with D_S(ha)≤R. For each fixed coset this count is actually o(R^(2/k)), by convergence of the series (split into a finite initial subset and an arbitrarily small tail), but again no uniform little-o is asserted.

Since complementary density identifies H/A with G^S/K^S, its number of cosets with D_out≤T is O(T³); the exact denominator-d count is d²∏_{q|d}(1+1/q), restricted to d coprime to S. Therefore, with no archimedean size assumption,

**#{h∈H : D_out(h)≤T, D_S(h)≤R} ≪_{A,S} T³ R^(2/k).**

More precisely, the weighted sum over the whole H obeys

**∑_{h∈H} D_S(h)^(−2/k) D_out(h)^(−s)<∞ for every s>3**, 

by summing the coset bound over the complementary arithmetic count. (Equally, one may retain all individual p-weights.)

The critical exponent 2/k comes from combining simultaneous p-discrete summability by Hölder. It improves estimates involving the total minimal-support denominator, and requires neither an archimedean radius nor the NIU height count. It does not force a lower growth exponent in any of these boxes.

## 4. What remains missing

The index lower bound excludes deep p-congruence approximation at subexponential complementary cost. The mixed mass bound excludes any proposed mechanism giving more than T³ R^(2/k) elements in the corresponding rectangular denominator boxes, and excludes even critical growth R^(2/k) inside one fixed complementary coset.

Neither local density nor the all-degree uniqueness condition has been shown to yield such a lower growth estimate. The complementary coset surjection does not bound the minimal-support heights of representatives, and p-density does not control their complementary denominator. The exact index formula and new logarithmic depth bound point in the same direction (large escape), rather than contradictory directions. A needed transfer principle would bound complementary cost from above for sufficiently many p-small elements, or force divergence of the critical orbital series for A. No such principle is supplied here.

No claim is made to settle NIU or Springer; the verified one-unipotent arithmeticity bridge is unaffected.
