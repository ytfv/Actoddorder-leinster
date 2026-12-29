# Ghosh Hypothesis L: exact homogeneous obstruction and local-algebra target

**Status: exact reduction only. Hypothesis L is not proved or disproved here.** This note isolates the remaining implication, records the analytic arc with its exact grid limit, and explains why ordinary isolated-zero/local-algebra arguments do not supply the missing step.

## 1. Setup

Fix \(n\geq4\), a word \(j=(j_1,\ldots,j_{n-1})\), and an unused index \(u\). Set \(z_{j_1}=z_u=0\), and let \(y\) denote the other \(q=n-2\) coordinates. Put
\[
d_i=n-i,\qquad
E_i(y)=e_{d_i}\big((z_k-z_{j_i})_{k=1}^n\big),\qquad
F_i(y)=e_{d_i+1}\big((z_k-z_{j_i})_{k=1}^n\big),
\]
and
\[
\gamma_i=F_i-z_{j_i}E_i,\qquad Q_{i,c}=E_i+c_i\gamma_i
\quad (2\leq i\leq n-1).
\]
Thus \(E_i\) is homogeneous of degree \(d_i\), \(\gamma_i\) is homogeneous of degree \(d_i+1\), and \(Q_{i,\mathbf1}=E_i+\gamma_i\).

Let \(\mathfrak m=(y_1,\ldots,y_q)\) in \(R=\mathbb C[y_1,\ldots,y_q]_{\mathfrak m}\).

## 2. Exact dichotomy (Ghosh, Theorem 5.2)

For this family the following are equivalent:

1. The homogeneous forms \(E_2,\ldots,E_{n-1}\) have no common zero in \(\mathbb C^q\setminus\{0\}\).
2. There are \(A,\epsilon>0\) such that
   \[
   \|Q_{\mathbf c}(y)\|\geq A\|y\|^q
   \]
   for all \(\|y\|<\epsilon\) and all \(\mathbf c\) in any prescribed compact subset of coefficient space.

Consequently, the requested conclusion near the finite grid is equivalent to the absence of a nonzero common zero of the homogeneous \(E_i\). In particular, the exponent can be taken to be \(q=n-2\) whenever that homogeneous obstruction is absent.

### Proof of the easy direction

Write \(y=r\omega\), \(\|\omega\|=1\). If the \(E_i\) have no common zero on the unit sphere, compactness gives
\[
\mu=\min_{\|\omega\|=1}\|(E_i(\omega))_{i=2}^{n-1}\|>0.
\]
For a compact coefficient set \(K\), let
\[
M_K=\max_{\substack{\|\omega\|=1\\c\in K}}
\|(c_i\gamma_i(\omega))_{i=2}^{n-1}\|<\infty.
\]
Homogeneity gives
\[
Q_{i,c}(r\omega)=r^{d_i}\big(E_i(\omega)+r c_i\gamma_i(\omega)\big).
\]
Since \(d_i\leq q\) and \(0<r<1\), \(r^{d_i}\geq r^q\). Hence
\[
\|Q_{\mathbf c}(r\omega)\|
\geq r^q(\mu-rM_K)
\geq \tfrac{\mu}{2}r^q
\]
for \(r\leq\mu/(2M_K)\) (with the evident interpretation if \(M_K=0\)). This proves the uniform estimate on every compact coefficient set.

### Exact grid arc from a nonzero homogeneous zero

Conversely, suppose \(p=(\zeta_k)\neq0\) is a common zero of all \(E_i\), with \(\zeta_{j_1}=\zeta_u=0\). Choose \(k_0\) among the remaining indices with \(\zeta_{k_0}\neq0\), and rescale \(p\) so that \(\zeta_{k_0}=1\).

For each \(i\), put \(\alpha_i=\zeta_{j_i}\), \(d=d_i\), and
\[
A_r=e_{d+r}\big((\zeta_k-\alpha_i)_{k=1}^n\big)
\quad(0\leq r\leq i).
\]
The common-zero hypothesis gives \(A_0=0\), and the zero entry at \(j_i\) gives \(A_i=0\). If every \(A_r\) is zero, the symmetric-transform identities in Ghosh's Lemma 5.1 show that \(E_i(\eta(t))=\gamma_i(\eta(t))=0\) along the curve below; take \(c_i(t)=d+1\), which is the grid value with denominator \(1\).

Otherwise let \(r_i\) be the least \(r\in\{1,\ldots,i-1\}\) with \(A_r\neq0\). Define
\[
\phi_t(z)=\frac{(1-t)z}{1-tz},\qquad
\eta_k(t)=\phi_t(\zeta_k),\qquad
D(t)=\prod_{k=1}^n(1-t\zeta_k).
\]
For small \(t\), all denominators are nonzero. The map \(\phi_t\) fixes \(0\) and \(1\), so the marked zero coordinates remain zero and \(\eta_{k_0}(t)=1\).

