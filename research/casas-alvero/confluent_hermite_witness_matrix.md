# Confluent Hermite matrix for the complete Casas–Alvero witness cover

**Status (29 December 2026).** This is an all-degree, rank-independent reformulation of the zero-cover hypothesis. The confluent determinant and the support/Hall consequences below are exact. A p-adic matching inequality is also proved from the branch's integral Taylor-coefficient lemma. None of these statements yet contradicts the zero-cover hypothesis; this is a new structural route, not a proof of Casas–Alvero.

## 1. One Appell chain contains all the \(Y_k\)

Let
\[
f(X)=\prod_{i=1}^r(X-a_i)^{m_i}
\]
be monic of degree \(n=\sum_i m_i\), with distinct \(a_i\), and put
\[
\delta_i=n-m_i,\qquad M=\max_i m_i,\qquad \delta=n-M.
\]
For \(0\le k\le n\), define
\[
P_k(X)=H_{n-k}f(X)=\frac{f^{(n-k)}(X)}{(n-k)!},
\qquad
Q_k(X)=\frac{P_k(X)}{(n)_k},
\]
where \((n)_k=n(n-1)\cdots(n-k+1)\) and \((n)_0=1\). Then
\[
\deg Q_k=k,\quad [X^k]Q_k=\frac1{k!},\quad
Q_0=1,\quad Q_k'=Q_{k-1}\quad(k\ge1).
\tag{1}
\]
Thus \((Q_k)\) is an Appell sequence in the derivative-normalized convention.

The factorization at a root \(a_i\) gives
\[
f(a_i+X)=X^nG_i(1/X),\qquad
G_i(t)=\prod_{j\ne i}(1+(a_i-a_j)t)^{m_j}.
\]
Comparing the coefficient of \(X^{n-k}\) yields
\[
P_k(a_i)=[t^k]G_i(t)=:g_{k,i},
\qquad
Q_k(a_i)=\frac{g_{k,i}}{(n)_k}.
\tag{2}
\]
In particular \(Y_k=\prod_i g_{k,i}\). The CA condition is exactly the assertion that, for each \(1\le k\le\delta\), at least one of the \(r\) values \(Q_k(a_i)\) vanishes. Since \(m_i\le M\), we have \(\delta_i\ge\delta\) for every \(i\).

The exact endpoint facts are
\[
Q_0(a_i)=1,\qquad Q_\ell(a_i)=0\ \ (\ell>\delta_i),\qquad
Q_{\delta_i}(a_i)\ne0.
\tag{3}
\]
The last inequality is the nonzero coefficient of \(X^{m_i}\) in the local expansion of \(f(a_i+X)\).

## 2. The confluent Hermite matrix has an explicit nonzero determinant

Index \(n\) rows by pairs \((i,j)\), where \(1\le i\le r\) and \(0\le j<m_i\), and \(n\) columns by \(k=0,\ldots,n-1\). Define
\[
\mathcal H_{(i,j),k}=Q_k^{(j)}(a_i).
\]
By (1),
\[
\mathcal H_{(i,j),k}=
\begin{cases}
Q_{k-j}(a_i),&k\ge j,\\
0,&k<j.
\end{cases}
\tag{4}
\]
This is the confluent evaluation matrix for the basis \(Q_0,\ldots,Q_{n-1}\). Its determinant is
\[
\boxed{\displaystyle
\det\mathcal H=
\frac{\prod_{i=1}^r\prod_{j=0}^{m_i-1}j!}
     {\prod_{k=0}^{n-1}k!}
\prod_{1\le i<\ell\le r}(a_\ell-a_i)^{m_im_\ell}\ne0.}
\tag{5}
\]
Indeed, in the monomial basis \(1,X,\ldots,X^{n-1}\), the confluent Vandermonde determinant is
\[
\left(\prod_i\prod_{j=0}^{m_i-1}j!\right)
\prod_{i<\ell}(a_\ell-a_i)^{m_im_\ell}.
\]
Changing to \(Q_k=X^k/k!+\) lower-degree terms divides the determinant by \(\prod_{k=0}^{n-1}k!\). Distinctness of the \(a_i\) proves nonvanishing.

