# Dyadic next-marker lift: audited exclusion of the unit-\(a_q\) branch

**Status:** Exact all-degree p-adic exclusion of one branch of the range \(2q\le\delta<5q/2\). This upgrades the corresponding provisional paragraph in conditional_prime_power_gap_branches.md. It does not handle the complementary \(a_q\)-nonunit branch and does not solve the unrestricted conjecture.

## Theorem

Let \(f\) be a hypothetical nontrivial monic characteristic-zero Casas--Alvero polynomial of degree
\[
n=Lq,\qquad q=2^a,\quad a\ge1,\qquad L\equiv3\pmod4.
\]
Let \(M=n-\delta\) be its maximum root multiplicity and assume
\[
2q\le\delta<\frac{5q}{2}.
\]
Translate a maximum-multiplicity root to \(0\), choose a p-adic maximal-diameter normalization, and write
\[
f(X)=\sum_{j=0}^{\delta}\binom nj b_jX^{n-j},
\qquad b_0=1,\qquad b_j\in\mathcal O_{\overline{\mathbb Q}_2}.
\tag{1}
\]
Put
\[
a_j=\binom nj b_j.
\]
Assume the coefficient at index \(q\) is a unit:
\[
v_2(a_q)=0.
\tag{2}
\]
Then no such Casas--Alvero polynomial exists.

The proof is uniform in the number of distinct roots. It uses the actual marked witnesses at complementary indices \(q\) and \(2q\).

## 1. Integral normalized Hasse recurrence

For each \(1\le k\le\delta\), choose a root \(w_k\) witnessing the Hasse derivative of order \(n-k\). The binomial identity
\[
\binom nj\binom{n-j}{n-k}
=\binom nk\binom kj
\]
gives
\[
H_{n-k}f(X)
=\binom nk F_k(X),\qquad
F_k(X)=\sum_{j=0}^k\binom kj b_jX^{k-j}.
\tag{3}
\]
Thus \(F_k(w_k)=0\). Solving this equation for \(b_k\) gives
\[
b_k=-\sum_{j=0}^{k-1}\binom kjb_jw_k^{k-j}.
\tag{4}
\]
All normalized roots \(w_k\) are integral, so (4) proves inductively that every \(b_k\) is integral. The coefficient cutoff \(j>\delta\) in (1) follows from the root multiplicity \(M=n-\delta\) at zero.

Since \(v_2\binom{Lq}{q}=0\) by Lucas, (2) is equivalent to \(b_q\) being odd.

## 2. The \(q\)-witness fixes the residue and the \(2q\)-coefficient

Since b_q is a unit, the reduction of F_q is X^q plus the nonzero residue of b_q; it has a unique nonzero root in characteristic 2. Any common-root witness w_q is therefore a unit. Choose \(w_q\) as the unit witness for index \(q\), and scale all roots by \(w_q^{-1}\). This preserves the p-adic integrality and the anchor \(0\), and makes
\[
w_q=1.
\]
Equation (3) at \(k=q\) becomes
\[
0=F_q(1)=1+\sum_{j=1}^{q-1}\binom qj b_j+b_q.
\tag{5}
\]
Because \(q=2^a\), every intermediate binomial coefficient \(\binom qj\), \(0<j<q\), is even. Hence
\[
b_q\equiv1\pmod2.
\tag{6}
\]
Also \(v_2\binom{Lq}{q}=0\), so \(a_q\) is a unit with residue \(1\).

The polynomial equation \(f(1)=0\) is
\[
0=\sum_{j=0}^{\delta}\binom njb_j.
\tag{7}
\]
Substitute \(b_q=-1-\sum_{j=1}^{q-1}\binom qj b_j\) from (5), and use
\[
\binom nq\binom qj=\binom nj\binom{n-j}{q-j}.
\]
This gives the exact identity
\[
\begin{aligned}
0={}&1-\binom nq\\
&+\sum_{1\le j<q}\binom nj
  \left(1-\binom{n-j}{q-j}\right)b_j\\
&+\sum_{q<j<2q}\binom njb_j
+\binom n{2q}b_{2q}
+\sum_{2q<j\le\delta}\binom njb_j.
\end{aligned}
\tag{8}
\]

