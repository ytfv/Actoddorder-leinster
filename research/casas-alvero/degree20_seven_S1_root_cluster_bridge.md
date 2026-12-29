# Degree 20, S1: a common local root factor and the 19-adic cluster radius

**Status:** new conditional local lemma, with the support-specific recurrence inputs independently checked by a standard-library script. This constructs the common integral polynomial missing from the earlier S1 bridge note and proves the cluster radius is exactly \(1/16\) for at least sixteen of the seventeen residual roots. It does **not** identify the residual constant in the all-seventeen-roots branch, so it is not an S1 exclusion or a degree-20 proof.

Let
\[
S_1=(3,4,10,12,14,15,19),
\]
and write the centered polynomial in the usual binomial basis
\[
f(X)=\sum_{m\in\{0\}\cup S_1}\binom{20}{m}b_mX^{20-m},
\qquad b_0=1,\quad b_{20}=0.
\]
Normalize the order-one witness to \(\theta_{19}=1\). For the other six support indices write
\[
\theta_m=1+u_m,\qquad m\in\{3,4,10,12,14,15\}.
\]
The triangular Hasse recurrence is
\[
b_m=-\sum_{\substack{j<m\\j\in\{0\}\cup S_1}}
\binom mj b_j\theta_m^{m-j}.
\tag{1}
\]

## Local hypotheses

Work in a henselian algebraic extension of \(\mathbb Q_{19}\), with valuation normalized by \(v(19)=1\), and valuation ring \(\mathcal O\). Assume the normalized coefficients and witnesses in (1) are integral, every \(\theta_m\) is a common root of \(f\) and its required Hasse derivative, and the Casas–Alvero root equation \(f(\theta_m)=0\) holds. These are the local hypotheses of the S1 chart; the global algebraization/normalization step is separate.

The order-one witness gives
\[
f(1)=f'(1)=0.
\]
Also \(f(0)=0\) from the centered form. The coefficient recurrence gives \(b_{19}\equiv-1\pmod {19}\): in the recurrence for \(b_{19}\), every \(\binom{19}{j}\) with \(1\leq j\leq18\) is divisible by 19. Since \(\binom{20}{m}\equiv0\pmod {19}\) for \(m=3,4,10,12,14,15\), it follows that
\[
\bar f(X)=X^{20}-X=X(X-1)^{19}.
\tag{2}
\]
The root 0 is simple in (2). Hensel uniqueness therefore says it is the only root of \(f\) reducing to 0. For every \(m\in\{3,4,10,12,14,15\}\), the witness \(\theta_m\) is nonzero, since
\[
H_{20-m}f(0)=\binom{20}{m}b_m\ne0
\]
in characteristic zero. Thus every such witness reduces to 1, so \(u_m\) lies in the maximal ideal.

