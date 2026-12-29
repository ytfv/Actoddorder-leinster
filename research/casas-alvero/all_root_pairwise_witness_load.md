# All-root pairwise Pascal bound for Casas–Alvero witness loads

**Status: proved necessary condition; does not close the unrestricted conjecture.** This extends the existing pairwise Pascal obstruction from pairs of interior labels to *arbitrary* pairs of distinct root labels. The proof is characteristic-zero and exact. It gives a useful witness-load inequality, but its count-level form is still too weak in the growing-root-count, near-squarefree regime.

## Statement

Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\). Let its distinct roots be \(a_1,\ldots,a_r\), with multiplicities \(m_1,\ldots,m_r\), and put
\[
M=\max_i m_i,\qquad \delta=n-M.
\]
For each \(k\in\{1,\ldots,\delta\}\), choose one root label \(a_{\sigma(k)}\) witnessing
\[
f^{(n-k)}(a_{\sigma(k)})=0.
\]
Define the witness loads
\[
K_i=\{k:\sigma(k)=i\},\qquad q_i=|K_i|.
\]
Thus \(\sum_iq_i=\delta\).

Then, for **every pair of distinct labels** \(i\ne j\),
\[
\boxed{m_i+m_j+q_i+q_j\le n.}\tag{1}
\]

No assumption that \(a_i\) or \(a_j\) is in the relative interior of the root hull is needed. The convex-hull boundary-witness lemma additionally implies \(q_i=0\) for every boundary label, but that fact is not needed to prove (1).

## Proof

Fix two distinct labels and write their multiplicities as \(u=m_i\) and \(v=m_j\). An affine change of variable, followed by a nonzero scalar normalization, lets us assume that these two roots are \(0\) and \(1\), respectively. Write
\[
f(X)=\sum_{e=u}^{n} A_eX^e,\qquad A_n=1.
\]
For every \(k\in K_i\), the vanishing of \(f^{(n-k)}(0)\) gives
\[
A_{n-k}=0. \tag{2}
\]

Put
\[
Q_j=\{n-k:k\in K_j\},\qquad
Q_R=\{n-k:k\in\{1,\ldots,\delta\}\setminus(K_i\cup K_j)\},
\]
and \(s=|Q_R|=\delta-q_i-q_j\). These are disjoint sets, and all their elements lie in \(\{M,\ldots,n-1\}\), because \(n-k\ge n-\delta=M\).

By (2), the only exponents that can have nonzero coefficients in \(f\) belong to
\[
C=\{u,u+1,\ldots,M-1\}\ \cup\ Q_j\ \cup\ Q_R\ \cup\{n\}. \tag{3}
\]
The first interval is empty when \(u=M\). Let \(d=M-u\). The number of columns in (3) is \(d+q_j+s+1\).

Suppose (1) fails. Then
\[
u+v+q_i+q_j\ge n+1=M+\delta+1,
\]
so
\[
v\ge M-u+s+1=d+s+1. \tag{4}
\]
Since \(1\) is a root of multiplicity \(v\), we have
\[
f^{(q)}(1)=0\qquad(0\le q\le v-1).
\]
In particular, (4) supplies all the rows with derivative orders \(0,1,\ldots,d+s\). The chosen witnesses in \(K_j\) supply the additional rows \(Q_j\). Thus every row index in
\[
R=\{0,1,\ldots,d+s\}\ \cup\ Q_j \tag{5}
\]
gives a vanishing equation at \(1\). The rows are distinct: \(d+s\le v-1\le M-1\), whereas every element of \(Q_j\) is at least \(M\). The number of rows equals the number of columns in (3).

Divide the equation \(f^{(q)}(1)=0\) by \(q!\). In the monomial basis, its entry in column \(e\) is \(\binom eq\). We use the following exact Pascal-minor fact.