This matrix is independent of the tensor state dimension \((r-1)^r\): it has exactly \(n\) rows and columns, and its determinant is known in closed form.

## 3. Every witness creates a whole diagonal of zero entries

Choose one witness label for each \(k=1,\ldots,\delta\), and let \(K_i\) be the set of indices assigned to root \(a_i\). Then
\[
\bigsqcup_{i=1}^rK_i=\{1,\ldots,\delta\},\qquad
K_i\subseteq\{\ell:Q_\ell(a_i)=0\}.
\tag{6}
\]
For every \(k\in K_i\) and every \(0\le j<m_i\), equation (4) gives the \(m_i\) zero entries
\[
\mathcal H_{(i,j),\,k+j}=Q_k(a_i)=0.
\tag{7}
\]
All these columns are in range: \(k+j\le\delta+M-1=n-1\).

Define the nonzero coefficient support at root \(a_i\) by
\[
S_i=\{\ell\in\{0,\ldots,\delta_i\}:Q_\ell(a_i)\ne0\}.
\tag{8}
\]
Then \(0,\delta_i\in S_i\), while every assigned witness index \(k\in K_i\) is absent from \(S_i\). There is also a rigid first-order constraint. If
\[
c=\frac1n\sum_i m_i a_i
\]
is the weighted centroid, then \(P_1(X)=n(X-c)\) and \(Q_1(X)=X-c\). The CA condition at derivative order \(n-1\) forces \(c=a_{i_0}\) for a unique root label \(i_0\). Consequently
\[
1\notin S_{i_0},\qquad 1\in S_i\ (i\ne i_0),\qquad 1\in K_{i_0}.
\tag{8a}
\]
There is a further root-multiplicity budget encoded by the gaps in \(S_i\). For \(0\le k<n\), define
\[
d_i(k)=\min\{s\in\{0,\ldots,k\}:k-s\in S_i\}.
\tag{8b}
\]
Because \(Q_k^{(j)}(a_i)=Q_{k-j}(a_i)\), the first nonzero derivative of \(Q_k\) at \(a_i\) has order exactly \(d_i(k)\). Thus \(d_i(k)\) is the multiplicity of \(a_i\) as a root of \(Q_k\), with multiplicity zero when \(d_i(k)=0\). Since the \(a_i\) are distinct and \(\deg Q_k=k\),
\[
\boxed{\displaystyle\sum_{i=1}^r d_i(k)\le k.}
\tag{8c}
\]
For \(1\le k\le\delta\), the zero-cover says at least one \(d_i(k)\) is positive; the inequality says that the total lengths of the consecutive zero-runs ending at \(k\), across all root labels, cannot exceed \(k\). This is an algebraic restriction on the positions of the missing indices which is invisible to a raw incidence count.

There is also a cross-root Appell shift identity, which is the precise algebraic compatibility omitted by abstract support systems. For any two root labels \(a_i,a_\ell\) and \(0\le k\le n\),
\[
\boxed{\displaystyle
Q_k(a_\ell)=\sum_{j=0}^k
Q_j(a_i)\frac{(a_\ell-a_i)^{k-j}}{(k-j)!}.}
\tag{8d}
\]
It is simply the Taylor expansion of \(Q_k\) at \(a_i\), using \(Q_k^{(h)}=Q_{k-h}\). Equivalently, for the truncated generating series
\[
A_i(z)=\sum_{k=0}^n Q_k(a_i)z^k,
\]
one has \(A_\ell(z)\equiv e^{(a_\ell-a_i)z}A_i(z)\pmod{z^{n+1}}\). Thus the support sets \(S_i\) are linked by binomial-free exponential convolution; they cannot be chosen independently. The zero-run budget and this convolution are two exact ways of retaining the algebraic dependence between root rows.

