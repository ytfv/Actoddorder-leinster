# Exact audit of the all-root two-label interpolation rank

**Purpose.** Independently audit the exact two-node interpolation dimension formula in all_root_pairwise_witness_load.md. This file adds a finite exact certificate and does not claim a new unrestricted Casas–Alvero theorem.

## Rank statement being audited

Fix degree \(n\), a maximum root multiplicity \(M\), and two distinct root labels normalized to \(0,1\), with multiplicities \(u,v\le M\). Let \(\delta=n-M\). Assign each high-derivative index \(k\in\{1,\ldots,\delta\}\) to one of three disjoint sets \(K_a,K_b,K_R\), and write \(q_a=|K_a|\), \(q_b=|K_b|\), \(s=|K_R|\).

Consider polynomials \(g\in\mathbb Q[X]_{\le n}\) satisfying the two-label conditions
\[
g^{(h)}(0)=0\quad(0\le h<u),\qquad
g^{(n-k)}(0)=0\quad(k\in K_a),
\]
\[
g^{(h)}(1)=0\quad(0\le h<v),\qquad
g^{(n-k)}(1)=0\quad(k\in K_b).
\]
The general proof in all_root_pairwise_witness_load.md asserts that this interpolation system has rank
\[
\min\{n+1,\;u+v+q_a+q_b\}
\]
and hence solution-space dimension
\[
\boxed{\dim V_{ab}=\max\{0,\;n+1-u-v-q_a-q_b\}.}
\]

The assertion is stronger than the pairwise load inequality: it says the two-site interpolation conditions are independent up to the available coefficient-space dimension, for every placement of the derivative indices.

## Exact audit method

The script all_root_pairwise_rank_audit.py enumerates, for each degree \(2\le n\le10\):

- every maximum multiplicity \(1\le M<n\);
- every pair \(1\le u,v\le M\) with \(u+v\le n\);
- every ternary assignment of \(k=1,\ldots,\delta\) to \(K_a,K_b,K_R\).

After imposing the conditions at \(0\), the surviving monomial columns are
\[
C=\{u,\ldots,M-1\}\cup Q_b\cup Q_R\cup\{n\},
\quad Q_\nu=\{n-k:k\in K_\nu\}.
\]
The remaining conditions at \(1\) have row indices
\[
R=\{0,\ldots,v-1\}\cup Q_b.
\]
The script constructs the maximal-size square minor from the block matching in the paper proof. It checks that both index sequences are strictly increasing, that each row index is at most its paired column index, and that the determinant
\[
\det\left[\binom{c_j}{r_i}\right]
\]
is strictly positive. Determinants are computed exactly over the integers by fraction-free Bareiss elimination, with no floating-point arithmetic. A positive maximal-size minor proves the claimed rank for that instance; the opposite rank inequality is automatic.

## Reproduced result

Run:

    python3 research/casas-alvero/all_root_pairwise_rank_audit.py

| Degree | Maximal-rank minors checked |
|---:|---:|
| 2 | 3 |
| 3 | 18 |
| 4 | 81 |
| 5 | 291 |
| 6 | 972 |
| 7 | 3,069 |
| 8 | 9,498 |
| 9 | 28,926 |
| 10 | 87,597 |
| **Total** | **130,455** |

Every determinant is a positive integer; the minimum observed determinant is \(1\). The run reproduced these exact counts and minimum using Python's integer arithmetic.

## Scope

This checks all incidence allocations and multiplicity parameters through degree ten. It is a finite indexing and determinant regression, not a substitute for the all-size Pascal-minor proof in all_root_pairwise_witness_load.md. In particular, it does not yield a uniform bound as the number of distinct roots grows, and it does not solve the Casas–Alvero conjecture.

The obstruction remains genuinely multipoint: the pairwise rank statement does not assert independence after constraints from a third or further root label are added. The repository's multipoint_pascal_extension_counterexample.md and multipoint_high_derivative_rank_counterexample.md show why naive row-count and dimension arguments are invalid there. A global proof still needs an inequality coupling the actual derivative-witness equations across at least three interior root labels, or a lift-level cross-prime argument that preserves their original labels.
