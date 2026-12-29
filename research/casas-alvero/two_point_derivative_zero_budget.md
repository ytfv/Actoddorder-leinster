# Two-point derivative-zero budget and exclusive high witnesses

**Status.** An all-degree characteristic-zero polynomial lemma, proved below by exact Pascal-matrix rank. Its Casas–Alvero consequence sharpens the two-interior-label reduction. It does **not** prove the unrestricted conjecture. No claim of publication novelty is made.

## 1. The two-point zero budget

Let \(F\in\mathbb C[X]\) have degree \(d\geq1\). For a point \(a\), put
\[
\nu_a(F)=\#\{j\in\{0,\ldots,d-1\}:F^{(j)}(a)=0\}.
\]

**Theorem.** For any two distinct points \(a,b\in\mathbb C\),
\[
\boxed{\nu_a(F)+\nu_b(F)\leq d.}\tag{1}
\]

The points need not be roots of \(F\). The bound is sharp even when both are roots: for \(d\geq2\), take \(F(X)=X^{d-1}(X-1)\). At 0 the vanishing orders are \(0,\ldots,d-2\), while at 1 only order 0 vanishes, giving \(d\) in total.

An affine change of variable preserves the vanishing pattern of the derivative orders, so it suffices to prove (1) for \(a=0,b=1\). Write
\[
F(X)=\sum_{k=0}^{d}c_kX^k,\qquad c_d\ne0.
\]
Let
\[
A=\{k<d:c_k=0\},\qquad C=\{k<d:c_k\ne0\},
\]
and
\[
B=\{j<d:F^{(j)}(1)=0\}.
\]
Then \(\nu_0(F)=|A|\), \(\nu_1(F)=|B|\), and \(|A|+|C|=d\). For each \(j\in B\),
\[
0=\frac{F^{(j)}(1)}{j!}
 =\sum_{k\in C\cup\{d\}}\binom{k}{j}c_k.\tag{2}
\]

The key point is that the degree-\(d\) column of the Pascal matrix cannot lie in the span of the lower columns whenever \(|B|>|C|\).

## 2. Pascal minors and the rank jump

For finite increasing sequences
\[
r_1<\cdots<r_s,\qquad k_1<\cdots<k_s,
\]
consider the minor
\[
\Delta(R,K)=\det\left[\binom{k_j}{r_i}\right]_{1\leq i,j\leq s}.
\]

**Pascal-minor lemma.**
\[
\Delta(R,K)>0\quad\Longleftrightarrow\quad r_i\leq k_i
\ \text{for every }i;
\]
otherwise \(\Delta(R,K)=0\).

**Proof.** Use the directed lattice with vertices \((x,y)\in\mathbb Z_{\geq0}^2\) and steps
\[
(x,y)\longrightarrow(x+1,y),\qquad
(x,y)\longrightarrow(x+1,y-1)\quad(y\geq1).
\]
The number of directed paths from \(S_r=(0,r)\) to \(T_k=(k,0)\) is \(\binom{k}{r}\): a path has \(k\) steps, exactly \(r\) of which decrease the second coordinate. The Lindström–Gessel–Viennot determinant formula expresses \(\Delta(R,K)\) as the signed count of vertex-disjoint path families. Planarity forces every vertex-disjoint family to pair the sources and sinks in their given order, so every surviving term has positive sign. Such a family cannot exist if some \(r_i>k_i\).

If \(r_i\leq k_i\) for all \(i\), a vertex-disjoint family is obtained by taking, for each \(i\), \(k_i-r_i\) horizontal steps followed by \(r_i\) down-right steps. The horizontal pieces lie at distinct heights; the diagonal pieces lie on distinct lines \(x+y=k_i\); and a diagonal piece cannot meet another path's horizontal piece because of the strict ordering of the \(k_i\). Thus a vertex-disjoint family exists and the determinant is positive. \(\square\)

For row and column sets \(R,C\), the rank of the rectangular Pascal matrix
\[
P_{R,C}=\left[\binom{k}{j}\right]_{j\in R,\,k\in C}
\]
is therefore the size of a largest matching in the bipartite graph with edge \(j\sim k\) exactly when \(j\leq k\). Indeed, a nonzero minor gives such a matching; conversely any matching can be uncrossed to an order-preserving matching, which gives a positive minor by the lemma.

