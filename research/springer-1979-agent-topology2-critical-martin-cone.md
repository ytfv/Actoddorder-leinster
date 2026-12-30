# Critical Martin cone, finite-cover splitting, and exact finite-rank targets

We continue the critical-transience theorem of 4e41365 for the inside-p quotient A\T_p (and the complementary product counterpart 1ed3c00). The critical Green function converges, but this neither guarantees a small harmonic cone nor prevents one. This note identifies the precise finite-rank target, a finite-cover obstruction, and a large-cone theorem in the sparse branch.

Write ρ for the convergence norm of simple walk on A\T_p. It is unchanged by finite-index passage. For every B≤A of finite index, let V_B be the real span of all nonnegative ρ-harmonic functions on T_p invariant under B. These spaces embed under reverse inclusion of B and their directed union V_virt is an H-module by translation, because A is commensurated. Nonzero nonnegative eigenfunctions are strictly positive by irreducibility. On infinite locally finite quotients such functions exist at the critical spectral value: choose vertices y_n leaving every finite set and take a diagonal pointwise limit of normalized Martin kernels G_R(x,y_n)/G_R(o,y_n); path comparisons bound each ratio above and below, and local finiteness passes the eigen-equation at each fixed x since eventually x≠y_n.

## 1. Exact finite-rank sufficient criterion

**Proposition.** Every finite-dimensional H-invariant subspace W of V_virt consists of functions constant on each vertex type. In particular if ρ<1, no nonzero such W exists; the H-orbit span of every positive critical harmonic function is infinite-dimensional.

Proof. For a finite-dimensional space of functions, finitely many vertex evaluations separate the vectors: otherwise the intersection of all evaluation kernels would not be zero, and finite dimension allows taking a finite subintersection. The pointwise stabilizer in H of those finitely many vertices is open in the p-adic topology and fixes every element of W, since translated functions remain in W and agree on the separating evaluations. Thus the kernel of H→GL(W) is open in H and is normal. Its closure in the dense local PSL₂(Q_p) is open and normal (contains a local open neighborhood by density of H), hence is the full local group by topological simplicity. Since the kernel is closed within H (an open subgroup is closed), it equals H. H-invariant functions are constant on the two vertex types, because H acts transitively on each by local density. The eigen-equations ρ c₀=c₁, ρ c₁=c₀ force zero unless ρ=1; for positive functions at ρ=1 both constants agree.

Thus a uniform finite bound on dim V_B over all finite-index B would suffice to force ρ=1, since the directed union would then be finite-dimensional. It is not enough to prove finite-dimensionality of V_A, or even finite-dimensionality of every V_B separately. If ρ=1, a one-dimensional positive cone is compatible with critical transience (example below), so even the uniform finite-dimensional conclusion would still require a new step in that case.

The same finite-evaluation argument works for the complementary restricted-product graph G_A/K and virtual harmonics over D: its vertex stabilizers are open, the complementary closure has no nontrivial continuous discrete quotient (every open normal kernel contains the local factors), and the full vertex set is transitive. Thus finite-dimensional H-invariant function spaces there are constant too, independently of spectral value or positivity.

## 2. Finite covers: exact dimension upper bound, but no uniform bound

Suppose d_A=dim V_A<∞. Then every finite-index B has

    dim V_B ≤ [A:B] d_A.

Here is a proof that does not assume the critical chain is recurrent, or that the positive cone is polyhedral. Choose a basis of V_A consisting of positive functions, and let u be their sum. Every positive function in V_A is dominated pointwise by a scalar multiple of u, since its basis expansion is bounded above by the sum with absolute coefficients. The Doob u-transform P^u(x,y)=P(x,y)u(y)/(ρu(x)) is stochastic. Its bounded harmonic functions identify with V_A by multiplication by u: every vector in V_A is bounded in modulus by a multiple of u, and any bounded transformed harmonic function is a difference of nonnegative ones after adding a constant. Thus the Poisson boundary algebra of the transformed A-chain is L∞ of a probability space with exactly d_A atoms.

First B is normal in A, Q=A/B finite. Lift u to B. For any positive B-critical harmonic function f, its average over Q deck translates descends to a positive function on A, so f≤|Q|·C u for some C. Consequently V_B similarly identifies with the bounded harmonic functions of the lifted u-transform on B. Its Poisson boundary carries the nonsingular Q-action (choose a probability representative of its measure class, or average over Q to make it invariant). The Q-invariant boundary algebra identifies with the bounded harmonic functions on A by descent of Q-invariant functions, so has exactly d_A atoms. On each invariant atom the Q-action is ergodic. An ergodic action of a finite group on a probability space consists of one finite orbit of atoms of size at most |Q|: otherwise a nonatomic positive-measure set of measure <1/|Q| would have a Q-saturation of strictly intermediate measure; atoms in an ergodic finite action necessarily form a single orbit. This proves the bound for normal B.