**Pascal-minor fact.** If
\[
0\le \rho_1<\cdots<\rho_N,\qquad
0\le c_1<\cdots<c_N,\qquad \rho_\ell\le c_\ell,
\]
then
\[
\det\!\left[\binom{c_j}{\rho_i}\right]_{i,j=1}^N>0. \tag{6}
\]
One proof is the Lindström–Gessel–Viennot path determinant. In the directed lattice with steps \((x,y)\mapsto(x+1,y)\) and \((x,y)\mapsto(x+1,y-1)\), the number of paths from \((0,\rho)\) to \((c,0)\) is \(\binom c\rho\). The determinant counts vertex-disjoint path families with sign. Planarity forces every such family to preserve the order of sources and sinks. At least one such family exists: for each \(\ell\), take the path that first moves horizontally from \((0,\rho_\ell)\) to \((c_\ell-\rho_\ell,\rho_\ell)\), then takes its \(\rho_\ell\) down-right steps. The strict ordering of both sequences makes these paths pairwise vertex-disjoint. Hence the determinant is positive.

It remains to check the componentwise condition in (6) for the sorted row set \(R\) and sorted column set \(C\). The first \(d\) rows are \(0,\ldots,d-1\), and the first \(d\) columns are \(u,\ldots,M-1\), so the row entries are no larger than the corresponding columns. The next \(s+1\) rows are \(d,\ldots,d+s\); by (4), they are at most \(v-1\le M-1\), whereas the next \(s+1\) columns are at least \(M\). For the remaining \(q_j\) rows, list \(Q_j=\{b_1<\cdots<b_{q_j}\}\) and \(Q_j\cup Q_R=\{c_1<\cdots<c_{q_j+s}\}\). Since \(Q_j\) is obtained by deleting \(s\) entries from this union, \(b_\ell\le c_{s+\ell}\). After the first \(s+1\) high columns have been used, the remaining columns are \(c_{s+2},\ldots,c_{s+q_j}\), followed by \(n\); these dominate \(b_1,\ldots,b_{q_j}\) termwise. (When \(q_j=0\), this last block is empty.)

Consequently the square matrix \([\binom eq]_{q\in R,e\in C}\) has nonzero determinant. But its product with the coefficient vector \((A_e)_{e\in C}\) is zero by (5). This forces every \(A_e\) in (3) to vanish, including \(A_n=1\), a contradiction. Therefore (1) holds. \(\square\)

## Exact two-node interpolation rank

The same proof gives more than the nonzero-polynomial inequality. Let \(V_{ij}\) be the vector space of polynomials \(g\in\mathbb C[X]_{\le n}\) satisfying just these two-label conditions:
\[
g^{(h)}(0)=0\ (0\le h<u),\qquad
g^{(n-k)}(0)=0\ (k\in K_i),
\]
\[
g^{(h)}(1)=0\ (0\le h<v),\qquad
g^{(n-k)}(1)=0\ (k\in K_j).
\]
Then the interpolation matrix has full possible rank, and
\[
\boxed{\dim V_{ij}
=\max\{0,\ n+1-u-v-q_i-q_j\}.}\tag{9}
\]

To see the full-rank assertion when \(v+q_j\le |C|\), keep the allowed column set \(C\) from (3). Its low block has \(d=M-u\) columns, and its high block is \(Q_j\cup Q_R\cup\{n\}\), of size \(q_j+s+1\). The rows at \(1\) are \(0,\ldots,v-1\) and \(Q_j\). Match the first \(\min(d,v)\) low rows to the same number of low columns. If \(v>d\), the remaining \(v-d\) low rows are at most \(s+1\) in number, by \(v+q_j\le d+q_j+s+1\); match them to the first \(v-d\) high columns. Match the \(q_j\) rows in \(Q_j\) to the largest \(q_j\) high columns. These two high-column blocks are disjoint, and the subset-order argument in the proof above shows the componentwise row-column inequalities. The resulting square minor is positive by (6). Thus the rows at \(1\) are independent. If \(v+q_j>|C|\), the square submatrix from (5) already has size \(|C|\) and is nonsingular, so the rows at \(1\) span all allowed coefficient coordinates. Adding the \(u+q_i\) coordinate constraints at \(0\) proves (9).

