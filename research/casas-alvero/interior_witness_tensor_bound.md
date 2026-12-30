# Interior-witness restriction of the tensor observability bound

**Status:** A proved all-degree refinement of the tensor deficiency estimate. It is a necessary condition for every nontrivial characteristic-zero Casas–Alvero polynomial, not a proof of the conjecture.

## Theorem

Let \(f\in\mathbb C[X]\) be monic, nontrivial and Casas–Alvero of degree \(n\). Write its distinct roots as \(a_1,\ldots,a_r\), with positive multiplicities \(m_1,\ldots,m_r\). Put
\[
M=\max_i m_i,\qquad \delta=n-M,\qquad d=r-1.
\]
Let \(I\subseteq\{1,\ldots,r\}\) be any set of \(t\ge1\) distinct root labels such that every high-order derivative has a common root in \(I\):
\[
\forall\,1\le k\le\delta,\quad
\exists i\in I:\ f^{(n-k)}(a_i)=0.
\tag{W}
\]
Then
\[
\boxed{\displaystyle
\delta\le (D-1)\left(\frac{tD}{2}+1\right),
\qquad D=(r-1)^t.}
\tag{1}
\]
Moreover, every such complete witness cover satisfies \(t\ge2\).

The hypothesis (W) is automatic when \(I\) is the set of all distinct root labels in the relative interior of the convex hull: for \(n-k\ge M\), the convex-hull witness lemma excludes boundary labels. Every finite convex hull has at least two boundary labels, so this choice gives \(2\le t\le r-2\); in particular \(r\ge4\). If the root hull is not a segment, it has at least three extreme labels and \(t\le r-3\).

Two useful specializations are:

- If a complete high-order witness cover has exactly two labels, then \(D=(r-1)^2\), and (1) simplifies to
  \[
  \boxed{\delta\le (r-1)^4-1.}
  \]
- Using all interior labels without a sharper count, every nontrivial CA polynomial satisfies
  \[
  \boxed{\displaystyle
  \delta\le
  \big((r-1)^{r-2}-1\big)
  \left(\frac{(r-2)(r-1)^{r-2}}2+1\right).}
  \tag{2}
  \]

This removes two root-indexed tensor factors from the earlier all-root bound. More importantly, the exponent is the number \(t\) of labels actually needed to witness the first \(\delta\) derivatives, not the total number \(r\) of roots.

## Why a complete witness cover cannot be a singleton

This is a direct Newton–Vandermonde argument and does not require that the singleton be the only interior root label.

