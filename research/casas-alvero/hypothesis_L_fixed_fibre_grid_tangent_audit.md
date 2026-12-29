# Hypothesis L: fixed-fibre isolation and the special-grid tangent obstruction

**Status: diagnostic audit, not a proof or a counterexample to Ghosh's family.**

This note tests a natural local-algebra shortcut for the remaining implication in Hypothesis L. It gives an exact model showing that the shortcut fails for general homogeneous families of the same degree pattern, derives the first-order equation for a branch in the actual family, and records what the marked-word descent already removes.

## 1. Blow-up and first-order lifting equation

Write the actual family as
\[
Q_{i,\mathbf c}(\mathbf y)=E_i(\mathbf y)+c_i\Gamma_i(\mathbf y),
\qquad
\Gamma_i=F_i-z_{j_i}E_i,
\]
where \(E_i\) is homogeneous of degree \(d_i=n-i\) and \(\Gamma_i\) is homogeneous of degree \(d_i+1\).

On the blow-up chart \(\mathbf y=t\mathbf w\),
\[
Q_{i,\mathbf c}(t\mathbf w)
=t^{d_i}\big(E_i(\mathbf w)+t c_i\Gamma_i(\mathbf w)\big).
\]
Suppose \(p\ne0\) is a common zero of the \(E_i\), normalized in a projective chart, and a branch has expansions
\[
\mathbf w(t)=p+t v+O(t^2),\qquad
\mathbf c(t)=\mathbf c^0+O(t).
\]
Its first-order equations are necessarily
\[
\boxed{J_E(p)v+\operatorname{diag}(\mathbf c^0)\Gamma(p)=0.}\tag{1}
\]
In particular, a branch in the fixed all-ones fibre would require (1) with \(\mathbf c^0=\mathbf1\). Ghosh's Möbius branch solves the corresponding equation at its limiting grid point \(\mathbf g\), not generally at \(\mathbf1\).

Equation (1) is only a necessary first-order condition: satisfying it does not by itself construct a branch. But it makes clear why isolatedness of the fibre at \(\mathbf1\) does not automatically exclude branches over other coefficient values.

## 2. Exact hostile model for generic local-algebra arguments

The following two-variable family has the same degree pattern as the \(n=4\) case, affine coefficient dependence, and the same \(n=4\) grid. It is not asserted to arise from any marked word or from elementary symmetric polynomials.

Let
\[
E_2(x,y)=xy,\qquad \Gamma_2(x,y)=\frac23y^3+xy^2,
\]
\[
E_3(x,y)=x,\qquad \Gamma_3(x,y)=y^2,
\]
and
\[
\mathcal Q_{2,c_2}=xy+c_2\left(\frac23y^3+xy^2\right),
\qquad
\mathcal Q_{3,c_3}=x+c_3y^2.
\]
Here \(\deg E_2=2,\deg\Gamma_2=3,\deg E_3=1,\deg\Gamma_3=2\). The leading forms have the nonzero common zero \(p=(0,1)\).

For \(n=4\), the prescribed grid is
\[
\mathscr G_4=\{3\}\times\{2,1\}.
\]
Choose \(\mathbf g=(3,2)\).

### The all-ones fibre is isolated

At \(\mathbf c=\mathbf1\), the second equation gives \(x=-y^2\). Substitution in the first gives
\[
-y^3+\frac23y^3-y^4=-y^3\left(\frac13+y\right)=0.
\]
For \(|y|<1/6\), the factor \(1/3+y\) is nonzero, so \(y=0\) and \(x=0\). The origin is isolated; the local algebra has length three.

### The grid-centre fibre is also isolated

At \(\mathbf c=(3,2)\), the second equation gives \(x=-2y^2\). Substitution in the first gives
\[
-2y^3+2y^3-6y^4=-6y^4.
\]
Thus the origin is isolated in this fixed fibre as well.

### Nevertheless there is an exact nonzero analytic arc

