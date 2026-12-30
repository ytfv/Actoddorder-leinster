# Same-trace power commutator: exact arithmetic exclusions and two-parameter finiteness

Status: new arithmetic theorems, not a forcing relation from H. Let A,B∈SL₂Q have equal trace t. Fricke identity for commutator trace ±P_k(t), where P_k(λ+λ⁻¹)=λ^k+λ⁻k, implies
    z²−t² z+2t²−2∓P_k(t)=0, z=tr(AB),
hence necessary square discriminant
    D_k^±(t)=t⁴−8t²+8±4P_k(t).
Changing signs of the two inputs does not affect commutator, so projective equal-trace version handled by ± signs (even degree insensitive to input sign, odd sign swaps).

## 1. Exact rank-zero k=4, both signs

For positive sign D₄=(t²−4)(5t²−4). Set u=t/2,v=sqrt(D₄)/4, so v²=(u²−1)(5u²−1). If u≠1 put z=(u+1)/(u−1), Y=v/(u−1)²; direct substitution yields
    Y²=z³+3z²+z.
Shift z=X−1 gives E:y²=X³−2X+1, [LMFDB 40.a3 / 40a3](https://www.lmfdb.org/EllipticCurve/Q/40/a/3), verified rank 0 and Mordell–Weil Z/4.

Independent standard 2-isogeny descent: for E in z coordinates, isogenous E':y²=x³−6x²+5x. The descent images α(E)⊂{±1} (squareclass x divides b=1), both realized by identity and (−1,1). For E', α(E')⊂{±1,±5}; x<0 gives negative RHS so only positive 1,5, both realized by identity and (0,0), whose descent image is b'=5. Rank formula 2^r=|α(E)||α(E')|/4 gives rank0. Good reductions #E(F3)=4,#E(F7)=12,#E(F11)=8; prime-to-prime torsion injections bound torsion by4 (in particular eliminate 3-primary via11), and explicit (−1,±1) double to (0,0), giving all points. Transform back: u=1 separately, z=0 gives u=−1, z=−1 gives u=0. Thus t∈{−2,0,2}; positive commutator trace P₄(t)=2, so NIU group commutator identity. Even ambient rational pair commutes: trace ±2 input unipotents (after signs) share line from Fricke product trace2, and trace0 input nonsplit eigenlines shared by reducibility (comm trace2) imply both lines shared by rationality.

Negative sign D₄=t²(8−3t²). For t≠0, rational square implies 3t²+s²=8; clear denominators to primitive integers 3a²+b²=8c², mod3 gives 3|b,c, then 3|a, contradiction. For t=0, Fricke gives tr A=tr B=tr AB=0. Thus A²=B²=(AB)²=−I, so AB=−BA, impossible over R (conjugate A standard complex structure; any real anticommuting B has square nonnegative scalar). Negative sign has no rational pair.

## 2. Negative k=2 rank-zero exclusion

D₂⁻=t⁴−12t²+16. For t≠0, let y²=D₂⁻, u=(y+4)/t², so (u²−1)t²=8u−12=x. Then Y=8x/t gives Y²=x(x+4)(x+20). Scale x=4X,Y=8Z, E:Z²=X(X+1)(X+5). Its 2-isogenous curve E':y²=x³−12x²+16x. α(E)={±1,±5} via rational 2-torsion. α(E')⊂{±1,±2}, only positive since x<0 gives negative cubic. Squareclass2 would require homogeneous descent N²=2(M⁴−6M²e²+4e⁴) with coprime M,e. If M odd, RHS mod8 either2 or6, impossible. If M even,e odd, RHS mod16=8 impossible. Thus α(E')={1}, rank0 by formula. #E(F3)=#E(F7)=4, so torsion exactly rational 2-torsion. Therefore Z=0, but Z=4X/t implies X=0 and u=3/2, contradicting (u²−1)t²=0 for t≠0. Only t=0, then tr comm=2 and inputs commute by same rational nonsplit reducibility argument. Positive k2 already excluded in NIU by construct3: D₂⁺=t²(t²−4); for non-torsion rational t with square discr must split, offdiag product −1 forces shared single rational fixed line with conjugate A, yielding nontrivial unipotent. For nonsplit infinite-order t, D₂⁺ itself nonsquare (t²−4 nonsquare).

Together construct3 k1 theorem and these results exclude k=1,2,4 (both signs) as nonidentity projective commutator targets in NIU. None forces such relation to exist.

## 3. Fixed input trace classes: only finitely many target powers

Fix rational input traces x,y with Δ_xΔ_y=(x²−4)(y²−4)∉{0,16}. Fix infinite-order rational target trace t=λ+λ⁻¹ (λ not root of unity), choose μ²=λ, field K containing μ,i. Fricke discr for output ±P_k(t) is
    Δ_xΔ_y−8±4P_k(t).
Write W=μ^k+μ⁻k, so P_k(t)=W²−2. Positive sign square y₀² gives u=y₀−2W,v=y₀+2W with uv=C=Δ_xΔ_y−16 and v−u=4W. Negative sign gives u=y₀−2iW,v=y₀+2iW with uv=C'=Δ_xΔ_y and v−u=4iW. Choose finite S of K places including denominator primes of inputs, μ and constants and primes dividing C,C'. Then W,y₀ are S-integral (y₀² S-integral), u,v S-integral with nonzero fixed S-unit product hence S-units.

The resulting homogeneous four-term S-unit equation in μ^k,μ⁻k,u,v has finitely many nondegenerate projective solutions by [Evertse–Schlickewei–Schmidt, Annals 2002](https://annals.math.princeton.edu/2002/155-3/p04). Degenerate pair of μ terms cannot cancel (μ not root unity); u=v similarly impossible; any other pair cancellations force C=−16 (positive sign) or C'=16 (negative sign), both excluded by hypothesis. A proper vanishing three-term subsum would force remaining nonzero term zero. Thus finitely many projective solutions, and ratio μ^{2k} varies injectively, so only finitely many k.

For equal x=y=t infinite-order rational, Δ_t² cannot be0 or16 (latter gives t²=0 or8), so finiteness applies. More generally in NIU noncentral x,y the only exception Δ_xΔ_y=16 forces BOTH split: x²y²=4x²+4y², x,y nonzero, so Δ_x=4x²/y² and Δ_y=4y²/x². Thus any finite set of nonsplit input trace classes cannot give all powers of any fixed infinite-order element as **single commutators**. This does not extend to products of boundedly many conjugates.

## 4. Strong two-parameter finiteness for nonsplit real hyperbolic a

Let a∈SL₂Q real hyperbolic with irrational eigenvalue, L=|λ|>1, t=tr a, b denominator of t. For EVEN m≥2 put t_m=P_m(t), so denominator exactly b^m (Chebyshev monic, valuations at each denominator prime scale), and 0<t_m≤2L^m. For any k≥1 put P=P_(mk/2)(t)>0 rational, denominator b^(mk/2), P≥L^(mk/2). Then
    D_k^+(t_m)=4P²+C_m, C_m=t_m⁴−8t_m²,
    D_k^−(t_m)=(t_m²−4)²−4P².
Negative sign is real negative for all sufficiently large k uniformly in m because (t_m²−4)²≤16L^(4m), P²≥L^(mk), L>1.

For positive sign and k≥4, suppose y²=4P²+C_m rational square, choose y≥0, u=y−2P, v=y+2P. Neither zero (C_m nonzero rational; infinite-order hyperbolic t_m not 0 or sqrt8). Then
    |v| ≤ C L^(mk/2), |v|≥2 L^(mk/2),
    |u|=|C_m|/|v| ≤ C L^(4m−mk/2),
with C independent of k,m (since k≥4). Put U=b^(mk/2)u, V=b^(mk/2)v. These are nonzero integers because scaled discriminant is integer square, and scaled P integral.

At every p|b, with d=v_p b, write t_m=A_m/b^m, gcd(A_m,b)=1. Then
    v_p(UV)=(k−4)m d
because C_m numerator A_m²(A_m²−8b^(2m)) coprime b. And
    V−U=4 b^(mk/2) P,
with scaled P unit at p, so min(v_p U,v_p V)≤v_p4. Partition b=b₁b₂ by assigning each prime power factor to U or V according to larger valuation, ties arbitrary. Hence
    b₁^((k−4)m)/4 ≤ |U| ≤ C (b/L)^(mk/2) L^(4m),
    b₂^((k−4)m)/4 ≤ |V| ≤ C (bL)^(mk/2).
Take logs and divide by m. If k unbounded over even m, one of finitely many partitions repeats; dividing by k forces
    log b₁ ≤ ½ log(b/L),  log b₂ ≤ ½ log(bL).
Sum equality since b₁ b₂=b, so both equal, implying L=b₂/b₁ rational. This contradicts nonsplit eigenvalue. Thus **k bounded uniformly over all even m** for both signs (finitely many small k excluded from estimates harmless).

For each fixed remaining k≥5, or k=3, use Siegel: u₀=λ^m is S-unit in fixed quadratic K=Q(λ); y²=D_k^±(u₀+u₀⁻¹) defines Laurent hyperelliptic curve, whose smooth projective model has genus≥1 because D_k has at least two simple roots distinct from ±2, each lifts to two simple distinct roots in u-variable. Proof of simple-root count in section5 below; k3 explicit factor D₃⁺=(t−2)(t³+6t²+4t−4), cubic discr1616 nonzero, no root ±2; negative reflected. The pair (u₀,y) is S-integral on the affine open u₀≠0 (D Laurent polynomial integral outside fixed S; y algebraic S-integral if square). Siegel gives finitely many m for each k. k1,2,4 already excluded for nonsplit hyperbolic t_m (positive k2 discr nonsquare; λ^m remains irrational since λ non-root unity and conjugate λ⁻¹ distinct).

Therefore **only finitely many even m have ANY k≥1, either sign, satisfying square Fricke discr at trace t_m**. In particular large even powers h of such a have no same-projective-trace commutator with trace class of h^k for any nonzero k, not merely bounded k.

Actual ZD rational H contains nonsplit real hyperbolic a: choose fg ZD core, strong approximation gives full reduction mod some good r≥5. Choose a₀ with irreducible characteristic polynomial mod r and nonzero trace mod r. Choose real hyperbolic b in same core (real ZD noncompact nonelementary). In b eigenbasis at least one diagonal entry of a₀ nonzero (trace nonzero), so trace of a₀ b^m unbounded for one sign of m. Multiples of reduction order of b keep residue of a₀, hence remain nonsplit. Choose large such m. This requires neither H finite generation nor single-prime support.

Hence a universal relation asserting **every** infinite-order element of H has some same-trace commutator power target is arithmetically impossible, even with unbounded exponent. The remaining group problem is forcing such a relation for one special element, not all.

## 5. Squareclass independence and finite-bound local exclusion

For k≥5 extremal points t_j=2cos(jπ/k), j=0,...,k give P_k=2(−1)^j. Base t⁴−8t²+8 ranges [−8,8] on interval [−2,2], equal only at 0 or ±2. Thus signs of D_k^± at extrema alternate strictly except possibly zeros at endpoints ±2 and internal center 0 (when even k, even polynomial, multiplicity at least2). Count intervals with strict sign changes; missing adjacent intervals at endpoint zeros accounted by one endpoint root each, missing two intervals at central zero by multiplicity≥2. Total lower-bound count equals degree k. So every other root simple and in (-2,2); for k≥5 at least two simple roots distinct from ±2 (even worst k=6 gives k−4=2; odd≥5 at most one endpoint zero, no central extremum). This proves genus claim in section4.

2-adic Newton polygon of D_k^± has lower segment (4,0)→(k,2): coefficient t⁴ odd, leading ±4, all other coefficients of degree>4 have valuation≥2. Hence k−4 roots with negative valuation −2/(k−4), nonintegral; these are simple (not 0,±2). Any common root of D_k^s and D_l^{s'} with k≠l would satisfy sP_k(t)=s'P_l(t), implying for t=λ+λ⁻¹ that λ^k=±λ^±l, root of unity, thus t integral. Opposite signs same k common roots satisfy P_k=0, monic integral roots again. Therefore each k≥5 sign polynomial has exclusive simple nonintegral irreducible factor. D₃⁺,D₃⁻ coprime to each other (P₃ roots 0,±sqrt3 not roots of base), each squareclass nontrivial. Consequently any finite collection of these polynomial squareclasses independent over Q(t), and over F_p(t) for all sufficiently large p (avoid finitely many resultants/discriminants/content primes of selected factors).

Weil multiplicative character bounds applied to expansion of ∏(1−Legendre(D_k^±(t))) give p/2^r+O_K(sqrt p) residues with all prescribed r discriminants nonsquares (exclude zeros). For any finite exponent bound K choose good p large, choose such residue avoiding torsion traces, and local p-density of H gives actual h with integral local trace in that residue. This is an alternative bounded-exponent exclusion for all h (one chosen h per bound), superseded for unbounded exponents by section4 but independent of Siegel.

**Remaining gap:** none of these precise arithmetic obstructions forces H to have a forbidden relation on the selected element. In fact single-trace commutator target k=1 cannot hold for any nonidentity even in ambient SL₂Q, so perfectness, uniform normal generation and abstract Springer counts cannot force it without genuinely NIU-specific reasoning (see companion group-theoretic boundary note).
