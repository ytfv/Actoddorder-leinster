# Trace-two product of conjugates: rational norm quadric and height barrier

Status: positive ambient rational construction and actual order-four structural lemma; no H-point forced. H is faithful rational unipotent-free Springer candidate. Let a,b∈H be nonsplit semisimple with distinct traces x,y (in particular independent quadratic eigenfields suffice). The target is g∈H with tr(a g b g⁻¹)=2; since x≠y, this product could not be identity and would be a forbidden unipotent.

## 1. Exact norm-form criterion and parametrization

For a nonzero rational vector e define
    q_a(e)=det(e,a e),   q_b(v)=det(v,b v).
These are anisotropic binary quadratic forms because no rational eigenline exists. For any chosen e₀≠0, identify Q² with K_a=Q[a]12 via z↦z(a)e₀. Then q_a(z(a)e₀)=d_a N_{K_a/Q}(z), where d_a=q_a(e₀), since z(a) commutes with a and determinant = norm. Similarly d_b=q_b(v₀).

The rational conjugator variety
    Y_ab={g∈SL₂Q: tr(a g b g⁻¹)=2}
is parametrized by projective quadric
    Q_ab: q_a(e)+q_b(v)=0   in P³.
For a rational point [e:v], both nonzero by anisotropy. Set
    g=[e,a⁻¹e] [v,bv]⁻¹.
Both frames invertible and their determinants equal (det(e,a⁻¹e)=−q_a(e)=q_b(v)); hence g∈SL₂Q. It sends v→e and bv→a⁻¹e, so a g b g⁻¹ fixes e, determinant1 hence trace2. It is nonidentity because tr b=y≠x. Conversely any g with trace2 gives unique fixed line Qe of nontrivial unipotent a g b g⁻¹; set v=g⁻¹e. Then those frame relations hold and determine g; common scaling irrelevant. Thus rational point correspondence is exact. Over any field where either binary form is split, restrict to open q_a(e)=−q_b(v)≠0 for the frame formula.

Equivalently,
    Y_ab(Q)≠∅ iff −d_a/d_b ∈ N(K_a*) N(K_b*).