In particular, whenever
\[
m_i+m_j+q_i+q_j=n,
\]
the two-label conditions determine a unique polynomial up to scalar. This describes the tight cases precisely: every remaining root/multiplicity condition and every witness assigned to a third label must cut that one-dimensional space. The rank calculation does **not** assert that those additional conditions are independent; the multipoint Pascal counterexample in multipoint_pascal_extension_counterexample.md is a warning against assuming that they are.

## Set-valued witness cover (independent of a chosen assignment)

The pairwise theorem can be stated without choosing a witness for each index. For \(1\le k\le\delta\), let
\[
\mathcal W_k=\{i\in\{1,\ldots,r\}:g_{k,i}=0\}.
\]
The zero-cover hypothesis says exactly that every \(\mathcal W_k\) is nonempty. For two distinct labels \(i,j\), put
\[
\mathcal C_{ij}
=\{k\in\{1,\ldots,\delta\}:
\mathcal W_k\cap\{i,j\}\ne\varnothing\}.
\]
Then the pairwise Pascal theorem implies the assignment-free inequality
\[
\boxed{|\mathcal C_{ij}|\le n-m_i-m_j.}\tag{11}
\]

**Proof.** For each \(k\in\mathcal C_{ij}\), choose a witness in \(\mathcal W_k\cap\{i,j\}\). For each remaining \(k\), nonemptiness of \(\mathcal W_k\) supplies a witness outside \(\{i,j\}\). This is a legitimate global witness assignment with \(q_i+q_j=|\mathcal C_{ij}|\). Apply (1). \(\square\)

Since \(\delta=n-M\), (11) is equivalently
\[
\boxed{|\{k\le\delta:\mathcal W_k\cap\{i,j\}=\varnothing\}|
       \ge m_i+m_j-M.}\tag{12}
\]
For a maximum-multiplicity label \(i\), this says that **every other label \(j\) is jointly absent with \(i\) from at least \(m_j\) of the high-derivative witness sets**:
\[
|\{k\le\delta:i,j\notin\mathcal W_k\}|\ge m_j.
\]
This is strictly stronger data than a bound on one arbitrarily chosen witness allocation: it controls the union of all orders that either member of the pair could witness.

Summing (12), weighted by \(m_j\), over \(j\ne i\) gives the exact aggregate missing-incidence inequality
\[
\boxed{
\sum_{\substack{1\le k\le\delta\\i\notin\mathcal W_k}}
\ \sum_{\substack{j\ne i\\j\notin\mathcal W_k}}m_j
\ \ge\ \sum_{j\ne i}m_j^2.}\tag{13}
\]
The left side counts, for each high derivative not witnessed at the maximum root \(i\), the total multiplicity of all other root labels which also fail to witness it. Formula (13) follows by interchanging the two finite sums in the weighted sum of (12); it does not assume uniqueness of any witness.

For the profile \((2,1,\ldots,1)\), the right side of (13) is \(\delta\), so this aggregate alone is still weak: one derivative index not witnessed at the double root can contribute as much as \(\delta\). To strengthen it, one must bound the total multiplicity of the *nonwitness set* \(\{j:j\notin\mathcal W_k\}\) from above or exploit its p-adic cluster structure. Neither follows from the zero-cover condition alone.

## Consequences

For \(r\ge3\), summing (1) over all \(j\ne i\) gives
\[
(r-1)(m_i+q_i)+\sum_{j\ne i}(m_j+q_j)\le(r-1)n.
\]
Since \(\sum_j(m_j+q_j)=n+\delta\), this simplifies to
\[
\boxed{m_i+q_i\le n-\frac{\delta}{r-2}.}\tag{7}
\]
In particular, for any maximum-multiplicity label \(i\),
\[
\boxed{q_i\le\delta\,\frac{r-3}{r-2}.}\tag{8}
\]
For \(r=2\), (1) contradicts \(\sum_i(m_i+q_i)=n+\delta>n\), so two distinct roots are already impossible.

