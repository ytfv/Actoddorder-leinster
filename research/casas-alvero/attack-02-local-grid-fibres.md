# Attack 02 — reduce Hypothesis L to local fibre isolation at the grid

**Status:** exact reformulation and research plan; no general proof claimed.  
**Primary source:** Ghosh, arXiv:2501.09272v3, Theorems 5.2 and 5.5, Lemma 7.6, §7.3.

## 1. The right pointwise question

Fix n, a word j, and an unused label u. Let q=n-2, let m=(y_1,...,y_q), and let

    I_{j,u} = (Q_{2,u,c},...,Q_{n-1,u,c}) subset Q[c,y],
    b_n = (n-1)!,
    b^0_{j,u} = ev_{y=0}(I_{j,u}:m^{b_n}).

Ghosh's Lemma 7.6 gives the exact equivalence, for a coefficient point c^0:

    c^0 notin V(b^0_{j,u})
    iff
    there are A,epsilon>0 such that
      ||Q_{u,c}(y)|| >= A ||y||^{b_n}
    for ||y||<epsilon and ||c-c^0||<epsilon.

In particular, the local obstruction ideal is not an arbitrary proxy: it exactly detects failure of a uniform local estimate at c^0.

For Hypothesis L, the finite coefficient set is G_n. Therefore the direct target is:

    For every (j,u) for which 0 is an isolated zero of Q_{u,1},
    and every c^0 in G_n,
    c^0 notin V(b^0_{j,u}).

Equivalently, the family Q_{u,c^0} has an isolated zero at y=0 for every relevant grid point c^0. Indeed, an isolated zero gives a local Artinian intersection algebra; the local Bézout bound is b_n, so m^{b_n} vanishes in that local algebra and Lemma 7.6 applies. Conversely, the estimate forces the zero at the origin to be isolated.

This is a much sharper computational target than constructing the global maximal admissible open set or its positive-dimensional-fibre obstruction ideal.

## 2. A crucial warning: the naive tangent-cone test is circular

Write

    Q_{i,u,c}(y) = fbar_i(y) + c_i gammabar_i(y),

where fbar_i is homogeneous of degree n-i and gammabar_i has degree n+1-i. The lowest homogeneous forms fbar_2,...,fbar_{n-1} are precisely the restrictions of the Casas–Alvero witness equations to z_u=0.

If these lowest forms have no common nonzero zero, then a compactness argument on the unit sphere gives a uniform estimate for bounded c. This is a valid sufficient criterion, but it is not a new route to the conjecture: by the witness/regular-sequence reformulation, proving that these forms have no nonzero common zero is exactly the degree-n regularity statement one is trying to establish.

So do not present a Groebner check of the tangent cone as a general solution. It can verify known small degrees or provide a conditional lemma, but it risks simply re-solving the original problem in a different notation.

## 3. The legitimate reduction from all grid points to a distinguished slice

Ghosh's Theorem 5.5 gives a useful reduction under the induction hypothesis C(n,w-1).

Suppose the word j uses w>=3 distinct labels. Let nu be the first position in the specified reverse indexing where the selected label changes, put i_*=n-nu+1, and define

    H_j = {c : c_{i_*}=nu},
    G^*_{n,j} = G_n intersect H_j.

Under C(n,w-1), Theorem 5.5 proves that the following are equivalent:

1. The only common zero of fbar_2,...,fbar_{n-1} is the origin.
2. A uniform local estimate holds for c restricted to H_j near G^*_{n,j}.
3. In a sufficiently small neighbourhood of the origin and G^*_{n,j}, the only zero of Q_{u,c}(y) is y=0.

When these hold, the exponent can be taken to be q=n-2.

The slice has size

    |G^*_{n,j}| = q!/(n-nu),

rather than |G_n|=q!. This is a genuine reduction in the conditional induction step, but note the logical limitation: condition 1 is itself the desired regularity statement for this word. Theorem 5.5 does not prove it unconditionally.

## 4. Exact finite computation to attempt

For each small n and each symmetry class of (j,u):

