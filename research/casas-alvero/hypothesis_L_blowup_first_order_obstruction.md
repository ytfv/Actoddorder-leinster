# Hypothesis L: blow-up and first-order obstruction audit

Date: 2026-12-29

## Status

This is a new local-algebra audit of the exact gap in
ghosh_hypothesis_L_exact_equivalence_audit.md. It is **not** a proof or
counterexample for Ghosh's elementary-symmetric family. Its purpose is to
identify precisely why the isolatedness of the all-ones fibre cannot be
converted into homogeneous zero-exclusion using only homogeneity, degree
shifts, and the first infinitesimal Möbius identity.

## 1. Notation

Put \(q=n-2\), \(d_i=n-i\), and
\[
\Gamma_i=F_i-z_{j_i}E_i.
\]
Then \(E_i\) and \(\Gamma_i\) are homogeneous of degrees \(d_i\) and
\(d_i+1\), respectively, and
\[
Q_{i,\mathbf c}=E_i+c_i\Gamma_i.
\]
In particular
\[
Q_{i,\mathbf 1}(tw)=t^{d_i}
  \big(E_i(w)+t\Gamma_i(w)\big).
\tag{1}
\]

Theorem 5.2 of Ghosh proves that the desired estimate near the grid is
equivalent to \(V(E_2,\ldots,E_{n-1})=\{0\}\). Thus the remaining implication
in Hypothesis L is
\[
0\text{ isolated for }Q_{\mathbf 1}
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
\tag{2}
\]

## 2. Exact infinitesimal Möbius identity at a homogeneous zero

Suppose \(p\ne0\) and \(E_i(p)=0\) for every \(i\). Let
\[
\varphi_t(x)=\frac{(1-t)x}{1-tx},\qquad
v_k=\zeta_k^2-\zeta_k,\qquad \zeta_k=z_k(p).
\]
The omitted coordinates are zero, and
\[
\varphi_t(\zeta_k)=\zeta_k+t(\zeta_k^2-\zeta_k)+O(t^2).
\]
Write \(A_{i,1}=e_{d_i+1}((\zeta_k-\zeta_{j_i})_k)\).
Since \(E_i(p)=0\), this is precisely \(\Gamma_i(p)\).

Lemma 5.1 of Ghosh, applied to \(e_{d_i}\), gives
\[
E_i(\varphi_t(p))
= -t(d_i+1)A_{i,1}+O(t^2)
\]
when \(A_{i,1}\ne0\). When \(A_{i,1}=0\), the coefficient of \(t\)
vanishes, so the same displayed first-order identity still holds. Comparing
with the chain rule proves
\[
\boxed{D E_i(p)[v]=-(d_i+1)\Gamma_i(p).}
\tag{3}
\]
This identity is exact for every \(i\), including the cases where the
first nonzero shifted elementary-symmetric coefficient occurs after
\(A_{i,1}\).

Let \(J(p)\) be the \(q\times q\) Jacobian matrix of
\((E_2,\ldots,E_{n-1})\) in the \(q\) remaining coordinates, and let
\(D=\operatorname{diag}(d_2+1,\ldots,d_{n-1}+1)\). Equation (3) says
\[
J(p)v=-D\Gamma(p).
\tag{4}
\]
Also \(J(p)p=0\), by Euler's identity and \(E_i(p)=0\), so
\(\operatorname{rank}J(p)\le q-1\).

If \(\operatorname{rank}J(p)=q-1\) and \(\lambda\) spans the left kernel,
(4) yields the necessary relation
\[
\boxed{\sum_i\lambda_i(d_i+1)\Gamma_i(p)=0.}
\tag{5}
\]
By contrast, a branch of zeros of the *fixed* all-ones fibre of the form
\[
y(t)=t(p+t w+O(t^2))
\]
would have to satisfy
\[
J(p)w+\Gamma(p)=0,
\]
and hence the different necessary condition
\[
\boxed{\sum_i\lambda_i\Gamma_i(p)=0.}
\tag{6}
\]
The weights \(d_i+1=n+1-i\) in (5) are distinct. Therefore (5) does not
imply (6). The Möbius tangent identity by itself does not produce a branch
in the all-ones fibre.

