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

The inequalities above are valid for arbitrary root count. They do not yield a new three-root case: the repository's at-least-two-interior-root theorem already rules out a nontrivial CA polynomial with only three distinct root labels.

## 4. What remains open

The capacity bounds are local to each root and hold for arbitrary \(r\). They do not yet force a contradiction when the number of interior labels grows: with \(t\ge3\) labels, the sum of the individual capacities can readily exceed the \(\delta\) orders that must be covered. In particular, this argument does not derive \(\delta\) below the largest prime power dividing \(n\), and it does not improve the tensor deficiency bound uniformly in \(r\).

A plausible next step is to combine the strictly positive Pascal minors in (7) with the p-adic cluster filtration: the proof gives exact nonvanishing of at least \(m_i\) jets at each nonzero root, while the cluster results constrain the valuations of the same root differences and witness values. No valuation-weighted minor inequality has been proved here. Do not treat (10)–(12) as closing the unbounded-\(r\) gap.

No computer search is used in the proof. No Lean formalization or CI result is claimed.


## 5. The positive minors are Schur dimensions (p-adic refinement target)

The determinant in (7) has an explicit representation-theoretic form. Put
\[
\lambda=(j_s-s,\ j_{s-1}-(s-1),\ldots,j_0).
\]
This is a partition: its parts are nonnegative because \(j_k\ge k\), and they are weakly decreasing because the \(j_k\) are strictly increasing. Reverse both the rows and columns of (7). The resulting matrix is the Jacobi–Trudi matrix
\[
\left[h_{\lambda_a-a+b}(1^M)\right]_{1\le a,b\le s+1},
\qquad
h_t(1^M)=\binom{M+t-1}{M-1}
\]
(with \(h_t=0\) for \(t<0\)). Reversing both axes does not change the determinant. Hence
\[
\boxed{\det K=s_\lambda(1^M).}
\tag{13}
\]
The hook-content formula gives
\[
s_\lambda(1^M)
=\prod_{(a,b)\in\lambda}\frac{M+b-a}{h_\lambda(a,b)}
=\prod_{1\le a<b\le M}
 \frac{\lambda_a-\lambda_b+b-a}{b-a},
\tag{14}
\]
where \(\lambda\) is padded with zero parts to length \(M\). This recovers strict positivity and exposes the exact prime valuations of the minor:
\[
v_p(\det K)
=\sum_{(a,b)\in\lambda}v_p(M+b-a)
 -\sum_{(a,b)\in\lambda}v_p(h_\lambda(a,b)).
\tag{15}
\]

There is a sharper valuation identity in the extremal case of (4), when exactly \(m\) of the lower jets are nonzero. Write their support as
\[
j_0<\cdots<j_{m-1}<j_m=\delta.
\]
The \(m\) equations \(H_iQ(\alpha)=0\), \(0\le i<m\), form an \(m\times(m+1)\) system on these jets. For each \(k\), let
\[
D_k=\det\left[
\binom{M+j_\ell-i-1}{M-1}
\right]_{\substack{0\le i<m\\0\le \ell\le m,\ \ell\ne k}}.
\]
Every \(D_k\) is positive by the same predecessor-chain proof; in fact each is another Schur dimension \(s_{\lambda^{(k)}}(1^M)\), where \(\lambda^{(k)}\) is formed from the \(m\) remaining column indices by subtracting \(m-1,m-2,\ldots,0\). Cofactor expansion of the one-dimensional nullspace gives, up to a sign,
\[
\frac{\alpha^{j_k}H_{j_k}R(\alpha)}
     {\alpha^\delta H_\delta R(\alpha)}
=
\frac{D_k}{D_m}\,
\frac{\binom{M+j_k}{M}}{\binom{M+\delta}{M}}
\qquad(0\le k<m).
\tag{16}
\]
Thus the valuations of all the nonzero jets are determined by explicit Schur dimensions and binomial coefficients, once \(\alpha\)'s valuation is fixed:
\[
\begin{aligned}
v_p(H_{j_k}R(\alpha))-v_p(H_\delta R(\alpha))
={}&(\delta-j_k)v_p(\alpha)
+v_p(D_k)-v_p(D_m)\\
&+v_p\binom{M+j_k}{M}
-v_p\binom{M+\delta}{M}.
\end{aligned}
\tag{17}
\]
No valuation inequality sufficient for the exceptional \(N\equiv1\pmod p\) branch has yet been extracted from (15)–(17). The value of this reformulation is that it turns the local root-multiplicity obstruction into explicit hook-content factors, which can be compared with the nested p-adic cluster depths rather than only with the number of witness labels.


## 6. P-adic cluster jets and the exact index-shift obstruction

The beta transform also gives a direct bridge to the nested cluster theorem.

Let \(v\) be a finite-place valuation in the normalization of padic_cluster_depths.md, with all roots integral. Fix a nonzero residue cluster \(C\) at depth \(t>0\), and let its total root multiplicity be \(W\). Choose any integral point \(\alpha\) in the closed cluster disk (in particular, the anchored maximum root may be used even though it is not a root of \(Q\)). Since \(C\) is a cluster, every root \(\beta\in C\) satisfies
\[
v(\alpha-\beta)\ge t.
\]
Because \(C\) is a nonzero residue class, the factorization of \(Q\) can be written
\[
Q(X)=U_C(X)V_C(X),\qquad
U_C(X)=\prod_{\beta\in C}(X-\beta)^{m_\beta},
\]
where \(\deg U_C=W\) and \(V_C\) has integral Taylor coefficients at \(\alpha\). For \(0\le k\le W\), every summand in \(H_kU_C(\alpha)\) is a product of \(W-k\) differences \(\alpha-\beta\), so
\[
v(H_kU_C(\alpha))\ge (W-k)t.
\]
The Hasse product rule and integrality of the Taylor coefficients of \(V_C\) therefore imply
\[
\boxed{
v(H_iQ(\alpha))\ge (W-i)t
\qquad(0\le i<W).
}
\tag{18}
\]
This is a coefficientwise cluster estimate, not merely a statement about the cluster's total mass. If the cluster is one of the p-adic blocks from the Frobenius quotient theorem, then \(W=q\mu_C\) for the corresponding quotient-root multiplicity \(\mu_C\).

