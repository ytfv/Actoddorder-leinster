# Full cyclic twist plus an actual independently variable mixed determinant

This is positive but restricted progress toward the projective Plücker route. It extends the primitive-divisor cyclic construction to permit arbitrary adjustment of one actual noncommuting orbit determinant while **all cyclic equations** remain satisfied. It does not yet enforce mixed cross-ratio relations.

Use the proved cyclic construction of a fixed h∈H with rational trace t=A/B, gcd(A,B)=1, B>0, and multiplicative independence of U_m(t) for all m≥2, obtained by prescribing good primitive divisors for m=2,…,30 and applying Bilu–Hanrot–Voutier thereafter. We may in addition choose |t|>2: keep all the finitely many primitive-rank congruences and multiply a chosen nonzero-trace element by powers of an appropriate real hyperbolic in their finite-index kernel in the Zariski-dense finitely generated seed; in the hyperbolic eigenbasis at least one diagonal coefficient of the starting element is nonzero, so one sign of large powers makes the real absolute trace large. Retain any additional local condition by taking the multiplier in a sufficiently small compact slice, when required. The trace need not be nonintegral for the present lemma. Put λ+λ⁻¹=t, U₀=0,U₁=1,U_{m+1}=tU_m−U_{m−1}; P_m=B^{m−1}U_m integral.

## 1. Infinitely many spare primitive primes

For odd prime r=2k+1 outside the discriminant and r>30,
```
U_r = (U_{k+1}−U_k)(U_{k+1}+U_k).
```
Clearing the common denominator B^k in the two factors gives P_{k+1}±BP_k. Consecutive P's are coprime and prime to B by the recurrence, so the two numerators are coprime up to 2. Their absolute values both grow beyond 1 because |t|>2. Every prime divisor of either numerator is primitive of rank r: no p|B; for p dividing the fixed discriminant the recurrence gives P_r≡r α^{r−1} so p=r, excluded; otherwise the ratio of distinct roots has exact order r in F_p or F_{p²} (r prime and not order one). For r>3 none can be 2. Thus at least two distinct primitive primes are available at every such prime rank.

More generally BHV applied to the Lehmer pair sqrt(Bλ),sqrt(B/λ), whose squares sum to A and whose product is B, yields a primitive divisor of λ-order m and another of order 2m for odd m>30, both rank m for λ²; the elementary prime-rank argument above suffices here.

Choose one primitive pivot q_m for each m≥2, pairwise distinct. At a large odd prime rank r choose two primitive primes p,q_r, leaving p spare and selecting the pivot so
```
v_p(U_r) log p ≤ v_{q_r}(U_r) log q_r.
```
In particular p and q_r are outside any prescribed finite bad-prime set for sufficiently large r (a fixed good prime has a fixed rank).

## 2. A log-bounded multiplicative freedom annihilating the entire cyclic sequence

Work on the rational valuation space V_Q=⊕_p Q e_p. There is a real linear functional ℓ with ℓ(e_p)=1, ℓ(ν(U_m))=0 for every m, and
```
|ℓ(e_q)| ≤ log(q)/log(p)  for every prime q.
```
To construct it, set ℓ(e_p)=1 and zero at all other nonpivots. Solve successively for ℓ(e_{q_m}) using cyclotomic coordinates C_m=∏_{d|m}U_d^{μ(m/d)} (equivalent to the U_m constraints). A pivot first enters at its rank m with positive valuation; later pivots do not divide earlier terms.

For a good odd prime q of rank s, LTE gives v_q(U_n)=0 unless s|n, in which case v_q(U_n)=v_q(U_s)+v_q(n/s). Möbius inversion shows q occurs in C_m only at m=s (the rank valuation) or m=s q^j, j≥1 (valuation one). All nonzero pivot weights consequently have ranks divisible by r; the earlier pivots are zero. At rank r the mass choice gives |ℓ(e_{q_r})|≤log(q_r)/log(p). At a later rank m any contributing earlier nonzero coordinate q divides m, has rank divisible by r, and q≠r (a good prime's order in F_q or F_{q²} here divides q±1, not q). Since r is prime, the product of these distinct q divides m/r. Induction gives the sum of their absolute contributions at most log(m/r)/log(p), and the pivot valuation is ≥1. A good primitive pivot satisfies m|q_m±1, so log(m/r)<log q_m. This proves the bound. All nonzero support beyond r is on good odd pivots, avoiding any bad-prime LTE issue. Finite-support rational inputs make ℓ well-defined without convergence assumptions.

Take the actual full cyclic multiplicative deformation φ₀(U_m(t))=U_m(τ) with τ different from t and all U_m(τ)≠0. Then
```
φ_s(x)=φ₀(x) exp(sℓ(ν(x))),   s∈C,
```
is still odd multiplicative and preserves every cyclic U_m value, for all s.

## 3. Actual noncommuting mixed determinant with arbitrary value

Choose r sufficiently large so p is a good strong-approximation prime of the fixed Zariski-dense finitely generated seed in H. Choose actual g∈H whose reduction at p has distinct split eigenlines and does not commute with h's reduction, and whose reduction at another good prime has nonsplit distinct eigenlines. Joint strong approximation supplies the prescribed residue pair (choose the auxiliary prime outside the finitely many denominators/bad primes). Then g is globally nonsplit with h,g noncommuting. The homogeneous determinant d_g(a,b)=det((a,b)ᵀ,g(a,b)ᵀ) is nonzero for every nonzero rational vector and has a simple projective root over F_p, taken in a finite slope chart. Hensel lift it to b/a=u∈Z_p.

For each e take an integer representative u_e mod p^e. The lattice Λ_e={(a,b)∈Z²:b≡u_e a mod p^e} has covolume p^e. Minkowski gives a nonzero v_e=(a_e,b_e)∈Λ_e with norm O(p^{e/2}), absolute constant. Clear a fixed denominator D of g (p∤D). The integer N_e=D d_g(v_e) is nonzero by global nonsplitting. It is divisible by p^e by the root congruence and homogeneity, and |N_e|≤C_g p^e by the norm bound and its quadratic degree. Thus
```
d_g(v_e)=p^e m_e / D,
```
where m_e run through a finite set of nonzero integers. In particular ℓ(ν(d_g(v_e)))=e+O_g(1) is nonzero for all sufficiently large e. This even gives an actual p-power progression of determinant values along a subsequence.

Fix such an e once and for all. Varying s above prescribes **any desired nonzero complex value** for φ_s(det(v_e,g v_e)), while every cyclic trace and cyclic determinant-ratio constraint for the fixed h (and its conjugates) stays intact. The cyclic representation may have the prescribed nonstandard trace τ throughout. The argument uses actual rational vectors and actual g∈H and does not rely on varying the trace witness or truncating its Lucas recursion.

## 4. Remaining mixed connections

One adjustable mixed weight is not a rank-two kernel on the union of the full cyclic orbit and g v. For example the very first extra connection requires
```
φ(D(h²v,gv)) = τ φ(D(hv,gv)) − φ(D(v,gv)).
```
The spare-prime variation may affect all three terms, and we have not proved that their exponents under ℓ differ in the way needed to solve even this extra connection, much less the arbitrary mixed quadruples associated to a group-index trace pinning table. Private-prime CRT for finite mixed differences must account for the recursive pivot corrections, not merely avoid finitely many U_m supports. The new bound controls one noncommuting determinant by geometry of numbers; simultaneous control would require stronger simultaneous small-height or rank estimates.

Thus the construction proves genuine additional multiplicative freedom after ALL cyclic constraints, but no actual mixed H representation or short determinant-zero collision. The full Springer gap remains open.
