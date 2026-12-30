# Actual valuation row criterion for a trace-changing Ad cocycle

This note gives an exact arithmetic linear system for a genuine H-fixed infinitesimal representation. It does not establish separation of a trace vector or integration. The prior orbit-partial-field note supplies notation.

## 1. Dual-number rank-two kernel and integrability

Let V_Q=⊕_p Q e_p, ν(x)=(v_p(x)) for x∈Q*, and R the actual orbit cross-ratio set for O=H v. Define
```
B_r = r ν(r) + (1−r) ν(1−r)  ∈ V_Q.
```
If a linear functional ℓ:V_Q→C kills every B_r, define φ(x)=x(1+εℓ(ν(x))) over C[ε]/ε², with φ(0)=0. This is odd and multiplicative. The cross-ratio additions hold precisely because ℓ(B_r)=0. As in the previous note, the alternating kernel K(h,g)=φ(det(hv,gv)) admits actual rank-two vector coordinates, now over dual numbers: choose an anchor determinant with nonzero residual value, hence a unit, and apply the Plücker formula. Simultaneous left translation gives a linear SL₂(C[ε]) action. Its residual representation is inclusion. Writing it after residual basis identification as (I+εc(h))h produces a genuine Ad cocycle of all H.

For a nonscalar h conjugated so det(v,hv)≠0, the trace from Cayley–Hamilton is φ(tr h). Thus if its nonzero trace t satisfies ℓ(ν(t))≠0, the trace derivative tℓ(ν(t)) is nonzero and c is not a coboundary. Equivalently it suffices to prove ν(t) outside span_Q{B_r:r∈R} for some actual t. This remains open.

For formal integration put φ_z(x)=x exp(Σ_{j≥1} z^jℓ_j(ν(x))). The second order condition is
```
ℓ₂(B_r)=−½[rℓ₁(ν(r))²+(1−r)ℓ₁(ν(1−r))²]
       =−r ℓ₁(ν(r))²/[2(1−r)].
```
Consequently every finite relation among rows B_r imposes a quadratic compatibility condition, and higher orders impose analogous conditions. The straight exponential with ℓ_j=0 for j>1 cannot itself integrate a trace-changing direction: first and second equations force ℓ₁ zero on all cross ratios and hence on traces by the earlier cross-ratio subgroup lemma. A formal integrated solution with nonconstant trace would produce an absolutely irreducible representation over C((z)) (irreducible residual implies a full matrix coefficient span); embed its countably generated coefficient field into C, preserving Q and the transcendence of the nonconstant trace, to contradict uniqueness.

The rows B_r are precisely Cathelineau's additive Bloch boundary r⊗r+(1−r)⊗(1−r) in Q⊗Q*. Full rational arguments span this space (Ω¹_Q=0 in the standard exact sequence); here only actual orbit arguments are permitted. Four-term entropy relations are universal dependencies, not a classification of all dependencies for this restricted orbit. Reference: S. Bloch and H. Esnault, [The additive dilogarithm](https://arxiv.org/abs/math/0210138), and Cathelineau's infinitesimal polylogarithm exact sequence.

## 2. Pointwise commuting/rank-one integration cannot work

For any nonzero cocycle c:H→V into a nontrivial irreducible module, the span of c(H) is H-invariant (Ad(g)c(h)=c(gh)−c(g)), hence equals V. If V=sl₂ and [c(g),Ad(g)c(h)]=0 for every g,h, fix g with c(g)≠0. Then Ad(g)V lies in the one-dimensional Lie centralizer of c(g), a contradiction. Likewise for off-diagonal X_v in so(1⊕V) (the even symmetric-power trick), [X_v,X_w] is proportional to v∧w, so pointwise vanishing of brackets forces the image span to have dimension at most one. A nonzero H-fixed tangent must integrate by cohomological cancellation or higher-order corrections, not by pointwise abelian directions.

## 3. Actual free-core positive but local deformation

In the branch with free infinite-rank L, whenever its projection to the prescribed finite local sets is jointly dense, select finite F₀⊂L achieving the desired finite congruences (for a noncompact open condition one may instead use a finite topologically dense generating set, obtained from compact-open Frattini generators plus a noncompact generator in each factor). Choose a free basis letter x outside the finite support of F₀. Approximate x⁻¹ times the desired local tuple by w∈〈F₀〉. Then h=xw is primitive in L by a Nielsen transformation and satisfies the local open conditions. In particular the Lucas primitive-divisor trace witness of the parallel research can, under its joint-density hypotheses, be made primitive. Varying this generator's matrix gives an actual integrable trace-changing H¹(L,Ad) (choose a noncentral matrix, trace differential nonzero). Infinitely many disjoint basis choices yield independent local tangent directions.

These directions are not a-fixed: finite-index commensuration compares restriction to overlapping cores, so ordinary free-core flexibility is not global representation flexibility.

## 4. No finite-rank non-elementary subcore stable under a

Suppose the actual mixed-free branch has L discrete at q, with the earlier critical-convergence conclusion (in particular L is not a uniform lattice there), and choose the p-hyperbolic conjugator a to be infinite-order q-anisotropic elliptic as in the earlier mixed-pair note. Then no finitely generated non-elementary F≤L is commensurated by a.

Indeed its q-limit set is closed and a-invariant under that assumption. The closure of 〈a〉 is an open subgroup of its compact anisotropic one-dimensional q-torus (use p-adic logarithm at q after a finite power). Such a torus has open orbits on P¹(Q_q), since no rational line is fixed and the orbit differential has rank one. The limit set would contain an open ball. But a finitely generated discrete non-elementary tree subgroup acts cocompactly on its minimal subtree (finite union of translates of paths for generators). If this subtree is proper, a missing branch recurs at uniformly bounded distance from every ray by cocompactness, so the boundary has empty interior. Therefore the subtree must be full, F a uniform tree lattice, and its discrete supergroup L has finite index over F (F\G_q compact and F\L closed discrete). This contradicts the convergence conclusion.

This prohibits closing the actual virtual commensuration on a fixed finite-rank Zariski-dense subcore. It does not prove finite systems of commensuration equations are flexible: they can involve overlapping growing free factors and repeated words without themselves forming a stable subgroup. Nor does it supply a fixed point in the infinite-rank virtual meromorphic/deformation space.

The central missing assertion is still a nonzero a-invariant virtual Ad class with vanishing obstruction (or an actual determinant row separation plus compatible higher rows). No solution claimed.