We check the valuations of every term in (8).

First,
\[
\binom{Lq}{q}
=L\prod_{h=1}^{q-1}\left(1+\frac{q(L-1)}h\right).
\]
Since \(v_2(L-1)=1\) and \(v_2(h)\le a-1\), every correction term has valuation at least \(2\). Therefore
\[
\binom nq\equiv L\equiv3\pmod4,
\qquad
v_2\left(1-\binom nq\right)=1.
\tag{9}
\]
For \(1\le j<q\), the product formula
\[
\binom{n-j}{q-j}
=\prod_{h=1}^{q-j}
\left(1+\frac{q(L-1)}h\right)
\]
shows
\[
v_2\left(1-\binom{n-j}{q-j}\right)\ge2.
\tag{10}
\]
Thus every term in the first sum of (8) has valuation at least \(2\).

For \(1\le s<q\), the identity
\[
\binom{Lq}{q+s}\binom{q+s}{q}
=\binom{Lq}{q}\binom{q(L-1)}s
\tag{11}
\]
shows
\[
v_2\binom{n}{q+s}
\ge a+1-v_2(s)\ge2.
\tag{12}
\]
Here \(\binom{q+s}{q}\) and \(\binom{Lq}{q}\) are odd by Lucas, while \(v_2(s)\le a-1\).

For \(1\le s<q/2\), similarly,
\[
\binom{Lq}{2q+s}\binom{2q+s}{2q}
=\binom{Lq}{2q}\binom{q(L-2)}s.
\tag{13}
\]
Both \(\binom{2q+s}{2q}\) and \(\binom{Lq}{2q}\) are odd: the latter is odd because \(L\equiv3\pmod4\). Since \(L-2\) is odd and \(s<q/2\),
\[
v_2\binom{n}{2q+s}
\ge a-v_2(s)\ge2.
\tag{14}
\]
All indices \(j\) in the last sum of (8) have this form, because \(\delta<5q/2\).

Finally, \(\binom n{2q}\) is odd by Lucas:
\[
\binom n{2q}\equiv\binom L2\equiv1\pmod2.
\tag{15}
\]
Equations (9)--(15) show that every term in (8), except \(1-\binom nq\) and \(\binom n{2q}b_{2q}\), has valuation at least \(2\). The first of these two terms has valuation exactly \(1\), and the binomial factor in the second is a unit. Therefore
\[
\boxed{v_2(b_{2q})=1.}
\tag{16}
\]

## 3. The \(2q\)-witness lies in the zero residue class

Let
\[
Q(X)=\sum_{j=0}^{\delta}a_jX^{\delta-j},
\qquad f(X)=X^{n-\delta}Q(X).
\tag{17}
\]
The coefficient information just proved gives the exact first reduction:
\[
\bar a_0=1,\qquad \bar a_q=1,\qquad
\bar a_{2q}=0,
\]
and every other \(\bar a_j\) vanishes. Indeed:
- for \(1\le j<q\), \(v_2\binom nj\ge1\);
- for \(q<j<2q\), (12) gives valuation at least \(2\);
- at \(j=2q\), (16) gives valuation one;
- for \(2q<j\le\delta\), (14) gives valuation at least two.

Consequently
\[
\bar f(X)=X^{n-q}(X^q+1)
=\bigl(X^{L-1}(X+1)\bigr)^q.
\tag{18}
\]
Write
\[
S(Y)=Y^{L-1}(Y+1).
\]
For \(L\equiv3\pmod4\), its Hasse derivative of order \(L-2\) is
\[
S^{[L-2]}(Y)
=\binom L2Y^2+(L-1)Y
=Y^2
\quad\text{in characteristic }2.
\tag{19}
\]
The Frobenius identity gives
\[
\overline{H_{n-2q}f}(X)
=\left(S^{[L-2]}(X)\right)^q=X^{2q}.
\tag{20}
\]
Choose the actual CA witness \(w=w_{2q}\) for \(H_{n-2q}f\). It is also a root of \(f\). By (18)--(20), its residue is a common root of \(S(X)^q\) and \(X^{2q}\), and therefore
\[
\bar w=0,\qquad v_2(w)>0.
\tag{21}
\]
If \(w=0\) in characteristic zero, then \(F_{2q}(0)=b_{2q}=0\), contradicting (16). Thus \(w\ne0\), so it is a root of \(Q\) with positive valuation and the Newton-polygon argument applies.