There is also an all-degree **row-density constraint** from the reduced Euler–beta/Pascal-minor theorem in [reduced_euler_beta_witness_capacity.md](reduced_euler_beta_witness_capacity.md). Translate a maximum-multiplicity root \(a_0\) to \(0\), so \(m_0=M\). For every other root label \(a_i\ne0\), of multiplicity \(m_i\), that theorem says at least \(m_i\) of the values
\[
H_j(H_Mf)(a_i),\qquad 0\le j<\delta,
\]
are nonzero. Since
\[
H_j(H_Mf)=\binom{M+j}{M}H_{M+j}f
\]
and \(Q_{\delta-j}\) is a nonzero scalar multiple of \(H_{M+j}f\), this is exactly
\[
\boxed{\left|S_i\cap\{1,\ldots,\delta\}\right|\ge m_i,\qquad
\left|\{1,\ldots,\delta\}\setminus S_i\right|\le\delta-m_i.}
\tag{8e}
\]
Thus each non-maximum support row has at least its root multiplicity many nonzero entries in the high-derivative index interval. This is stronger than merely bounding the number of *chosen* witnesses assigned to that root: it constrains all its zero positions.

Summing the density bounds gives at least
\(\sum_{i\ne0}m_i=\delta\) nonzero incidences across the non-maximum rows. This does not itself contradict the zero-cover: different rows may have their nonzero positions at the same indices, while each index only needs one zero row. The unresolved cluster question is whether the Appell shift convolution forces enough separation between these row supports when their roots lie in one p-adic block.

By (4), the support of row \((i,j)\) is exactly the translate \(j+S_i\).

Since (5) is nonzero, the bipartite graph of nonzero entries has a perfect matching. Hall's theorem therefore gives the following necessary inequalities, for every choice of subsets \(J_i\subseteq\{0,\ldots,m_i-1\}\):
\[
\boxed{\displaystyle
\left|\bigcup_{i=1}^r\bigcup_{j\in J_i}(j+S_i)\right|
\ge\sum_{i=1}^r|J_i|.}
\tag{9}
\]
In particular, for arbitrary integers \(0\le u_i\le m_i\),
\[
\boxed{\displaystyle
\left|\bigcup_{i=1}^r\bigl(S_i+\{0,\ldots,u_i-1\}\bigr)\right|
\ge\sum_i u_i.}
\tag{10}
\]
For \(u_i=m_i\) for all \(i\), the union is a subset of \(\{0,\ldots,n-1\}\) with cardinality at least \(n\), so it is the entire column interval:
\[
\bigcup_i\bigl(S_i+\{0,\ldots,m_i-1\}\bigr)=\{0,\ldots,n-1\}.
\tag{11}
\]

Equations (6)–(11) are a rank-independent restriction on the complete witness allocation. They retain which root witnesses which derivative order and how that zero propagates through all jets at the root. They are stronger data than the bare statement “each column \(k\) has at least one zero”.

### Why Hall alone does not close the gap

