# Exact phase-Ulam modulus, finite-core pinning, and Haagerup obstruction to relative TT

2026-12-30. This follows the invariant quasimorphism and trace-tail notes. It gives a precise U(1) stability modulus for the subclass of approximate characters that homogeneous real quasimorphisms actually produce, a finite-core elementary estimate, and an intrinsic obstruction to applying relative (T)/(TT)/(TTT) to the faithful rational candidate. It also exhibits exact character pinning with robust remote approximate phases in an abstract model. It does not prove uniform Ulam stability of the Springer H.

## 1. Exact-lift homogeneous phases: classification and finite-core modulus

Let H be perfect. A normalized phase map f:H→U(1) is called cyclic-homogeneous here if f(h^m)=f(h)^m for every integer m. Use the phase defect

def_ph(f)=sup_{x,y}|Arg(f(x)f(y)f(xy)^(-1))|.

Assume it is ≤θ with 0<θ<1 (in radians). The principal defect c(x,y) is then a bounded real 2-cocycle: associativity gives its cocycle relation modulo 2π, and the four terms have total absolute value ≤4θ<2π, so equality is real. Restrict attention to **ordinary-exact defect**, i.e. c=δu for a real-valued function u. This is precisely the subclass relevant to exponentiated real quasimorphisms; we do not presume ordinary exactness of every approximate phase.

Then f·exp(−iu) is a genuine unitary character, trivial since H is perfect. Hence f=exp(iu), where u is a real quasimorphism of defect ≤θ. Homogenize u to q; the standard bound |u(g)−q(g)|≤θ follows by applying defect along powers and dividing.

In fact cyclic-homogeneity forces u=q. For fixed g, exp(iu(g^m))=f(g)^m=exp(i m u(g)), while |u(g^m)−m q(g)|≤θ. Thus every integer power of exp(i(q(g)−u(g))) stays within chordal distance θ<1 from one. A nonidentity unit circle point has some power of chordal distance at least sqrt(3) (finite cyclic groups of order≥2 attain at least this maximum, and infinite cyclic orbit is dense). Therefore q(g)−u(g) is a multiple of 2π, and absolute value ≤θ forces equality zero.

Conversely any real homogeneous q of defect ≤θ gives f=exp(iq), cyclic-homogeneous, principal defect δq (since |δq|<π) and ordinary-exact. The lift is unique for perfect H: if two such q give the same phase, their difference is valued in 2πZ and has defect ≤2θ<2π, so defect zero and is a genuine additive homomorphism, hence zero.

Thus for small θ:

**cyclic-homogeneous phase maps with ordinary-exact defect ≤θ are exactly exp(iq), with q homogeneous of defect ≤θ.**

For fixed h∈H and sufficiently small θ (relative to its finite scl), Bavard duality now gives an exact local modulus:

**sup_f |Arg f(h)| = 2θ·scl_H(h).**

Indeed |q(h)|≤2D(q) scl_H(h), so for θ small q(h)∈(−π,π) and principal argument is q(h). Taking the supremum over all q of defect ≤θ gives the stated identity by Bavard (including the zero-scl case). For a fixed finite core E, the supremum of max_{h∈E}|Arg f(h)| is similarly 2θ max_{h∈E}scl_H(h) when θ is small enough. In chordal defect ε, take θ=2arcsin(ε/2) in this small regime; the analogous finite-core modulus is 2 sin(θ max scl), using monotonicity near zero.

Consequently **superlinear** o(θ) stability on a fixed element for this subclass is exactly vanishing of its scl. Ordinary linear O(θ) finite-core stability is compatible with positive scl. Uniform stability on all cyclic powers of h at once also requires scl_H(h)=0: if q(h)≠0, take t_j=π/(j|q(h)|), then f_j=exp(i t_j q) has defect→0 but f_j(h^j)=−1. Global uniform stability for this entire exact-lift cyclic subclass is equivalent to absence of nonzero homogeneous quasimorphisms. No assertion is made that this also classifies approximate phases whose principal defect represents a nonzero ordinary cohomology class.

This identifies precisely the extra assertion needed beyond finite-core pinning to contradict a hypothetical q: not pointwise convergence to the unique character, but a vanishing first-order modulus (or a bound uniform over powers).

## 2. What perfectness and exact degree-one pinning already give

Let f be a normalized arbitrary U(1) approximate character in chordal defect ε= sup_{x,y}|f(x)f(y)−f(xy)|. Then inverse factors satisfy |f(g)f(g⁻¹)−1|≤ε. Evaluating f([x,y]) along the four factors costs at most 3ε, and the product of their four phase values differs from one by at most 2ε (abelian target and the inverse bounds). Thus |f([x,y])−1|≤5ε.

If h is a product of l commutators, telescoping gives

**|f(h)−1| ≤ (6l−1)ε.**