## 4. Newton polygon forces \(v_2(w)\ge1/q\)

We now use the coefficients of \(Q\) in (17). Their valuations satisfy
\[
\begin{array}{c|c}
\text{index }j&v_2(a_j)\\ \hline
j=0&0\\
1\le j<q&\ge1\\
j=q&0\\
q<j<2q&\ge2\\
j=2q&1\\
2q<j\le\delta&\ge2.
\end{array}
\tag{22}
\]
Plot the Newton points \((\delta-j,v_2(a_j))\), omitting zero coefficients. The two consecutive distinguished points are
\[
(\delta-2q,1),\qquad(\delta-q,0);
\]
their segment has slope \(-1/q\).

Every point to the right of \((\delta-q,0)\) lies above the horizontal axis by (22). Every point strictly between the two distinguished abscissae has height at least \(2\), so lies above their segment. For a point to the left, write \(x\le\delta-2q-1\). Since \(0\le\delta-2q<q/2\), the extension of the distinguished line to that abscissa has height
\[
1+\frac{\delta-2q-x}{q}<\frac32,
\]
whereas (22) gives height at least \(2\). Thus all points to the left lie strictly above the extension of the line.

It follows that the lower Newton polygon has the indicated face of slope \(-1/q\), and all faces to its left have slopes at most \(-1/q\). By the Newton polygon theorem, every root of \(Q\) with positive valuation has valuation at least \(1/q\). In particular, (21) gives
\[
\boxed{v_2(w)\ge1/q.}
\tag{23}
\]

## 5. The normalized \(2q\)-Hasse equation contradicts (16)

At the actual witness \(w=w_{2q}\), equation (3) reads
\[
0=F_{2q}(w)
=w^{2q}+\sum_{i=1}^{2q-1}\binom{2q}{i}b_iw^{2q-i}+b_{2q}.
\]
For every \(1\le\ell\le2q\),
\[
v_2\binom{2q}{\ell}+\frac{\ell}{q}\ge2.
\tag{24}
\]
To verify (24), if \(\ell=q\), then
\(v_2\binom{2q}{q}=1\) by Kummer's theorem (adding \(q+q=2q\) creates exactly one binary carry), so equality holds. If \(1\le\ell<q\), use
\[
\binom{2q}{\ell}
=\frac{2q}{\ell}\binom{2q-1}{\ell-1}
\]
to get \(v_2\binom{2q}{\ell}\ge a+1-v_2(\ell)\ge2\). If \(q<\ell<2q\), use symmetry
\(\binom{2q}{\ell}=\binom{2q}{2q-\ell}\); the complementary index is smaller than \(q\), so the same estimate applies. The endpoint \(\ell=2q\) gives \(0+2=2\).

By (23), integrality of all \(b_i\), and (24), every term of
\[
w^{2q}+\sum_{i=1}^{2q-1}\binom{2q}{i}b_iw^{2q-i}
\]
has valuation at least \(2\). The recurrence therefore forces
\[
v_2(b_{2q})\ge2,
\]
contradicting (16). This proves the theorem. \(\square\)

## Scope and remaining branch

The proof excludes the whole unit-\(a_q\) branch under
\[
p=2,\quad L\equiv3\pmod4,\quad
2q\le\delta<5q/2.
\]
It uses the actual second marked witness and a sharp Newton-slope bound. It is not a finite-degree computation.

It does **not** handle the complementary branch in which \(a_q\) is nonunit and \(a_{2q}\) is the first unit coefficient. It also does not treat all \(2q\le\delta<3q\), all odd-prime branches, or \(\delta\ge3q\). Those remain genuine gaps. No Lean formalization of this p-adic argument is claimed; the proof is supplied in exact valuation form.