On the other hand, the inverse Euler–beta transform gives the exact identities
\[
H_iQ(\alpha)
=\sum_{j=i}^{\delta}
(-1)^{j-i}\alpha^{j-i}
\frac{\binom{M+j-i-1}{M-1}}{\binom{M+j}{M}}
H_jR(\alpha).
\tag{19}
\]
Thus (18) is a family of growing valuation constraints on a Pascal-weighted tail of the same jet vector that appears in the rootwise capacity theorem. Equations (18)–(19), together with the Schur-minor valuations (15)–(17), are a concrete candidate system for a cluster-level interpolation inequality.

There is an exact reason the first critical-witness lift uses these constraints and the next one does not. For the light cluster in the exceptional quotient, \(W=q\), and the marked witness for \(H_{n-q}f\) is a zero of
\[
H_{\delta-q}R(\alpha).
\]
When \(\delta<2q\), its jet index \(\delta-q\) lies in the initial block \(0,\ldots,q-1\) of the \(q\) equations (18)–(19). The simultaneous root and derivative equations then give the coefficient identity (9) in critical_witness_coefficient_lift.md, with a strict valuation gap. Once \(\delta\ge2q\), the marked jet index \(\delta-q\) lies in the tail \(j\ge q\). The first \(q\) cluster equations do not eliminate that tail, and the quotient has no useful second marked class at \(2q\) in the cases covered by (3) of critical_witness_lift_independent_audit.md.

The unresolved step can now be stated precisely:

> Prove a valuation-sensitive, block-level analogue of the rootwise Pascal-minor lemma for all original labels in a residue cluster of total weight \(q\mu_C\), retaining the actual marked zeros \(H_{\delta-q\ell}R(\alpha)=0\) and the Schur factors in (15)–(17).

The existing rootwise theorem controls one exact root of multiplicity \(m\). It does not automatically replace \(m\) by the total p-adic cluster weight \(W\): distinct roots in the same residue class are not equal in characteristic zero. Making that replacement without a proved block argument would be invalid. No such block-level inequality is established here.


### Integer Pascal transform and the tail-cancellation condition

There is a useful equivalent form of (19) with no rational matrix entries. A coefficientwise binomial convolution gives
\[
\boxed{
\frac{H_jR(X)}{\binom{M+j}{M}}
=\sum_{h=0}^{\delta-j}\binom Mh X^hH_{j+h}Q(X).
}
\tag{20}
\]
To verify it on \(Q=X^k\), use
\[
\sum_h\binom Mh\binom{k}{j+h}
=\binom{M+k}{M+j},
\quad
\binom{M+j}{M}\binom{M+k}{M+j}
=\binom{M+k}{M}\binom kj.
\]
Linearity proves (20).

At a nonzero p-adic cluster root \(\alpha\), put
\[
x_i=\alpha^iH_iQ(\alpha),\qquad
y_j=\frac{\alpha^jH_jR(\alpha)}{\binom{M+j}{M}}.
\]
Then (20) and its inverse are the finite Pascal transforms
\[
y_j=\sum_{h=0}^{\delta-j}\binom Mh x_{j+h},
\qquad
x_i=\sum_{h=0}^{\delta-i}(-1)^h
\binom{M+h-1}{h}y_{i+h}.
\tag{21}
\]
The inverse in (21) is exactly the totally-positive Pascal matrix used in the rootwise support proof, after conjugating alternate signs.

Suppose the cluster has mass \(W\), so \(v(x_i)\ge(W-i)t\) for \(i<W\). For any \(j<W\), split the first sum in (21):
\[
y_j=
\underbrace{\sum_{0\le h<W-j}\binom Mh x_{j+h}}_{A_j}
+
\underbrace{\sum_{W-j\le h\le\delta-j}\binom Mh x_{j+h}}_{B_j}.
\]
The cluster estimate yields the exact lower bound
\[
v(A_j)\ge
\nu_j:=
\min_{0\le h<W-j}
\left(v\binom Mh+(W-j-h)t\right).
\tag{22}
\]
Therefore, whenever \(H_jR(\alpha)=0\), one has \(y_j=0\) and hence
\[
\boxed{v(B_j)=v(-A_j)\ge\nu_j.}
\tag{23}
\]
This says that a marked zero jet below the cluster mass forces a p-adic cancellation in the uncontrolled high Taylor tail. It is stronger information than merely saying the jet is zero, and it avoids denominators in the forward transform.

For the exceptional two-cluster quotient, \(W=q\) at the light root and the only guaranteed marked index is \(j=\delta-q\). It lies below \(W\) exactly when \(\delta<2q\), the range already eliminated by the critical-witness lift. For \(\delta\ge2q\), this marker lies outside the controlled block, so (23) gives no condition. For a quotient with deficiency at least two, additional marked indices may enter the range \(j<W\); the necessary combinatorial problem is to show that enough of them are assigned to a common original cluster/root set to make (23) incompatible with the tail coefficients. The current argument does not prove that assignment or the resulting contradiction.