This calculation also explains the grid phenomenon: the Möbius curve cancels
the first nonzero coefficient in component \(i\) at the grid value
\((d_i+1)/r_i\), not at a common coefficient equal to one.

## 3. Blow-up interpretation

In a projective chart of the blow-up of the origin, write \(y=tw\). The
strict-transform equations for the all-ones fibre are
\[
E_i(w)+t\Gamma_i(w)=0.
\tag{7}
\]
A nonzero common zero \(p\) of the \(E_i\) is a point of the exceptional
divisor \(t=0\) in the strict transform. The isolatedness of the origin in
the original fibre says that there are no solutions of (7) with \(t\ne0\)
sufficiently close to \((0,p)\). It does not say that the exceptional
intersection \(t=0,w=p\) is absent.

Locally there are \(q\) equations in \(q\) variables \((t,w)\) (with
\(w\) in a \(q-1\) dimensional projective chart). Such an intersection can
be isolated. The following exact model demonstrates that this possibility
persists even with the same degree pattern and the infinitesimal identity
(3).

## 4. An exact abstract model (not a Casas--Alvero counterexample)

Take \(q=2\), with \(d_2=2,d_3=1\), and coordinates \(x,y\). Set
\[
L=x-2y,
\]
\[
E_2=yL,\qquad E_3=L,\qquad
\Gamma_2=-\frac23y^3,\qquad \Gamma_3=-y^2.
\tag{8}
\]
The degrees are exactly \(2,1,3,2\), in the required order.

For the all-ones fibre,
\[
Q_{2,\mathbf1}=yL-\frac23y^3,\qquad
Q_{3,\mathbf1}=L-y^2.
\]
The second equation gives \(L=y^2\); substituting into the first gives
\(y^3/3=0\). Thus the origin is the **only** common zero, in particular
it is isolated.

But \(E_2=E_3=0\) contains the whole line \(L=0\). At the exact degree-four
grid point \((c_2,c_3)=(3,2)\),
\[
Q_{2,(3,2)}=y(L-2y^2),\qquad
Q_{3,(3,2)}=L-2y^2.
\]
Hence
\[
\boxed{(x(t),y(t))=(2t+2t^2,t)}
\tag{9}
\]
is a nonzero algebraic arc of common zeros for every \(t\), tending to the
origin at the grid point \((3,2)\).

This model even satisfies the exact infinitesimal identity (3) at
\(p=(2,1)\). Indeed \(v=(x^2-x,y^2-y)|_p=(2,0)\), and
\[
\nabla E_2(p)=\nabla E_3(p)=(1,-2),
\]
so both Jacobian evaluations equal \(2\), while
\[
-3\Gamma_2(p)=2,\qquad -2\Gamma_3(p)=2.
\]
For the left-kernel vector \(\lambda=(1,-1)\), condition (5) reads
\[
3\Gamma_2(p)-2\Gamma_3(p)=0,
\]
whereas condition (6) fails:
\[
\Gamma_2(p)-\Gamma_3(p)=\frac13\ne0.
\]
This is why the all-ones fibre is isolated while the grid fibre has an
exact nonzero branch.

Crucially, (8) is an abstract homogeneous family. It has **not** been
realised as the particular elementary-symmetric family coming from any word
\(\mathbf j\) and unused index \(u\). It is not a counterexample to
Hypothesis L. It proves only that arguments based solely on the degree
pattern, blow-up, and first-order Möbius identity cannot establish (2).

## 5. What the actual family must still supply

A successful proof must use a further identity among the shifted
elementary-symmetric coefficients
\[
e_{d_i+r}((z_k-z_{j_i}(p))_k),
\]
as \(i\) varies through the *same* marked root configuration. In
particular, it must rule out the kind of weighted/unweighted cokernel
separation in (5)--(6), or control its higher-order analogue when the
projective homogeneous zero is singular.

