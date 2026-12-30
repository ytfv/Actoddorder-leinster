# Refined mixed-pair dichotomy: critical convergence, geometric rigidity and Euler obstruction

Use actual rational hypothetical full-Springer NIU H with dense individual local projections. Work projectively, ignoring finite centers. This note uses the recently proved closed-subdirect splitting and p-open unboundedness argument (rank agent), and extends these to the finite-product height/core setting. No contradiction to full Springer is claimed.

## 1. Compact slices are unbounded at every omitted local place

Let J be a finite set for which H has discrete diagonal projection and minimal for this property; all individual projections dense. By the closed-subdirect splitting lemma (a nondiscrete closed subgroup contains a whole factor: compact pro-distinct-prime Goursat/CRT and possibly connected real factor, then iterate), projection to every proper subset of J is full dense.

More generally let K be any finite set of finite primes with full joint H projection. Choose compact opens U_v at these primes and B_K=H∩∏_{v∈K}U_v. Its projections in these compacts are jointly dense, so B_K infinite Zariski dense, and it is commensurated by H. For a distinct omitted local field r, consider closure of H in G_K×G_r. If full, B_K has dense r projection. Otherwise splitting off whole factors leaves a nonempty discrete residual subproduct D; D must include r, since projection to K jointly dense. The projection of B_K to D lies in compact coordinates away from r, and the discrete closure/projection group there implies its r projection is discrete: distinct elements with r-images converging would give convergent subsequence in the compact others, contradicting discreteness. The r projection is injective (rational projective inclusion), hence infinite and therefore unbounded. Consequently B_K is unbounded in EVERY omitted finite factor; it is also real-unbounded by Zariski density. This generalizes the single p-open unboundedness statement without assuming full joint density involving omitted r.

For minimal nonarch J, each single-factor slice B_{J\{i}} is discrete at i by mixed discreteness, and unbounded at any outside factor used as target. The earlier cross-local recurrence obstruction now applies (global H dense at source and destination, slice commensurated and ZD, destination nonelementary), giving
```
Σ_{b∈B_{J\{i}}} ||b||_i^(-2) < ∞
```
for every i. If J contains real, use the real slice defined by compact opens at the other finite coordinates: it is real-discrete and unbounded at an omitted finite target, so the Lyons–Sullivan real recurrence argument gives the real critical sum. Do not define other slices by a real compact (not open, no automatic commensuration).

The mixed quotient has infinite volume because quotient by all the other compact opens identifies with the single-factor slice quotient (proper projection dense), whose critical series converges. Each factor acts without L² invariant vectors because projection to the proper complementary subproduct is dense and total volume infinite. The earlier positive-convolution shell theorem (agent-topology2-higher-mixed-height.md) thus gives
```
# {h∈H : ∏_{v∈J} ||h||_v ≤T} = o(T²(log T)^(|J|−2)).
```
In particular any discrete p×q pair has o(T²) product-norm count under marginal density alone. In the actual finite-integral-section branch, exterior full density outside S\cup J gives Θ(D³) right compact cosets with denominator D/2≤d≤D outside that fixed set; rational height includes d times the mixed product norm up to constant/larger real factor. Therefore most of those cosets require full rational height exceeding every fixed multiple of D^(5/2)/(log D)^((|J|−2)/2), as in the previous escape theorem, but now no unjustified joint density at intermediate places is needed.

## 2. Pair-discrete free core is convergence type even at its own exponent

If closure H in G_p×G_q is discrete, L=H∩U_p for deep torsionfree compact U_p is q-discrete free, infinite-rank (if fg, H=<L,a> for p-hyperbolic a would be fg rational linear, impossible). H commensurates L and is q-dense, so the tree limit set of L is full. Its ambient exponent series converges by §1 using real or any other finite factor as destination.

Also its own critical exponent δ_q (displacement metric on T_q) is of convergence type. If divergent at δ_q, the divergence-type uniqueness of Patterson–Sullivan conformal densities on proper CAT(-1) tree boundaries (rank-one Hopf–Tsuji–Sullivan) holds for L and every finite-index core. Commensuration then gives H-fixed projective conformal density ray, and q-density extends to full G_q. Compact vertex stabilizer acts transitively on boundary, forcing normalized measure visual, whose conformal exponent is log q. Comparing at a translated vertex forces δ_q=log q, contradiction to ambient critical convergence. Thus critical recurrence/unique conformal ray is excluded already at its own exponent.

## 3. The compact commensurator cannot fix all lifts by taking large powers

