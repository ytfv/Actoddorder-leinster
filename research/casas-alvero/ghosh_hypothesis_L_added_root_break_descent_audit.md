# Hypothesis L: common added-root formulation and marked-break descent audit

**Date:** 29 December 2026  
**Status:** exact reformulation and obstruction audit; not a proof or counterexample to unrestricted Hypothesis L.

Fix \(n\geq4\), a word \(\mathbf j\), and an unused index \(u\). Put
\[
P(X)=\prod_{k=1}^n(X-z_k),\qquad
d_i=n-i,\qquad a_i=z_{j_i},
\]
and impose \(z_{j_1}=z_u=0\). Write
\[
E_i=e_{d_i}((z_k-a_i)_k),\quad
F_i=e_{d_i+1}((z_k-a_i)_k),\quad
\Gamma_i=F_i-a_iE_i.
\]
For a polynomial \(S\), let \(H_rS(a)\) denote the coefficient of \(T^r\) in \(S(a+T)\), i.e. its \(r\)-th Hasse derivative at \(a\).

## 1. The coefficient \(c_i\) is an added root

The Taylor expansion of \(P\) at \(a_i\) gives
\[
H_iP(a_i)=(-1)^{d_i}E_i,\qquad
H_{i-1}P(a_i)=(-1)^{d_i+1}F_i.
\]
The Hasse product rule for a linear factor is
\[
H_i\bigl((1-c_iX)P(X)\bigr)(a_i)
=(1-c_ia_i)H_iP(a_i)-c_iH_{i-1}P(a_i).
\]
Consequently the exact identity is
\[
\boxed{\quad
Q_{i,\mathbf c}(\mathbf y)
=(-1)^{d_i}H_i\bigl((1-c_iX)P(X)\bigr)(a_i).
\quad}                                                    \tag{1}
\]
For \(c_i\ne0\), the polynomial inside the Hasse derivative is a scalar multiple of
\[
(X-c_i^{-1})P(X).
\]
Thus \(Q_{i,\mathbf c}=0\) says that the \(i\)-th Hasse derivative of \(P\) with one extra root \(c_i^{-1}\) vanishes at the selected root \(a_i\).

This gives a useful distinction:

- At \(\mathbf c=\mathbf1\), all \(q\) equations use the **same** added root \(1\), namely the single polynomial \((1-X)P(X)\).
- At a general grid point, the equations use **independent added roots** \(c_i^{-1}\). The Möbius arc from Ghosh has limits \(c_i(0)=(d_i+1)/r_i\), so its added roots are \(r_i/(d_i+1)\), which need not agree as \(i\) varies.

Accordingly, isolatedness at \(\mathbf c=\mathbf1\) is a rigidity statement for one common added root. The missing implication in Hypothesis L is a transfer from that common-root rigidity to the independent added-root configurations prescribed by the grid. Identity (1) makes the distinction exact; it does not itself supply the transfer.

## 2. What a zero-valued break would allow

Let \(p\ne0\) be a common zero of all the leading forms \(E_i\). Set
\[
a_h=z_{j_{n-h}}(p),\qquad 1\leq h\leq q=n-2,
\]
and use Ghosh's break set
\[
\mathscr B_{\mathbf j}
=\{1\leq h<q:\ j_{n-h-1}\notin
                   \{j_{n-h},\ldots,j_{n-1}\}\}.
\]
For \(h\in\mathscr B_{\mathbf j}\), put \(i=n-h\). Since \(E_i(p)=0\),
\[
\Gamma_i(p)=F_i(p)=e_{h+1}((z_k-a_h(p))_k).
\]
If this value is zero, then the preceding derivative form also vanishes at the current selected root:
\[
f_{i-1}\big|_{z_{j_{i-1}}=a_h(p)}
=e_{n-i+1}((z_k-a_h(p))_k)
=\Gamma_i(p)=0.
\]
Therefore replacing the word entry \(j_{i-1}\) by \(j_i\) preserves the common-zero property of \(p\) for the leading system. This is the exact witness-merging operation available at a zero-valued break.

It is not available when \(\Gamma_i(p)\ne0\). Moreover, changing one word entry can alter other break positions, so a global descent also needs a well-founded measure and control of the nonzero breaks.

## 3. The first break is necessarily nonzero

Suppose the selected centres are not all equal, and let
\[
s=\min\{h\geq2:a_h(p)\ne a_1(p)\}.
\]
Write \(a=a_1(p)=\cdots=a_{s-1}(p)\) and \(b=a_s(p)\ne a\). Then \(s-1\in\mathscr B_{\mathbf j}\). The translation identity for elementary symmetric functions, together with
\[
e_d((z_k-a)_k)=0\qquad(1\leq d<s),
\]
and \(e_0=1\), gives
\[
0=e_s((z_k-b)_k)
  =\binom ns(a-b)^s+e_s((z_k-a)_k).
\]
At the break \(h=s-1\), the selected form has degree \(s\), and its \(-a f_i\) term vanishes. Hence
\[
\boxed{\quad
\Gamma_{n-s+1}(p)
=e_s((z_k-a)_k)
=-\binom ns(a-b)^s\ne0.
\quad}                                                    \tag{2}
\]
So the first genuine change of centre is exactly a break at which the witness-merging operation cannot be used.

This matches the unconditional estimate of Ghosh, Theorem 7.1: at a nonzero common zero of all \(E_i\), at least one \(\Gamma_{n-h}\) with \(h\in\mathscr B_{\mathbf j}\) must be nonzero. Theorem 7.1 therefore rules out the case of no breaks, but it does **not** say that the break \(\Gamma\)'s all vanish. Corollary 7.2 further restricts the possible limiting grid centres to the sets \(\mathscr F_s\) indexed by the first change \(s\).

## 4. Exact status

The following implications are established in Ghosh's Theorem 5.2:

\[
V(E_2,\ldots,E_{n-1})=\{0\}
\quad\Longleftrightarrow\quad
\text{the uniform estimate of Hypothesis L},
\]
and a nonzero projective common zero of the \(E_i\) gives an exact nonzero Möbius arc with limiting coefficient in \(\mathscr G_n\). If the leading system has only the origin as a common zero, the exponent \(B=n-2\) works uniformly on every compact coefficient set.

The added-root identity (1) and the break calculation (2) sharpen the interpretation of the remaining step, but neither proves that isolatedness of the common-added-root fibre at \(\mathbf c=\mathbf1\) excludes all nonzero leading-form common zeros. In particular, the zero-break replacement cannot cross the first genuine change of selected centre. No counterexample to the actual elementary-symmetric family is produced here.

**References:** Ghosh, *A conditional proof of the Casas-Alvero conjecture*, arXiv:2501.09272v3, Lemma 5.1, Theorem 5.2, Theorem 7.1, and Corollary 7.2.