Now take \(R=B\) and the lower-column set \(C\subseteq\{0,\ldots,d-1\}\). If \(|B|>|C|\), the old matrix has rank \(q\leq |C|<|B|\). There is an unmatched row in a maximum matching. The new column \(k=d\) is adjacent to every row \(j\in B\), since \(j<d\). Adding this column therefore raises the matching size, and hence the matrix rank, by exactly one:
\[
\operatorname{rank}P_{B,C\cup\{d\}}
=\operatorname{rank}P_{B,C}+1.\tag{3}
\]
In particular the new column is not in the span of the old columns.

But (2), viewed as a vector equation, says
\[
c_d\left(\binom{d}{j}\right)_{j\in B}
=-\sum_{k\in C}c_k\left(\binom{k}{j}\right)_{j\in B}.
\]
Since \(c_d\ne0\), this puts the degree-\(d\) column in the span of the lower columns, contradicting (3). Thus \(|B|\leq|C|\), and
\[
\nu_0(F)+\nu_1(F)=|A|+|B|
\leq |A|+|C|=d.
\]
This proves (1).

## 3. Tail form

Apply (1) to \(F^{(s)}\), whose degree is \(d-s\). For every \(0\leq s<d\),
\[
\boxed{
\#\{s\leq j<d:F^{(j)}(a)=0\}
+
\#\{s\leq j<d:F^{(j)}(b)=0\}
\leq d-s.}\tag{4}
\]
This controls any consecutive tail of derivative orders, not only the full list starting at order zero.

**Root-indexed sparsity corollary.** Let \(a_i,a_j\) be distinct roots of a degree-\(n\) polynomial \(f\), with multiplicities \(m_i,m_j\). Define
\[
Z_i=\#\{m_i\leq q<n:f^{(q)}(a_i)=0\},\qquad
Z_j=\#\{m_j\leq q<n:f^{(q)}(a_j)=0\}.
\]
The first \(m_i\) and \(m_j\) derivative orders at the respective roots vanish automatically, so
\[
\nu_{a_i}(f)=m_i+Z_i,\qquad \nu_{a_j}(f)=m_j+Z_j.
\]
Equation (1) therefore gives
\[
\boxed{Z_i+Z_j\leq n-m_i-m_j.}\tag{5}
\]
This is the pairwise Pascal sparsity inequality for full root-indexed zero loads recorded in the current research summary. Equation (4) is a tail refinement: for any \(s\geq\max(m_i,m_j)\), it also bounds the zeros at these two labels restricted to the common tail \(q\geq s\) by \(n-s\).

**Weighted all-root consequence.** Write \(e_3(m)=\sum_{i<j<k}m_im_jm_k\). Multiplying (5) by \(m_im_j\) and summing over all unordered pairs gives
\[
\boxed{
\sum_i m_i(n-m_i)Z_i
=\sum_{i<j}m_im_j(Z_i+Z_j)
\leq\sum_{i<j}m_im_j(n-m_i-m_j)
=3e_3(m).}\tag{6}
\]
Unlike the weighted selected-witness inequality, (6) counts **every** common-root derivative incidence at every root, not just one chosen witness for each derivative. It is stronger because the selected load \(q_i\) is at most \(Z_i\). It is still weak in the near-squarefree profile \((2,1,\ldots,1)\): \(e_3(m)\) grows cubically with the degree, so (6) does not supply the required uniform obstruction as the number of roots grows.

## 4. Casas–Alvero consequence: unique high-order witness with two interior labels

Let \(f\) be a nontrivial characteristic-zero Casas–Alvero polynomial of degree \(n\), let \(M\) be its maximum root multiplicity, and set \(\delta=n-M\). Suppose that exactly two distinct root labels \(a,b\) lie in the relative interior of the convex hull of the root labels.

The boundary-witness lemma already established in this repository says that a boundary root cannot be a common root of \(f\) and \(f^{(j)}\) when \(j\geq M\): a derivative root on a supporting face would persist as a root through all preceding derivatives, forcing original multiplicity at least \(j+1>M\). Therefore every derivative order
\[
M,M+1,\ldots,n-1
\]
has a common-root witness at \(a\) or \(b\).

