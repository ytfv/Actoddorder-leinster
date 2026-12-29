# Marked-index resultant and its exact root-product norm

**Status (29 December 2026).** This is an exact all-degree algebraic packaging of the high-derivative witness equations for a hypothetical nontrivial characteristic-zero Casas–Alvero polynomial. It gives a global resultant of degree \(\delta^2\), a coefficient-independent root product, a forced factor from automatic multiplicity roots, and a residual-root product identity. It does not prove the unrestricted conjecture. The local rootwise capacity bound below is already available by the Euler–beta/Pascal argument; the contribution here is the simultaneous resultant and its global norm.

## 1. Maximum-root coordinates

Let \(f\in K[X]\) be monic, nontrivial, and Casas–Alvero, where \(K\) is an algebraically closed field of characteristic zero. Let \(n=\deg f\), let \(M\) be the largest root multiplicity, and set
\[
\delta=n-M\ge1.
\]
Translate a root of multiplicity \(M\) to zero and write
\[
f(X)=X^M Q(X),\qquad
Q(X)=\sum_{j=0}^{\delta}a_jX^{\delta-j},
\qquad a_0=1,\quad a_\delta\ne0.
\]
Let the distinct nonzero roots of \(f\), equivalently the roots of \(Q\), be
\(\alpha_1,\ldots,\alpha_s\), with multiplicities \(m_1,\ldots,m_s\). Thus
\[
\sum_{i=1}^s m_i=\delta,\qquad 1\le m_i\le M.
\]
Put \(z_i=\alpha_i^{-1}\), and define the falling factorial
\[
(x)_{\underline j}=x(x-1)\cdots(x-j+1),\qquad
(n)_{\underline j}=n(n-1)\cdots(n-j+1).
\]

For each nonzero root label define the degree-\(\delta\) polynomial
\[
P_i(T)=\sum_{j=0}^{\delta}
a_j\,\frac{(T)_{\underline j}}{(n)_{\underline j}}\,z_i^j.
\tag{1}
\]
It has degree exactly \(\delta\), with leading coefficient
\[
[T^\delta]P_i(T)=\frac{a_\delta z_i^\delta}{(n)_{\underline\delta}}\ne0,
\qquad P_i(0)=1.
\]

## 2. Exact interpretation of integer roots

For every integer \(1\le k\le\delta\), the Hasse derivative evaluation is
\[
\boxed{
H_{n-k}f(\alpha_i)
=\binom nk\,\alpha_i^k P_i(k).
}
\tag{2}
\]
Indeed, the coefficient of \(X^{n-j}\) in \(f\) is \(a_j\), and
\[
\frac{\binom{n-j}{n-k}}{\binom nk}
=\frac{\binom kj}{\binom nj}
=\frac{(k)_{\underline j}}{(n)_{\underline j}}.
\]
Terms with \(j>k\) vanish automatically. Thus \(P_i(k)=0\) if and only if \(\alpha_i\) witnesses the derivative of degree \(n-k\).

Write
\[
\mathcal W_k=\{i:P_i(k)=0\}\qquad(1\le k\le\delta),
\]
and
\[
A=\{k\in\{1,\ldots,\delta\}:a_k\ne0\}.
\]
Since \(H_{n-k}f(0)=a_k\), the root \(0\) can witness the derivative of degree \(n-k\) exactly when \(a_k=0\). Therefore the Casas–Alvero property implies
\[
\mathcal W_k\ne\varnothing\qquad(k\in A).
\tag{3}
\]

Each \(P_i\) also has the \(m_i\) automatic, distinct integer roots
\[
n-m_i+1,\ldots,n.
\tag{4}
\]
They arise because \(n-k<m_i\) at those indices, so the derivative still vanishes at \(\alpha_i\) by multiplicity. These automatic roots are disjoint from \(\{1,\ldots,\delta\}\), since
\[
n-m_i+1\ge n-M+1=\delta+1.
\tag{5}
\]

## 3. The global marked-index resultant

Introduce
\[
Q^\vee(Z)=\sum_{j=0}^{\delta}a_jZ^j
=\prod_{i=1}^{s}(1-\alpha_iZ)^{m_i}
\]
and
\[
\Phi(Z,T)=\sum_{j=0}^{\delta}
a_j\,\frac{(T)_{\underline j}}{(n)_{\underline j}}Z^j.
\]
The roots of \(Q^\vee\) are \(z_i\), with multiplicities \(m_i\), and
\(\Phi(z_i,T)=P_i(T)\). Define
\[
\mathscr R(T)=\operatorname{Res}_Z(Q^\vee(Z),\Phi(Z,T)).
\]
The product formula for the resultant gives the exact identity
\[
\boxed{
\mathscr R(T)=a_\delta^\delta\prod_{i=1}^{s}P_i(T)^{m_i}.
}
\tag{6}
\]
Consequently
\[
\deg_T\mathscr R=\delta^2,
\tag{7}
\]
and its leading and constant coefficients are
\[
\boxed{
[T^{\delta^2}]\mathscr R
=\frac{(-1)^{\delta^2}a_\delta^\delta}
       {(n)_{\underline\delta}^{\,\delta}},
\qquad
\mathscr R(0)=a_\delta^\delta.
}
\tag{8}
\]
For the leading coefficient, use
\[
\prod_i z_i^{m_i}
=\frac{(-1)^\delta}{a_\delta},
\]
which follows from the constant coefficient of \(Q^\vee\). The product of all roots of \(\mathscr R\), counted with multiplicity, is therefore the coefficient-independent integer
\[
\boxed{
\prod_{\mathscr R(\rho)=0}\rho
=(n)_{\underline\delta}^{\,\delta}.
}
\tag{9}
\]

