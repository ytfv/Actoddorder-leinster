# Uniform weak approximation cannot beat the trace-quadric threshold in the adelically discrete branch

This is a quantitative obstruction using the actual hypothetical group, not a reserve-prime countermodel. It does not solve selective approximation to a particular rational hypersurface.

## 1. Precise dichotomy

Let H≤SL₂(Q) have no nontrivial finite quotient and be locally dense in each place, and assume provisionally that it has no infinite-order element of globally integral trace. Then H∩SL₂(Z) is finite: it is a torsion subgroup of the virtually torsion-free group SL₂(Z). Consequently H is discrete in the finite adeles, since its intersection with the compact open K=∏_p SL₂(Z_p) is finite and a smaller compact open subgroup excludes the remaining nonidentity elements. Conversely if H is jointly dense in the full finite adeles, H∩K is dense in K and cannot be finite, and its intersection with a torsion-free finite-index subgroup of SL₂(Z) yields an infinite-order integral-trace element. Thus the difficult branch is local density without full finite-adelic density.

For g∈SL₂(Q), let d(g) be the least positive integer clearing all entries. Its local valuation is the nonnegative Cartan exponent k_p, since determinant one implies the maximum of the entry norms equals p^{k_p}. At p, the number of right K_p cosets of exponent k≥1 is p^{2k}(1+1/p). Hence for d≥1 the total number of right K cosets of denominator exactly d is d²∏_{p|d}(1+1/p).

Every such coset meets H in at most |H∩K| elements: if h₁,h₂∈H∩gK then h₁⁻¹h₂∈H∩K. Therefore
```
# {h∈H : d(h)≤D} ≤ |H∩K| Σ_{d≤D} d²∏_{p|d}(1+1/p) = O_H(D³).
```
For the upper bound, expand the product as Σ_{e|d} μ²(e)/e and sum d² over multiples of e, yielding O(D³ Σ_e e⁻²). This bound has no real-height restriction.

## 2. Uniform local-target approximation cost

Fix a compact real 3-dimensional coordinate box of SL₂(R) with nonempty interior, and finitely many p-adic coordinate boxes. At real scale ε, one can choose ≫ ε⁻³ pairwise disjoint target boxes. At the p-adic places with precision n_p one can choose ≫ p^{3n_p} disjoint target boxes. Put M=∏ p^{n_p}. These claims follow from the usual three-entry chart with one entry invertible, solving the fourth entry by the determinant equation. The boxes may be chosen inside fixed compact patches.

If an approximation theorem asserts the existence of h∈H with d(h)≤D(ε,M) in every such simultaneous local target, then the disjointness and the counting bound force
```
D(ε,M) ≫_H M/ε.
```
This is a *necessary lower bound* on any uniform approximation exponent for the actual hypothetical group in this branch.

## 3. Even uniform approximation on the trace-two hypersurface is too expensive

Fix nonsplit a,b∈H of distinct traces, and suppose the rational trace-two conjugator quadric from the preceding norm-quadric note is nonempty. Let
F(g)=tr(a g b g⁻¹)−2.
On a smooth rational patch of F=0 in SL₂, the real dimension is two and the p-adic analytic dimension is two. At a rational smooth point, for any good prime p there is a local chart of the surface (implicit function theorem); at any fixed finitely many good primes, choose compact smooth patches. The trace surface is smooth here, e.g. for distinct traces a stationary point of the trace functional would mean a commutes with gbg⁻¹, but commuting determinant-one matrices with trace-two product and a nonsplit torus would force gbg⁻¹=a⁻¹ and equal traces.

Choose ≫ε⁻² disjoint real ambient neighborhoods of size O(ε) centered on the surface, and ≫p^{2n_p} disjoint p-adic ambient congruence neighborhoods centered on the surface at each good prime p. Each corresponding simultaneous target satisfies
```
|F(g)|∞ ≤ C ε,   v_p(F(g)) ≥ n_p−C_p.
```
The second assertion follows from local Lipschitz continuity on a compact coordinate chart. For notational simplicity fix the finite set of good primes while letting the precisions increase; all constants are fixed.

There are ≫(M/ε)² disjoint simultaneous targets on this surface. **Uniform approximation even to all these surface targets therefore needs**
```
D(ε,M) ≫_H (M/ε)^(2/3).
```

On the other hand, choose fixed integer L clearing the coefficients of the quadratic polynomial F on SL₂ (inverse is adjugate). Then L d(g)² F(g)∈Z. At the selected p-adic places the congruence neighborhoods lie in a fixed compact set, so p-valuations of d(g) are bounded; for the following lower bound it suffices they are nonnegative. If F(g)≠0 this integer is divisible by a fixed-constant multiple of M, while its real absolute value is ≤C L d(g)² ε. Thus
```
F(g)≠0  ⇒  d(g) ≫ (M/ε)^(1/2).
```
Equivalently an approximation with a sufficiently small fixed constant at the exponent 1/2 forces F(g)=0 exactly. Since traces a,b differ, this then produces a nonidentity unipotent in H.

But exponent 1/2 is *strictly below* the necessary uniform surface exponent 2/3. Consequently a proof based on uniform local approximation to this entire hypersurface cannot possibly achieve the integer-clearing threshold. Whole-group approximation is even farther away (exponent ≥1). This rules out improving a generic strong-approximation estimate until it beats the threshold uniformly, without changing the kind of target selection.

More generally, amongst these disjoint surface targets the fraction meeting H at denominator ≤(M/ε)^α is O((M/ε)^{3α−2}); for α=1/2 this is at most O((M/ε)^−1/2). A successful argument needs exceptional, adaptively selected hypersurface targets or a special arithmetic relation, not uniform coverage.

## 4. Logical scope

The counting lower bound is valid in the actual hypothetical discrete branch and is compatible with no finite quotients and exact all-degree trace pinning. Neither of those additional hypotheses currently supplies the required exceptional-target theorem. This note does not rule out hitting *one* specially chosen rational point or varying the a,b conjugacy classes/primes together; it only shows why a uniform quantitative weak-approximation improvement of the standard kind cannot settle the problem through the square-denominator clearing argument. No proof of integral trace or unipotent existence is obtained.