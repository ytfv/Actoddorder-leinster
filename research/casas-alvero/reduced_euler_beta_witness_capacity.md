# Reduced Euler–beta transform and a rootwise witness-capacity lemma

**Status:** Exact arbitrary-degree lemma proved on paper in characteristic zero. The finite-matrix positivity argument is included. This is a new necessary condition on every nonzero root of a hypothetical CA polynomial; it does **not** close the unbounded-root-count case. No Lean formalization is claimed.

## 1. Reduce the high derivative flag

Let \(f\) be a nontrivial monic CA polynomial of degree \(n\), let \(M\) be its maximum root multiplicity, and put \(\delta=n-M\). Translate a root of multiplicity \(M\) to \(0\), and write
\[
f(X)=X^M Q(X),\qquad
Q(X)=\sum_{k=0}^{\delta}q_kX^k,\qquad q_0q_\delta\ne0.
\]
Write \(H_j\) for the \(j\)-th Hasse derivative and set
\[
R(X):=H_Mf(X)
=\sum_{k=0}^{\delta}\binom{M+k}{M}q_kX^k.
\]
The exact Hasse composition identity is
\[
\boxed{H_jR=\binom{M+j}{M}H_{M+j}f}
\qquad(0\le j\le\delta).
\tag{1}
\]
Thus for every \(0\le j<\delta\), the polynomial \(H_jR\) has a common root with \(f\), hence with the root-label set
\[
\{0\}\cup Z(Q).
\]
The root \(0\) is essential here: \(q_0\ne0\), so it is not a root of \(Q\), but it is a root of \(f\). In fact
\[
H_jR(0)=\binom{M+j}{M}q_j,
\tag{2}
\]
so \(0\) witnesses order \(j\) exactly when \(q_j=0\).

Equivalently, with the Euler operator \(\theta=X\,d/dX\),
\[
R=\binom{M+\theta}{M}Q.
\]
The inverse operator has the coefficientwise beta-integral representation
\[
\boxed{
Q(X)=M\int_0^1(1-t)^{M-1}R(tX)\,dt.
}
\tag{3}
\]
Indeed, on \(X^k\) the multiplier on the right is
\(M\int_0^1t^k(1-t)^{M-1}dt
=M!k!/(M+k)!=\binom{M+k}{M}^{-1}\).

## 2. Rootwise jet-support theorem

**Theorem.** Let \(\alpha\ne0\) be a root of \(Q\) of multiplicity \(m\). Then
\[
\boxed{
\#\{0\le j<\delta:H_jR(\alpha)\ne0\}\ \ge m.
}
\tag{4}
\]
In particular, \(\alpha\) can witness at most \(\delta-m\) of the reduced derivative orders \(j=0,\ldots,\delta-1\).

**Proof.** Since \(\alpha\) has multiplicity \(m\) in \(Q\),
\[
H_iQ(\alpha)=0\qquad(0\le i<m).
\tag{5}
\]
Differentiate (3) in Hasse form:
\[
H_iQ(X)
=M\int_0^1 t^i(1-t)^{M-1}H_iR(tX)\,dt.
\]
Expand at \(X=\alpha\):
\[
H_iR(t\alpha)
=\sum_{j=i}^{\delta}\binom ji
H_jR(\alpha)\,\alpha^{j-i}(t-1)^{j-i}.
\]
The beta integral
\[
M\int_0^1t^i(1-t)^{M+j-i-1}\,dt
=\frac{M\,i!\,(M+j-i-1)!}{(M+j)!}
\]
therefore gives
\[
H_iQ(\alpha)
=\sum_{j=i}^{\delta}
(-1)^{j-i}\alpha^{j-i}
\frac{\binom{M+j-i-1}{M-1}}{\binom{M+j}{M}}
H_jR(\alpha).
\tag{6}
\]
For \(j<i\), the same binomial coefficient is zero: here \(i<m\le M\), so its upper argument is a nonnegative integer smaller than \(M-1\). Thus (6) may be read as a sum over all \(0\le j\le\delta\).

Suppose, toward a contradiction, that only \(s<m\) of the values \(H_jR(\alpha)\), \(0\le j<\delta\), are nonzero. The top value \(H_\delta R(\alpha)\) is the nonzero leading coefficient of \(R\), so the support of
\[
x_j:=\alpha^jH_jR(\alpha),\qquad 0\le j\le\delta,
\]
has exactly \(s+1\) indices
\[
0\le j_0<j_1<\cdots<j_s=\delta.
\]
Because these are distinct nonnegative integers, \(j_k\ge k\). Also \(s<m\le M\), so \(M\ge s+1\).

Use (5) and (6) for \(i=0,\ldots,s\). After multiplying rows and columns by nonzero signs and scalars, the square coefficient matrix on the supported variables \(x_{j_k}\) is
\[
K_{i,k}=\binom{M+j_k-i-1}{M-1},
\qquad 0\le i,k\le s.
\tag{7}
\]
We show its determinant is strictly positive.

Let \(U\) be the finite upper-triangular \(0\)-\(1\) matrix
\[
U_{a,b}=\begin{cases}1&a\le b,\\0&a>b,\end{cases}
\]
with indices \(0,\ldots,\delta\). Its minors are \(0\) or \(1\): for increasing row and column tuples \(a_0<\cdots<a_s\) and \(b_0<\cdots<b_s\), the minor is \(1\) precisely when
\[
a_i\le b_i<a_{i+1}\ (i<s),\qquad a_s\le b_s.
\tag{8}
\]
Otherwise it is zero. Hence \(U\) is totally nonnegative. Counting weakly increasing intermediate indices gives
\[
(U^M)_{i,j}
=\binom{M+j-i-1}{M-1}
\]
(with value zero when \(j<i\)); thus \(K\) is the minor of \(U^M\) with row tuple \((0,1,\ldots,s)\) and column tuple \((j_0,\ldots,j_s)\).