As \(f(0)=f(1)=f'(1)=0\), there is a monic \(g\in\mathcal O[X]\) of degree 17 such that
\[
f(X)=X(X-1)^2g(X).
\tag{3}
\]
Equation (2) gives \(\bar g(X)=(X-1)^{17}\). Let \(\delta_1,\ldots,\delta_{17}\) be the roots of \(g(1+T)\), counted with multiplicity. All have positive valuation. Every \(u_m\) is either 0 or one of these \(\delta_i\).

## The two recurrence inputs

Put \(h_j=H_jf(1)\), where \(H_j\) is the order-\(j\) Hasse derivative. The exact recurrence (1) gives
\[
\frac{h_2}{19}\in\mathbb Z_{19}[u_3,u_4,u_{10},u_{12},u_{14},u_{15}]
\]
and its reduction modulo 19 has zero constant term. More precisely, in variable order \((a,b,c,d,e,f)=(u_3,u_4,u_{10},u_{12},u_{14},u_{15})\), its constant and linear terms modulo 19 are
\[
\frac{h_2}{19}=10a+17c+9d+18e+O((a,b,c,d,e,f)^2).
\tag{4}
\]
Likewise, \(h_3/19\) is integral and has constant term 1 modulo 19:
\[
\frac{h_3}{19}=1+O(a,b,c,d,e,f).
\tag{5}
\]
These are not guessed Taylor data: the attached independent checker rebuilds the recurrence modulo 19, to first order, and asserts (4)–(5). Integrality of \(h_2/19\) follows directly because every active \(\binom{20}{m}\), \(m<19\), is divisible by 19.

Write
\[
g(1+T)=\sum_{k=0}^{17}c_kT^k.
\]
From \(f(1+T)=(1+T)T^2g(1+T)\), coefficient comparison gives
\[
c_0=h_2,\qquad c_1=h_3-h_2,
\]
and, for \(2\leq k\leq16\),
\[
c_k=h_{k+2}-h_{k+1}+\cdots+(-1)^kh_2.
\tag{6}
\]
By (2), \(H_j\bar f=0\) for every \(2\leq j\leq18\). Hence
\[
v(c_k)\geq1\quad(2\leq k\leq16).
\tag{7}
\]
Equations (4)–(5), and the fact that every \(u_m\) is in the maximal ideal, give
\[
v(c_1)=1.
\tag{8}
\]

## The root-cluster radius

Let
\[
s=\min_i v(\delta_i)>0.
\]
Since every \(u_m\) is either zero or one of the \(\delta_i\), (4) implies
\[
v(c_0)=v(h_2)\geq 1+\min\{1,s\}.
\tag{9}
\]
Indeed, the constant coefficient of \(h_2/19\) is divisible by 19 and each of its nonconstant monomials has valuation at least \(s\).

Choose \(\delta_i\) with valuation \(s\). It is a root of \(g(1+T)\), so
\[
0=\delta_i^{17}+c_{16}\delta_i^{16}+\cdots+c_2\delta_i^2
+c_1\delta_i+c_0.
\]
If \(s<1/16\), then \(17s<1+s\). By (7)–(9), the term \(\delta_i^{17}\) has strictly smaller valuation than every other term: the \(c_1\delta_i\) and \(c_0\) terms have valuation at least \(1+s\), while \(c_k\delta_i^k\) has valuation at least \(1+ks\) for \(k\geq2\). A sum with a unique lowest-valuation term cannot vanish. Therefore
\[
s\geq\frac1{16}.
\tag{10}
\]

There is also an upper bound on this minimum. Since
\[
c_1=\sum_{i=1}^{17}\prod_{j\ne i}\delta_j
\]
and \(v(c_1)=1\), while every \(\delta_i\) has valuation at least \(1/16\), at least one product of sixteen roots must have valuation exactly 1. All sixteen roots in that product therefore have valuation exactly \(1/16\). Thus
\[
s=\frac1{16},
\qquad
\#\{i:v(\delta_i)=1/16\}\geq16.
\tag{11}
\]
At most one of the seventeen roots can have larger valuation.

## The common integral polynomial

Choose an extension containing \(\pi\) with \(\pi^{16}=19\), so \(v(\pi)=1/16\), and define
\[
F(Z)=\pi^{-17}g(1+\pi Z).
\tag{12}
\]
Equations (7), (9), (10), and (8) show coefficient by coefficient that \(F\in\mathcal O[Z]\). Its reduction has the form
\[
\bar F(Z)=Z^{17}+\lambda Z+C,
\qquad \lambda=1.
\tag{13}
\]
In fact, coefficient comparison gives \(c_1=h_3-h_2\). Since
\(\pi^{16}=19\), the coefficient of \(Z\) in \(F\) is
\[
\lambda=\overline{\frac{c_1}{\pi^{16}}}
=\overline{\frac{h_3-h_2}{19}}
=\overline{\frac{h_3}{19}}-\overline{\frac{h_2}{19}}
=1-0=1.
\]
Here \(h_3/19\) is integral with constant term \(1\) modulo \(19\), while
\(h_2/19\) is integral with zero constant term; all six \(u_m\) lie in the
maximal ideal, so every nonconstant term vanishes on reduction. The attached
first-order recurrence checker verifies precisely the two constant terms
needed for this conclusion.

All intermediate coefficients vanish: for \(2\leq k\leq16\), their
valuations are at least
\[
1+\frac{k-17}{16}=\frac{k-1}{16}>0.
\]
The constant coefficient is integral by (9)–(10).

This is the promised common polynomial. Every support witness \(\theta_m\ne1\) is a root of the same \(g\), and its scaled displacement \(u_m/\pi\) is a root of \(F\). Thus equal *simple* residue roots really do have equal characteristic-zero lifts; the shared-root-polynomial hypothesis is no longer an additional assumption.

There are two residual cases:

1. If one root \(\delta_i\) has valuation greater than \(1/16\), then it is the unique such root by (11), and \(C=0\). In this case
   \[
   \bar F(Z)=Z(Z^{16}+\lambda)
   \]
   is squarefree: its derivative at 0 is \(\lambda\), and at a nonzero root it is \(-16\lambda\), both nonzero in characteristic 19. The Hensel uniqueness step is therefore valid for every residue root in this case, including the zero residue.

2. If all seventeen roots have valuation exactly \(1/16\), then \(C\ne0\). The common polynomial is still constructed, but squarefreeness is not automatic. A repeated root exists exactly when
   \[
   \left(\frac{17C}{16}\right)^{16}=-\frac1{17}
   \quad\text{in the residue field}.
   \tag{14}
   \]
   The present audit does not rule out (14), nor does it identify \(C\) with the hard-coded constant \(-2\) in the older \(Z^{17}+Z-2\) residue sweep. That identification (or a direct treatment of the exceptional discriminant locus) is the remaining nonzero-residue obligation.

## The residual constant and the zero-\(a\) subcase

Write the scaled witness displacements as
\[
(a,b,c,d,e,f)=
\left(\frac{u_3}{\pi},\frac{u_4}{\pi},
\frac{u_{10}}{\pi},\frac{u_{12}}{\pi},
\frac{u_{14}}{\pi},\frac{u_{15}}{\pi}\right)
\]
in the residue field. These are well-defined because every \(u_m\) is either zero or one of the \(\delta_i\), and \(v(\delta_i)\geq1/16=v(\pi)\).

The constant coefficient of \(F\) is \(C=\overline{h_2/\pi^{17}}\). The first-order recurrence (4), together with \(\pi^{16}=19\), therefore gives the additional exact relation
\[
C=10a+17c+9d+18e.
\tag{15}
\]
The independent centroid expansion in the companion S1 audit has linear part
\[
G_1=14a+12c+12d.
\tag{16}
\]
Since \(f(1)=0\), its first nonzero homogeneous part must vanish, so (16) is zero.

These two identities already remove the \(a=0\) chart in the nonzero-constant case, without any squarefreeness assumption on \(\bar F\). Suppose \(C\ne0\) and \(a=0\). Equation (16) gives \(c+d=0\), because \(12\) is invertible in characteristic \(19\).

If \(c,d\ne0\), both are roots of \(\bar F(T)=T^{17}+T+C\). Since \(d=-c\) and the nonconstant part \(T^{17}+T\) is odd,
\[
0=\bar F(c)+\bar F(-c)=2C,
\]
contrary to \(C\ne0\). Otherwise \(c=d=0\). Equation (15) then gives \(C=18e\). If \(e=0\), this contradicts \(C\ne0\); if \(e\ne0\), it is a root of \(\bar F\), and
\[
0=\bar F(e)=e^{17}+e+18e=e^{17},
\]
again impossible. Hence
\[
C\ne0\quad\Longrightarrow\quad a\ne0.
\tag{17}
\]
This argument uses only the common root polynomial and the exact first-order equations; it does not identify different lifts merely from equal residues.

The remaining nonzero-\(C\) problem is now confined to \(a\ne0\). In particular, the unresolved issue is not the old zero-\(a\) lifting chart, but the classification of the nonzero roots \(a,c,d,e\) of \(T^{17}+T+C\), subject to (15)–(16), together with the higher-order centroid equations. The repeated-root locus in this normalization is still the finite condition (14) with \(\lambda=1\).

The multiple-zero chart in the older S1 note must still distinguish a witness that is exactly 1 from a witness whose scaled displacement has zero residue. Equation (13) supplies the common polynomial needed to make that distinction, but no full exceptional-branch exclusion is claimed here.

## Reproduction

Run:

\`\`\`sh
python3 research/casas-alvero/degree20_seven_S1_root_cluster_bridge.py
python3 -m unittest research/casas-alvero/test_degree20_seven_S1_root_cluster_bridge.py -v
\`\`\`

The checker verifies the first-order recurrence inputs (4)–(5), the coefficient \(b_{19}\bmod19\), and the binomial divisibility giving (2). The valuation deductions (6)–(14) are proved above and are not inferred from a finite-field search.

**Scope:** this improves the S1 Hensel bridge but does not eliminate S1, all seven-support profiles, degree 20, or the full Casas–Alvero conjecture.
