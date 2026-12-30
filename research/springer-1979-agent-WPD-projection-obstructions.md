# WPD, projection complexes, proper products, and commensurated peripherals

Status: rigorous geometry obstructions, not a resolution. Continue assuming faithful rational Zariski-dense residual NIU H, locally dense at all places and jointly dense over every finite collection of places, with A=H∩SL₂(Z) infinite and commensurated. No assertion of general acylindrical hyperbolicity or its negation is made.

## 1. Local axes cannot support the standard projection complex

For a fixed local p-tree, any finite segment has pointwise stabilizer an open subgroup of SL₂(Q_p). Its intersection with H is infinite by local density. For real H² the analogous statement is that for any two points x,y and ε>0 there are infinitely many h∈H moving each point by less than ε, because an open neighborhood of the identity does so. Thus no loxodromic element of either local action satisfies WPD, and neither action is acylindrical.

For any local loxodromic g, let L be its axis. The setwise stabilizer of L is contained in the proper torus normalizer (it preserves its pair of distinct boundary eigenlines). This local subgroup is closed nowhere dense. Given any finite segment I⊂L in the p-tree, choose h∈H outside that normalizer in the open pointwise stabilizer of I. Then hL≠L but L∩hL contains I. Hence nearest-point projection of hL to L has arbitrarily large diameter. In H² choose h outside the normalizer sufficiently near the identity to move both ends of I by <1; nearest projections of these two moved points to L are each within 2 of the original endpoints, so projection diameters again become arbitrarily large.

This specifically rules out the uniform pairwise projection bound in the usual projection-complex construction on all translates of L (see [Bestvina–Bromberg–Fujiwara framework, Fujiwara exposition](https://slmath-production-assets.sfo3.digitaloceanspaces.com/system/paperclip/documents/data/000/026/637/original/fujiwara.pdf)). Quotienting by equality of axes already occurred; the problematic axes are distinct. No assertion is made about all conceivable modified projection constructions on algebraically selected families.

The local failure of WPD persists for finite sets of factors: by stipulated joint density, any neighborhood of the identity in that finite product contains infinitely many H-elements, giving infinitely many arbitrarily small motions of any two chosen points. In particular a finite collection of independent coordinates does not cure WPD directly.

## 2. Proper full product action, but no contracting line

There is a natural proper action if real and all finite places are retained. Equip
\[
X=\mathbb H^2\times\prod_p'(T_p,o_p)
\]
with the weighted ℓ² metric using any weights w_p>0 with w_p→∞, and basepoint (i,(o_p)_p). Here restricted product points have all but finitely many coordinates equal to the indicated vertex. It is a geodesic CAT(0) space (for two points all relevant coordinates lie in a finite product; comparison inequalities hold there); its completion is equally available. The rational action preserves restricted support and metric. If d(o,ho)≤R, all primes of nonintegrality lie in the finite set {p:w_p≤R}. At each such prime the allowed local matrices lie in finitely many double cosets of SL₂(Z_p), a compact set; all others are integral. The real displacement condition also bounds entries (Cartan decomposition). Therefore entries have bounded common denominator and bounded real absolute values, leaving finitely many rational matrices. This is metric properness.

However every geodesic line of X lies in a Euclidean plane. Indeed, each coordinate of a product geodesic is a constant-speed geodesic or a constant point. At least one coordinate is nonconstant, and any other coordinate either already supplies a line or can be replaced by a complete line through its constant point (H² and regular trees are geodesically complete). Vary independently in these two coordinate lines, retaining the prescribed linear motions of all remaining coordinates when needed. More formally a product line is (s↦γ_1(a_1s),γ_rest(s)); if the rest is nonconstant it is a line with positive speed, and the product of these two lines is a flat plane containing the original. If rest constant, select a line in another factor. This argument also works in the ℓ² completion. Thus no line is rank one or contracting: in the flat plane arbitrarily large balls disjoint from the line have nearest projections of unbounded diameter. The usual proper-action-plus-rank-one WPD argument cannot be applied by simply passing to the full proper arithmetic product.

## 3. Infinite commensurated elliptic peripherals force boundedness in acylindrical actions

This observation applies to **any** isometric acylindrical action H↷Y on a geodesic δ-hyperbolic space, unrelated to arithmetic geometry. If an infinite commensurated subgroup A has bounded orbit, then H has bounded orbit.

Take one bounded A-orbit B and let r=inf_y sup_{b∈B}d(y,b). Choose x with radius at most r+1. The set of all such approximate centers has uniformly bounded diameter C(δ), by the standard midpoint inequality: if x,y are both centers and m their midpoint, then sup_{b∈B}d(m,b)≤r+1−d(x,y)/2+O(δ), whereas the radius is at least r. Thus d(x,ax)≤C(δ) for all a∈A. For h∈H, the point hx is correspondingly moved by at most C(δ) under every element of hAh⁻¹. The intersection A∩hAh⁻¹ is infinite by commensuration, and all its elements move both x and hx by at most C(δ). Acylindricity therefore bounds d(x,hx) uniformly in h. QED.

In the residual arithmetic branch A is infinite and Zariski dense, thus not virtually cyclic. By [Osin's acylindrical action trichotomy](https://arxiv.org/abs/1304.1246), any non-elementary acylindrical H-action must itself have non-elementary A-action. In particular one cannot construct such an action by making A elliptic (e.g. coning it off as a peripheral subgroup). This does not exclude an acylindrical action in which the infinitely generated free-like A is already non-elementary.

## 4. No infinite small commensurated subgroup

If C≤H is infinite virtually solvable, its connected Zariski closure in NIU is a positive-dimensional torus: a solvable connected closure is triangularizable, and the diagonal map on the subgroup in a Borel is injective because unipotents are excluded; alternatively use classification of NIU solvable subgroups from prior global-small-edge note. Finite-index subgroups have the same identity component of Zariski closure. Thus every commensurator of C normalizes this torus, so Comm_H(C) lies in a proper algebraic subgroup. C cannot be commensurated by all of the Zariski-dense H. This reinforces the distinction between the genuinely commensurated arithmetic vertex groups (which are large) and small projective point stabilizers (which may be malnormal up to center but are not infinite commensurated peripherals).

## Conclusion

The usual WPD/axis-projection method fails at local factors and finite products by density. The proper full product cannot supply contracting axes by its product geometry. Global acylindrical peripheral actions are additionally constrained by the commensurated A: making A elliptic forces the whole action elliptic. These arguments do not establish that H has no non-elementary acylindrical action whatsoever, nor do they construct a small-edge splitting by other means. The NIU step remains unresolved.