1. Normalize j_1=1 and u=n by relabelling.
2. Enumerate the distinct-label pattern of j_2,...,j_{n-1}, not all raw words independently.
3. If an induction hypothesis C(n,w-1) is available, compute only the distinguished slice G^*_{n,j}; otherwise retain the full G_n.
4. Substitute each rational grid point exactly into Q_{i,u,c}. All coefficients are rational.
5. Compute the local dimension at m=(y_1,...,y_q) of the ideal I(c^0)=(Q_{2,u,c^0},...,Q_{n-1,u,c^0}).
6. A zero-dimensional local quotient means the origin is isolated and the point passes the test. A positive local dimension is an explicit obstruction to Hypothesis L for that pair and grid point.
7. Independently verify every claimed local dimension certificate. A global affine dimension computation is not enough: other components away from the origin must not be confused with a component through the origin.
8. Record separately whether the premise that Q_{u,1} has an isolated zero holds. Cases failing that premise are irrelevant to Hypothesis L.

A useful certificate for an isolated origin is a local identity

    h(y) y_k^{b_n} = sum_i A_{ki}(y) Q_{i,u,c^0}(y),

where h(0) is a nonzero rational number. This identity is directly checkable by exact polynomial expansion and proves the required local containment. It is preferable to reporting only a black-box dimension output.

## 5. What would count as progress

- **A counterexample to Hypothesis L:** a word (j,u), a verified isolated zero of Q_{u,1}, and a grid point c^0 for which the origin is not isolated in Q_{u,c^0}. This would invalidate this conditional route as stated, not disprove Casas–Alvero.
- **A positive finite-degree result:** exact certificates for every relevant word and grid point in a fixed degree. This proves Hypothesis L in that degree.
- **A general theorem:** a structural argument showing local isolation at all relevant grid points, or a uniform certificate construction depending on n and the witness pattern. This would prove Hypothesis L and hence the conjecture by Theorem A.

## 6. Do not confuse local and global obstructions

The ideal b^0_{j,u} controls the local estimate required by Hypothesis L. The separate ideal b^fib_{j,u} in Lemma 7.7 detects positive-dimensional components anywhere in the affine fibre. The latter is needed for Ghosh's largest admissible Zariski open set in Theorem 7.8, but it is not a necessary condition for Hypothesis L. Avoid computing b^fib unless a separate argument genuinely needs global finite fibres.

## 7. Immediate next mathematical task

Build a verified local-standard-basis workflow for rational specializations, beginning with n=5 and n=6. The output must distinguish:
- isolated origin;
- positive-dimensional component through the origin;
- positive-dimensional components not passing through the origin;
- failure of the premise at c=1.

Do not use ordinary global Groebner dimension as a substitute for local dimension. Do not claim a positive result from a finite scan beyond the degrees and cases actually exhausted.


## 8. Logical audit: this is exact, but not an easier problem by itself

The companion [Audit 01](attack-01-equivalence-audit.md) records the key point from Ghosh's Theorem 5.2: for a fixed word and unused label, absence of a nonzero common zero of the lowest homogeneous forms is equivalent to the uniform estimate near the finite grid. The nontrivial converse uses the fractional-linear deformation in Ghosh's proof.

Combining that theorem with Lemma 7.6 means the pointwise local-fibre formulation above is an exact algebraic restatement of the same obstruction. It is not, on its own, a reduction in mathematical difficulty. A primary-decomposition calculation may still produce a useful certificate or reveal a pattern, but it must be compared against the homogeneous system and must not be advertised as a shortcut.

Theorem 5.5's distinguished-slice reduction is conditional on the lower-witness induction hypothesis. It compresses the finite parameter set in that induction step; it does not dispose of the homogeneous obstruction unconditionally.

**Updated standard for a meaningful computational result:** report both (a) the homogeneous common-zero test and (b) the local fibre decomposition at the relevant grid point, explain the theorem connecting them, and identify what new structural information the latter calculation reveals. If it reveals none, prioritise the homogeneous formulation.