For general B pass to its normal finite-index core C in A. By the normal case its transformed Poisson boundary is finite, with d_A orbits under Q=A/C. The functions descending to B are the invariants under B/C. Each transitive Q-orbit splits into at most [Q:B/C]=[A:B] such suborbits. Counting gives the asserted bound for general B.

In particular, if V_A is finite-dimensional, every finite-index cone is finite-dimensional, but the bound grows with index and the directed union need not be finite-dimensional. The next explicit example shows this is a real distinction.

## 3. A critically transient one-dimensional positive cone with arbitrary finite-cover splitting

Take the free group F₃ on three generators acting on its 6-regular Cayley tree, and A₀ the kernel of the abelianization map F₃→Z³. The quotient graph is the standard nearest-neighbor lattice Z³. Its walk has ρ=1 and is transient. For example the Fourier formula for the Green function has integrand

    (1−(cos θ₁+cos θ₂+cos θ₃)/3)^−1

on the three-dimensional torus, locally O(|θ|⁻²) at its sole singularity, hence integrable. The convergence norm is 1 either by the Fourier maximum or by Følner test functions.

Every positive harmonic function on Z³ is constant. Here is an elementary convex argument. Normalize at the origin. The normalized positive harmonic family is compact convex in pointwise topology by path Harnack bounds and the finite-degree equation. Its extreme points are minimal positive harmonic functions: if 0≤g≤f is harmonic then normalize g and f−g to split the normalized f, unless proportional. For an extreme f, each coordinate translate is dominated by 6f by the harmonic identity and positivity, so is proportional to f. The translate constants are positive c_i and inverse c_i⁻¹, giving a positive multiplicative character on Z³. Its harmonic equation is Σ_i(c_i+c_i⁻¹)=6, forcing all c_i=1 by AM-GM. Thus all extreme points are constant, and compact convexity (Krein–Milman) makes the whole family constant.

However, for each d≥2 take the following connected d-sheet covering of the lattice graph. Start with d disjoint copies of Z³ and choose the same single undirected edge {u,v} in each. Replace its d copies by cross-edges from u in sheet i to v in sheet i+1 cyclically modulo d. The projection remains a local bijection of labelled graphs, hence a d-sheet connected cover of A₀'s quotient of the Cayley tree. It corresponds to a finite-index subgroup B_d≤A₀. Each sheet differs from Z³ only at two vertices, with connections through a finite set of such vertices. There is a positive chance from any connection point of entering a sheet and never returning to the connection set, by transience of ordinary Z³ outside this finite set. The minimum over finitely many connection vertices is positive, so visits to the connection set are almost surely finite (strong Markov and geometric bound). Every trajectory therefore eventually remains in one sheet.

The functions assigning the probability of eventual stay in sheet i are bounded nonnegative harmonic. Far from the connection set in sheet i, the probability of hitting it tends to zero (the ordinary Z³ Green hitting probabilities tend to zero at infinity), so that function tends to one there and the others to zero. Thus these d functions are linearly independent. Finite-index spectral invariance gives common critical ρ=1 and transience. The base positive cone has dimension one, whereas the finite covers have dimension at least d (in fact exactly d by §2). This demonstrates arbitrary finite-cover splitting in the critically transient regime, so a bound on the base cone cannot be silently promoted to a bound on the virtual cone.

This is a tree/graph model, not a faithful rational locally dense Springer group. It isolates precisely why a finite critical harmonic cone or positive Liouville property at ρ=1 is not a recurrence theorem.

## 4. A genuinely large Martin cone in the sparse residual branch

There is also an exact positive-dimension result in the actual inside-p residual setting when A is sufficiently sparse. Put s=(log p)/2. If

    Σ_{a∈A}(1+d(o,ao)) exp(−s d(o,ao)) < ∞,

in particular if δ(A)<s, then the positive critical harmonic cone on A\T_p contains continuum linearly independent functions. Indeed the tree Green formula of 4e41365 gives ρ=ρ_T=2sqrt(p)/(p+1) in this branch. For an end ξ put K(v,ξ)=exp(s b_ξ(v)), where Busemann height is positive toward ξ and zero at o. This is the critical tree Martin kernel, as seen either from the Green ratio or from the neighbor equation: one neighbor contributes p^(1/2), the other p neighbors p^(−1/2), giving eigenvalue ρ_T.

Let ν be visual probability on the tree boundary. If d=d(o,v) and k is the common prefix length of [o,v] with the ray to ξ, then b_ξ(v)=2k−d, and ν(k≥j)≤C p^(−j), j≥1. Hence

    ∫ K(v,ξ) dν(ξ)
      = p^(−d/2) E[p^k] ≤ C(d+1) p^(−d/2).

Tonelli and the weighted sum hypothesis imply that for ν-a.e. ξ the following periodization is finite at o:

    f_ξ(v)=Σ_{a∈A} K(a v,ξ).

Busemann comparison K(av,ξ)≤p^{d(o,v)/2}K(ao,ξ) makes it finite at every vertex; nonnegative sums commute with the locally finite neighbor equation. It is positive, ρ_T-harmonic and A-invariant by reindexing.