In the pair-discrete case choose q-anisotropic p-hyperbolic a∈H: take deep q-open torsionfree core M, which is p-discrete by the symmetric pair argument and q-dense in its compact. Regular nonsplit elliptic elements exist in arbitrarily deep q-open groups (small Cayley transforms of traceless anisotropic matrix); the nonsplit condition is open. A rational nonidentity choice in M has infinite order, hence is p-hyperbolic because M p-discrete and torsionfree. Choose sufficiently deep q neighborhood that logarithm of anisotropic eigenvalues is in its injective small domain.

Put C_m=L∩a^-m L a^m. Since H p-dense and these conditions open, [L:C_m]=[U_p:U_p∩a^-m U_p a^m] ≍p^(2k m), where k>0 is a's stable p-Cartan exponent (compare finite-index U_p with standard K_p; Cartan exponent of a^m is k m+O(1), sphere coset count Θ(p^(2km))).

At q, however, a^m fixes only O(m^C) vertices for fixed a. To see this write a^m=α_m I+β_m a with α_m,β_m∈Z_q by the trace recurrence (a q-integral). In eigenvalue field,
```
β_m=(λ^m−λ^−m)/(λ−λ^−1),  v_q(β_m)=v_q(m)+O_a(1)
```
by the small p-adic logarithm/exponential valuation, with q here the anisotropic eigenvalue place. If a^m fixes a vertex g o, then ||g^-1 a g||_q≤q^{v_q(β_m)} after subtracting α_m I. Write g=k₁ diag(q^r,q^-r) k₂. The relevant off-diagonal entry of k₁^-1 a k₁ is nonzero for every k₁∈K_q (otherwise a has a rational q-eigenline). Compactness makes its absolute value uniformly bounded below. Hence ||g^-1 a g||_q≥c_a q^(2r), forcing vertex distance 2r≤v_q(m)+O_a(1). The fixed ball has O_a(m^C) vertices (indeed O(m) on the type-preserving orbit).

A single marked vertex in L\T_q has [L:C_m] distinct lifts in the common cover, since L acts freely. It is therefore impossible to make a^m fix all these lift representatives pointwise in T_q for large m: exponentially many vs polynomially many. This rules out the naive 'take a large q-near-identity power to fix a compact graph marking on the common finite cover' strategy. It does not exclude a nontrivial gauge equivalence or permutation between connection data.

## 4. Geometric free-core deformation strategies are rigid for the single conjugator

Give the underlying q-tree positive edge lengths invariant under L, bounded above/below away from zero (in particular a compactly supported perturbation in L\T_q). Suppose its marked translation-length function is invariant under conjugation by a on a finite-index common core C≤L∩a^-1La. Regard C as acting on this metric tree in two ways, standard and conjugated by a. Both actions are minimal irreducible; finite-index passage retains full minimal q-tree, and bounded length changes preserve the underlying tree structure. The Culler–Morgan marked-length rigidity theorem for minimal irreducible R-tree actions gives an isometry intertwining them. It preserves branching vertices (all degrees≥3), thus is a combinatorial tree automorphism. Compare with the standard a_q combinatorial intertwiner: their difference centralizes C's tree action, fixing each hyperbolic's endpoints individually and hence the full boundary, so is identity. Therefore a_q itself preserves the edge lengths. Since H=<L,a> and H_q dense, all edge lengths in the single edge orbit are equal. No nonconstant a-fixed edge-length deformation is possible; a compact-supported one is trivial.

There is a related obstruction for continuous Schottky boundary embeddings. Suppose σ:L→PSL₂(C) is Zariski dense with a continuous injective equivariant map θ:P¹(Q_q)→P¹(C), and suppose σ's virtual class is a-fixed for the anisotropic a of §3. Its unique projective intertwiner I_a conjugates σ on a finite-index core C. Every q-hyperbolic c in C acts north-south on the source, so σ(c) must be loxodromic on the embedded Cantor image and its attracting point is θ(c_+). Comparing I_a θ and θ a_q on these attracting points, dense in the full q-boundary, gives equality everywhere. Thus I_a acts conjugately to infinite-order compact fixed-point-free a_q on the Cantor set. Impossible: finite-order Möbius would contradict injectivity/infinite order; loxodromic/parabolic Möbius is not pointwise recurrent off its finitely many fixed points; irrational elliptic has non-fixed orbit closure a whole circle, not contained in a Cantor set. So the natural continuous Schottky realization cannot yield an a-fixed class. Any useful exotic virtual representation must go beyond an a-invariant tree metric or continuous embedded boundary model.

Neither obstruction addresses arbitrary irregular complex representations of L; those remain the actual fixed-class target.
