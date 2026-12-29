# Ghosh Hypothesis L: unconditional degree-four case

**Status: proved.** This note establishes Hypothesis L for \(n=4\), for every word and unused index, with exponent \(B=2\). It does not address \(n\geq5\).

## Setup and exact expansions

By relabelling, take \(j_1=1\), \(u=4\), and write
\[
(z_1,z_2,z_3,z_4)=(0,x,y,0).
\]
The remaining selected indices \(j_2,j_3\) belong to \(\{1,2,3\}\). Directly from the definitions,
\[
E_2=e_2(z_k-z_{j_2}),\qquad E_3=e_1(z_k-z_{j_3}).
\]
The correct expansions are
\[
\begin{array}{c|c}
j_2 & E_2\\ \hline
1&xy\\
2&3x^2-2xy=x(3x-2y)\\
3&3y^2-2xy=y(3y-2x)
\end{array}
\qquad
\begin{array}{c|c}
j_3&E_3\\ \hline
1&x+y\\
2&y-3x\\
3&x-3y .
\end{array}
\]
In particular, the cases \(j_2=2\) and \(j_3=2\) are not the same as the cases \(j_2=1\); the distinction matters.

## No common nonzero zero

For each pair \((j_2,j_3)\), substitute the linear equation \(E_3=0\) into \(E_2\). The resulting values are:

\[
\begin{array}{c|ccc}
 & j_3=1\ (y=-x)&j_3=2\ (y=3x)&j_3=3\ (x=3y)\\ \hline
j_2=1&-x^2&3x^2&3y^2\\
j_2=2&5x^2&-3x^2&\frac73x^2\\
j_2=3&5x^2&21x^2&-3y^2
\end{array}
\]
Every entry is a nonzero scalar multiple of the square of the remaining free coordinate. Therefore \(E_2=E_3=0\) forces \(x=y=0\) in all nine cases. This proves that the homogeneous leading forms have no common nonzero zero.

## Uniform estimate

Let
\[
m_0=\min_{\|(v_1,v_2)\|=1}
\|(E_2(v),E_3(v))\|>0.
\]
For any compact coefficient set \(K\subset\mathbb C^2\), let \(M_K\) bound
\(\|(c_2\Gamma_2(v),c_3\Gamma_3(v))\|\) on the unit sphere, where
\(\Gamma_i=F_i-z_{j_i}E_i\). The degrees are
\[
\deg E_2=2,\quad\deg\Gamma_2=3,\qquad
\deg E_3=1,\quad\deg\Gamma_3=2.
\]
For \(y=rv\), \(0<r\leq1\),
\[
Q_{i,\mathbf c}(rv)=r^{d_i}
  \big(E_i(v)+r c_i\Gamma_i(v)\big),\qquad d_i=4-i.
\]
Consequently, if \(rM_K\leq m_0/2\),
\[
\|Q_{\mathbf c}(rv)\|
\geq r^2\left(m_0-rM_K\right)
\geq \frac{m_0}{2}r^2.
\]
Thus for a suitable \(A_K,R_K>0\),
\[
\|Q_{\mathbf c}(y)\|\geq A_K\|y\|^2
\qquad(\|y\|<R_K,\ \mathbf c\in K).
\]
A compact neighbourhood of the finite grid \(\mathscr G_4\) gives Hypothesis L with \(B=2\).

## Audit correction

An earlier version of this note incorrectly grouped \(j_2=1,2\) and \(j_3=1,2\) together. The correct expansions and all-nine-pairs table above replace that case split. The conclusion is unchanged, but the earlier displayed calculations were not valid.

## Scope

This is a complete special case in degree four only. It does not establish the implication from isolatedness of \(Q_{\mathbf1}\) to absence of a common nonzero zero of the \(E_i\) for arbitrary \(n\geq5\), and it gives no counterexample.
