# Mixed-block defect: exact quotient reduction

**Status: proved algebraic reduction; no exclusion of all even figure-eights.**
All vector spaces and matrices are over \(\mathbb F_2\). This note starts from the exact block system in
[gauss_block_projection_and_countermodels.md](gauss_block_projection_and_countermodels.md).

Let \(p,q\ge 6\) be even, \(M=pq-4\), and write the idempotent matrix in crossing classes as
\[
B=\begin{pmatrix}
X&0&U\\
0&Y&V\\
U^\top&V^\top&W
\end{pmatrix}.
\]
Here the first two classes consist of self-crossings in the respective lobes and the last class consists of the \(M\) mixed crossings. The required equations are
\[
\begin{aligned}
X^2+UU^\top&=X,&Y^2+VV^\top&=Y,&UV^\top&=0,\\
XU+UW&=U,&YV+VW&=V,\\
W^2+W&=U^\top U+V^\top V,
\end{aligned}
\tag{1}
\]
together with
\[
U\mathbf1=V\mathbf1=W\mathbf1=0.
\tag{2}
\]
The final equation in (1) is the part of the full system that remains difficult.

## 1. Defect-support lemma

Define the mixed-block defect
\[
T:=W^2+W+U^\top U+V^\top V.
\]

**Lemma 1.** Every solution of the first five equations in (1) and (2) satisfies
\[
UT=0,\qquad VT=0,\qquad T\mathbf1=0.
\]
In particular, since \(T\) is symmetric,
\[
TU^\top=TV^\top=0.
\]
There is one further useful compatibility: the first five block equations say
\[
B^2+B=\operatorname{diag}(0,0,T).
\]
The matrix \(B^2+B\) commutes with \(B\), so its mixed-block commutator gives
\[
TW=WT.
\]
Also \(\operatorname{row}(U)\) and \(\operatorname{row}(V)\) are \(W\)-invariant by
\(UW=(I+X)U\) and \(VW=(I+Y)V\); the all-ones row is sent to zero by symmetry and \(W\mathbf1=0\). Thus \(S\) is \(W\)-invariant, and the quotient operator induced by \(W\) on \(\mathbb F_2^M/S\) is compatible with the induced defect form.

In particular, \(T\) annihilates the subspace
\[
S:=\operatorname{row}(U)+\operatorname{row}(V)+\langle\mathbf1\rangle
\subseteq \mathbb F_2^M.
\]

**Proof.** From \(XU+UW=U\) we have
\[
UW=(I+X)U.
\]
Consequently
\[
\begin{aligned}
U(W^2+W)
  &=(UW)W+UW\\
  &=(I+X)^2U+(I+X)U\\
  &=(X^2+X)U\\
  &=UU^\top U,
\end{aligned}
\]
where the last equality uses \(X^2+UU^\top=X\). Therefore
\[
\begin{aligned}
UT
 &=UU^\top U+UU^\top U+UV^\top V\\
 &=0,
\end{aligned}
\]
using \(UV^\top=0\). Interchanging \(U,X\) with \(V,Y\) gives \(VT=0\). Since \(T\mathbf1=0\) follows directly from (2), and \(T=T^\top\), the remaining statements follow. \(\square\)

This lemma uses the cross-block equation \(UV^\top=0\) and both within-lobe idempotence equations. It is not a consequence of interval parity alone.

## 2. The residual quotient

Because \(T\) is symmetric and kills \(S\), the formula
\[
\beta([x],[y])=x^\top Ty
\]
defines a well-defined symmetric bilinear form on
\[
Q:=\mathbb F_2^M/S.
\]
The final mixed-block equation in (1) is exactly \(T=0\), and hence is equivalent to \(\beta=0\).

Equivalently, let \(R\) be any \(M\times r\) matrix whose columns are representatives of a basis of \(Q\), where \(r=\dim Q\). Then
\[
T=0\quad\Longleftrightarrow\quad R^\top T R=0.
\tag{3}
\]
For the reverse implication, \(R^\top T R=0\) says that the induced bilinear form vanishes on a basis of the quotient, hence vanishes identically; since \(T\) already kills \(S\), its bilinear form on the whole space is zero, which forces \(T=0\).

**Dimension bound.** There are
\[
n_A=\binom p2-p=\frac{p(p-3)}2,\qquad
n_B=\binom q2-q=\frac{q(q-3)}2
\]
self-crossing symbols in the two lobes. Thus
\[
\dim S\le \operatorname{rank}U+\operatorname{rank}V+1
\le n_A+n_B+1,
\]
and so
\[
r=\dim Q\ge M-n_A-n_B-1
=\frac{-(p-q)^2+3(p+q)-10}{2}.
\tag{4}
\]
For balanced lobes \(p=q=n\), this reads \(r\ge 3n-5\); in particular, for \(p=q=6\), the quotient has dimension at least \(13\). Thus the argument guarantees elimination of at most \(19\) of the \(32\) mixed coordinates; it does not assert that the residual quotient has dimension exactly \(13\).

For highly unbalanced \(p,q\), the lower bound in (4) can be nonpositive and then gives no information. Even in the balanced case, (3) is a reduction of the remaining equation, not a contradiction: no claim is made that the induced form is necessarily nonzero.

## 3. Exact interval-graph formula for the ranks of \(U\) and \(V\)

