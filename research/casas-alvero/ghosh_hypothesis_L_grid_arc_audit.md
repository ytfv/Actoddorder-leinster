# Ghosh Hypothesis L: grid-arc equivalence and remaining obstruction

**Status: reduction audited; the all-degree implication remains open.**  
This note does not claim a proof or counterexample to Hypothesis L. It records an exact equivalence for this special family, the arc construction that covers every grid point, the word-dependent reduction already available in Ghosh v3, and one unconditional word subcase.

## 1. Normal form

Put \(q=n-2\), \(d_i=n-i\), and work on the slice
\[
z_{j_1}=z_u=0.
\]
Write
\[
E_i(\mathbf y)=e_{d_i}\bigl((z_k-z_{j_i})_{k=1}^n\bigr),\qquad
\Gamma_i(\mathbf y)=F_i(\mathbf y)-z_{j_i}E_i(\mathbf y).
\]
Then
\[
Q_{i,\mathbf c}=E_i+c_i\Gamma_i,
\]
where \(E_i\) is homogeneous of degree \(d_i\) and \(\Gamma_i\) is homogeneous of degree \(d_i+1\). In particular \(1\le d_i\le q\).

Let
\[
\mathcal B=\{\mathbf y\ne0:E_2(\mathbf y)=\cdots=E_{n-1}(\mathbf y)=0\}.
\]
This is the projective base-locus obstruction: by homogeneity, it is nonempty exactly when the \(E_i\) have a nonzero common zero.

## 2. Exact equivalence: uniform estimate versus empty base locus

For this family, the following are equivalent:

1. \(\mathcal B=\varnothing\).
2. There exist \(A,R>0\) such that
   \[
   \|Q_{\mathbf c}(\mathbf y)\|\ge A\|\mathbf y\|^q
   \]
   for all \(\|\mathbf y\|<R\) and all \(\mathbf c\) in any prescribed compact coefficient set.
3. There is no nonzero analytic arc \((\mathbf y(t),\mathbf c(t))\) with
   \[
   \mathbf y(t)\longrightarrow0,\quad
   \mathbf c(t)\longrightarrow\mathbf g\in\mathscr G_n,\quad
   Q_{\mathbf c(t)}(\mathbf y(t))=0.
   \]

In particular, when the estimate holds, one can take the exponent \(B=q=n-2\); no general Łojasiewicz exponent is needed.

### 2.1 Empty base locus implies the uniform estimate

Assume \(\mathcal B=\varnothing\). Compactness of the unit sphere gives
\[
m_0=\min_{\|\omega\|=1}\|(E_i(\omega))_{i=2}^{n-1}\|>0.
\]
For a compact coefficient set \(K\), put
\[
M_K=\max_{\mathbf c\in K,\ \|\omega\|=1}
       \|(c_i\Gamma_i(\omega))_{i=2}^{n-1}\|<\infty.
\]
For \(0<r\le1\) and \(\|\omega\|=1\),
\[
Q_{i,\mathbf c}(r\omega)
=r^{d_i}\bigl(E_i(\omega)+r c_i\Gamma_i(\omega)\bigr).
\]
Since \(d_i\le q\), \(r^{d_i}\ge r^q\). Hence
\[
\begin{aligned}
\|Q_{\mathbf c}(r\omega)\|
&\ge r^q\|(E_i(\omega)+r c_i\Gamma_i(\omega))_i\|\\
&\ge r^q(m_0-rM_K).
\end{aligned}
\]
Choose \(R\le1\) with \(RM_K\le m_0/2\) (if \(M_K=0\), take \(R=1\)). Then
\[
\boxed{\ \|Q_{\mathbf c}(\mathbf y)\|\ge(m_0/2)\|\mathbf y\|^{n-2}\ }
\]
uniformly for \(\mathbf c\in K\) and \(\|\mathbf y\|<R\). A compact neighborhood of the finite grid is an admissible \(K\).

### 2.2 Any nonzero base point produces a grid arc

Assume \(p\in\mathcal B\). By homogeneity, choose \(k_0\notin\{j_1,u\}\) with \(z_{k_0}(p)=1\). Put \(\zeta_k=z_k(p)\), including \(\zeta_{j_1}=\zeta_u=0\), and define
\[
\varphi_t(x)=\frac{(1-t)x}{1-tx},\qquad
z_k(\eta(t))=\varphi_t(\zeta_k).
\]
All denominators are nonzero near \(t=0\), and
\[
z_{j_1}(\eta(t))=z_u(\eta(t))=0,\qquad
z_{k_0}(\eta(t))=1.
\]
Thus \(\mathbf y(t):=t\eta(t)\) is nonzero for \(t\ne0\) and tends to zero.

