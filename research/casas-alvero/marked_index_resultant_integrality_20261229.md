# P-adic integrality of the global marked-index resultant

**Status (29 December 2026).** This is a further all-degree necessary condition extracted from the marked-index resultant. After normalizing the roots to be integral at a finite place, clearing the universal denominator makes the global resultant an algebraic-integer polynomial. Removing all automatic roots and all actual marked integer roots preserves coefficient integrality. The constant term gives a multiplicity-weighted valuation inequality involving *all* common-root labels at each derivative index. It does not yet contradict the known near-critical cluster models.

## 1. Integral normalization

Assume a hypothetical nontrivial CA polynomial has been algebraized over a number field \(K\), including its finite set of derivative witnesses. Fix a non-archimedean place \(v\) of \(K\), normalized by \(v(p)=1\) above the rational prime \(p\).

Translate a maximum-multiplicity root to zero. Choose a root difference \(D\) having maximal \(v\)-adic absolute value among all root differences, and scale the variable by \(D\). The resulting monic polynomial still has a root of multiplicity \(M\) at zero, and all its roots are \(v\)-integral, with at least one root difference a \(v\)-adic unit.

Use the notation from marked_index_resultant_norm_20261229.md:
\[
f(X)=X^M Q(X),\quad
Q(X)=\sum_{j=0}^{\delta}a_jX^{\delta-j},\quad
\delta=n-M,
\]
with nonzero root labels \(\alpha_i\) of multiplicities \(m_i\), and
\[
\sum_i m_i=\delta,\qquad
a_\delta=(-1)^\delta\prod_i\alpha_i^{m_i}.
\]
All \(\alpha_i\) and all \(a_j\) are in the valuation ring \(\mathcal O_v\).

For \(1\le k\le\delta\), let
\[
\mathcal W_k
=\{i:H_{n-k}f(\alpha_i)=0\}
=\{i:P_i(k)=0\}.
\]
This set is allowed to be empty when the maximum root zero itself witnesses the derivative.

Put
\[
I=\{k\in\{1,\ldots,\delta\}:\mathcal W_k\ne\varnothing\},
\qquad
w_k=\sum_{i\in\mathcal W_k}m_i\quad(k\in I).
\tag{1}
\]
The root multiplicities \(m_i\) are counted in \(w_k\), not merely the number of distinct witness labels.

## 2. The cleared resultant is integral

Let
\[
\mathscr R(T)=a_\delta^\delta\prod_iP_i(T)^{m_i}
=\operatorname{Res}_Z(Q^\vee(Z),\Phi(Z,T))
\]
be the global resultant. Define
\[
\widehat{\mathscr R}(T)
=(n)_{\underline\delta}^{\,\delta}\mathscr R(T).
\tag{2}
\]
Then
\[
\boxed{\widehat{\mathscr R}(T)\in\mathcal O_v[T].}
\tag{3}
\]

Here is the coefficientwise proof. List the nonzero roots with multiplicity as
\(\alpha_1,\ldots,\alpha_\delta\), repeating each root \(m_i\) times. Then
\[
a_\delta^\delta=(-1)^{\delta^2}
\prod_{r=1}^{\delta}\alpha_r^\delta
\]
and
\[
\widehat{\mathscr R}(T)
=(-1)^{\delta^2}
\prod_{r=1}^{\delta}\alpha_r^\delta
\prod_{r=1}^{\delta}
\left(
\sum_{j=0}^{\delta}
a_j\frac{(T)_{\underline j}}{(n)_{\underline j}}
\alpha_r^{-j}
\right)
(n)_{\underline\delta}^{\,\delta}.
\tag{4}
\]
Expand the product in (4). In a term indexed by \(j_1,\ldots,j_\delta\), each \(0\le j_r\le\delta\), the root-coordinate factor is
\[
\prod_{r=1}^{\delta}\alpha_r^{\delta-j_r},
\]
which is integral because every exponent is nonnegative. The coefficient factors \(a_{j_r}\) are integral. Finally,
\[
\prod_{r=1}^{\delta}(n)_{\underline{j_r}}
\quad\text{divides}\quad
(n)_{\underline\delta}^{\,\delta}
\]
in \(\mathbb Z\), since each \((n)_{\underline{j_r}}\) divides
\((n)_{\underline\delta}\). Thus every coefficient of (4) is in
\(\mathcal O_v\).

This argument uses the full product over all root labels; it does not require the individual monic normalizations of all \(P_i\) to be integral.

## 3. Divide out every forced integer root

For each root label \(i\), the polynomial \(P_i\) has the automatic factor
\[
B_i(T)=\prod_{u=n-m_i+1}^{n}(T-u).
\]
For each \(k\in I\), it also has a root at \(T=k\) for every
\(i\in\mathcal W_k\). The low indices \(1,\ldots,\delta\) are disjoint
from every automatic block, because
\(n-m_i+1\ge\delta+1\).

