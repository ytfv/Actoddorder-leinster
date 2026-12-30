# Root-of-unity specialization with one denominator prime

Status: positive bounded-S representation construction in a checkable class of two-generator stages; no cofinality theorem for actual H. This is distinct from requiring a character component through the trivial representation.

## 1. Monicity of alternating trace polynomials at prime-order torsion traces

For A,B∈SL₂ write x=tr A, y=tr B, z=tr AB. If w=a^{e₁}b^{f₁}⋯a^{e_s}b^{f_s} is cyclically reduced alternating with all exponents nonzero, its trace polynomial has degree s in z and leading coefficient
  ∏_{i=1}^s U_{e_i−1}(x) U_{f_i−1}(y),
where U is the normalized Chebyshev sequence U₀=1,U₁=x with the usual recurrence, extended to negative exponents. Indeed A^e=U_{e−1}(x)A−U_{e−2}(x)I and similarly for B; the term retaining all A and B factors gives tr((AB)^s), monic of degree s. Any omitted factor lowers at least one of the numbers of A,B factors; combine adjacent blocks and use the same expansion/induction to bound their alternating degree by s−1.

Choose a sufficiently large odd prime R dividing none of these nonzero exponents, and specialize x=ζ+ζ⁻¹,y=η+η⁻¹ with ζ,η any primitive Rth roots of unity. Every factor U_{e−1}(ζ+ζ⁻¹)=(ζ^e−ζ⁻e)/(ζ−ζ⁻¹) is an algebraic unit: numerator and denominator are associates among primitive-R cyclotomic differences. The same holds for y. Therefore imposing any algebraic-integral target for tr(w) yields a polynomial in z monic up to a unit; every z-root is an algebraic integer.

For such an integral triple, realize
  A=diag(ζ,ζ⁻¹),
  B=[[u,1],[uv−1,v]],
  u=(z−ζ⁻¹y)/(ζ−ζ⁻¹),  v=y−u.
This gives determinant one and prescribed traces. Matrix entries are algebraic integers outside the single rational prime R by cyclotomic denominator arithmetic. If the triple belongs to an irreducible character, this representative realizes that character up to conjugacy and hence satisfies all group relations defining it.

## 2. Two-generator dominant character component criterion

Let J be any two-generated stage, with natural rational Zariski-dense representation. Suppose a detecting component X of its SL₂ character variety has dimension at least two, where detecting means that for a prescribed fixed g∈J the function tr(g)−2 is not identically zero. (For the natural NIU point and nonidentity g this is automatic.) Character coordinates x,y,z for two generators give the usual affine three-space; restrict to the absolutely irreducible locus, which must be nonempty on the chosen component.

At least two of x,y,z are algebraically independent on X. By Nielsen changing the generating pair among (a,b),(a,ab),(b,ab), take those to be the two individual traces x,y. The projection of X to this plane is dominant. If J is free, choose arbitrary algebraic-integral z in the open detecting locus. Otherwise take any nonidentity word relator w on the new pair. It cannot be a pure generator power after cyclic reduction, since that would pin one of the dominant individual traces to finitely many values. Thus w has a cyclically alternating form as in section 1, and P_w(x,y,z)=2 on the component. This trace equation is only used to obtain integrality of z; all group relations are enforced by choosing a point of X itself.

The open detecting irreducible locus has a constructible image containing a nonempty Zariski-open subset of the x,y plane. For every sufficiently large R the grid of independent primitive-R trace choices for x and y meets this open: its size in each coordinate is (R−1)/2, and no fixed nonzero polynomial can vanish on all such grids of unbounded size. Avoid primes R dividing exponents in the relator. Take z on the detecting component above that pair. Section 1 makes it integral, and gives a number-field representation integral outside R, with tr(g)≠2. No bound on relator length, number of relations, or coefficient field degree is needed.

Thus if this component property held for a cofinal family of actual two-generator stages containing one fixed g, the literature4 bounded-denominator criterion (k=1) would contradict Springer. The property is not known cofinally.

## 3. One-relator torsion special case

For J=<a,b | w^m=1> with m≥3, suppose the natural NIU image has a,b of infinite order and w has order≥3. Put c=tr(w) at natural (a root-of-unity trace different from ±2). The equation P_w(x,y,z)=c describes actual w^m=1 solutions: determinant one and distinct eigenvalues equal to the prescribed roots of unity force the matrix relation, not just its trace.

At the natural point all leading Chebyshev factors from section 1 are nonzero because a,b have infinite order and rational semisimple eigenvalues not roots of unity. The component through natural of that hypersurface therefore dominates the x,y plane (finite polynomial projection after inverting its leading coefficient). The irreducible detecting locus for any nonidentity fixed g is nonempty there, so section 2 applies. This yields a concrete root-of-unity specialization for torsion one-relator stages, even with large varying syllable exponents.

None of these stage hypotheses has been established for arbitrary NIU H. This construction is a bounded-denominator alternative under a low-dimensional geometric condition, not an actual short-word collision in the selected fixed-F problem.