The degree-four note
ghosh_hypothesis_L_degree4.md proves the actual family has no nonzero
homogeneous zero for \(n=4\), hence proves Hypothesis L in that degree.
Nothing in this note extends that result to \(n\ge5\).

**Status: the all-degree implication (2) remains open in this repository.**
No actual word, unused index, or counterexample arc for the elementary-
symmetric family is claimed.


## 6. Strict-transform transversality at a smooth projective base point

There is a sharper local-algebra formulation of the obstruction in (5)--(6).
Suppose (p\ne0) is a common zero of the (E_i), choose a coordinate
(k_0) with (p_{k_0}\ne0), and normalize (p_{k_0}=1). In the projective
chart (w_{k_0}=1), write the remaining direction coordinates as
(x\in\mathbb C^{q-1}), with (x=x_0) corresponding to (p). The
blow-up (strict-transform) equations for the all-ones fibre are
\[
\Psi_i(t,x)=E_i(w(x))+t\Gamma_i(w(x))=0,
\qquad i=2,\ldots,n-1,
\]
because
\[
Q_{i,\mathbf1}(tw(x))=t^{d_i}\Psi_i(t,x).
\]

Assume the projective base point is smooth and isolated, equivalently the
(q\times(q-1)) direction Jacobian
\[
J_T=\left(\frac{\partial E_i(w(x))}{\partial x_a}(x_0)\right)
\]
has rank (q-1). Let (\lambda\ne0) span the left kernel of (J_T).
Since the (E_i) are homogeneous and vanish at (p), Euler's identity gives
(J(p)p=0). Thus, under the rank assumption, the image of the full
(y)-Jacobian (J(p)) equals the image of the chart-direction matrix
(J_T); the same (\lambda) annihilates both. The full (q\times q) Jacobian of (\Psi) in variables ((t,x)) has
columns
\[
[\,\Gamma(p)\mid J_T\,].
\]
It is invertible if and only if
\[
\boxed{\lambda\cdot\Gamma(p)\ne0.}
\]
In that case the holomorphic inverse-function theorem says that
((t,x)=(0,x_0)) is an isolated zero of the strict transform. Hence this
direction supplies no nonzero zeros of the fixed all-ones fibre approaching
the origin. This is fully compatible with (0) being an isolated zero of
(Q_{\mathbf1}).

By contrast, the exact Möbius tangent identity gives
\[
J(p)v=-D\Gamma(p),\qquad
D=\operatorname{diag}(d_i+1),
\]
and therefore only
\[
\lambda\cdot D\Gamma(p)=0.
\]
Since the diagonal entries of (D) are distinct, this is not the
transversality obstruction (\lambda\cdot\Gamma(p)=0). In particular,
when (\lambda\cdot\Gamma(p)\ne0), the all-ones strict transform can be
transverse even though the special Möbius/grid deformation is tangent and
has a branch. The abstract model (8)--(9) realizes exactly this situation:
in the chart (y=1), (p=(2,1)), (\lambda=(1,-1)), and
\[
\lambda\cdot\Gamma(p)=\tfrac13\ne0,
\qquad
\lambda\cdot D\Gamma(p)=0.
\]
The grid fibre has the displayed exact arc, while the all-ones fibre is
isolated.

If (\lambda\cdot\Gamma(p)=0), the inverse-function theorem gives no
conclusion: higher-order terms can still make the strict-transform zero
isolated. Thus even proving the unweighted pairing vanishes at every
smooth base point would not by itself finish the problem. A complete
argument must control the higher local intersection multiplicity, or
establish a stronger structural statement forcing a positive-dimensional
strict-transform component. Singular or positive-dimensional projective
base loci require their own local-algebra analysis.

**Consequence for a proof attempt.** The missing implication is a special
standard-basis statement: for this elementary-symmetric family, if the
ideal generated by (E_i+\Gamma_i) is (\mathfrak m\)-primary at the
origin, then the homogeneous ideal generated by the (E_i) has no
projective base point. This implication is false for general homogeneous
families, as (8)--(9) show. The special identities must prevent precisely
the transverse (or higher-order isolated) exceptional intersections
described above.
