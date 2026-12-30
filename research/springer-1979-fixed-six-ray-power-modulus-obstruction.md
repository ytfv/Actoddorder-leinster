# Fixed six-ray obstruction to multiplicative Pluecker modulus-power deformations

Status: exact finite and global restriction on a determinant-deformation route; no theorem excluding arbitrary wild multiplicative deformations and no Springer proof.

Let v be a nonzero rational column vector and X a set of actual labels in a real-dense subgroup H of SL2(Q). Write d(x,y)=det(xv,yv). Let phi:Q* -> C* be an odd multiplicative map, extended by phi(0)=0. Consider K(x,y)=phi(d(x,y)), with the full rank-two Pluecker relations on a finite or infinite actual table. The construction below applies to all such tables, regardless of repeated-generator relations. Assume for some real c that

    |phi(q)| = |q|^c   (q in Q*).

This includes complex powers/characters with unitary phases for c=1, and excludes all other exponents with one fixed finite panel. It is not assumed that phi is continuous, additive, or a field embedding.

## 1. Exact affine distances from rank-two identities

Choose three actual labels i,o,u whose natural rational rays are distinct. For x off the infinity ray i, define

    t(x) = d(o,x)d(i,u) / (d(i,x)d(o,u)),
    f(x) = K(o,x)K(i,u) / (K(i,x)K(o,u)).

Then t(o)=0, t(u)=1, and f(x)=phi(t(x)); denominators are nonzero. The alternating rank-two identity gives

    t(x)-t(y) = d(i,u)d(o,i)d(x,y) /
                 (d(o,u)d(i,x)d(i,y)).

The identical formula holds for differences of f with K in place of d. Multiplicativity consequently proves the exact identity

    f(x)-f(y)=phi(t(x)-t(y)).

Thus one has

    |f(x)-f(y)| = |t(x)-t(y)|^c

for distinct finite rational rays. No approximation or sign selection enters this argument; equality of zero brackets also gives well-defined f on distinct-ray classes.

The natural projective orbit of v under H is dense in RP1, since H is real dense and SL2(R) acts transitively on lines. Hence its affine coordinates away from i are dense in R.

## 2. Four finite rays already exclude every 0 <= c < 1

For alpha=2c with 0<alpha<2, there is a constant C_alpha>0 such that

    |x|^alpha=C_alpha integral_0^infty (1-cos(tx)) t^(-1-alpha) dt.

This follows by substitution for x!=0, and the integral near 0 and infinity converges since 0<alpha<2. For distinct real t_1,...,t_n and nonzero real a=(a_i) with sum a_i=0, summing this identity gives

    sum_{ij} a_i a_j |t_i-t_j|^alpha
      = -C_alpha integral_0^infty |sum_i a_i exp(i t t_i)|^2 t^(-1-alpha) dt
      < 0.

Strictness follows because the exponential polynomial cannot vanish identically unless all a_i=0: its first n derivatives at t=0 give an invertible Vandermonde system on the distinct t_i. The integral is finite by sum a_i=0 and the stated exponent range.

If z_i=f(t_i) were complex-plane points with these squared distances, then

    sum_{ij} a_i a_j |z_i-z_j|^2 = -2 |sum_i a_i z_i|^2.

For n>=4 there is a nonzero real a satisfying sum a_i=0 and sum a_i z_i=0, by three real linear constraints on >=4 unknowns. This contradicts strict negativity. At c=0, the off-diagonal squared-distance matrix is all ones and diagonal zero, so its quadratic form on sum-zero vectors is -sum a_i^2, again strict. Equivalently four pairwise equidistant points cannot lie in C.

For c>1, any three ordered finite t give a contradiction via the ordinary triangle inequality, since (b+a)^c>b^c+a^c for positive gaps a,b.

## 3. Add one finite ray to exclude all c<0 uniformly

Fix four distinct finite rays, including coordinates 0,1. The zero-diagonal matrix with off-diagonal entries |t_i-t_j|^(2c) is continuous in c. At c=0 its form on the unit sphere of the sum-zero hyperplane is identically -1. By compactness, choose delta>0 so it is still negative definite there for -delta<=c<=0. This rules those c out as in section 2.

