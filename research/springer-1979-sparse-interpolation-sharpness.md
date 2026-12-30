# Sharpness of the sparse-interpolation bound at a unipotent target

30 December 2026. Partial obstruction only; not a counterexample to 19.79. Reference: quotient branch research/springer-1979-group-ring-interpolation.md. That note proves that for an unipotent-free H≤SL2(Q) and X∉H, a simultaneous rational group-ring interpolant for X through Sym^N needs support ≥2N+1. The following realizes equality for every N in one explicit Zariski-dense rational group, with X a nonidentity unipotent.

Set

    X = [[3/2,-1/2],[1/2,1/2]],
    t = diag(1/2,2),
    g = X t^(-1) = [[3,-1/4],[1,1/4]].

All matrices have determinant 1. X has trace 2 and is nonidentity. The g trace is 13/4>2, so g is real hyperbolic. Its fixed points on RP^1 are not the two eigenlines of t (the off-diagonals of g are nonzero).

## Construct a free unipotent-free rational subgroup

Let e1,e2 denote the two t eigenlines. For every nonzero integer k, the four entries of g^k are nonzero. To prove this for k>0, set s_0=0,s_1=1,s_(k+1)=(13/4)s_k-s_(k-1). Cayley-Hamilton gives g^k=s_k g-s_(k-1)I. Both off-diagonals are nonzero. The ratios r_k=s_(k-1)/s_k begin at r_1=0, r_2=4/13 and obey r_(k+1)=1/(13/4-r_k), so for k≥2 they are increasing and in [4/13,1). This follows inductively from monotonicity of the recurrence on [0,1), which maps that interval into (0,1). Neither diagonal coefficient g_ii (3 or 1/4) can equal r_k; both diagonals of g^k are nonzero. Negative k follows by inversion, which swaps diagonal entries and negates off-diagonals. Thus g^k never maps either t eigenline to either t eigenline.

Choose two small disjoint closed intervals D1,D2 in RP^1 about e1,e2 and put D=D1∪D2, avoiding the g fixed points, such that g^k D∩D=∅ for every k≠0, with the closure A of the union of all these nonzero translates also disjoint from D. Such a simultaneous choice is possible: first use the uniform convergence of g^k toward its attracting/repelling fixed points on compact sets away from the opposite fixed point for all sufficiently large positive/negative k; those fixed points avoid e1,e2. Then handle the remaining finitely many k by shrinking the intervals, using the previous paragraph. In particular A is compact and avoids e1,e2.

For some sufficiently large integer M≥2, for every nonzero integer l, t^(Ml) maps A into the interior of D1 or D2 according to the sign of l, by the same uniform dynamical convergence. Meanwhile g^k maps D into A for each k≠0. This is ping-pong, proving H=<g,t^M> is free of rank two. In fact every nonidentity element is hyperbolic. A nontrivial cyclically reduced mixed word, after cyclic conjugacy, has initial t-power and final g-power. It maps D into the interior of one D_i, hence has a fixed point there by interval continuity. Its inverse maps A into an interval g^k D_j⊂A: the penultimate factor when evaluating leftmost-first notation is a t-power that maps A into a single D_j, and the leftmost g-power maps that interval into A. Thus the inverse maps that closed interval into itself and has a fixed point there. The two fixed points are distinct because A∩D=∅. The word is not projectively identity because it maps D into only one component. A nonidentity orientation-preserving real projective Möbius transformation with two fixed points is hyperbolic. Pure powers of g or t^M are hyperbolic directly; conjugating preserves this property. In particular H has no nonidentity unipotent and X∉H. It is Zariski-dense in SL2 since free rank two is not virtually solvable, while each proper algebraic subgroup of SL2 is virtually solvable.

## Exact rational interpolation

Write z for a nonzero rational scalar and T(z)=diag(z,z^(-1)). For each j≤N the entries of Sym^j(g T(z)) are Laurent polynomials in z with rational coefficients and powers between -j and j. The target is X=g T(1/2). Select the 2N+1 distinct rational nodes z_k=2^(-Mk), 0≤k≤2N. Evaluation of Laurent polynomials of powers -N,...,N at these nodes is an invertible rational linear map: multiply each node's value by z_k^N and use ordinary polynomial Vandermonde interpolation of degree ≤2N. Hence there are rational c_k such that for every Laurent polynomial f in this space,

    f(1/2)=Σ c_k f(z_k).

Taking f=1 gives augmentation one. Applying the same identity entrywise to every Sym^j(g T(z)) for j≤N gives the exact simultaneous group-ring interpolation at X by support elements g t^(Mk)∈H. All coefficients are nonzero, either from the explicit Lagrange formula (1/2 is not a node since M≥2) or from the lower bound 2N+1 for unipotent-free H. Thus the minimum support is exactly 2N+1 for all N.

Finally, rational GL2 conjugacy sends X to U(1) since every rational nonidentity unipotent of trace 2 is conjugate to this Jordan matrix. Conjugate H simultaneously; the interpolation identities are preserved under each symmetric-power conjugacy. Thus this is exact sharpness even at U(1).

## Limitation

This example establishes that the geometric 2N bound cannot be improved for arbitrary Zariski-dense unipotent-free rational subgroups using rational sparse interpolation. It does not satisfy no finite quotients or uniqueness of irreducible representations, and its coefficients are rational rather than necessarily integral. The full uniqueness hypothesis must supply additional arguments to exclude linear-support interpolants of size 2N+1 or to force smaller support. No solution of 19.79 asserted.