Because every high-order witness is an interior label, one may also sum (1) over pairs involving boundary labels. For example, if \(i\) is a maximum-multiplicity boundary label and \(j\) is any interior label, then
\[
m_j+q_j\le\delta.
\]
Summing this over the \(t\) interior labels recovers \(\sum_{j\in I}m_j\le(t-1)\delta\), the sparse-Taylor support inequality already in sparse_taylor_support_interior_root_exclusion.md. The additional content of (1) is that it also constrains a pair consisting of an interior maximum-multiplicity label and a non-maximal boundary label, a case not covered by that boundary-maximum argument.

## A symmetric weighted-load consequence

Multiplying (1) by \(m_im_j\) and summing over all unordered pairs gives a second useful form:
\[
\sum_i m_i(n-m_i)q_i
=\sum_{i<j}m_im_j(q_i+q_j)
\le\sum_{i<j}m_im_j(n-m_i-m_j)
=3\sum_{i<j<k}m_im_jm_k.
\]
Thus, with \(e_3(m)=\sum_{i<j<k}m_im_jm_k\),
\[
\boxed{\sum_i m_i(n-m_i)q_i\le3e_3(m).}\tag{10}
\]
In particular,
\[
q_i\le\frac{3e_3(m)}{m_i(n-m_i)}
\]
for every label. This is a symmetric multiplicity-profile bound on the witness allocation. It is useful when the third elementary symmetric sum is small, but is weak for \((2,1,\ldots,1)\): there the right side is of order \(n^3\), while the left side is only of order \(n^2\). Consequently it does not supply the missing uniform control as \(r\) grows.

## Exact modular obstruction: the Pascal rank need not survive reduction

A natural attempted bridge to the p-adic cluster quotient is to reduce the two-node Pascal minor modulo \(p\), hoping that \(p\) larger than the quotient degree makes it a unit. This is false, even in degree \(4<p=5\).

Over \(\mathbb F_5\), consider
\[
H(X)=X^4+X^3+3X=X(X-1)^2(X-2).
\]
Its Hasse derivatives are
\[
H^{[1]}=4X^3+3X^2+3,\qquad
H^{[2]}=X^2+3X,\qquad
H^{[3]}=4X+1.
\]
Thus \(H^{[1]}(1)=0\), \(H^{[2]}(0)=0\), and \(H^{[3]}(1)=0\). It is a nontrivial degree-four Casas–Alvero polynomial in characteristic \(5\), with multiplicities \(1,2,1\), so \(M=2\) and \(\delta=2\).

Choose the pair of labels \(0,1\). The witness for derivative degree \(1\) (that is, \(k=1\)) is \(1\), and the witness for derivative degree \(2\) (\(k=2\)) is \(0\). Therefore
\[
u=1,\quad v=2,\quad K_0=\{2\},\quad K_1=\{1\}.
\]
The characteristic-zero inequality (1) would read \(1+2+1+1\le4\), which fails. The exact interpolation matrix on columns \(1,3,4\) and rows \(0,1,3\) is
\[
\begin{pmatrix}
1&1&1\\
1&3&4\\
0&1&4
\end{pmatrix},
\qquad \det=5.
\]
It is nonsingular over \(\mathbb Q\) but singular over \(\mathbb F_5\); the coefficient vector \((3,1,1)\) is its nonzero kernel vector modulo \(5\), giving \(H=3X+X^3+X^4\).

This is **not** a characteristic-zero Casas–Alvero counterexample. It is an exact counterexample to the proposed modular inference that the pairwise Pascal rank automatically remains full when \(p\) exceeds the polynomial degree. Therefore the characteristic-zero load inequality cannot simply be applied to the characteristic-\(p\) polynomial obtained from a p-adic cluster reduction. Any such descent needs a more refined valuation statement about the particular minors and their coefficient vectors, not just the positivity of the minors over \(\mathbb Z\).

## Interaction with the near-critical p-adic two-cluster theorem