Define
\[
c_2(t)=3,\qquad c_3(t)=2+t,
\]
\[
y(t)=-\frac{t}{3(2+t)},\qquad
x(t)=-(2+t)y(t)^2.
\]
These functions are holomorphic near \(t=0\). The second equation vanishes identically by the definition of \(x(t)\). After substituting \(x=-(2+t)y^2\), the first equation becomes
\[
-y^3\big(t+3(2+t)y\big)=0,
\]
which vanishes by the definition of \(y(t)\). For \(t\ne0\), \(y(t)\ne0\), while
\[
(x(t),y(t))\longrightarrow(0,0),\qquad
(c_2(t),c_3(t))\longrightarrow(3,2)\in\mathscr G_4.
\]
Therefore no uniform lower bound by any positive power of \(\|(x,y)\|\) can hold near this grid point.

The tangent equation explains the difference. At \(p=(0,1)\),
\[
J_E(p)=
\begin{pmatrix}1&0\\1&0\end{pmatrix},
\qquad
\Gamma(p)=
\begin{pmatrix}2/3\\1\end{pmatrix}.
\]
Equation (1) becomes
\[
v_x+\frac23c_2^0=0,\qquad v_x+c_3^0=0.
\]
It is solvable exactly when \(c_3^0=2c_2^0/3\). The grid point \((3,2)\) satisfies this; the all-ones vector \((1,1)\) does not.

**Scope warning.** This is not a counterexample to Hypothesis L: the displayed forms have not been realized by a word \(\mathbf j\), an unused index \(u\), and the actual elementary-symmetric definitions. It shows only that homogeneity, the degree pattern, affine coefficient dependence, isolatedness at \(\mathbf1\), and even isolatedness at the grid centre do not suffice as abstract local-algebra hypotheses. A proof for Ghosh's family must use additional identities special to that family.

## 3. What the actual marked-word descent does prove

Let \(q=n-2\) and
\[
\mathscr B_{\mathbf j}
=\{1\le h<q:\ j_{n-h-1}\notin\{j_{n-h},\ldots,j_{n-1}\}\}.
\]
This set records the positions where the selected label changes when the word is read from the end.

Ghosh's word-dependent estimate controls all leading forms and, at each change position, an additional marked form. If \(\mathscr B_{\mathbf j}\) is empty, the leading homogeneous system has no nonzero common zero, so Hypothesis L follows for that word without using the isolated-fibre premise.

For a general word, Corollary 7.2 reduces the possible limiting coefficient vectors to the smaller sets
\[
\mathscr F_s=
\left\{\mathbf c\in\mathscr G_n:
c_{n-h}=\frac{h+1}{s-h}\ (1\le h<s)\right\},
\qquad s-1\in\mathscr B_{\mathbf j},
\]
where \(s\) is the first change position. These sets are disjoint and have cardinality \((q-s+1)!\). This is a genuine sharpening of the full grid, but it does not eliminate the remaining sets for arbitrary words.

Under the additional lower-word premise used in Ghosh's Proposition 5.4, the first-change component is forced by a non-zero-divisor identity. That still pins the coefficient to the first-change grid value, not to the all-ones vector. It therefore does not establish the missing implication from isolatedness at \(\mathbf1\).

## 4. Audited conclusion and exact remaining target

For the genuine elementary-symmetric family, the remaining implication is still
\[
Q_{\mathbf1}^{-1}(0)\text{ is isolated at }0
\quad\Longrightarrow\quad
V(E_2,\ldots,E_{n-1})=\{0\}.
\]
The exact Möbius construction shows that a nonzero point of this projective base locus yields a nonzero analytic arc over an actual grid point. The word-dependent estimate removes words with no change positions and narrows the other words to the sets \(\mathscr F_s\). The generic hostile model above shows that no proof based solely on the degree pattern and generic local algebra can bridge the gap.

No actual word/index/grid counterexample has been produced here, and no all-degree proof has been established. The next mathematical step must exploit an additional identity specific to the elementary symmetric forms, or show that the isolated all-ones fibre imposes such an identity on every possible first-change stratum.