Suppose \(I=\{c\}\). Let \(b_1,\ldots,b_q\) be the other distinct roots, with multiplicities \(\mu_1,\ldots,\mu_q>0\), where \(q=r-1\). Since \(M\) is the largest root multiplicity, deleting a root of multiplicity \(M\) leaves at least \(r-1\) other root labels, so
\[
\delta=n-M\ge r-1=q.
\]
Define
\[
G(z)=\prod_{j=1}^{q}(1+(c-b_j)z)^{\mu_j}
=\sum_{k\ge0}g_kz^k.
\]
The factorization of \(f\) gives the exact identity
\[
f(c+Z)=Z^nG(1/Z),
\qquad
g_k=\frac{f^{(n-k)}(c)}{(n-k)!}.
\]
Condition (W) for the singleton cover forces \(g_1=\cdots=g_\delta=0\). Thus \(G'(z)/G(z)\) is divisible by \(z^\delta\) in \(\mathbb C[[z]]\). Logarithmic differentiation gives
\[
\frac{G'(z)}{G(z)}
=\sum_{j=1}^{q}\frac{\mu_j(c-b_j)}{1+(c-b_j)z}
=\sum_{\ell\ge0}(-1)^\ell
\left(\sum_{j=1}^{q}\mu_j(c-b_j)^{\ell+1}\right)z^\ell.
\]
Therefore
\[
\sum_{j=1}^{q}\mu_j(c-b_j)^\ell=0
\qquad(1\le\ell\le q).
\]
The coefficient matrix in the unknowns \(\mu_1,\ldots,\mu_q\) is the Vandermonde matrix
\[
V_{\ell j}=(c-b_j)^\ell.
\]
Its determinant is
\[
\det V=
\left(\prod_{j=1}^{q}(c-b_j)\right)
\left(\prod_{1\le i<j\le q}(b_i-b_j)\right)
\]
up to sign, which is nonzero because the \(b_j\) are distinct from one another and from \(c\). Hence all \(\mu_j=0\), a contradiction. So \(t\ge2\).

## Proof of the tensor bound

For each root label \(i\), define the reverse-Taylor polynomial
\[
G_i(z)=\prod_{j\ne i}(1+(a_i-a_j)z)^{m_j}
      =\sum_{k\ge0}g_{k,i}z^k.
\]
It has degree \(N_i=n-m_i\), and
\[
g_{k,i}=f^{[n-k]}(a_i),
\]
where \(f^{[q]}\) is the \(q\)-th Hasse derivative. In characteristic zero, its vanishing is equivalent to that of the ordinary derivative \(f^{(q)}\).

Put
\[
A_i(z)=\prod_{j\ne i}(1+(a_i-a_j)z)
      =\sum_{j=0}^{d}A_{ij}z^j,
\]
and
\[
B_i(z)=A_i(z)\frac{G_i'(z)}{G_i(z)}
      =\sum_{j=0}^{d-1}b_{ij}z^j.
\]
Here \(A_{i0}=1\), \(A_{id}\ne0\), and the top coefficient of \(B_i\) is \(b_{i,d-1}=A_{id}N_i\). Comparing coefficients in \(A_iG_i'=B_iG_i\) gives the exact recurrence
\[
(k+1)g_{k+1,i}
=\sum_{j=0}^{d-1}
\bigl(b_{ij}-(k-j)A_{i,j+1}\bigr)g_{k-j,i},
\tag{3}
\]
where negative-index coefficients are zero.

Let
\[
v_{k,i}=(g_{k,i},g_{k-1,i},\ldots,g_{k-d+1,i})^{\mathsf T}.
\]
Equation (3) is a companion update \(v_{k+1,i}=M_i(k)v_{k,i}\). Its entries have a common denominator \(k+1\), with numerators of degree at most one in \(k\), and
\[
\det M_i(k)=\pm\frac{A_{id}(N_i-k+d-1)}{k+1}.
\tag{4}
\]
In particular \(M_i(k)\) is invertible for integer \(0\le k<N_i+d-1\). Since \(m_i\le M\), every selected label satisfies \(N_i=n-m_i\ge\delta\); hence all updates \(M_i(0),\ldots,M_i(\delta-1)\) are invertible.

Tensor only the \(t\) selected states:
\[
W_k=\bigotimes_{i\in I}v_{k,i}\in\mathbb C^D,\qquad
M(k)=\bigotimes_{i\in I}M_i(k),\qquad D=d^t.
\]
Then \(W_{k+1}=M(k)W_k\). Let \(e\) select the tensor coordinate consisting of the first coordinate in every factor, and put
\[
Y_k=eW_k=\prod_{i\in I}g_{k,i}.
\]
We have \(Y_0=1\). Hypothesis (W) gives the finite zero window
\[
Y_1=\cdots=Y_\delta=0.
\tag{5}
\]
This finite window is the point at which the argument must differ from the original all-root proof: a selected subset of witnesses is not known to kill \(Y_k\) for every \(k>\delta\).

Work over \(\mathbb C(k)\). The matrix \(M(k)\) is invertible over this rational-function field. Define
\[
O_0(k)=e,\qquad
O_j(k)=eM(k+j-1)\cdots M(k)\quad(j\ge1).
\]
The shift \(T(u)(k)=u(k+1)M(k)\) is a semilinear bijection and sends \(O_j\) to \(O_{j+1}\). If the forward span has dimension \(s\), then \(1\le s\le D\), and its first \(s\) rows \(O_0,\ldots,O_{s-1}\) form a basis: a first dependence propagates forward under \(T\). The span is \(T\)-stable, so every backward row \(T^{-L}e\) lies in it.

Multiply \(O_j(k)\) by its common denominator
\[
\prod_{h=1}^{j}(k+h)^t.
\]
The resulting polynomial row has degree at most \(tj\). Choose a nonzero \(s\times s\) minor \(\Delta(k)\) of the first \(s\) cleared rows. Then
\[
\deg\Delta\le\sum_{j=0}^{s-1}tj
=\frac{t\,s(s-1)}2.
\tag{6}
\]

Suppose \(\delta-s+1>\deg\Delta\). There is an integer
\[
1\le L\le\delta-s+1
\]
at which \(\Delta(L)\ne0\). At \(k=L\), the first \(s\) forward rows are independent and their chosen minor is nonzero. Cramer's rule therefore specializes their rational row-span expression for \(T^{-L}e\) at \(L\). The backward row is regular there as well: its inverse updates are \(M_i(0),\ldots,M_i(L-1)\), all invertible by (4), because \(L\le\delta\).

For every \(0\le j<s\),
\[
O_j(L)W_L=Y_{L+j}=0
\]
by (5), since \(1\le L+j\le\delta\). Their span would therefore imply
\[
(T^{-L}e)(L)W_L=0.
\]
But the inverse updates telescope:
\[
(T^{-L}e)(L)
=eM(0)^{-1}M(1)^{-1}\cdots M(L-1)^{-1},
\]
while \(W_L=M(L-1)\cdots M(1)M(0)W_0\). Hence
\[
(T^{-L}e)(L)W_L=eW_0=Y_0=1,
\]
a contradiction. Thus \(\delta-s+1\le\deg\Delta\). Using (6),
\[
\delta\le\frac{t\,s(s-1)}2+s-1
\le\frac{t\,D(D-1)}2+D-1
=(D-1)\left(\frac{tD}{2}+1\right),
\]
which proves (1). \(\square\)

## Exact rank stress test

The accompanying exact-rational script reconstructs the matrices in (3) using SymPy 1.14.0. For roots \((-2,0,1,2,4)\), multiplicities \((3,2,2,2,2)\), and selected interior labels \(0,1\), the tensor dimension is \(D=4^2=16\). The \(16\times16\) observability matrix at \(k=0\) has exact rank 16 and nonzero determinant
\[
-\frac{
17976915640455343024101774534775791505302922335164001196355832641167395636933897569839362765697843200000
}{23521211623}.
\]
The script checks every recurrence update for the two selected labels. The first selected witness product is \(Y_1=-24\ne0\), so this is **not** a CA example. It shows only that the shared root-difference parameters and the fact that selected labels are interior do not, by themselves, force an observability-rank drop. Any stronger compression must exploit the actual CA zero equations (5), not just generic geometry.

## Consequence from the repository's prime-power lemma

The separate argument in the effective deficiency bound note gives \(n\mid\operatorname{lcm}(1,\ldots,\delta)\) by excluding any prime power \(p^e\parallel n\) larger than \(\delta\). Combining it with (1) gives, for a witness set of size \(t\),
\[
n\le\operatorname{lcm}\!\left(
1,\ldots,
\left\lfloor(D-1)\left(\frac{tD}{2}+1\right)\right\rfloor
\right).
\]
This corollary uses that separate algebraization and valuation argument; it is not needed for the proof of (1).

## What this does not settle

The new estimate is stronger when a small number of distinct interior labels witness all \(n-1,n-2,\ldots,M\) derivatives. But the number \(t\) of marked witnesses may itself grow with \(r\), up to \(r-2\). Even the universal bound (2) still grows rapidly with \(r\). No argument here bounds \(t\) independently of \(r\), forces a rank drop on the CA locus, or produces a degree-independent contradiction. The unrestricted conjecture remains open.

The 05:14 UTC repository handoff also records separate dyadic-mod-8 and two-interior/boundary-maximum attacks. This tensor estimate does not duplicate the latter's M-fold Hermite integration calculation: it applies to any complete finite high-order witness cover, whether or not a maximum-multiplicity root lies on the boundary.

The exact next target is sharpened to one of:

1. prove a bound on the minimum number of distinct labels needed to witness the whole high-order window;
2. prove that the CA equations force the observability rank or minor degree substantially below its generic \(D\)-dimensional bound; or
3. couple this finite-window tensor certificate with a genuinely global root-geometry or cross-prime identity.

No conjectural lemma is assumed. The rational-function observability and specialization argument above is proved on paper here; the accompanying Lean file formalizes the selected-witness Taylor/Hasse zero extraction, but not this full determinant and specialization step. The CI workflow is added separately to this branch so that the saved Lean lemma and exact Python script can be checked without writing to the active research branch.
