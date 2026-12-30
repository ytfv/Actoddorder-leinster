# Exact mixed-word deformation with a moving rational group element

**Status:** Positive finite-pattern construction for an actual hypothetical H; NOT the fixed-core global deformation or NIU theorem.

Let H≤SL₂(Q) be Zariski dense and choose a finitely generated Zariski-dense H₀≤H. Strong approximation for SL₂ gives simultaneous surjectivity of H₀ onto SL₂(Z/q²) at any finite set of sufficiently good, distinct primes q (exclude its fixed denominator primes and finite exceptional set). Fix an arbitrary finite list of words w_i(X) with coefficients in H, in a variable X∈SL₂. In particular the fixed coefficients can be any specified trace-pinning core, and the words may contain arbitrary interleaved positive and negative powers of X and fixed coefficients. Define
\[
P_{ij}(X,v)=\det(w_i(X)v,w_j(X)v),\qquad
(X,v)\in V=SL_2\times\mathbb A^2.
\]

**Theorem.** There are h∈H₀ and v∈Z², v≠0, such that all the nonidentically-zero P_ij(h,v) are nonzero, and for each sufficiently nearby X'∈SL₂(C) there is an odd multiplicative map φ:Q×→C× with
\[
\phi(P_{ij}(h,v))=P_{ij}(X',v)
\]
for every nonzero bracket. Extend φ(0)=0; then the equality holds also for identically zero brackets. The map can be chosen to fix every member of a preassigned finite subset of Q× (including all fixed-coefficient entries and any finite rational scalars). If tr X is appended to the list of regular functions, it can also satisfy φ(tr h)=tr X'. This realizes all mixed Plucker equations on the actual finite word orbit, simultaneously and exactly. The same holds formally with X' a C[[ε]]-valued matrix specializing to h.

**Proof.** The coordinate ring R=Q[a,b,c,d,v₁,v₂]/(ad−bc−1) is a UFD with units Q×: localization at a is a Laurent polynomial ring and (a) is prime, since R/(a)≅Q[b,b⁻¹,d,v₁,v₂]; Nagata's criterion gives factoriality. Units of R embed in the Laurent localization's units Q×a^Z and only exponent zero survives. Fixed-coefficient group word entries are regular, as inverse on SL₂ is adjugate. Factor all nonzero regular functions under consideration:
\[
P_j=c_j\prod_{\ell=1}^s f_\ell^{e_{j\ell}}
\]
with irreducibles f_l pairwise nonassociate, c_j rational nonzero. Include tr X if requested (a nonconstant function). Collect c_j, the finitely many coefficient denominators, and preassigned finite rational scalars in a finite prime support T.

For each l, select a geometric smooth point on an irreducible geometric component of the divisor f_l=0 avoiding all other divisors. Such a point exists: characteristic zero gives geometric reducedness, and distinct Q-irreducible polynomials cannot share a geometric component because their geometric component sets are Galois-stable, each transitive. The ambient SL₂×A² is smooth. At a point away from other components the differential of f_l is nonzero. Take a point over a number field, with the nonzero differential and the other nonvanishing functions recorded there. Infinitely many rational primes split completely in the Galois closure of that field, and outside finitely many bad reduction primes this yields a smooth F_q point of f_l=0 with all other f_j≠0 and rank(df_l)=1 on ambient tangent space. This is the ordinary split-prime Chebotarev argument, applied separately to each finite divisor. Choose such q_l pairwise distinct, outside T and H₀'s strong-approximation exceptions.

Smoothness lifts the point mod q_l² in SL₂×A². Changing the lift by q_l times a tangent vector changes f_l/q_l mod q_l by the nonzero differential; choose lift with f_l≠0 mod q_l². The others are units. Simultaneous strong approximation for h and ordinary CRT for v now realize the chosen lifts, giving
\[
v_{q_l}(f_l(h,v))=1,\quad
v_{q_l}(f_j(h,v))=0\quad (j\ne l).
\]
These congruences imply all evaluations are nonzero, and v≠0 can be ensured by an irrelevant CRT choice; the trace function can also be included for nonzero trace. Hence their multiplicative classes are independent modulo Q× supported on T. More strongly each q_l is a pivot enabling assignment of any desired unit factor multiplier without changing any other factor. For X' close to h all f_l(X',v) remain nonzero. Define on the primes q_l
\[
\phi(q_l)=q_l\cdot f_l(X',v)/f_l(h,v),
\]
on all other positive primes set φ(p)=p, and φ(−1)=−1. Extend multiplicatively to Q×. Private valuations immediately give φ(f_l(h,v))=f_l(X',v), while constants and all requested rational scalars are fixed. Thus every factorization, determinant and Plucker equation on this finite orbit is transported exactly. For X'∈SL₂(C[[ε]]) with X'(0)=h the same formulas give units, no extension property required.

## Scope and exact obstruction

This removes the restriction of previous cyclic-union work to freely selected g_i and bounded cyclic differences: **the fixed coefficient words are completely arbitrary**, and their multiplication identities as algebraic words in X are preserved. For example one can take every prefix of every relator involving fixed core plus a new formal free generator X, provided the relator is an identity in the generic X. Fixed core entries themselves remain unchanged.

However h is selected *after* the finite pattern. If a relator holds at the selected h but is not a generic-X identity, it is not guaranteed to be preserved by X'. Indeed we may append that relation's nonzero coordinate functions to the private-prime list to ensure it does not hold at h, if the list of such forbidden relations is finite. This is just generic freedom, not flexibility of the actual whole H presentation.

A fixed trace t=tr h cannot be chosen once and then carried through arbitrary finite pinning patterns by this argument: later private primes and residue constraints can change h and t. Nor does the dominant-word approximation make a rational equality. Taking ultraproducts produces a moving generic h, not a deformation of a fixed actual H element. Requiring h to lie in a fixed finite trace-pinned subgroup while keeping all its actual multiplication relations defeats this theorem's deformation exactly where non-generic relations are present. A mechanism for **including all actual relations of the chosen h in cofinal fixed patterns while preserving its nonzero trace derivative** remains necessary. No unipotent or determinant-zero identity has been proved.