For cyclic-homogeneous maps exact inverses improve this to (4l−1)ε. The estimate only needs the finitely many approximate multiplication identities used in a fixed chosen commutator decomposition. For a perfect group and any prescribed finite core these witnesses all fit in one sufficiently large finitely generated stage. This proves a uniform-in-f **linear finite-core Ulam modulus** for degree one already from perfectness, with no use of higher-degree representation uniqueness.

Exact degree-one character pinning at such a stage also follows: every genuine character kills those commutators. But the estimate grows with the number of commutators needed; for h^n the trivial bound grows linearly in n, and this is consistent with exp(itq). Section 1 identifies the stable obstruction hidden by that growth.

Noetherianity of generator relation equations does not improve this by itself. For finite stage generators g_i, a polynomial word equation constrains the **evaluated word** in the assigned matrices or phases. For an approximate representation this word value only approximates the map's actual value on the group element represented by the word, with accumulated multiplication errors. A word with zero exponent sums is exactly trivial for *every* generator phase assignment, but its actual approximate-character value can still differ from one to first order in the defect. Thus even exact vanishing of all generator-level monomial relation polynomials in such an assignment supplies no superlinear control on actual approximate map values. Higher-degree trace equations constrain exact homomorphisms, not this uncontrolled accumulation.

A concrete faithful rational illustration of this logical distinction (degree-one, not full Springer pinning): take a free rational Schottky subgroup F≤SL₂(Q) with basis x,y, as in the earlier ping-pong notes. It is NIU. The Brooks homogeneous counting quasimorphism for the word w=[x,y] vanishes on x,y but has q(w)=1 (the cyclic repetitions of w contain its oriented pattern and not the inverse). Every genuine one-dimensional character kills w, and the generator assignments of exp(itq) are exactly trivial, so every generator-level relation/word evaluation in U(1) is exactly that of the trivial character. Nevertheless exp(itq)(w)=exp(it), and its w-powers stay far from trivial for suitable t→0. This example lacks the global Springer uniqueness hypothesis and is only a faithful-rational obstruction to inferring approximate word-value control from exact degree-one generator equations.

## 3. Bounded normal width gives an exact relative stability inequality, not stability itself

From ad74be6, in the residual branch H is a product of ≤5 conjugates of B=A∩U for every complementary congruence-open U≤K, independently of depth.

For any normalized approximate character f of chordal defect ε, conjugation invariance holds up to 3ε:

|f(g b g⁻¹)−f(b)|≤3ε

(two multiplication errors and one inverse error). If every h is a product of r≤5 such conjugates, telescoping gives

**sup_{h∈H}|f(h)−1| ≤ 5 sup_{b∈B}|f(b)−1| +19ε.**

For cyclic-homogeneous f use exact inverses, improving 19 to 14. This gives a genuine reduction: a uniform stability theorem on the restrictions of H's approximate characters to one such B would yield a global theorem, but finite-core pinning does not give the required uniform bound on B. In fact if q(a)≠0 for some a∈A, every finite-index B contains a positive power of a, so the restriction of exp(itq) to B has the same cyclic-power obstruction. Deep congruence normal width does not remove it.

If uniform ordinary commutator width were established for H, the estimate in §2 would imply global U(1) stability even without exact-lift assumptions. Conversely the width-five normal-generation theorem is not a commutator-width theorem: A is virtually free and can have unbounded internal commutator lengths, and conjugates of deep residual factors need not be short commutator products in H.

For contrast, the desired full group SL₂(Q) has bounded commutator width by elementary algebra: every upper elementary E(t) is [diag(2,1/2),E(t/3)], likewise every lower elementary is a commutator by inverse diagonal scaling, and any determinant-one matrix is a product of at most four elementary matrices by Gauss decomposition (use a preliminary F(1) when needed). Thus SL₂(Q) has genuine uniform U(1) stability by §2. This is also the conclusion of the verified one-unipotent branch, but does not supply the missing first unipotent.

## 4. Relative (T)/(TT)/(TTT) safeguards are unavailable for rational candidates

The usual unitary-representation/quasicocycle rigidity theorems for higher rank groups, e.g. Ozawa, *Quasi-homomorphism rigidity with noncommutative targets*, https://arxiv.org/abs/0911.3975, and Burger–Ozawa–Thom, *On Ulam stability*, concern strong analytic hypotheses such as property (TTT). They cannot simply be imported from higher rank or inferred from bounded normal width.

Indeed **every subgroup H of SL₂(Q) has the Haagerup property as a discrete group**, by the following explicit proper cocycle construction. At a finite prime p the tree edge path gives a genuine affine Hilbert cocycle whose squared norm is d_p(o_p,h o_p). One realization uses oriented edges with antisymmetric coefficients; the oriented path from o to h o satisfies the cocycle identity because backtracking edges cancel, and normalize one unoriented edge to norm one. For any fixed rational h all but finitely many prime terms are zero.