Fix \(i\), abbreviate \(d=d_i\) and \(\alpha=\zeta_{j_i}\), and put
\[
A_r=e_{d+r}((\zeta_k-\alpha)_{k=1}^n),\qquad 0\le r\le i.
\]
We have \(A_0=E_i(p)=0\), and \(A_i=0\) because the factor indexed by \(j_i\) is zero.

If some \(A_r\ne0\) for \(1\le r<i\), let
\[
r_i=\min\{r\in\{1,\ldots,i-1\}:A_r\ne0\}.
\]
Set
\[
\begin{aligned}
H_i(t)&=\sum_{r=r_i}^{i-1}(-t)^{r-r_i}
 \binom{d+r}{d}(1-t\alpha)^{i-r}A_r,\\
J_i(t)&=\sum_{r=r_i}^{i-1}(-t)^{r-r_i}
 \binom{d+r}{d+1}(1-t\alpha)^{i-r}A_r,\\
D_p(t)&=\prod_{k=1}^n(1-t\zeta_k).
\end{aligned}
\]
The elementary-symmetric Möbius identity (Ghosh, Lemma 5.1) gives
\[
E_i(\eta(t))
=(-t)^{r_i}\frac{(1-t)^d}{(1-t\alpha)^dD_p(t)}H_i(t)
\]
and
\[
\Gamma_i(\eta(t))
=(-t)^{r_i-1}
\frac{(1-t)^{d+1}}{(1-t\alpha)^{d+1}D_p(t)}
\bigl(J_i(t)+\alpha tH_i(t)\bigr).
\]
As
\[
H_i(0)=\binom{d+r_i}{d}A_{r_i}\ne0,\qquad
J_i(0)=\binom{d+r_i}{d+1}A_{r_i}\ne0,
\]
the function
\[
c_i(t)=\frac{1-t\alpha}{1-t}
       \frac{H_i(t)}{J_i(t)+\alpha tH_i(t)}
\]
is holomorphic near zero and satisfies
\[
c_i(0)=
\frac{\binom{d+r_i}{d}}{\binom{d+r_i}{d+1}}
=\frac{d_i+1}{r_i}
=\frac{n+1-i}{r_i}.
\]
Direct substitution gives
\[
E_i(\eta(t))+t c_i(t)\Gamma_i(\eta(t))=0.
\]

If instead every \(A_r\) for \(1\le r<i\) vanishes, the same symmetric-function identity gives \(E_i(\eta(t))=\Gamma_i(\eta(t))=0\); choose the constant \(c_i(t)=d_i+1\), which is the grid value with denominator \(r_i=1\).

Doing this independently for every \(i\) gives a holomorphic vector \(\mathbf c(t)\) with
\[
\mathbf c(0)\in\prod_{i=2}^{n-1}
 \left\{\frac{n+1-i}{r}:1\le r\le i-1\right\}
=\mathscr G_n.
\]
Homogeneity now yields
\[
Q_{i,\mathbf c(t)}(\mathbf y(t))
=t^{d_i}\bigl(E_i(\eta(t))+t c_i(t)\Gamma_i(\eta(t))\bigr)=0
\]
for every \(i\), while \(z_{k_0}(\mathbf y(t))=t\). This is the required nonzero analytic arc.

This proves that **every** nonzero projective common zero of the leading forms creates an arc at an actual point of the prescribed grid. It is not merely a generic-coefficient obstruction.

### 2.3 An arc forces a base point

Conversely, take a nonzero analytic arc of common zeros, and write its first nonzero term as
\[
\mathbf y(t)=t^m p+O(t^{m+1}),\qquad p\ne0.
\]
In
\[
0=Q_{i,\mathbf c(t)}(\mathbf y(t))
=E_i(\mathbf y(t))+c_i(t)\Gamma_i(\mathbf y(t)),
\]
the first term has order at least \(md_i\), while the second has order at least \(m(d_i+1)\), because \(\mathbf c(t)\) is bounded near zero. The coefficient of \(t^{md_i}\) is therefore \(E_i(p)\), so \(E_i(p)=0\) for every \(i\). Thus \(p\in\mathcal B\).

The three conditions above are equivalent.

