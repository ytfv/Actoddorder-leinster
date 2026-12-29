# Hypothesis L: isolated-fibre toy model and the need for symmetric structure

**Purpose:** rule out a tempting but false abstract local-algebra shortcut. This is not a counterexample to Hypothesis L, because the forms below are not the special elementary-symmetric forms.

## The model

Take two variables \(x,y\), with degree pattern \(d_2=2,d_3=1\), and define
\[
E_2=x^2,\qquad \Gamma_2=\frac23xy^2,\qquad
E_3=x,\qquad \Gamma_3=y^2.
\]
Thus each \(\Gamma_i\) has degree one more than \(E_i\), exactly as in the Ghosh family for \(n=4\). Put
\[
Q_{2,\mathbf c}=E_2+c_2\Gamma_2,\qquad
Q_{3,\mathbf c}=E_3+c_3\Gamma_3.
\]

At the all-ones parameter,
\[
Q_{2,\mathbf1}=x^2+\frac23xy^2,\qquad
Q_{3,\mathbf1}=x+y^2.
\]
The second equation forces \(x=-y^2\). Substitution into the first gives
\[
y^4-\frac23y^4=\frac13y^4=0.
\]
Hence the origin is an isolated common zero of \(Q_{\mathbf1}\) (indeed, the local quotient is finite-dimensional).

But the leading forms have the nonzero common-zero locus
\[
V(E_2,E_3)=\{x=0\}.
\]

## An exact arc at a point of the \(n=4\) grid

For \(n=4\), the grid is
\[
\mathscr G_4=\{3\}\times\{2,1\}.
\]
At \(\mathbf g=(3,2)\), take
\[
x(t)=-2t^2,\qquad y(t)=t.
\]
Then
\[
Q_{3,\mathbf g}(x(t),y(t))
=x(t)+2y(t)^2=0
\]
and
\[
Q_{2,\mathbf g}(x(t),y(t))
=x(t)^2+2x(t)y(t)^2
=4t^4-4t^4=0.
\]
For every \(t\ne0\), this is a nonzero common zero, and it tends to the origin as \(t\to0\).

Thus an isolated all-ones fibre, the correct degrees of \(E_i,\Gamma_i\), and the exact numerical grid do **not** imply uniform isolation for a general polynomial family.

## Consequence for a proof of Hypothesis L

Any proof of the implication
\[
Q_{\mathbf1}^{-1}(0)\text{ isolated at }0
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}
\]
must use identities special to
\[
E_i=e_{n-i}((z_k-z_{j_i})_k),\qquad
\Gamma_i=e_{n+1-i}((z_k-z_{j_i})_k)-z_{j_i}E_i.
\]
Neither the degree pattern, isolatedness of one fibre, nor the finite grid alone can establish it. This model is only a diagnostic counterexample to an abstract lemma; it does not instantiate any word \(\mathbf j\), unused index \(u\), or the required elementary-symmetric forms, and it does not disprove Hypothesis L.
