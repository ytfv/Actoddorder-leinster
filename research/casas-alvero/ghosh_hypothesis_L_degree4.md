# Ghosh Hypothesis L: unconditional degree-four case

Status: proved. This note establishes Hypothesis L for \(n=4\), for every word and unused index, with exponent \(B=2\). It does not address \(n\geq5\).

## Setup

By relabelling, take \(j_1=1\) and \(u=4\), and write
\[
(z_1,z_2,z_3,z_4)=(0,0,x,y).
\]
The remaining selected indices \(j_2,j_3\) belong to \(\{1,2,3\}\). The lowest-degree homogeneous parts of \(Q_2\) and \(Q_3\) are
\[
E_2=e_2((z_k-z_{j_2})_{k=1}^4),\qquad
E_3=e_1((z_k-z_{j_3})_{k=1}^4).
\]
Direct expansion gives
\[
E_2=
\begin{cases}
xy,&j_2\in\{1,2\},\\
3x^2-2xy,&j_2=3,
\end{cases}
\qquad
E_3=
\begin{cases}
x+y,&j_3\in\{1,2\},\\
y-3x,&j_3=3.
\end{cases}
\]

## No common projective zero

There are four cases.

1. If \(j_2\in\{1,2\}\) and \(j_3\in\{1,2\}\), then \(xy=x+y=0\) implies \(x=y=0\).
2. If \(j_2\in\{1,2\}\) and \(j_3=3\), then \(xy=y-3x=0\) implies \(x=y=0\).
3. If \(j_2=3\) and \(j_3\in\{1,2\}\), then \(y=-x\) and \(3x^2-2xy=5x^2=0\), so \(x=y=0\).
4. If \(j_2=j_3=3\), then \(y=3x\) and \(3x^2-2xy=-3x^2=0\), so \(x=y=0\).

Thus \(E_2,E_3\) have no common zero on the unit sphere. By compactness there is \(\delta>0\) such that
\[
\max(|E_2(v)|,|E_3(v)|)\geq\delta
\]
for every \(v\in\mathbb C^2\) with \(\|v\|=1\).

## Uniform estimate

Write \(\Gamma_i=F_i-z_{j_i}E_i\), so \(Q_{i,\mathbf c}=E_i+c_i\Gamma_i\). Since \(\Gamma_i\) is homogeneous of degree one more than \(E_i\), for \(r>0\) and \(\|v\|=1\),
\[
Q_{2,\mathbf c}(rv)=r^2\big(E_2(v)+r c_2\Gamma_2(v)\big),
\]
\[
Q_{3,\mathbf c}(rv)=r\big(E_3(v)+r c_3\Gamma_3(v)\big).
\]
For any fixed compact coefficient set \(K\), put
\[
M_i=\max_{\mathbf c\in K,\ \|v\|=1}|c_i\Gamma_i(v)|<\infty.
\]
Choose \(r_0\leq1\) so small that \(r_0M_2\leq\delta/4\) and \(r_0M_3\leq\delta/2\) (a condition with \(M_i=0\) is automatic).

If \(|E_2(v)|\geq\delta/2\), then for \(0<r<r_0\),
\[
|Q_{2,\mathbf c}(rv)|\geq r^2(\delta/2-rM_2)\geq(\delta/4)r^2.
\]
Otherwise \(|E_2(v)|<\delta/2\), so the sphere bound gives \(|E_3(v)|\geq\delta\). Hence
\[
|Q_{3,\mathbf c}(rv)|\geq r(\delta-rM_3)\geq(\delta/2)r
\geq(\delta/2)r^2.
\]
In either case, using that the Euclidean norm of the vector \(Q\) dominates the modulus of each component,
\[
\boxed{\|Q_{\mathbf c}(y)\|\geq(\delta/4)\|y\|^2}
\]
for all sufficiently small \(y\), uniformly for \(\mathbf c\in K\). Taking \(K\) to be a compact neighborhood of the finite grid \(\mathscr G_4\) proves Hypothesis L for \(n=4\), with \(B=2\).

## Scope and limitation

This proof uses the special degree-four fact that \(E_2,E_3\) have no common nonzero zero. It is not an all-degree proof and makes no assertion that the leading homogeneous \(E_i\) have only the origin as a common zero for \(n\geq5\). No counterexample to Hypothesis L is produced here.