At the real place, real hyperbolic distance is also a squared affine Hilbert distance (measured halfspaces). An elementary verification for H²: invariant measure on unoriented geodesics with ordered finite endpoints x<y has density dxdy/(y−x)^2. It is PSL₂(R)-invariant by direct Möbius derivative cancellation. The measure of geodesics separating two points depends only on their distance and is additive along a straight segment, since apart from measure-zero geodesics through its subdivision point, a geodesic crosses at most once. It is finite and normalized nonzero: for the vertical segment i to e i, separating geodesics have endpoints −u and v with u,v>0 and 1<uv<e²; its measure is

∫_{1}^{e²} dt ∫_0^∞ u/(u²+t)^2 du = ∫_1^{e²} (2t)⁻¹ dt =1

by t=uv. Thus separator measure equals distance. On oriented halfspaces the difference of the indicator sets of halfspaces containing i and containing h i is an affine L²-cocycle, with squared norm twice separator measure (scale by a fixed constant).

Take the Hilbert direct sum of the real cocycle and all p-tree cocycles weighted by sqrt(log p). Its squared norm is

Ψ(h)=d_∞(i,h i)+Σ_p (log p)d_p(o_p,h o_p)
    =2 log||h||_(op,∞)+2 log den(h),

by real Cartan decomposition and local tree distance d_p(o,h o)=2log_p||h||_p. Here den is the common rational denominator. This equals 2 log primitive-projective-matrix-height(h)+O(1), since the real operator norm is equivalent to max-entry norm and ≥1. It is proper on the rational discrete group (bounded numerator and denominator give finitely many matrices). Thus the cocycle is proper on every subgroup H. Equivalently the normalized positive-definite Gaussian functions exp(−sΨ(h)) (s>0) vanish at infinity and tend to one pointwise, giving the Haagerup property.

Consequences:

- The pair (H,B) fails relative property (T) for **every infinite subgroup B**, since the genuine unitary Hilbert cocycle is unbounded on B (equivalently Gaussian almost invariant coefficients cannot be uniform on B).
- In the residual branch one can already use a single p-tree cocycle, which is unbounded on the p-discrete infinite A and every finite-index subgroup B≤A.
- Relative (TT) and (TTT) require boundedness on the subgroup of quasi-cocycles and weak quasi-cocycles respectively; a genuine unbounded cocycle is already a counterexample. No property (T)/(TT)/(TTT) safeguard of this type can establish stability on A or any infinite B.

This argument does not contradict vanishing of **real scalar** quasimorphisms (SL₂(Q) itself has the above proper Hilbert cocycle but bounded commutator width). It only excludes a broad route through relative Kazhdan-type hypotheses.

## 5. Exact all-degree finite-stage pinning with robust remote phases in an abstract model

Use the abstract tail model of 9b82438:

G_abs=SL₂(Q)×(⊕_{i≥1} J_i),

where the J_i are copies of a finitely generated infinite simple group admitting a nontrivial homogeneous quasimorphism (Hyde–Lodha–Rivas, https://arxiv.org/abs/2102.02419, Corollary 1.0.7). Each J_i has trivial finite-dimensional linear representations by simplicity and Malcev residual finiteness of finitely generated linear groups. Hence G_abs is countable perfect, no finite quotients, and has exactly one irreducible complex representation in every dimension, from SL₂(Q).

Its exhaustion G_m=SL₂(Z[1/S_m])×∏_{i≤m}J_i has exact trace invisibility of every J_i in that stage in every degree: any stage representation restricts trivially to each included J_i, not merely eventual pinning.

For any given stage m, choose a nonzero homogeneous quasimorphism q supported on J_{m+1}, and h therein with q(h)≠0. For n→∞ define f_n=exp(i π q/(n|q(h)|)). Then def_ph(f_n)→0, all maps f_n are **exactly the trivial character on the entire specified stage G_m**, and f_n(h^n)=−1. Since G_abs perfect and its only true U(1) character trivial, every f_n has uniform distance exactly two from every genuine character. This remains true even though their restrictions to the whole prescribed stage obey every relation exactly, not just approximate character pinning on a finite list. A sequence of stages m→∞ gives approximate maps indistinguishable from the exact trivial character on any fixed finite core yet maximally far globally.

The model lacks a faithful rational rank-two embedding, as all its finite-dimensional representations kill the J-coordinate. Thus it does not settle Ulam stability for the actual H. It rigorously rules out deriving it from abstract perfectness/no-finite-quotients and exact finite-stage all-degree character pinning alone.

## Status

The exact finite-core phase modulus is stable commutator length, not exact character pinning. The faithful rational setting does give a strong analytic fact (proper Hilbert cocycle), but this excludes rather than supplies relative (TT)/(TTT) stability machinery. Bounded normal generation gives a clear conditional reduction of stability to control on deep residual subgroups, not that control itself. No proof of scl_H=0, no nonzero q for the actual H, and no uniform Ulam stability theorem for that H has been established.