The elementary-symmetric transformation formulas give
\[
E_i(\eta(t))=
\frac{(-t)^{r_i}(1-t)^d}{(1-t\alpha_i)^dD(t)}H_i(t),
\]
\[
\gamma_i(\eta(t))=
\frac{(-t)^{r_i-1}(1-t)^{d+1}}
{(1-t\alpha_i)^{d+1}D(t)}
\big(J_i(t)+\alpha_i tH_i(t)\big),
\]
where
\[
H_i(t)=\sum_{r=r_i}^{i-1}(-t)^{r-r_i}
 {d+r\choose d}(1-t\alpha_i)^{i-r}A_r,
\]
\[
J_i(t)=\sum_{r=r_i}^{i-1}(-t)^{r-r_i}
 {d+r\choose d+1}(1-t\alpha_i)^{i-r}A_r.
\]
In particular,
\[
H_i(0)={d+r_i\choose d}A_{r_i}\neq0,\qquad
J_i(0)={d+r_i\choose d+1}A_{r_i}\neq0.
\]
Thus
\[
c_i(t)=\frac{1-t\alpha_i}{1-t}
       \frac{H_i(t)}{J_i(t)+\alpha_i tH_i(t)}
\]
is holomorphic near \(0\), and
\[
c_i(0)=\frac{{d+r_i\choose d}}{{d+r_i\choose d+1}}
      =\frac{d+1}{r_i}
      =\frac{n+1-i}{r_i}\in
      \left\{\frac{n+1-i}{r}:1\leq r\leq i-1\right\}.
\]
The defining choice of \(c_i(t)\) gives the exact identity
\[
E_i(\eta(t))+t\,c_i(t)\gamma_i(\eta(t))=0.
\]
Set \(y(t)=t\eta(t)\). By homogeneity,
\[
Q_{i,c(t)}(y(t))
=t^{d_i}\big(E_i(\eta(t))+t c_i(t)\gamma_i(\eta(t))\big)=0.
\]
Also \(y_{k_0}(t)=t\), so \(y(t)\neq0\) for \(t\neq0\), while \(y(t)\to0\) and \(c(t)\to g\in G_n\). This is an exact analytic arc of nonzero common zeros at a grid point. It contradicts every proposed positive lower bound \(A\|y\|^B\).

This gives the claimed dichotomy. The formulas above are included to make the grid value and nonvanishing coordinate explicit; they are not a new proof of Hypothesis L.

## 3. The homogeneous obstruction is exactly a Casas–Alvero polynomial

A nonzero common zero \(p=(\zeta_k)\) of the \(E_i\), with \(\zeta_{j_1}=\zeta_u=0\), is equivalent to a nontrivial degree-\(n\) Casas–Alvero polynomial.

Indeed, form
\[
P(X)=\prod_{k=1}^n(X-\zeta_k).
\]
The two zero entries give \(P(0)=P'(0)=0\). For each \(i=2,\ldots,n-1\), expansion at \(\alpha_i=\zeta_{j_i}\) gives
\[
\frac{P^{(i)}(\alpha_i)}{i!}
=(-1)^{n-i}e_{n-i}\big((\zeta_k-\alpha_i)_k\big)
=(-1)^{n-i}E_i(p)=0.
\]
Thus every derivative of order \(1,\ldots,n-1\) has a common root with \(P\), and \(P\) is not a pure \(n\)-th power because \(p\neq0\).

Conversely, for a nontrivial Casas–Alvero polynomial, choose a multiple root as the two zero-labelled entries, and for each derivative order choose a common-root label. If a chosen witness is the unused duplicate label, use the other zero label instead. Translating the multiple root to zero gives a nonzero common zero of the corresponding homogeneous \(E_i\).

Therefore proving that the homogeneous \(E_i\) have only the origin as common zero for every word and unused index is exactly the degree-\(n\) Casas–Alvero conjecture—not a weaker preliminary lemma.

## 4. The remaining implication is not formal local algebra

For a fixed word and unused index, the requested instance of Hypothesis L is exactly
\[
(E_i+\gamma_i)_{i=2}^{n-1}\text{ is }\mathfrak m\text{-primary}
\quad\Longrightarrow\quad
(E_i)_{i=2}^{n-1}\text{ is }\mathfrak m\text{-primary}.
\]
The implication is false for arbitrary homogeneous forms with one-degree-higher perturbations. For example, in \(\mathbb C[x,y]_{(x,y)}\), take
\[
E_1=x^2,\quad \gamma_1=x^3,\qquad
E_2=x,\quad \gamma_2=y^2.
\]
Then \((E_1+\gamma_1,E_2+\gamma_2)=(x^2+x^3,x+y^2)\) is \((x,y)\)-primary, since \(1+x\) is a unit and the quotient is isomorphic to \(\mathbb C[y]_{(y)}/(y^4)\). But \((E_1,E_2)=(x)\) is not primary. This is not a counterexample to Ghosh's special family; it shows why isolatedness of the perturbed system alone is insufficient.

The missing proof must use identities special to the shifted elementary symmetric polynomials, or an additional marked-witness/deformation constraint that rules out the nonzero homogeneous \(E_i\) zero. A generic initial-form argument cannot do that.

## 5. Relation to the current branch

The branch's all-root pairwise Pascal inequality
\[
m_a+m_b+q_a+q_b\leq n
\]
is a valid necessary condition on witness loads, but does not prove the implication in Section 4 or exclude all multipoint witness configurations. The branch note itself records that its count-level consequence remains too weak in the growing-root-count regime. See all_root_pairwise_witness_load.md.

**Conclusion.** This attack recovers the exact grid obstruction and identifies the precise special-algebra statement still needed. It does not prove or disprove Hypothesis L: no nonzero homogeneous common zero satisfying the Casas–Alvero conditions is known here, and no proof that the isolated-\(Q_{\mathbf1}\) premise excludes one has been established.