The set conditions \(0,\delta_i\in S_i\), \(K_i\cap S_i=\varnothing\), the witness partition, the unique-centroid rule (8a), and all Hall inequalities still do not force a positive carry cost as abstract finite-set conditions. Take \(n=4\), multiplicities \((m_1,m_2,m_3)=(2,1,1)\), so \(M=2,\delta=2\), and choose
\[
S_1=\{0,2\},\qquad S_2=\{0,1,3\},\qquad
S_3=\{0,1,2,3\}.
\]
These have the required endpoints \(\delta_1=2,\delta_2=\delta_3=3\), the unique-centroid support pattern \(1\notin S_1\) and \(1\in S_2,S_3\), and the zero-cover assignment \(K_1=\{1\},K_2=\{2\},K_3=\varnothing\). A perfect matching is
\[
(1,0)\mapsto0,\quad (1,1)\mapsto1,\quad
(2,0)\mapsto3,\quad (3,0)\mapsto2.
\]
Thus every Hall inequality holds, but for \(p=2\) every matched addition \(j+(\sigma(i,j)-j)\) has zero carries, so the minimum carry statistic in (16) is \(0\). This pattern also satisfies the rootwise density condition (8e): the two non-maximum rows have respectively one and two nonzero entries in \(\{1,2\}\), each at least their multiplicity \(1\). It satisfies the zero-run budget (8c) as well: for \(k=1,2,3\), the vectors \((d_1(k),d_2(k),d_3(k))\) are respectively \((1,0,0),(0,1,0),(1,0,0)\), whose sums are at most \(k\). This is only an abstract support pattern; it is not asserted to arise from a polynomial. In fact, its extra zero \(Q_2(a_2)=0\) is impossible for this multiplicity profile once the centroid relation is imposed: after translating the centroid root \(a_1\) to \(0\), the weighted centroid equation forces \(a_3=-a_2=: -u\), and
\[
f(X)=X^2(X-u)(X+u)=X^4-u^2X^2,\qquad
Q_2(X)=\frac{6X^2-u^2}{12}.
\]
Thus \(Q_2(a_2)=5u^2/12\ne0\). This identifies precisely the additional algebraic relation that the abstract support model forgets.

## 4. Exact hostile test: total zero-incidence bounds fail

A tempting shortcut is to bound the total number
\[
Z=\sum_{i=1}^r\#\{1\le k\le\delta:g_{k,i}=0\}
\]
by \(\delta-1\), or to assert that each column \(k\) has at most one zero. Both statements are false even for a simple-rooted polynomial with integer roots.

Take
\[
f(X)=X(X^2-1)(X^2-9)=X^5-10X^3+9X.
\]
Its five distinct roots are \(0,1,-1,3,-3\), with \(n=5\), \(M=1\), and \(\delta=4\). Directly expanding \(G_i\) gives
\[
\begin{array}{c|rrrr}
a_i&g_{1,i}&g_{2,i}&g_{3,i}&g_{4,i}\\ \hline
0&0&-10&0&9\\
1&5&0&-20&-16\\
-1&-5&0&20&-16\\
3&15&80&180&144\\
-3&-15&80&-180&144
\end{array}
\]
There are exactly four zero incidences, so \(Z=4=\delta\), and column \(k=2\) has two distinct zero entries. The example is **not** a Casas–Alvero polynomial: column \(k=4\) has no zero. It is an exact obstruction to the proposed incidence-count and unique-zero-per-column lemmas, not a counterexample to the conjecture.

The redesign is therefore to retain the full shifted support sets \(j+S_i\) and the determinant, rather than to count zeros without their positions.

## 5. A p-adic valuation inequality from the support matching

This subsection uses the integral Taylor-coefficient lemma in padic_cluster_depths.md (and the corresponding normalized recurrence in RESEARCH.md). Algebraize a hypothetical CA configuration and choose a finite place above \(p\), normalized by \(v_p(p)=1\), after translating/scaling so all roots and witnesses are integral.

At any root \(a_i\), write the binomial-normalized Taylor expansion
\[
f(a_i+X)=\sum_{\ell=0}^n\binom n\ell b_{\ell,i}X^{n-\ell}.
\]
The repository's triangular Hasse-witness recurrence gives \(b_{\ell,i}\) integral. From (2),
\[
g_{\ell,i}=\binom n\ell b_{\ell,i},\qquad
Q_\ell(a_i)=\frac{g_{\ell,i}}{(n)_\ell}=\frac{b_{\ell,i}}{\ell!},
\]
and consequently
\[
v_p(Q_\ell(a_i))\ge-v_p(\ell!)
\quad\text{whenever }Q_\ell(a_i)\ne0.
\tag{12}
\]