Using density, choose one additional finite ray with coordinate 0<t<1/2 sufficiently small that

    t^(-delta) - (1-t)^(-delta) > 1.

For a=-c>=delta the function t^(-a)-(1-t)^(-a) is increasing in a: if A=1/t>B=1/(1-t)>1, then A^a log A > B^a log B. Hence for all c<=-delta, the f distances violate the triangle inequality for coordinates 0,t,1:

    |f(t)-f(0)| = t^c > (1-t)^c + 1
                                 = |f(t)-f(1)| + |f(1)-f(0)|.

Therefore this ONE fixed table of six rays (one infinity, four finite including 0,1, and the extra small positive coordinate) excludes ALL c!=1, no exponent bound required.

The same six fixed group labels can be chosen uniformly for moving base columns whose real projective direction tends to a limit. Choose the above panel at the limit ray using H real density. For sufficiently late bases all six natural rays remain distinct, their affine coordinates converge to the chosen ones, the negative-definite form for c in [-delta,0] persists uniformly (decrease delta if desired before fixing the extra small coordinate), and the strict triangle inequality violation at -delta persists. The 0<c<1 and c>1 arguments need no uniform gap. Thus this obstruction is also uniform for v_n=(1,n) and exponents varying with n.

## 4. At c=1 the Pluecker deformation is only row-factor scaling and a sign twist

For any finite coordinate t, |f(t)|=|t| and |f(t)-1|=|t-1| because f(0)=0, f(1)=1. Subtraction of the two squared equalities gives Re f(t)=t; the first equality then gives Im f(t)=0. Thus f(t)=t, without needing continuity and even for a sparse finite table.

Choose reconstructed rank-two vectors w_x for K. This reconstruction is elementary: use a nonzero anchor bracket K(i,o) to express every vector in the anchor basis by the two anchor determinants, with prescribed determinant K(i,o). The full quadruple identity ensures their pairwise determinants are precisely K. In particular vectors are nonzero since each label has some nonzero bracket. The affine equality just proved, together with the infinity class, identifies all projective lines of w_x with those of x v under a single fixed invertible linear matrix T (the projective map taking the three distinct natural anchor rays to the reconstructed anchor rays). Thus

    w_x=s_x T x v,    s_x in C*;
    K(x,y)=det(T) s_x s_y d(x,y).

On the full actual H table, translation invariance of both K and d follows immediately from relative labels and determinant one. For each g in H and x,y with distinct natural rays it yields

    (s_(gx)/s_x)(s_(gy)/s_y)=1.

Three distinct rays force the ratio to be a single epsilon(g) in {+1,-1}, independent of x; every other x can be paired with anchors in distinct rays. Since the ratios telescope under multiplication, epsilon is a homomorphism H -> {+1,-1}. The reconstructed representation consequently is

    rho(g)=epsilon(g) T g T^-1

by its action on two independent w_x. Perfectness kills epsilon identically, giving exactly natural traces.

The identical sign argument applies in finite complete multiplication-path tables containing the common three anchors and all necessary translates: each reconstructed generator matrix is natural times a sign because it must map all three projective anchor rays to their natural translated rays in the same projective identification. The determinant-one condition fixes the scalar to a sign. Actual matrix relations require the signs to satisfy their abelianized constraints. For a fixed old h in perfect H, include a finite commutator decomposition of h and its actual defining paths; this forces epsilon(h)=1 in every such table. Hence even allowing varying c across finite stages, modulus-power twists cannot supply a fixed nonstandard trace witness once these fixed finite panels and paths are included.

## 5. Scope

This provides an exact, small, fixed all-relation-compatible obstruction to an entire family of determinant maps. Wild multiplicative maps with magnitudes not given by a single archimedean power can still satisfy particular finite local polygons. Nothing here proves that their full mixed rank-two constraints force a power modulus or a sign twist, nor does the exact tower obstruction follow. The arbitrary finite-relator compatibility remains unresolved.