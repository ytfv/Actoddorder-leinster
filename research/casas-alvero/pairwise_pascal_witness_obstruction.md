# Pairwise interior-witness obstruction via Pascal minors

**Status.** An unconditional all-degree necessary condition for any pair of interior root labels, with the convex-hull boundary-witness lemma proved explicitly below. This is not a proof of the unrestricted conjecture.

## Theorem

Let f be a nontrivial monic complex Casas–Alvero polynomial of degree n. Let M be its maximum root multiplicity and let δ=n−M. The derivative orders n−k, 1≤k≤δ, are all at least M. A root on the boundary of the convex hull cannot witness any of these derivatives: by the boundary form of Gauss–Lucas, if a derivative has a root at a supporting-line point, the preceding polynomial has a root there too; iterating would force the original root multiplicity to exceed the derivative order. Hence each such derivative has an interior root witness.

**Boundary-witness justification.** Let L be a supporting line at a boundary point z₀. Every derivative of f has the same centroid c as f: if f has degree n and leading coefficients a_n,a_{n−1}, its centroid is −a_{n−1}/(n a_n), and differentiating preserves this value. Since c is a positive-multiplicity average of all roots, it lies in the relative interior of their convex hull; in particular, it lies strictly on the inner side of L. By Gauss–Lucas, the roots of every derivative remain in the original hull. If z₀ is a root of P′ for one of these successive derivatives P, then z₀ belongs to the hull of the roots of P and is on its supporting boundary. That hull also contains c, which is strictly off L. If it is two-dimensional, rotate/translate so all its roots lie in Re z≥0 and z₀ lies on Re z=0. If P(z₀)≠0, then
\[
0=\frac{P'(z₀)}{P(z₀)}=\sum_j\frac{m_j}{z₀-a_j}.
\]
For every root a_j off L, Re(1/(z₀−a_j))<0; roots on L contribute purely imaginary terms. At least one root is off L because c is in the hull, so the sum has strictly negative real part, a contradiction. If the root hull of P is one-dimensional, it is a segment containing c and z₀; because c is off L and z₀ lies on L, z₀ is an endpoint, and all other roots lie strictly on the same side. The reciprocals then have the same strict real sign, again contradicting P′(z₀)=0 with P(z₀)≠0. Thus a derivative root at z₀ must also be a root of the preceding polynomial. Iterating shows that f^(q)(z₀)=0 forces f(z₀)=f′(z₀)=⋯=f^(q)(z₀)=0, so its multiplicity in f is at least q+1. For q≥M this is impossible.

Choose one witness for each k and partition {1,…,δ} into sets K_i indexed by the distinct interior roots c_i, where k∈K_i means c_i witnesses f^(n−k). Then for any two distinct interior labels a,b, with multiplicities u,v,

\[
\boxed{u+v+|K_a|+|K_b|\le n.}
\tag{1}
\]

In particular, if there are exactly two interior labels, their multiplicities satisfy u+v≤M. Thus a maximum-multiplicity root cannot be interior when there are exactly two interior labels.

## Witness-set union strengthening

For each interior label c_i, let
\[
W_i=\{k\in\{1,\ldots,\delta\}:f^{(n-k)}(c_i)=0\}
\]
be its full set of high-derivative witness indices, not just a chosen allocation. For any distinct i,j, assign every index in W_i∪W_j to one of these two labels, and assign each remaining index to any interior witness (which exists by the boundary-witness lemma). Applying (1) to this chosen allocation gives the stronger, allocation-free condition
\[
\boxed{m_i+m_j+|W_i\cup W_j|\le n.}
\tag{1'}
\]
Equivalently, if m_i+m_j>M, then at least m_i+m_j−M high derivative orders must have witnesses outside the pair. This does not force a contradiction when all interior roots are simple and M=2: then m_i+m_j=M and (1′) is automatic.

## Pascal-minor lemma

For strictly increasing nonnegative integer sequences r_1<⋯<r_s and c_1<⋯<c_s satisfying r_i≤c_i for every i,

\[
\det\!\left[\binom{c_j}{r_i}\right]_{i,j=1}^s>0.
\tag{2}
\]

Proof by the Lindström–Gessel–Viennot path determinant. In the directed lattice graph with edges (x,y)→(x+1,y) and (x,y)→(x+1,y−1) (for y≥1), the number of paths from S_r=(0,r) to T_c=(c,0) is binom(c,r): a path has c steps, of which r are down-right. The graph is planar, so a vertex-disjoint path family can only pair sources and sinks in their order. For each i, take the path that first takes c_i−r_i horizontal steps and then r_i down-right steps. These paths are pairwise vertex-disjoint: for i<j, r_i<r_j and c_i<c_j; the horizontal levels differ, the diagonal segments lie on distinct lines x+y=c_i, and neither horizontal segment reaches the diagonal of the other path. Thus the determinant counts at least this one order-preserving disjoint family and is strictly positive. ∎

## Proof of (1)

Translate and scale so a=0 and b=1. Write

\[
f(X)=\sum_{j=u}^{n} A_jX^j,\qquad A_n\ne0,
\]

using the multiplicity u at 0. For each k∈K_a, f^(n−k)(0)=0, so A_{n−k}=0. Put

\[
Q_b=\{n-k:k\in K_b\},\quad
Q_R=\{n-k:k\in K_R\},\quad
K_R=\bigcup_{c_i\ne a,b}K_i,
\]

and s=|K_R|, d=M−u. The only possibly nonzero coefficients therefore have exponents in

\[
C=\{u,u+1,\ldots,M-1\}\ \cup\ Q_b\ \cup\ Q_R\ \cup\{n\}.
\]

At X=1, the multiplicity v gives f^(q)(1)=0 for q=0,…,v−1, and the assigned high witnesses give f^(q)(1)=0 for q∈Q_b.

Suppose, contrary to (1), that u+v+|K_a|+|K_b|≥n+1. Since |K_a|+|K_b|+s=δ=n−M, this is equivalent to

\[
v\ge M-u+s+1=d+s+1.
\]

Consequently the following rows are all available among the vanishing derivatives at 1:

\[
R=\{0,1,\ldots,d+s\}\cup Q_b.
\]

The row and column sets R and C have equal size. In the coefficient equations f^(q)(1)=0, divide row q by q!; the matrix entry in column j becomes binom(j,q). In increasing order, R_i≤C_i: the first d rows 0,…,d−1 are below the d columns u,…,M−1; the next s+1 rows d,…,d+s are below the first s+1 columns from Q_b∪Q_R∪{n}; and the remaining Q_b rows are componentwise below the remaining columns because Q_b is obtained from Q_b∪Q_R by deleting s entries and n is appended. The Pascal-minor lemma makes this square matrix invertible. Hence all coefficients A_j for j∈C vanish, contradicting A_n≠0. This proves (1). ∎

## What this adds, and what it does not

- The inequality couples multiplicities and the same chosen derivative-witness allocation. It is not obtained by applying the sparse-root multiplicity lemma independently at each root.
- With exactly two interior labels, K_R is empty and (1) gives u+v≤M. This excludes every two-interior-label configuration in which one of the two roots has maximum multiplicity.
- With three or more interior labels, the term |K_R| remains. The result does not bound the number of interior labels and does not yet contradict the all-boundary-maximum case.
- In the difficult near-squarefree multiplicity profile (M=2, all other roots simple), (1) becomes |K_a|+|K_b|≤n−2, which is automatic because the K_i partition the n−2 high derivative orders. Thus this pairwise obstruction does not by itself eliminate the profile highlighted by the cross-prime checkpoint.
- No assumption is made that the roots or coefficients are real.

The Pascal minor argument is exact and characteristic zero is used in the derivative/Taylor setup. The finite checker in pairwise_pascal_witness_certificate.py verifies the relevant minor shapes for all n≤10; it is a reproducibility check, not the proof of (2).