By repeated Cauchy–Binet, this minor is a sum of nonnegative products of \(U\)-minors. At least one product is \(1\). To see this, for any increasing tuple \(c=(c_0,\ldots,c_s)\) define
\[
B(c)=(0,c_0+1,c_1+1,\ldots,c_{s-1}+1).
\]
It is strictly increasing, and (8) gives
\[
\det U_{B(c),c}=1.
\]
Moreover, \(j_k\ge k\) implies
\[
B^{s+1}(j_0,\ldots,j_s)=(0,1,\ldots,s),
\]
and \(B(0,1,\ldots,s)=(0,1,\ldots,s)\). Since \(M\ge s+1\), iterating this predecessor tuple supplies an \(M\)-step Cauchy–Binet chain from \((0,\ldots,s)\) to \((j_0,\ldots,j_s)\), with every intermediate minor equal to \(1\). Therefore
\[
\det K\ge1>0.
\]
The equations (5) for \(i=0,\ldots,s\) consequently force every supported \(x_{j_k}\) to vanish, contradicting \(x_\delta\ne0\). This proves (4). \(\square\)

## 3. Consequences for the moving witness cover

Let the nonzero roots of \(Q\) be \(\alpha_1,\ldots,\alpha_{r-1}\), with multiplicities \(m_1,\ldots,m_{r-1}\), so \(\sum_i m_i=\delta\). Define
\[
Z_i=\{j<\delta:H_jR(\alpha_i)=0\},\qquad
Z_0=\{j<\delta:q_j=0\}.
\]
The theorem and (2) give the exact capacity bounds
\[
\boxed{|Z_i|\le\delta-m_i\quad(i\ge1),}
\qquad
\boxed{|Z_0|=\#\{j<\delta:q_j=0\}.}
\tag{9}
\]
For each reduced order \(j<\delta\), the CA property says that \(j\) belongs to at least one of these zero sets. Choosing one witness per order therefore gives a cover of \(\{0,\ldots,\delta-1\}\) with the capacities in (9).

If the maximum-multiplicity root \(0\) is on the convex-hull boundary, the boundary-witness lemma says it cannot witness any derivative of order \(M+j\ge M\). Hence \(Z_0=\varnothing\), every \(q_j\) for \(j<\delta\) is nonzero, and all \(\delta\) indices must be covered by interior nonzero roots. If \(I\) is the set of interior nonzero labels, then
\[
\delta\le\sum_{i\in I}|Z_i|
\le |I|\delta-\sum_{i\in I}m_i,
\]
so
\[
\boxed{\sum_{i\in I}m_i\le(|I|-1)\delta.}
\tag{10}
\]
This recovers the sparse-Taylor interior-multiplicity inequality in the repository by a different, rootwise beta/Pascal argument. It also makes explicit the stronger individual restriction \(|Z_i|\le\delta-m_i\) for every interior root.

If \(0\) is itself interior, it can witness precisely the indices in \(Z_0\). Put
\(s=\#\{0\le k\le\delta:q_k\ne0\}\); since \(q_\delta\ne0\),
\(|Z_0|=\delta+1-s\). If \(I\) is the set of nonzero interior roots, the remaining \(s-1\) indices must be covered there, giving
\[
\boxed{s-1\le\sum_{i\in I}(\delta-m_i).}
\tag{11}
\]
In particular, if there are exactly two interior labels, namely \(0\) and the nonzero centroid \(c\), then
\[
\boxed{m_c\le\delta+1-s.}
\tag{12}
\]
Thus this two-interior configuration requires at least \(m_c\) zero coefficients among \(q_0,\ldots,q_{\delta-1}\); it cannot have full Taylor support at the maximum root.

There is also an exact saturation consequence for the three-distinct-root case when the maximum root is boundary. The two other roots must be interior by the repository's at-least-two-interior theorem. Their multiplicities \(u,v\) satisfy \(u+v=\delta\), and all \(\delta\) reduced derivative orders are witnessed among them. By (9), their respective capacities are \(v\) and \(u\), whose sum is exactly \(\delta\). Consequently both capacities must be saturated, with no derivative order witnessed at both labels:
\[
|Z_\alpha|=v,\qquad |Z_\beta|=u.
\]
Equivalently, the Taylor expansion of \(R\) at \(\alpha\) has exactly \(u+1\) nonzero coefficients (including its leading coefficient), and at \(\beta\) exactly \(v+1\). This is an exact strengthening of the remaining two-interior-label Hermite branch, but it is not itself a contradiction for \(\delta\ge4\).

## 4. What remains open

The capacity bounds are local to each root and hold for arbitrary \(r\). They do not yet force a contradiction when the number of interior labels grows: with \(t\ge3\) labels, the sum of the individual capacities can readily exceed the \(\delta\) orders that must be covered. In particular, this argument does not derive \(\delta\) below the largest prime power dividing \(n\), and it does not improve the tensor deficiency bound uniformly in \(r\).

A plausible next step is to combine the strictly positive Pascal minors in (7) with the p-adic cluster filtration: the proof gives exact nonvanishing of at least \(m_i\) jets at each nonzero root, while the cluster results constrain the valuations of the same root differences and witness values. No valuation-weighted minor inequality has been proved here. Do not treat (10)–(12) as closing the unbounded-\(r\) gap.

No computer search is used in the proof. No Lean formalization or CI result is claimed.