Consequently the monic integer polynomial
\[
D(T)=
\left(\prod_iB_i(T)^{m_i}\right)
\left(\prod_{k\in I}(T-k)^{w_k}\right)
\tag{5}
\]
divides \(\widehat{\mathscr R}(T)\) in \(K[T]\). Since \(D\) is monic
and \(\widehat{\mathscr R}\in\mathcal O_v[T]\), polynomial long
division gives
\[
G(T)=\widehat{\mathscr R}(T)/D(T)\in\mathcal O_v[T].
\tag{6}
\]
In particular \(G(0)\) is \(v\)-integral.

Set
\[
E=\sum_i m_i^2+\sum_{k\in I}w_k.
\]
The constants of the factors in (5) are
\[
B_i(0)=(-1)^{m_i}(n)_{\underline{m_i}},
\qquad (0-k)^{w_k}=(-1)^{w_k}k^{w_k}.
\]
Using \(\mathscr R(0)=a_\delta^\delta\), we obtain
\[
G(0)=
(-1)^E a_\delta^\delta
\frac{(n)_{\underline\delta}^{\,\delta}}
{\displaystyle
 \prod_i(n)_{\underline{m_i}}^{\,m_i}
 \prod_{k\in I}k^{w_k}}.
\tag{7}
\]
Taking \(v\)-valuations in (7) proves the promised global marked-witness inequality:
\[
\boxed{
\delta\,v(a_\delta)
+\delta\,v\bigl((n)_{\underline\delta}\bigr)
-\sum_i m_i\,v\bigl((n)_{\underline{m_i}}\bigr)
-\sum_{k\in I}w_k\,v(k)
\ge0.
}
\tag{8}
\]
Equivalently, since \(a_\delta=(-1)^\delta\prod_i\alpha_i^{m_i}\),
\[
\boxed{
\delta\sum_i m_i v(\alpha_i)
+\delta\,v\bigl((n)_{\underline\delta}\bigr)
\ge
\sum_i m_i\,v\bigl((n)_{\underline{m_i}}\bigr)
+\sum_{k\in I}w_kv(k).
}
\tag{9}
\]
All witness sets \(\mathcal W_k\) occur in (8)–(9); no arbitrary choice of one witness per index is made.

## 4. Consequences and hostile near-critical test

If the maximum-multiplicity root zero lies on the boundary of the root
convex hull, the boundary-witness lemma gives \(a_k\ne0\) for every
\(1\le k\le\delta\). Hence \(I=\{1,\ldots,\delta\}\), every \(w_k\ge1\),
and (9) includes the full weighted index sum
\[
\sum_{k=1}^{\delta}w_kv_p(k).
\]

The condition is compatible with the known two-cluster \(q+2\) valuation
pattern; thus it does not close that case by itself. For example, take
the valuation-level profile
\[
p=q=5,\quad n=30,\quad \delta=7,\quad M=23,
\qquad (m_i)=(1,1,5).
\]
This is the mass profile with two simple extra roots in the large
cluster and one root of multiplicity five in the light cluster. Let the
two extra roots have valuations \(1/2,1/2\), so
\(v(a_\delta)=1\), and let the order-\(q\) marked witness be the
multiplicity-five light root, so \(w_5=5\). Then
\[
v_5((30)_{\underline7})=3,\qquad
\sum_i m_i v_5((30)_{\underline{m_i}})=7,
\qquad
\sum_{k\in I}w_kv_5(k)\ge5.
\]
The left side of (8) is therefore at least
\[
7\cdot1+7\cdot3-7-5=16>0.
\]
So even the stronger all-witness resultant integrality inequality can
leave substantial slack in a two-cluster valuation pattern. This is a
valuation model only, not a polynomial satisfying the CA equations.

## 5. Precise remaining obstacle

The new condition links the marked common-root *mass* \(w_k\) to the
weighted depth \(\sum_i m_i v(\alpha_i)\) of the nonzero roots at every
finite place. It is stronger in scope than a bound for one selected
witness allocation, but its first surviving test already shows that
the p-adic root-depth term can absorb the critical marked index.

To get a contradiction one still needs one of:
- an upper bound for \(\sum_i m_i v(\alpha_i)\) in terms of the same
  cluster tree and the maximum-root normalization;
- a lower bound on several distinct \(w_k\), not just the critical
  \(w_q\), strong enough to exceed the right-hand root-depth budget;
- a global product-formula or archimedean comparison that couples (9)
  across different primes.

The current cluster and marked-witness checkpoints do not yet supply
such an upper bound or simultaneous lower bound. No unrestricted
Casas–Alvero proof or characteristic-zero counterexample is claimed.