Order the mixed-crossing occurrences along the first lobe as \(1,\ldots,M\). Each row of \(U\), corresponding to a self-crossing symbol \(x\) of that lobe, is the indicator of the mixed occurrences strictly between the two visits to \(x\). Thus it has the form
\[
u_x=\mathbf1_{(\ell_x,r_x]}
\quad\text{for some}\quad
0\le\ell_x\le r_x\le M.
\]
The empty interval \(\ell_x=r_x\) is allowed as a zero row.

Define the injective discrete-difference map
\[
\partial:\mathbb F_2^M\longrightarrow\mathbb F_2^{M+1}
\]
by
\[
(\partial z)_0=z_1,\quad
(\partial z)_k=z_k+z_{k+1}\ (1\le k<M),\quad
(\partial z)_M=z_M.
\]
For an interval row,
\[
\partial\mathbf1_{(\ell,r]}=e_\ell+e_r.
\]
Build a multigraph \(H_U\) on gap vertices \(0,1,\ldots,M\), with one edge \(\{\ell_x,r_x\}\) for each row \(u_x\). Loops and repeated edges are retained.

**Lemma 2 (interval rank certificate).**
\[
\operatorname{rank}U=M+1-\kappa(H_U),
\tag{5}
\]
where \(\kappa(H_U)\) is the number of connected components, including isolated vertices.

**Proof.** The map \(\partial\) is injective, so it preserves the dimension of the row span. The rows \(\partial u_x=e_{\ell_x}+e_{r_x}\) are precisely the rows of the incidence matrix of \(H_U\) over \(\mathbb F_2\). The incidence matrix of a graph with \(M+1\) vertices has rank \(M+1-\kappa(H_U)\): in each connected component its row span is the even-weight subspace on that component, of dimension one less than the number of vertices. Loops contribute zero rows and multiple edges do not change the span. This proves (5). \(\square\)

The same formula holds for \(V\), using the order of mixed occurrences along the second lobe and its corresponding gap graph \(H_V\).

Moreover, (2) says every row interval has even cardinality. Hence \(r_x-\ell_x\) is even, so every edge of \(H_U\) joins gaps of the same parity. Both parity classes of gap vertices are nonempty, and therefore \(\kappa(H_U)\ge2\). Likewise \(\kappa(H_V)\ge2\). In particular,
\[
\operatorname{rank}U\le M-1,\qquad
\operatorname{rank}V\le M-1.
\]
The more useful upper bounds in (4) are the row-count bounds; (5) is an exact certificate that can sharpen them for a specific crossing order.

## 4. Explicit expression in the two mixed-crossing orders

Index the \(M\) mixed symbols by their labels, and let \(a(c)\) and \(b(c)\) be the zero-based positions of symbol \(c\) in the mixed-occurrence orders along the first and second lobes. Define order matrices \(K_A,K_B\) by
\[
(K_A)_{cd}=
\begin{cases}
1,&c\ne d\text{ and }a(c)<a(d),\\
a(c)\bmod2,&c=d,\\
0,&c\ne d\text{ and }a(c)>a(d),
\end{cases}
\]
and analogously for \(K_B\). Let \(J=\mathbf1\mathbf1^\top\).

For any total order on an even number \(M\) of labels, its matrix \(K\) has
\[
K^2=K,\qquad KJ=J,\qquad JK=0.
\tag{6}
\]
For \(c\ne d\), assume \(c\) has rank \(s\) and \(d\) rank \(t>s\). In the \((c,d)\) entry of \(K^2\), the intermediate labels strictly between them contribute \(t-s-1\), while the two endpoint terms contribute \(s+t\) modulo two. Their sum is \(1\), which is \(K_{cd}\). The diagonal identity is immediate because exactly one of \(K_{cd},K_{dc}\) is \(1\) for each \(d\ne c\). The row sum of row \(c\) is \((M-1-s)+s=M-1=1\pmod2\), whereas column \(c\) has \(s+s=0\pmod2\). This proves (6).

Two mixed symbols interlace in the concatenated Euler word precisely when their relative orders along the two lobes agree. Including the diagonal chosen by \(W\mathbf1=0\), this gives
\[
W=J+K_A+K_B.
\]
Since \(M\) is even, \(J^2=0\). Using (6), expansion in characteristic two yields the exact identity
\[
W^2+W=J+K_AK_B+K_BK_A.
\]
Therefore the mixed defect has the order-explicit form
\[
\boxed{T=J+K_AK_B+K_BK_A+U^\top U+V^\top V.}
\tag{7}
\]
In (7), \(U,V\) are still the interval-incidence matrices from §3. Thus the quotient equation (3) is now an explicit condition on the two prescribed mixed-crossing permutations together with the self-crossing interval endpoints.

## 5. What this does and does not close

The reduction isolates the unsolved content of the full matrix system:

1. Find a basis of the quotient by the row spaces of the two interval matrices and the all-ones vector.
2. Express the induced defect form \(R^\top T R\) in terms of the two mixed crossing orders and the self-crossing interval endpoints.
3. Prove it is nonzero for every order allowed by the figure-eight edge-block constraints, or find an order for which it vanishes and then verify the *entire* system.

The present note proves only the support and quotient reduction in Lemma 1 and the rank identity in Lemma 2. It does **not** prove that \(T\ne0\), does not produce a solution of \(T=0\), and does not produce a thrackle. Any alleged counterexample still has to pass the full \(B^2=B,\ Ba=0\) criterion (or an independently checked planar rotation-system genus computation).