This resultant packages every nonzero root label and every high-derivative index in a single polynomial in the derivative-index variable \(T\). It is not a resultant in the degree parameter \(n\), and it does not assert that the roots not forced by the CA conditions are integers.

## 4. Forced factors and the residual root product

For each \(i\), remove the automatic factor
\[
B_i(T)=\prod_{u=n-m_i+1}^{n}(T-u)
\]
from \(P_i(T)\), and write \(P_i=B_iU_i\). Then
\[
\deg U_i=\delta-m_i,\qquad
U_i(0)=\frac{(-1)^{m_i}}{(n)_{\underline{m_i}}},
\qquad
[T^{\delta-m_i}]U_i
=\frac{a_\delta z_i^\delta}{(n)_{\underline\delta}}.
\]
The quotient
\[
\mathscr U(T)=\frac{\mathscr R(T)}
 {\prod_i B_i(T)^{m_i}}
=a_\delta^\delta\prod_iU_i(T)^{m_i}
\]
is a polynomial of degree
\[
\boxed{\deg\mathscr U=\delta^2-\sum_i m_i^2.}
\tag{10}
\]
Its root product has a particularly simple form:
\[
\boxed{
\prod_{\mathscr U(\rho)=0}\rho
=\frac{(n)_{\underline\delta}^{\,\delta}}
       {\prod_i (n)_{\underline{m_i}}^{\,m_i}}.
}
\tag{11}
\]
To verify this, the product of the roots of \(U_i\) is
\[
(-1)^{\delta-m_i}\frac{U_i(0)}
 {[T^{\delta-m_i}]U_i}
=
\frac{(-1)^\delta(n)_{\underline\delta}}
 {(n)_{\underline{m_i}}a_\delta z_i^\delta}.
\]
Raise this to \(m_i\), multiply over \(i\), and use
\(\prod_i z_i^{m_i}=(-1)^\delta/a_\delta\). All factors involving
\(a_\delta\) and all signs cancel, giving (11).

Every marked low index \(k\in A\) is a root of \(U_i\) for each
\(i\in\mathcal W_k\), by (2) and (5). Thus, defining the marked mass
\[
w_k=\sum_{i\in\mathcal W_k}m_i,
\]
the residual polynomial contains the factor
\[
\prod_{k\in A}(T-k)^{w_k}.
\]
In particular its degree gives the exact incidence budget
\[
\boxed{
\sum_i m_i^2+\sum_{k\in A}\sum_{i\in\mathcal W_k}m_i
\le \delta^2.
}
\tag{12}
\]
The residual root product after removing all these marked integer roots is also fixed:
\[
\boxed{
\prod_{\substack{\mathscr U(\rho)=0\\
                  \rho\notin A\text{ as a marked root}}}\rho
=
\frac{(n)_{\underline\delta}^{\,\delta}}
 {\displaystyle
  \prod_i(n)_{\underline{m_i}}^{\,m_i}
  \prod_{k\in A}k^{w_k}},
}
\tag{13}
\]
where roots are removed with the displayed multiplicities. This is an exact algebraic identity, not an integrality or divisibility assertion about the remaining roots.

If the maximum-multiplicity root \(0\) is on the boundary of the root convex hull, the boundary-witness lemma forces \(a_k\ne0\) for all \(1\le k\le\delta\). Then \(A=\{1,\ldots,\delta\}\), every low index is marked, and (12) specializes to
\[
\sum_i m_i^2+\sum_{k=1}^{\delta}w_k\le\delta^2.
\tag{14}
\]

## 5. What this does and does not improve

The identity (6) is a global resultant formulation of the same moving-witness problem, and (11)–(13) retain a multiplicity-weighted product of all marked indices. They may be useful in a future arithmetic argument that controls the remaining roots of \(\mathscr U\) at several primes or places.

However, the local inequality \(m_i+|K_i|\le\delta\) and its Pascal-minor strengthening are already proved in the reduced Euler–beta/Pascal and confluent Hermite checkpoints. Equation (12) is their global resultant count, not a stronger rootwise capacity theorem. For the near-squarefree profile \((m_i)=(1,\ldots,1)\), its left side only forces \(\delta+\sum_{k\in A}w_k\le\delta^2\), which leaves substantial room as \(\delta\) grows. The root-product identity does not bound the remaining roots of \(\mathscr U\), and it gives no contradiction by itself.

**Precise remaining obstacle:** derive a uniform restriction on the unforced roots of \(\mathscr U\), or an arithmetic/archimedean comparison for the marked product in (13), strong enough to contradict the multiplicity-weighted witness cover when the number of distinct roots grows. The current p-adic cluster arguments constrain root separations and certain marked indices but do not yet control this remaining resultant factor. No unrestricted proof or characteristic-zero counterexample is claimed.

## 6. Reproducible exact audit

Run:

    python3 research/casas-alvero/marked_index_resultant_norm_audit.py

The companion SymPy script computes the cleared resultant exactly for
\(\delta=1,2,3,4\) and checks its degree, leading coefficient, and constant
coefficient against (7)–(8). Clearing the denominator by
\((n)_{\underline\delta}\) multiplies the resultant by
\((n)_{\underline\delta}^{\,\delta}\), so the checked polynomial has leading
coefficient \((-1)^{\delta^2}a_\delta^\delta\) and constant coefficient
\(a_\delta^\delta(n)_{\underline\delta}^{\,\delta}\). The all-degree
identities (6)–(13) are proved algebraically above; the finite symbolic audit
checks the construction and signs only.