Let \(\mathscr M(S)\) be the set of perfect matchings of the nonzero-entry support graph of \(\mathcal H\). It is nonempty by (5). Define the finite assignment statistic
\[
\Lambda_p(S)=
\max_{\sigma\in\mathscr M(S)}
\sum_{i=1}^r\sum_{j=0}^{m_i-1}
v_p\bigl((\sigma(i,j)-j)!\bigr),
\tag{13}
\]
where \(\sigma(i,j)\) is the column assigned to row \((i,j)\); a support edge ensures \(\sigma(i,j)-j\in S_i\subseteq\mathbb N\). Each nonzero term in the determinant expansion is indexed by such a matching. By (12), its valuation is at least the negative of the corresponding sum in (13), and the non-Archimedean triangle inequality gives
\[
v_p(\det\mathcal H)\ge-\Lambda_p(S).
\]
Comparing with the exact determinant (5) yields the necessary inequality
\[
\boxed{\displaystyle
\sum_{i<\ell}m_im_\ell\,v_p(a_\ell-a_i)
\ge
\sum_{k=0}^{n-1}v_p(k!)
-\sum_i\sum_{j=0}^{m_i-1}v_p(j!)
-\Lambda_p(S).}
\tag{14}
\]
This couples the actual zero pattern of the marked CA witnesses to the weighted p-adic root-separation sum. There is a more transparent form of the same inequality. Let \(s_p(x)\) denote the sum of the base-\(p\) digits of \(x\), and define the total carry count in the addition \(u+v\) by
\[
c_p(u,v)=\frac{s_p(u)+s_p(v)-s_p(u+v)}{p-1}\in\mathbb N.
\]
For any support matching \(\sigma\), write \(\ell_{i,j}=\sigma(i,j)-j\). Legendre's formula and \(j+\ell_{i,j}=\sigma(i,j)\) give the exact identity
\[
\sum_{k=0}^{n-1}v_p(k!)
-\sum_i\sum_{j<m_i}v_p(j!)
-\sum_i\sum_{j<m_i}v_p(\ell_{i,j}!)
=
\sum_i\sum_{j<m_i}c_p(j,\ell_{i,j}).
\tag{15}
\]
The linear terms cancel because a matching uses every column exactly once. Taking the minimum over matchings shows that (14) is precisely
\[
\boxed{\displaystyle
\sum_{i<\ell}m_im_\ell\,v_p(a_\ell-a_i)
\ge
\min_{\sigma\in\mathscr M(S)}
\sum_i\sum_{j<m_i}c_p\bigl(j,\sigma(i,j)-j\bigr).}
\tag{16}
\]
Thus the p-adic root-separation sum dominates the *minimum total number of base-\(p\) carries* over all perfect matchings of the shifted nonzero-entry support. This is a rank-independent integer invariant of the complete witness cover, not a bound involving \((r-1)^r$.

### Cluster-refined version

The p-adic cluster theorem gives a sharper entry bound than (12). Fix a threshold \(t\) with \(0<t<\lambda_a=1/(n-p^{a-1})\), and let \(\mathcal B_t\) be the corresponding ultrametric partition. Every block \(B\) has total multiplicity \(W_B\) divisible by \(q=p^a\). For a root \(a_i\in B_i\), put \(e_i=n-W_{B_i}\), the total multiplicity outside its block.

In the coefficient \(g_{\ell,i}\), each monomial selects \(\ell\) factors from the multiset of offsets \(a_i-a_j\), with multiplicities. At most \(e_i\) selected factors can come from outside \(B_i\); every selected factor from inside \(B_i\) has valuation at least \(t\). Hence
\[
v_p(g_{\ell,i})\ge(\ell-e_i)_+t,\qquad
(\ell-e_i)_+=\max(0,\ell-e_i).
\]
The integral Taylor-coefficient bound also gives \(v_p(g_{\ell,i})\ge v_p\binom n\ell\). Combining and dividing by \((n)_\ell=\ell!\binom n\ell\) gives
\[
v_p(Q_\ell(a_i))
\ge -v_p(\ell!)+\eta_{i,\ell}(t),\qquad
\eta_{i,\ell}(t)=
\max\!\left(0,(\ell-e_i)_+t-v_p\binom n\ell\right).
\tag{17}
\]

For a perfect matching \(\sigma\) of the support graph, write \(\ell_{i,j}=\sigma(i,j)-j\). Define
\[
\Lambda_{p,t}(S,\mathcal B_t)=
\max_{\sigma\in\mathscr M(S)}
\sum_{i=1}^r\sum_{j=0}^{m_i-1}
\left(v_p(\ell_{i,j}!)-\eta_{i,\ell_{i,j}}(t)\right).
\tag{18}
\]
The same determinant-expansion argument as above proves the cluster-refined inequality
\[
\boxed{\displaystyle
\sum_{i<\ell}m_im_\ell\,v_p(a_\ell-a_i)
\ge
\sum_{k=0}^{n-1}v_p(k!)
-\sum_i\sum_{j=0}^{m_i-1}v_p(j!)
-\Lambda_{p,t}(S,\mathcal B_t).}
\tag{19}
\]
Since \(\eta_{i,\ell}(t)\ge0\), this is at least as strong as (14). Using the carry identity (15), the same bound can be written without factorials:
\[
\boxed{\displaystyle
\sum_{i<\ell}m_im_\ell\,v_p(a_\ell-a_i)
\ge
\min_{\sigma\in\mathscr M(S)}
\sum_{i=1}^r\sum_{j=0}^{m_i-1}
\left(c_p(j,\ell_{i,j})+\eta_{i,\ell_{i,j}}(t)\right).}
\tag{20}
\]
It uses the actual zero support and the p-adic cluster partition in a single assignment statistic. The additional penalty is effective exactly for entries with \(\ell>e_i\) and \((\ell-e_i)t>v_p\binom n\ell.

For the near-critical range \(\delta<2q\), the latest critical-witness lift note already excludes the entire range by proving \(\delta\ge2q\). Thus (19) should be applied to the remaining multi-block configurations with \(\delta\ge2q\), not presented as a replacement for that lift argument. The unresolved step is to show that the marked zero cover forces enough matching edges into the penalized region to make (20), after a product-formula/archimedean comparison, incompatible with the explicit root-separation upper control. That matching-loss estimate is not established here.

**Limitation.** Inequality (14) is a lower bound on p-adic root separation. The current cluster theorem also gives lower bounds on that same quantity. Without an upper bound or a product-formula argument that makes (14) incompatible at some place, these two lower bounds do not contradict one another. The remaining research task is to prove a uniform loss in \(\Lambda_p(S)\) forced by the full CA zero cover, then couple it to the archimedean witness-diameter estimate or to cross-prime marked-witness restrictions. No such loss has yet been proved.

## 6. Precise next lemma

A concrete sufficient target for this route is a bound, uniform in \(r\), on
\[
\Lambda_p(S)
\]
for support sets arising from a CA witness allocation, stronger than the unconstrained maximum over all \(S_i\) with \(0,\delta_i\in S_i\). It must use the fact that each \(k=1,\ldots,\delta\) is omitted from at least one \(S_i\), the zero-run budget (8c), the non-maximum row-density bound (8e), the cross-root exponential shift (8d), and the p-adic cluster/marked-witness equations. The abstract support pattern above shows that zero-cover, centroid, Hall, carry, zero-run, and row-density constraints alone are insufficient; the remaining leverage must come from the actual value-level Appell shift identities (or an equivalent algebraic relation among the \(G_i\)).

No claim is made that (14) proves \(\delta<q\), where \(q\) is the largest prime power dividing \(n\). No characteristic-zero counterexample is known. The unrestricted Casas–Alvero conjecture remains open in this repository.