This is also direct classification of SL₂ versus GL₂ conjugacy: same nonsplit trace gives GL₂ conjugacy, determinant ambiguity exactly norm group of centralizer. The quadric criterion proves local-global by Hasse–Minkowski (if locally isotropic everywhere, globally so; rational anisotropy of individual binary forms ensures suitable frame point). For independent quadratic fields this also follows [Pollio–Rapinchuk multinorm principle](https://arxiv.org/abs/1203.0359), but quadratic form suffices. At each place, if either field split or their nonsplit local extensions distinct, local product of norm groups full (distinct index2 subgroups). If both same nonsplit local field, ratio must lie in its norm group. At odd common inert unramified primes this is exactly parity of ratio valuation (can fail even if a,b both integral, due to different cyclic determinant classes). Thus independent global fields do not automatically make every local condition soluble.

A nonempty smooth rational quadric surface is rational by projection from a rational point, hence weak approximation on its nonempty open solution variety, for any finite set of places. This supplies ambient rational conjugators with arbitrary finite compatible local accuracy, but gives no H-point: H may avoid entire codimension-one surface.

## 2. Explicit witness and rational NIU avoidance model

Take companions
    a=[[22/7,−1],[1,0]], b=[[23/7,−1],[1,0]].
K_a=Q(sqrt2), eigenvalues (11±6sqrt2)/7, K_b=Q(sqrt37). Both cyclic determinants at e₁=1; −1 norm from Q(sqrt2) via 1+sqrt2. More explicitly
    e=(17/6,7/6)=((7a−5I)/6)e₁, q_a(e)=−1,
    g=[[17/6,−57/7],[7/6,−3]],
and det g=1. This g=[e,a⁻¹e][e₁,b e₁]⁻¹, since [e,a⁻¹e]=[[17/6,7/6],[7/6,5/6]]. Directly
    a g b g⁻¹=I+(1/7)e det(e,−)
nontrivial rational unipotent.

Conjugate b by SL₂(Z) matrix whose mod7 projective action places its two attracting/repelling residue balls away from a's (0,∞; choose 1,2). Both companions have p=7 depth1, and outside their repelling residue ball they strictly send into attracting ball and expand 7-adic vector norm by factor7; inverses likewise. Distinct four balls give p-adic Schottky freeness, discreteness and NIU for the conjugated pair. Ambient trace2 solution g adjusted by inverse of this b-conjugator remains. Add countably many further free generators with attracting/repelling subballs disjoint inside remaining directions by the earlier p-reserved construction, meeting all opens jointly real and finite away7. Result is actual rational NIU free group F, containing pair with nonempty rational Y_ab but Y_ab∩F empty. This is an exact obstruction to inferring variety intersection from joint local density on a cofinite set of places; F lacks density at reserve7 and no-finite-quotients condition.

Analogously choose companion a with arbitrarily large real trace from Q(sqrt2) norm-one powers and b with distinct real quadratic field, both cyclic determinants1. Their real attracting and repelling directions approach standard coordinate directions as traces large; conjugate b into disjoint intervals by fixed rational determinant1 map, get strict real ping-pong. Extend by prior real-reserved construction to jointly dense full finite adeles, real-discrete free NIU F. Again ambient Y_ab nonempty, no F-point. Thus even all finite adelic density alone does not force intersection. Full actual H remains unmodeled.

## 3. Exact rational height threshold for modular approximations

Fix actual H and nonsplit pair a,b with x≠y. Let F(g)=tr(a g b g⁻¹)−2. Since NIU, F(g)≠0 for every g∈H. Write primitive rational matrix g=M/d with integral entries M and common denominator d>0. Let C fixed integer clearing a,b denominators. Then
    C d² F(g)=C tr(a M b adj(M))−2C d²
is nonzero integer of absolute value at most C' H(g)², H primitive max of entries numerator and denominator. Thus if F(g) is congruent zero at good modulus L (g integral at its prime factors, C prime to L), the nonzero numerator divisible by L, forcing H(g)≥c L^(1/2). More generally v_p F(g)≥n gives same bound p^(n/2), product over chosen primes (if d not integral unit there, denominator only strengthens numerator divisibility).

If choose a good finitely generated ZD core, local smooth trace2 solutions and strong approximation allow solving congruence modulo large good moduli; superapprox expansion gives some word-length O(log L) and hence H(g)≤L^C for an unspecified C. To force zero by the above numerator bound would need strict exponent C<1/2 or more subtle cancellation. This is not supplied by expansion/density; 1/2 is critical for quadratic numerator and the prior O(T²) arithmetic height ceiling in NIU. Exact multiplication and norm-form geometry thus still leave reachability gap rather than solve via approximation.

## 4. Actual order-four structural supply of especial eigenfields

If H contains J with J²=−I (trace0), rationally GL₂-conjugate all H so J=[[0,−1],[1,0]]. For any g∈H,
    c=[J,g]=g^(−T)g⁻¹=(g gᵀ)⁻¹
is rational symmetric positive definite determinant1. Unless g commutes J it is real hyperbolic. Moreover J c J⁻¹=c⁻¹ (transpose-inverse for symmetric). For c=[[A,B],[B,D]], its discriminant
    Δ_c=(A−D)²+4B².
If square rational, we have a split element (target); otherwise B≠0 and −1 is a rational norm from Q(sqrtΔ_c), since Δ_c=r²+s² with s≠0 ⇒ N(r/s+sqrtΔ_c/s)=−1. Thus actual H then supplies real hyperbolic inverted tori whose eigenfields have this especial norm property.

Infinitely many independent such fields can be obtained if no split element: choose fg ZD core containing J. At any good prime r≡1 mod4 outside prior ramification, J split mod r² with eigenvalues square roots of −1. In a local diagonal basis prescribe g=[[1,1],[r/4,1+r/4]] mod r² det1. Since trace of [J,g] =2−(λ_J−λ_J⁻¹)² g₁₂g₂₁=2+4g₁₂g₂₁, it is 2+r mod r². Strong approximation mod r² realizes this in H. Thus new discriminant has v_r=1 independently of previous fields, and real positivity above applies. This uses actual strong approximation and order4, not an arbitrary ambient conjugator.

The subgroup D=< [J,g]:g∈H > is normal: g[J,h]g⁻¹=[J,g]⁻¹[J,gh]. It is noncentral and ZD. All stated symmetric generators have even denominator depth at inert odd p≡3 mod4: if g p-max-depth k>0, normalized p^k g rank1 mod p with at least one unit entry, so leading sum of entry squares is (r₁²+r₂²)(s₁²+s₂²) for rank-one factors, nonzero by anisotropy of binary sums of squares. Hence tr c=tr(ggᵀ) valuation exactly −2k. Products of such matrices can have odd depth (axis overlap), so no global parity character or boundedness deduced. If J absent the lemma says nothing.

**Remaining actual gap:** force H∩Y_ab nonempty for some compatible independent pair, or derive split/integral trace from the special symmetric commutator family without assuming order4 or exact conjugator access. Hasse–Minkowski, weak approximation and congruence expansion all stop at ambient/local points; full Springer uniqueness and perfectness have not bridged that exact orbit intersection.