## 3. What the isolated \(Q_{\mathbf1}\)-fibre does—and does not—supply

The premise in Hypothesis L is that \(Q_{\mathbf1}^{-1}(0)\) is isolated at \(\mathbf y=0\). The equivalence above shows that the desired conclusion is exactly the additional implication
\[
\boxed{
Q_{\mathbf1}^{-1}(0)\text{ is isolated at }0
\quad\Longrightarrow\quad
\mathcal B=\varnothing.
}
\tag{*}
\]
The premise is a statement about the single fibre
\[
E_i+\Gamma_i=0.
\]
The conclusion is a statement about the initial homogeneous system
\[
E_2=\cdots=E_{n-1}=0
\]
on projective space. The Möbius arc shows why the grid is special, but it does not turn the isolatedness of the fibre at \(\mathbf1\) into the absence of a base point: the arc's limiting coefficients are the ratios \((d_i+1)/r_i\), not generally \(1\).

Consequently, a proof of Hypothesis L must prove (*) from the special symmetric identities (or an equivalent marked-witness descent). Assuming \(\mathcal B=\varnothing\) would simply assume the exact obstruction away. Conversely, a counterexample to (*) with the isolated-fibre premise would immediately disprove Hypothesis L, with the arc above furnishing the requested exact grid arc.

## 4. Word-dependent sharpening already in Ghosh v3

The full grid is not always needed. Ghosh's Theorem 7.1 gives a quantitative estimate involving the \(\bar f_i\) and the extra forms \(\bar\gamma_i\) at indices where the selected label changes. Corollary 7.2 then reduces the possible limiting centers to smaller sets
\[
\mathscr F_s=
\left\{\mathbf c\in\mathscr G_n:
c_{n-h}=\frac{h+1}{s-h}\ (1\le h<s)\right\},
\qquad s-1\in\mathscr B_{\mathbf j},
\]
where
\[
\mathscr B_{\mathbf j}
=\{1\le h<q:j_{n-h-1}\notin\{j_{n-h},\ldots,j_{n-1}\}\}.
\]
The sets \(\mathscr F_s\) are disjoint and have size \((q-s+1)!\). If \(\mathscr B_{\mathbf j}=\varnothing\), Corollary 7.2 says the leading system has no nonzero common zero unconditionally. Under the additional lower-word hypothesis \(C(n,w-1)\), Proposition 5.4 and Theorem 5.5 force the first-change coordinate as well, leaving only the corresponding \(\mathscr F_\nu\) inside a distinguished coefficient hyperplane.

These are genuine reductions, not a resolution when \(\mathscr B_{\mathbf j}\ne\varnothing\). In particular, none of them establishes (*) for arbitrary words from isolatedness of \(Q_{\mathbf1}\) alone.

## 5. An elementary unconditional subcase

If every letter of the word is \(j_1\), then \(z_{j_i}=0\) for every \(i\). Since \(z_{j_1}=z_u=0\), the \(E_i\) are exactly
\[
e_{n-i}(y_1,\ldots,y_q),\qquad i=2,\ldots,n-1.
\]
If all these forms vanish, then every positive-degree elementary symmetric function of \(y_1,\ldots,y_q\) vanishes. Therefore
\[
\prod_{\ell=1}^q(T-y_\ell)=T^q,
\]
so every \(y_\ell=0\). Hence \(\mathcal B=\varnothing\), and the uniform estimate follows with exponent \(q=n-2\), for all bounded coefficient sets. The isolated-fibre premise is not needed in this subcase.

## 6. Current conclusion

The exact algebraic-geometric reduction is complete:

- no projective common zero of the \(E_i\) gives the uniform estimate, with the explicit exponent \(n-2\), uniformly on every compact coefficient set;
- any projective common zero gives a convergent nonzero analytic arc whose limiting coefficient vector is exactly in \(\mathscr G_n\);
- the isolatedness assumption at \(\mathbf c=\mathbf1\) has not yet been shown to exclude such a projective base point for arbitrary words.

Thus this note does **not** claim Hypothesis L or the Casas–Alvero conjecture is solved. The remaining theorem is precisely (*), or a counterexample to it satisfying its premise.

## References

- S. Ghosh, *A conditional proof of the Casas–Alvero conjecture*, arXiv:2501.09272v3, especially Lemma 5.1, Theorem 5.2, Proposition 5.4, Theorems 5.5 and 7.1, and Corollary 7.2.
