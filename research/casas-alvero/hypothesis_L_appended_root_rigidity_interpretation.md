# Hypothesis L: the common appended-root interpretation

**Purpose:** isolate the exact geometric difference between the all-ones fibre and the special grid. This is an interpretation of the existing equations, not a proof of Hypothesis L.

Put \(d_i=n-i\) and \(\Gamma_i=F_i-z_{j_i}E_i\). For every \(c_i\ne0\), the elementary-symmetric addition identity gives
\[
\begin{aligned}
Q_{i,\mathbf c}
&=E_i+c_i\Gamma_i\\
&=c_i\left(F_i+(c_i^{-1}-z_{j_i})E_i\right)\\
&=c_i e_{d_i+1}\left((z_k-z_{j_i})_{k=1}^n,\ c_i^{-1}-z_{j_i}\right).
\end{aligned}
\tag{1}
\]
Thus the \(i\)-th equation is the \(i\)-th Hasse-derivative root condition for the polynomial
\[
P_{i,\mathbf y}(X)=(X-c_i^{-1})\prod_{k=1}^n(X-z_k),
\]
evaluated at \(z_{j_i}\), up to the nonzero sign and factor in (1).

## The all-ones fibre is a shared-root slice

At \(\mathbf c=\mathbf1\), every appended root in (1) is the same point \(1\). Equivalently, define the single degree-\((n+1)\) polynomial
\[
P_{\mathbf y}(X)=(X-1)\prod_{k=1}^n(X-z_k).
\]
Then
\[
Q_{i,\mathbf1}(\mathbf y)=0
\quad\Longleftrightarrow\quad
P_{\mathbf y}^{[i]}(z_{j_i})=0,
\]
where \(P^{[i]}(a)\) denotes the \(i\)-th Hasse derivative evaluated at \(a\), or equivalently the coefficient of \(T^i\) in \(P(a+T)\). The two coordinates \(z_{j_1}=z_u=0\) make \(0\) a double root of \(P_{\mathbf y}\), so derivative order \(1\) already has the common root \(0\). Thus the all-ones fibre is a single-polynomial, shared-appended-root partial Casas–Alvero system (orders \(1,\ldots,n-1\)).

At \(\mathbf y=0\), this polynomial is \(X^n(X-1)\). The premise in Hypothesis L says that this labelled partial system is locally rigid at this particular polynomial.

## A grid arc is not a shared-root deformation

For a general coefficient vector, (1) appends a different root \(c_i^{-1}\) for each derivative order \(i\). If the limiting coefficient vector is \(\mathbf g\in\mathscr G_n\), then
\[
g_i=\frac{n+1-i}{r_i}
\quad\Longrightarrow\quad
g_i^{-1}=\frac{r_i}{n+1-i},
\qquad 1\le r_i\le i-1.
\]
These are generally different appended roots. The Möbius arc from Ghosh is therefore a mixed system of derivative conditions for different degree-\((n+1)\) polynomials, not a deformation inside the shared-root partial Casas–Alvero slice \(P_{\mathbf y}\).

There is an especially rigid separation in the first coordinate:
\[
g_2=n-1
\quad\text{for every }\mathbf g\in\mathscr G_n,
\qquad
(\mathbf1)_2=1.
\]
Consequently
\[
\operatorname{dist}(\mathbf1,\mathscr G_n)\ge n-2.
\]
In appended-root coordinates, the first grid equation appends \(1/(n-1)\), while the all-ones equation appends \(1\). Thus no grid arc supplied by Theorem 5.2 can approach the all-ones parameter, even in the \(i=2\) coordinate.

For the first-change stratum \(\mathscr F_s\) in Corollary 7.2, the prescribed prefix has the more explicit appended-root values
\[
g_{n-h}^{-1}=\frac{s-h}{h+1}
\qquad(1\le h<s).
\]
This makes the word-dependent restriction transparent: the initial run of repeated witnesses determines a string of distinct (in general) appended-root locations, while the later locations remain free grid choices.

## What a successful bridge must prove

The desired implication is not a continuity statement between nearby fibres: the shared-root parameter \(\mathbf1\) is a fixed positive distance from every grid point. Nor can one replace it by the assertion that each grid fibre is isolated; the relevant failure is an arc in the total incidence space with the coefficients varying.

A proof of Hypothesis L must establish a special rigidity principle of the following form:

> If the shared-root partial Casas–Alvero system for \(P_{\mathbf y}(X)=(X-1)\prod_k(X-z_k)\) is isolated at \(X^n(X-1)\), then no nontrivial limiting degree-\(n\) Casas–Alvero configuration can be realized by the independent appended-root locations \(r_i/(n+1-i)\) prescribed by the word and the grid.

Ghosh's Theorem 5.2 proves the converse geometric mechanism: every nonzero common zero of the homogeneous \(E_i\) produces an exact analytic arc at a grid point. Corollary 7.2 reduces the possible grid limits to the first-change sets \(\mathscr F_s\). Neither result supplies the displayed shared-root-to-independent-roots rigidity principle. This is the remaining all-degree step; the interpretation above does not prove it.
