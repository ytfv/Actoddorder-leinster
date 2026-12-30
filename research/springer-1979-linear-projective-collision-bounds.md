# Linear projective collision bounds
30 Dec 2026. Independent improvement of the quotient branch determinant-level / approximate-spread rank criteria. All vectors are nonzero real 2-vectors; rational inputs yield exact rational collisions. This is an unconditional configuration theorem, not existence of the needed short-block family.

## Theorem 1: cardinality linear in distinct absolute levels
Suppose m vectors v_i have pairwise nonzero determinant, and the absolute determinants |det(v_i,v_j)| for i≠j take k distinct values. Then m≤32k for m≥2.

Proof. For each i and each nonzero signed determinant level λ, draw the line det(v_i,x)=λ. There are at most L=2mk distinct lines, since different i give different directions by the nonzero determinant hypothesis, and same i gives different parallel lines. Each of the m points v_j lies on exactly one line from family i for i≠j; hence I=m(m−1) incidences. Join consecutive incident points along every line. This is a simple graph on m vertices (two points determine a unique line). It has E≥I−L edges. Its straight-line drawing has at most L²/2 crossings counted by unordered pairs of crossing edges: two lines intersect at most once; no edge contains a nonincident vertex because all consecutive points on it were included. A perturbation at multiple crossings yields no larger number of pair crossings.

For completeness, if E≥4m then the crossing inequality X≥E³/(64m²) follows by retaining each vertex independently with probability p=4m/E. In the induced drawing, planar edge bound after deleting one edge per crossing gives p²E≤3pm+p⁴X in expectation (crossing edges have four distinct endpoints). Substitute p.

If m>32k, k≥1, m≥33 and E≥m(m−1−2k)>m²/2≥4m. Thus X>m⁴/512, whereas X≤L²/2≤2m²k². These force m<32k, contradiction. QED.

Equivalently a collection of more than 32k vectors whose nonzero determinant absolute values belong to a list of k levels has an exact projective collision (zero off-diagonal determinant). This improves asymptotically over the existing verified rank bound (k+1)² for k large. Its constant is not optimal. Linear order is optimal: v_i=(1,i), 1≤i≤m, has k=m−1.

## Theorem 2: spread linear in cardinality
Suppose all pair determinants are nonzero and their absolute values lie in [a,B], 0<a≤B. Then
    m ≤ 2(1+floor(2B/a)).
Proof. Select a pair u,v of maximum absolute determinant B'≤B; change to its basis, so every vector has |x|,|y|≤1 by Cramer's rule and maximality. Every pair's determinant in these coordinates has absolute value≥a/B'. Partition the vectors into |x|≥|y| and |x|<|y|. In the first class x≠0 and slopes t=y/x are in [-1,1]; for two vectors the absolute determinant is |x_i x_j|·|t_i−t_j|≤|t_i−t_j|. Therefore all slopes differ by at least a/B'. The interval accommodates at most 1+floor(2B'/a) such slopes. The second class is identical with coordinates swapped. Sum and use B'≤B. QED.

The result holds even after arbitrary nonzero individual real rescalings of the input, just as the rank criterion did. Thus a family meeting m>2(1+floor(2B/a)) has an exact zero determinant or else violates its stated determinant spread condition. This replaces the Chebyshev-based square-root/logarithmic necessary lower bound by a linear bound B/a≥(m−2)/4. Again linear order is optimal by (1,i).

## Relevance to the subgroup problem
For the existing word-family line test with evaluated vectors y_i=w_i v_n and distinct formal cyclic cosets, either cardinality criterion above can replace the older quadratic/approximate rank inequalities; then a rational endpoint collision implies the short-alternation witness with ≤2L relative block length according to the previous reduction. But neither statement supplies a family meeting these hypotheses in an actual Springer group. In particular the prior disjoint-cone result already forbids such a family at sublogarithmic L for any NIU fixed subgroup. The improved bounds sharpen necessary determinant diversity of every such collision-free candidate but do not establish U in H. The proof is independent mathematical text, not a Lean-checked replacement for ProjectiveCollision.lean.