Combine the assignment-free inequality (11) with the marked quotient theorem and the two-cluster result in
\`frobenius_cluster_witness_descent.md\` and
\`two_cluster_marked_descent_obstruction.md\`.

Assume \(q=p^a\parallel n\) and \(q\le\delta<2q\). The quotient theorem says that the quotient has deficiency \(1\), hence exactly two residue roots of multiplicities \(N-1,1\), where \(N=n/q\equiv1\pmod p\). The two-cluster theorem identifies the corresponding original residue classes as a large cluster \(C_0\) of weight \(n-q\) and a small cluster \(C_1\) of weight \(q\). Let \(A\) be any original root of multiplicity \(M\) in \(C_0\). The full marked quotient statement says that **every** original root label in
\[
\mathcal W_q=\{j:f^{[n-q]}(a_j)=0\}
\]
reduces to the singleton-multiplicity quotient root, so \(\mathcal W_q\subseteq C_1\).

Fix \(j\in\mathcal W_q\). Then \(A\ne j\), and \(q\in\mathcal C_{Aj}\). By (11),
\[
|\mathcal C_{Aj}|\le n-M-m_j=\delta-m_j.
\]
Consequently
\[
\boxed{
\left|\left\{k\in\{1,\ldots,\delta\}\setminus\{q\}:
\mathcal W_k\cap\{A,j\}=\varnothing\right\}\right|
\ge m_j.}\tag{14}
\]
In words: every actual root witnessing the critical order-\((n-q)\) derivative forces at least its own multiplicity many *other* high-derivative orders to be witnessed away from both that root and the maximum root in the opposite p-adic cluster. This uses all possible witnesses \(\mathcal W_k\), not an arbitrarily selected assignment.

For the endpoint \(\delta=q\), (14) implies \(m_j\le q-1\) for every \(j\in\mathcal W_q\). In particular, the small cluster of total weight \(q\) cannot consist of a single original root of multiplicity \(q\); it must contain at least two distinct original root labels. More generally, if the small cluster were a single root of multiplicity \(q\), then (14) would force \(q\) distinct indices other than \(q\), so \(\delta\ge q+1\).

This is a genuine lift-level restriction on the marked \(q\)-cluster. It still does not contradict the near-critical range: the forced missing indices for different \(j\in\mathcal W_q\) can overlap, and their witnesses may all lie at other labels in the large cluster. A further argument must control that overlap or the interpolation rank of the remaining large-cluster labels.

## Why this does not close the unbounded-\(r\) gap

The obstruction is visible already in the profile
\[
(m_1,\ldots,m_r)=(2,1,\ldots,1),\qquad \delta=n-2.
\]
For two simple labels, (1) reduces to \(q_i+q_j\le\delta\). For the double label and a simple label it reduces to \(q_M+q_j\le\delta-1\). These count inequalities are compatible, for example, with \(q_M=0\) and simple-label loads \(q_1=\delta-1,\ q_2=1\), all other loads zero. This is only a feasible **load vector**; it is not a polynomial or a Casas–Alvero counterexample. In a geometric configuration with exactly two interior labels, the existing two-endpoint obstruction eliminates the extreme allocation in which one non-centroid label witnesses every high derivative. But once the high-order witnesses move among three or more interior labels, (1) alone does not control the allocation.

The p-adic cluster theorem in padic_cluster_depths.md gives divisibility of the *total multiplicity* in residue clusters. The marked-witness work in cross_prime_marked_witness_sieve.md shows why the identities of the witnesses must be retained across primes, and gives explicit models showing that a few marked equalities plus cluster masses are insufficient. Inequality (1) is a characteristic-zero constraint on original-label loads; it does not yet give a divisibility or upper bound for the total witness load in any p-adic cluster. That is the missing bridge needed to turn it into \(\delta<q\), where \(q\) is the largest prime power dividing \(n\).

**Next mathematical target:** derive a cluster-level analogue of (1) that retains the *sets* \(K_i\) (not only their cardinalities) and couples their distribution to the p-adic cluster depths. A proof that only sums (1) or checks pairwise loads cannot resolve the near-squarefree growing-\(r\) case.

No proof of the unrestricted Casas–Alvero conjecture is claimed. No finite-degree search is used in this argument, and no Lean formalization is claimed for this new extension.
