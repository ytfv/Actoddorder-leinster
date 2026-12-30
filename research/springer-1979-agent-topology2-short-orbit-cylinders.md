# Short relative orbit geometry: disjoint cylinders and determinant diversity along chains

Use the user's fixed-alphabet short-alternation problem (research/springer-1979-short-alternation.md) and the projective collision/rank criterion 5c78868c61e356898bad6c669cc9d2d68095fd91. No sublogarithmic relation is obtained. This note gives a sharper geometric obstruction to attempts based only on long translate blocks, topological density or moving arithmetic presentations.

Fix a finitely generated free real-dense NIU subgroup F≤SL2(Q), fixed symmetric alphabet S, and n→∞. Work in shifted basis by V(−n), so the external shear becomes U(k), v_n=(1,n)^T becomes e1, and short F block f=D^−1[[a,b],[c,d]] becomes
```
g_f = [[A,B],[C,E]]
    = D^−1 [[a+nb, b], [c+n(d−a)−n²b, d−nb]].
```
Let L=L(n), M=(2K)^L where K=max_{s∈S} M(s), and assume L=o(log n), so M=n^{o(1)}. Include only nonscalar projective F factors of word length≤L. In particular every such f has rational height ≤M.

## 1. Strong cone estimates

Uniformly for these f and n large,
```
|C| ≥ c n/M,
(|A|+2|B|+2|E|)/|C| ≤ C₀ M/n =: δ_n → 0.
```
If b≠0, estimate |D C|≥n²|b|−2nM−M, and numerator of the displayed ratio is O(n|b|+M), so in fact |C|≫n²/M and ratio O(1/n). If b=0, NIU and nonscalarity imply d−a≠0; then |D C|≥n−M, while numerator is O(M). This proves both estimates (denominator cancels in the ratio).

Use the cone of slopes t=y/x in C₀=[−2,2]. For z=(x,y) therein write g_f z=(P,Q). We have |Q|≥(1−δ_n)|C||x| and |P|≤δ_n|C||x|, hence |P/Q|=o(1). Thus for k∈Z\{0},
```
|P+kQ| ≥ (1−2δ_n)|k||C||x|,
|Q/(P+kQ)| ≤ 2.
```
Every block U(k)g_f preserves the cone and expands absolute first coordinate by at least c'|k|n/M. The final g_f without a left shear expands the lower coordinate similarly from the cone input.

## 2. Disjoint relative cylinders and closure dimension

Define projective contractions
```
T_{k,f}(t)=(C+Et)/(A+Bt+k(C+Et)),   t∈[−2,2].
```
Their derivatives equal 1/(A+Bt+k(C+Et))² by determinant one, so
```
Lip(T_{k,f}) ≤ C₁ (M/(n |k|))².
```
Their images are pairwise disjoint for distinct pairs (k,f) with f projective. For differing k, the reciprocal slope lies in a small interval about k, disjoint from intervals about the other integers. For equal k and distinct f_1,f_2, intersection would imply g_{f₂}^{−1}g_{f₁} sends some point of C₀ into C₀. Its underlying rational F matrix is nonscalar of height≤2M²=n^{o(1)}, and the same estimates show it sends C₀ entirely into near-vertical |x/y|=o(1), disjoint from C₀. Contradiction.

For every fixed s>1/2,
```
Σ_{k,f} Lip(T_{k,f})^s
 ≤ #F_L · (C₂ M/n)^(2s) · Σ_{k≠0}|k|^(−2s) → 0,
```
since #F_L≤(2|S|+1)^L=n^{o(1)}. For large n this is <1. Thus the countable iterated-function-system limit set has Hausdorff dimension ≤s by covering with length-r cylinders and summing their s-diameter costs. Its closure adds only points from finite prefixes followed by the limit t=0 of branches with |k|→∞: from a convergent sequence of coded points, either the first differing unbounded k appears after finitely many common prefixes (giving this accumulation point), or extract a subsequence with stable prefix at every depth and limit an infinite code. The same countable post-prefix set covers finite-word orbit endpoints.

Every evaluated projective line of a formal right cyclic coset with F-blocks≤L belongs, in shifted coordinate, to this closure or one of its finitely many g_f-images (a leading F syllable); strip right t-powers because they fix e1. Therefore the closure of the entire short-block projective orbit has real Hausdorff dimension at most 1/2+o(1) along any sublog L sequence. Möbius images preserve dimension on compact projective circle.

This is a concrete geometric reason ordinary real density of the enlarged arithmetic group does not locate any witness in the sublog-relative language: the closure of the restricted language's projective orbit is a thin Cantor-type set despite full Γ_T density. Its cylinders already separate all codes under NIU, even with unbounded integer external powers and unbounded number of blocks.

## 3. Linear determinant-level diversity on nested chains

Consider any nested chain of distinct formal right cyclic cosets
```
w_i=f₁ t^{k₁} f₂ ... t^{k_{i−1}} f_i,  i=1,...,m,
```
with all f_j nonscalar and blocks≤L, k_j nonzero integers. Let y_i=ev(w_i)v_n. For i<m, the determinant det(y_i,y_m) equals the lower coordinate of the shifted suffix
```
g_{i+1} U(k_{i+1}) ... U(k_{m−1})g_m e₁
```
(up to sign; the omitted leading U(k_i) leaves the lower coordinate fixed). Start with g_m e1=(P,Q), Q≠0 and |P/Q|=o(1). Adding the next U(k) on the left gives a cone vector with absolute first coordinate ≥(1−o(1))|kQ|. Adding the next g then gives a lower coordinate of magnitude at least c(n/M)|Q|, again with ratio |P/Q|=o(1). Iterating backwards along the suffix, the absolute determinants |det(y_i,y_m)| strictly increase as i decreases, since c n/M→∞. Thus this chain realizes at least m−1 different nonzero determinant levels.

In particular the signed-rank criterion m>(k+1)^2 cannot be triggered just by arbitrarily long nested translate paths, even with varying coefficients and arbitrarily large shear exponents. Branching families with exact determinant concentration would be needed, and under NIU the disjoint projective cylinders show that an actual collision cannot occur at this radius.

## 4. Consequence for movable pinning

The movable equation system R from d12ee908 can be solved in each enlarged arithmetic group, but a solution with short lifts would have to be accessible through this extremely restricted language. Ordinary arithmetic generation, topological density, projective orbit transitivity and bounded total presentations supply no implication that any particular conjugacy class of solutions intersects the language. Even moving the solution by external t-powers preserves relative radius without reducing it.

The additional full-Springer pinning hypothesis is precisely what makes a nonidentity solution impossible in the formal free product. It has not yet supplied any mechanism forcing such a solution into the short-language image, which the estimates here show cannot be obtained by generic geometric orbit approximations under NIU. No proof of the requested liminf zero is made.