The cocycle identity gives the exact boundary measure representation

    f_ξ(v) = ∫ K(v,η) dμ_ξ(η),
    μ_ξ = Σ_{a∈A} K(ao,ξ) δ_{a⁻¹ξ},

a finite positive measure on the countable A-orbit of ξ. This transform is injective even for finite signed measures, by an elementary cylinder formula. For an edge x→y directed away from o let C_y be the shadow cylinder of y. For η∈C_y, K(y,η)=p^(1/2)K(x,η), and for η outside it the ratio is p^(−1/2). On the cylinder K(x,η) is the constant p^{d(o,x)/2}. Thus if f is the transform of μ,

    f(y)−p^(−1/2)f(x)
        = (p^(1/2)−p^(−1/2)) p^{d(o,x)/2} μ(C_y).

All cylinder masses are recovered; they determine the measure. Distinct A-orbits give disjoint supports of the measures μ_ξ, so the corresponding functions are linearly independent. The full-ν-measure set of eligible ends has cardinality continuum, ν is nonatomic, and A is countable, so one can choose continuum distinct A-orbits. This proves the asserted continuum lower bound.

In particular a strategy claiming that very sparse inside-p orbit growth makes the critical harmonic cone finite-dimensional has the direction reversed: strict sub-half critical exponent produces the maximal-size independent family above. For the full regular tree itself the same kernel formula (without periodization) exhibits continuum independent critical harmonic functions while the critical Green sum is finite.

At the borderline δ=(log p)/2 the earlier unweighted critical Green convergence does not imply the extra distance-weighted summability above. For δ>half the visual expectation method also fails (the visual average of the higher exponent kernel is governed by the opposite complementary exponent). More general atomic periodization would require summability of the Busemann orbit weights for many ends, related to dissipativity of the single-boundary nonsingular action, which is not the same as convergence of the ordinary Poincaré series. See Kaimanovich, *Hopf decomposition and horospheric limit sets*, https://arxiv.org/abs/0807.0995 , for the precise distinction. We do not assert the continuum result outside the stated summability criterion.

## 5. What a finite critical cone does give for Hecke operators

Suppose again V_A is finite-dimensional. Average virtual functions over the finite A-orbits of a commensurated subgroup: for v invariant under B≤A of finite index, set P_A v=[A:B]⁻¹Σ_{a∈A/B} a v; refinement to a smaller subgroup does not change this average. The operators T_h=P_A h on V_A are the spherical Hecke operators. They preserve the positive cone, and commute because the complementary completion is the restricted product of rank-one local groups with their integral compact opens, whose spherical Hecke algebra is commutative (Cartan double-coset algebra in each factor, combined by restricted tensor products).

A finite-dimensional positive cone normalized by evaluation at o is compact convex (use the pointwise Harnack bounds and a finite set of separating evaluations). Every T_h preserves the cone and sends nonzero positive functions to positive functions. The normalized projective map v↦T_hv/(T_hv)(o) is continuous on this compact convex section, so has a fixed point by Brouwer. For finitely many commuting operators one iterates this argument in the previous positive eigencone, which is invariant under the remaining operators; the intersection with the normalization section remains compact convex. Compactness and the finite intersection property then give a common positive eigenray f for all T_h.

Thus T_h f=c_h f with c_h>0: an exact positive spherical Hecke character. Also each translate h f is comparable to f, because it is one positive summand of the finite average T_hf (hence bounded above by a finite scalar multiple of f); apply h⁻¹ similarly for the lower comparison.

But this does **not** make the H-orbit span finite-dimensional. A spherical Hecke character is not a group character, and insertion of P_A between two translations changes their product. Infinite-dimensional spherical representations are the standard source of such one-dimensional Hecke eigenspaces. If one additionally proved that this eigenray remained minimal in every finite-index quotient, its domination of translates on each common finite cover would force each h f proportional to f, perfectness would make it H-invariant, and density would force ρ=1. The explicit cover-splitting model of §3 shows that minimality need not persist even under perfectly legitimate finite covers of critically transient graphs. Thus the needed finite-index stability is a genuinely new hypothesis.

## Status

Three precise limitations/targets:
- Any nonzero finite-dimensional critical H-orbit module in a branch with ρ<1 is impossible; forcing such a module would contradict NIU.
- Finite-dimensional cone at one quotient only gives the index-dependent bound d_B≤[A:B]d_A and a Hecke eigenray, not finite-dimensional virtual module. At ρ=1 even a one-dimensional critical cone is compatible with transience.
- In the sparse branch δ(A)<(log p)/2 (or the stated weighted critical sum criterion) the residual positive critical harmonic cone is necessarily continuum-dimensional, so finite-rank strategies cannot apply there.

No implication from full Springer uniqueness to a finite critical harmonic H-module, uniform finite-index bound, or persistent minimality is known. The result is a new boundary obstruction, not a solution.