Define
\[
U=\{j:M\leq j<n,\ f^{(j)}(a)=0\},\qquad
V=\{j:M\leq j<n,\ f^{(j)}(b)=0\}.
\]
Their union is the full tail, so \(|U\cup V|=\delta\). The tail inequality (4), with \(s=M\), gives
\[
|U|+|V|\leq\delta=|U\cup V|.
\]
It follows that
\[
\boxed{U\cap V=\varnothing.}
\]
Thus **each** of the high derivatives \(f^{(M)},\ldots,f^{(n-1)}\) has exactly one of the two interior labels as a common-root witness. This is stronger than merely choosing one witness for each derivative: it proves that the other interior label is not also a witness.

In the normalized two-interior witness-word reduction, this adds the nonvanishing conditions
\[
f^{(n-k)}(b)\ne0\quad\text{if }a\text{ is the selected witness},
\qquad
f^{(n-k)}(a)\ne0\quad\text{if }b\text{ is selected}.
\]
The existing exact witness-word census checks the selected vanishing equations and the two root equations. These additional nonvanishing conditions are another constraint that an eventual all-degree exclusion may exploit; they do not by themselves prove its currently conjectural polynomial-gcd lemma.

## 5. Exact regression

The companion script two_point_derivative_zero_budget_audit.py uses only the Python standard library and exact integer/rational arithmetic. Run it with max degree set to 8; it defaults to that value. It checks:

| Degree | Pascal minors | Rank-augmentation cases | Monic coefficient samples |
|---:|---:|---:|---:|
| 1 | 2 | 1 | 3 |
| 2 | 9 | 5 | 9 |
| 3 | 34 | 22 | 27 |
| 4 | 125 | 93 | 81 |
| 5 | 461 | 386 | 243 |
| 6 | 1,715 | 1,586 | 729 |
| 7 | 6,434 | 6,476 | 2,187 |
| 8 | 24,309 | 26,333 | 6,561 |
| **Total** | **33,089** | **34,902** | **9,840** |

The first audit checks every square minor of the degree-\(d\) Pascal rectangle against the path-positivity criterion. The second checks the rank jump (3) for every pair of row and lower-column subsets with more rows than columns. The third checks all monic polynomials in the indicated coefficient box at 0 and 1. These are regression tests for the coefficient and rank calculations; the all-degree proof is the path-determinant and rank argument above, not extrapolation from the finite sweep.

## 6. Exact remaining obstacle and formalization status

This result does **not** exclude the exactly-two-interior-label case: it makes its high-order witness word unique, but does not prove the two-root equations and recurrence inconsistent for arbitrary \(M,\delta\). The current witness-word note still identifies the all-degree polynomial-gcd assertion as conjectural; it must remain conjectural until proved. The argument also does not control configurations with three or more interior root labels. In that setting (4) constrains each pair of labels but does not force pairwise-disjoint witness sets or bound the number of labels independently of the degree.

**Hostile test of a tempting uniform-cover lemma.** A natural but false strengthening would say that if \(F\) has \(r\) distinct roots and maximum multiplicity \(M\), then at most \(r-2\) of the derivative orders \(M,\ldots,d-1\) have a common root with \(F\). The exact counterexample
\[
F(X)=(X-1)^2(X-4)^3(X+2)^3
\]
has \(d=8\), \(r=3\), and \(M=3\). Its derivative values at the three roots for the high orders are
\[
\begin{array}{c|rrr}
q&F^{(q)}(1)&F^{(q)}(4)&F^{(q)}(-2)\\\hline
3&0&11664&-11664\\
4&5832&54432&54432\\
5&0&123120&-123120\\
6&-19440&162000&162000\\
7&0&120960&-120960
\end{array}
\]
so three of the five high orders have a common root, all at \(1\), whereas \(r-2=1\). The polynomial is not a CA counterexample because orders \(4\) and \(6\) have no root among its three labels. This exact test rules out that shortcut; it does not weaken the proved two-point budget.

No new Lean theorem is claimed in this checkpoint. The local execution environment used for this audit did not have a Lean/Lake executable, so I have not added uncompiled Lean code or represented the rank lemma as machine-checked. The neighboring Lean formalizations of the Hasse coefficient recurrence and all-anchor coefficient bounds remain separate results.
