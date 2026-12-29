# Degree 20, S1: a common local root factor and the 19-adic cluster radius

**Status:** support-specific degree-20 exclusion for \(S_1=(3,4,10,12,14,15,19)\), conditional only on the standard algebraization of a hypothetical complex solution and the p-adic normalization proved below. The common integral root factor, both residual-constant branches, the first two centroid Taylor terms, and the final two-value contradiction now have executable exact-arithmetic certificates. This does **not** settle the other degree-20 support profiles or the full Casas–Alvero conjecture.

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

The repeated-root case is not merely a cross-check. Its exact first-order census gives \(a=c=d=e=10\rho\) over \(\mathbb F_{19^{10}}\), so Hensel uniqueness identifies \(U_3=U_{10}=U_{12}=U_{14}\). The same verifier also checks the remaining second-order equation for all 289 zero-or-root choices of the other two witness residues and finds no solution. This supplies a separate exclusion of the repeated-root branch, including the cases in which either of those two witnesses is exactly 1. Full details are given in the repeated-root Python audit and in the completed \(C\ne0\) analysis below.

The intermediate root-cluster lemma alone is not enough to exclude S1: the residual analysis below is required to resolve both constant branches.

## Reproduction

Run:

\`\`\`sh
python3 research/casas-alvero/degree20_seven_S1_root_cluster_bridge.py
python3 -m unittest research/casas-alvero/test_degree20_seven_S1_root_cluster_bridge.py -v
\`\`\`

The checker verifies the first-order recurrence inputs (4)–(5), the coefficient \(b_{19}\bmod19\), and the binomial divisibility giving (2). The valuation deductions (6)–(14) are proved above and are not inferred from a finite-field search.

**Scope of this intermediate section:** the root-cluster lemma constructs the common integral factor and identifies the residual forms. The later audit closes the nonzero-constant branch, but the zero-constant exact-zero lift remains open.


## Completing the S1 support exclusion

The preceding root-cluster lemma leaves a residual constant \(C\). The
checker degree20_seven_S1_residual_exclusion.py reconstructs the centroid
Taylor polynomial through degree two and verifies exact resultant
certificates for \(C\ne0\). For \(C=0\), it exhausts the finite residue
possibilities in a Rabin-certified model of \(\mathbb F_{19^8}\), but the
exact-zero/high-valuation lift issue described below is not yet resolved.

### The normalized local chart follows from any hypothetical solution

It is enough to work with an algebraic solution. The coefficient and witness
equations are polynomial equations over \(\mathbb Q\); exact support is
enforced by adjoining inverse variables for the required nonzero
coefficients. A complex solution makes this system proper, so the weak
Nullstellensatz supplies a solution over \(\overline{\mathbb Q}\). Embed its
number field in \(\overline{\mathbb Q}_{19}\) and complete.

Translate the root of the order-19 Hasse derivative to zero. The
Casas--Alvero condition makes zero a root of \(f\), so in the binomial
coordinates above \(b_1=b_{20}=0\). Choose a nonzero root \(\rho\) of minimum
19-adic valuation and replace \(f(X)\) by \(\rho^{-20}f(\rho X)\). All roots
and all witnesses are then integral, and \(1\) is a root.

The order-one witness \(\theta_{19}\) is nonzero because \(b_{19}\ne0\).
It is integral. If it reduced to zero, the recurrence
\[
b_{19}=-\sum_{j<19}\binom{19}{j}b_j\theta_{19}^{19-j}
\]
would put \(b_{19}\) in the maximal ideal: the \(j=0\) term has positive
valuation and every \(1\le j\le18\) binomial coefficient is divisible by
19. Every other nonleading coefficient of \(f\) is also in the maximal
ideal, since \(\binom{20}{m}\) is divisible by 19 for
\(m=3,4,10,12,14,15\). The reduction would be \(X^{20}\), contradicting
that \(1\) is a root. Hence \(\theta_{19}\) is a unit. A further scaling by
this unit normalizes \(\theta_{19}=1\) without losing integrality. This
justifies the local hypotheses used above for any hypothetical polynomial
with this exact support.

### Shared centroid expansion

Let \(U_m=\theta_m-1\), and let
\[
G(U_3,U_4,U_{10},U_{12},U_{14},U_{15})=\frac{f(1)}{19}.
\]
The exact recurrence makes \(G\) a polynomial over \(\mathbb Z_{19}\).
The new checker reconstructs it through total degree two and verifies
\[
G_1=14a+12c+12d
\tag{18}
\]
and
\[
\begin{aligned}
G_2={}&14a^2+8b^2+3ab+c^2+11ac+16ad\\
     &+2cd+f^2+17ef,
\end{aligned}
\tag{19}
\]
where \((a,b,c,d,e,f)\) are in support order
\((U_3,U_4,U_{10},U_{12},U_{14},U_{15})\), and the displayed homogeneous
forms are reduced modulo 19. The constant term of \(G\) is exactly zero.
Since \(f(1)=0\), after writing \(U_m=\pi x_m\) with
\(\pi^{16}=19\), equation (18) gives
\[
14a+12c+12d=0
\tag{20}
\]
for the residue coordinates.

The root factor gives, in both residual cases,
\[
\bar F(Z)=Z^{17}+Z+C.
\tag{21}
\]
The coefficient of \(Z\) is exactly 1 modulo 19, as proved above. Its
constant term is
\[
C=10a+17c+9d+18e.
\tag{22}
\]
These two linear equations are the only first-order constraints used below;
no truncated support-index derivative equation is added as an independent
condition.

### The case \(C\ne0\)

The zero-\(a\) argument above gives \(a\ne0\). Every nonzero scaled witness
coordinate is a root of \(P_C(T)=T^{17}+T+C\); a coordinate equal to zero
corresponds to a witness exactly equal to \(1\), and must be treated
separately. If \(c=0\), equation (20) gives \(d=2a\); if \(d=0\), it gives
\(c=2a\). In either case \(a\) and \(2a\) are nonzero roots of \(P_C\), so
\[
(2^{17}-1)a^{16}+1=0,\qquad a^{16}=2.
\]
It follows that \(P_C'(2a)=17(2a)^{16}+1=0\): the residual polynomial has a
repeated root. The repeated-root branch is excluded below, so in the
squarefree branch we may assume \(c,d\ne0\).

Put \(x=c/a\) and \(t=a^{16}\). Subtracting \(P_C(a)=0\) from
\(P_C(c)=P_C(d)=0\), with \(d=2a-c\), gives
\[
t(x^{17}-1)+(x-1)=0,\qquad
t((2-x)^{17}-1)+(1-x)=0.
\]
Adding these equations yields
\[
Q(x)=x^{17}+(2-x)^{17}-2=0.
\tag{23}
\]

**Subcase \(e\ne0\).** Then \(e\) is also a root of \(P_C\). From (22) and
\(C=-a^{17}-a\),
\[
\frac ea=t+10+8x.
\]
For \(x\ne1\), the first root equation gives \(D=x^{17}-1\ne0\) and
\(t=(1-x)/D\). Set
\[
E=1-x+(10+8x)D,\qquad
N=(1-x)E^{17}+(E-(1-x))D^{17}-D^{18}.
\]
The equation \(P_C(e)=0\), after clearing \(D^{18}\), gives \(N(x)=0\).
The exact Euclidean certificate over \(\mathbb F_{19}\) in the checker
verifies
\[
\gcd\bigl(Q,N\bmod Q\bigr)=(x-1)^2.
\tag{24}
\]
Thus \(Q(x)=N(x)=0\) forces \(x=1\). Consequently
\[
a=c=d.
\]
The equation for \(e\) becomes \(e=a(t-1)\), and \(P_C(e)=0\) gives
\[
t(t-1)^{17}=2.
\tag{25}
\]
The derivative at \(a\) is nonzero: if \(17t+1=0\), then \(t=10\), but
\(10\cdot9^{17}=18\ne2\pmod{19}\). Since \(a,c,d\) are roots of the same
integral polynomial \(F\) and reduce to a simple root, Hensel uniqueness
identifies the exact lifts \(U_3=U_{10}=U_{12}\).

After this equality, the quadratic centroid form (19) is
\[
T=6a^2+8b^2+3ab+f^2+17a(t-1)f.
\tag{26}
\]
Let
\[
A(a)=a^{16}(a^{16}-1)^{17}-2,\quad
B(a,b)=b^{17}+b-a^{17}-a,\quad
D_f(a,f)=f^{17}+f-a^{17}-a.
\]
The common-root condition and (25) give \(A=B=D_f=0\) whenever the
corresponding witness coordinate is nonzero. The audit treats all four
possibilities for \(b,f\), rather than silently assuming they are nonzero.

When \(b,f\ne0\), it forms
\[
R_f=\operatorname{Res}_f(D_f,T),\qquad
R_b=\operatorname{Res}_b(B,R_f)
\]
and checks exactly that \(\gcd(A,R_b)=1\) in
\(\mathbb F_{19}[a]\). The recorded degrees are
\[
\deg A=288,\quad
(\deg_aR_f,\deg_bR_f)=(306,34),\quad
\deg R_b=5202.
\]
When \(b=0,f\ne0\), it checks
\[
\gcd\!\left(A,\operatorname{Res}_f(D_f,T|_{b=0})\right)=1.
\]
When \(f=0,b\ne0\), it checks
\[
\gcd\!\left(A,\operatorname{Res}_b(B,T|_{f=0})\right)=1.
\]
If \(b=f=0\), then \(T=6a^2\ne0\). These exact resultant assertions are
all performed by degree20_seven_S1_residual_exclusion.py. Hence the
\(e\ne0\) subcase is excluded for every zero/nonzero pattern of \(b,f\).

**Subcase \(e=0\).** Now (22) reads \(C=9a+8c\), so \(P_C(a)=0\) gives
\(t=-10-8x\). Since \(c,d\ne0\), their root equations imply
\[
Q(x)=0,\qquad
(-10-8x)(x^{17}-1)+(x-1)=0.
\]
The exact gcd of these two polynomials in \(\mathbb F_{19}[x]\) is \(x-1\).
Thus \(x=1\), \(t=1\), and \(a=c=d\). In particular \(C=-2a\), and
\[
P_C(aX)=a(X^{17}+X-2).
\]
Again \(a\) is a simple residual root, so Hensel uniqueness gives
\(U_3=U_{10}=U_{12}\).

Set \(X=b/a\) and \(Y=f/a\). Each is either zero or a root of
\(P_0(T)=T^{17}+T-2\). With \(e=0\), the quadratic form (19), divided by
\(a^2\), is
\[
H_0(X,Y)=6+8X^2+3X+Y^2.
\]
The exact Gröbner basis over \(\mathbb F_{19}\) of
\[
\left\langle XP_0(X),\;YP_0(Y),\;H_0(X,Y)\right\rangle
\]
is \(\{1\}\). This treats zero as well as nonzero values of both \(b\) and
\(f\), and excludes the \(e=0\) subcase.

**Repeated-root subcase.** The independent algebraic-closure census in
degree20_seven_S1_repeated_root_census.py treats zero coordinates
explicitly. If \(\bar F\) has a repeated root \(\rho\), then
\[
\rho^{16}=10,\qquad C=-11\rho.
\]
After setting \(x=a/\rho,\ y=c/\rho,\ z=d/\rho,\ w=e/\rho\), every
nonzero coordinate is a root of \(R(T)=10T^{17}+T-11\), while \(y,z,w\)
may also be zero. The equations become
\[
y+z=2x,\qquad w=11+9x+8y.
\]
All roots of \(R\) lie in \(\mathbb F_{19^{10}}\). The script splits its
squarefree part and checks all \(16\cdot17=272\) possible \((x,y)\);
the only compatible tuple is
\[
(x,y,z,w)=(10,10,10,10).
\]
Hence \(a=c=d=e=10\rho\), which is a simple root of \(\bar F\), and
Hensel uniqueness identifies the four corresponding actual lifts.

For this tuple \(a^{16}=2\), \(C=16a\). The remaining normalized
coordinates \(X=b/a,\ Y=f/a\) are each zero or roots of
\(Q_0(T)=2T^{17}+T+16\), and
\[
G_2/a^2=6+3X+8X^2+Y^2+17Y.
\]
The same script checks all \(17^2=289\) pairs in
\(\mathbb F_{19^{10}}\) and finds no zero. This excludes the repeated-root
subcase, including \(b=0\) and \(f=0\).

Combining the repeated-root, \(e\ne0\), and \(e=0\) subcases excludes
\(C\ne0\). The leading-term argument is valid because the exact equality
\(U_3=U_{10}=U_{12}\) makes the linear contribution divisible by \(19\);
it has valuation at least \(1+1/16\), while a nonzero \(G_2\) has valuation
\(2/16\), and all terms of degree at least three have valuation at least
\(3/16\). Thus \(G=0\) is impossible.

### The case \(C=0\)

Here \(\bar F(Z)=Z^{17}+Z=Z(Z^{16}+1)\), which is squarefree. Its
17 roots, including zero, lie in \(\mathbb F_{19^8}\); the exact checker
certifies the degree-eight field by Rabin's criterion and constructs all
17 roots.

Exhausting the \(17^4=83,521\) possibilities for the residue coordinates
\((a,c,d,e)\), subject to (20) and (22) with \(C=0\), leaves only
\[
a=c=d=e=0.
\tag{28}
\]
The interpretation of (28) needs care. Each corresponding actual witness
displacement is either exactly zero (the witness is exactly \(1\)), or is a
nonzero root of the common integral factor \(F\) reducing to zero. There is
at most one such nonzero root, since at least sixteen of the seventeen
roots of \(g\) have valuation exactly \(1/16\). Denote the possible
exceptional root by \(\Delta\). Thus
\[
U_3,U_{10},U_{12},U_{14}\in\{0,\Delta\},
\]
but they are not automatically all equal: Hensel uniqueness identifies
the nonzero lifts with one another, not an exact zero displacement with
a root of \(F\) whose constant term is merely divisible by the maximal
ideal.

At the residue level, substituting (28) into the quadratic centroid form
gives
\[
G_2=8b^2+f^2.
\tag{29}
\]
The finite-field check shows that among the roots of \(Z^{17}+Z\), the
only pair satisfying (29) is \((b,f)=(0,0)\). Indeed, if exactly one is
zero then the other is zero; if both are nonzero, then
\(b^{16}=f^{16}=-1\), while (29) gives \((f/b)^2=11\), hence
\((f/b)^{16}=11^8=7\ne1\). The executable audit also exhausts all
\(17^2=289\) pairs.

However, this does **not yet prove** that (29) must vanish. The previous
version of this argument claimed that all four actual shifts in (28) are
roots of \(F\) and hence exactly equal. That assertion is false when one
of the corresponding witnesses is exactly \(1\): its displacement is
zero, and zero need not be an actual root of \(F\). In a mixed
zero/\(\Delta\) chart, the linear part \(G_1\) can therefore contribute
before, or at the same valuation as, the quadratic term \(G_2\).

The exceptional nonzero root has actual displacement \(\Delta\), and its
scaled root in \(F\) is \(Z_\Delta=\Delta/\pi\). Put
\(s=v_\pi(Z_\Delta)>0\), and write \(Z_\Delta=\pi^s\eta\) with
\(\eta\) a unit. The valuation cases \(s\ne1\) reduce to the two-value
configuration and are therefore excluded by the exact two-value audit.
The possibility that the unique zero-residue root is exactly \(\Delta=0\)
is separate: then every support displacement with zero residue is exactly
zero, and the leading centroid equation is \(8B^2+F^2=0\). The root-of-unity
argument below forces \(B=F=0\), so all support witnesses equal \(1\), which
is also excluded by the two-value certificate.

If \(0<s<1\), the linear centroid term from the high displacements has
valuation \(1+s<2\), with coefficient
\(\beta=14\epsilon_a+12\epsilon_c+12\epsilon_d\). If \(\beta\ne0\),
it is the unique lowest-order term, impossible. If \(\beta=0\), the
order-\(\pi^2\) centroid equation is
\[
8B^2+F^2=0.
\]
If exactly one of \(B,F\) is zero this is impossible; if both are nonzero,
then \((F/B)^2=11\), contradicting \((F/B)^{16}=1\) because
\(11^8=7\ne1\). Thus \(B=F=0\), and all support witnesses lie in
\(\{1,1+\Delta\}\), excluded by the two-value certificate.

If \(s>1\), the order-\(\pi\) term of the root equation
\(F(Z_\Delta)=0\) and the order-\(\pi^2\) term of the centroid equation
give respectively
\[
15B^2+7F^2=0,\qquad 8B^2+F^2=0.
\]
The determinant \(15-7\cdot8=-41=16\) is nonzero modulo 19, so
\(B=F=0\) again, reducing to the excluded two-value configuration.
Consequently only \(s=1\), equivalently
\[
\Delta=\pi^2\eta,\qquad \eta\in k^\times,
\]
requires a genuinely mixed lift analysis.

The first boundary requiring a genuine mixed lift is
\[
\Delta=\pi^2\eta,\qquad \eta\in k^\times,
\]
where \(k\) is the residue field. Let \(B,F\in k\) be the residues of
\(U_4/\pi,U_{15}/\pi\). Each is either zero or a root of
\(T^{17}+T\), so a nonzero one has sixteenth power \(-1\).
Write
\[
\epsilon=(\epsilon_a,\epsilon_c,\epsilon_d,\epsilon_e)\in\{0,1\}^4
\]
for the pattern \(U_3,U_{10},U_{12},U_{14}\in\{0,\Delta\}\), and set
\[
\alpha=10\epsilon_a+17\epsilon_c+9\epsilon_d+18\epsilon_e,\qquad
\beta=14\epsilon_a+12\epsilon_c+12\epsilon_d
\quad\pmod {19}.
\]
The recurrence for \(h_2/19\), independently recomputed through total
degree two by the C-zero mixed-lift checker, gives the
leading residual-root and centroid equations
\[
(1+\alpha)\eta+15B^2+7F^2=0,\qquad
\beta\eta+8B^2+F^2=0.
\tag{30}
\]
Eliminating \(\eta\) yields
\[
\bigl(15\beta-8(1+\alpha)\bigr)B^2+
\bigl(7\beta-(1+\alpha)\bigr)F^2=0.
\tag{31}
\]

The checker classifies the zero/nonzero patterns as follows. When
\(\beta=0\), the centroid equation forces \(F^2/B^2=-8=11\) if both
\(B,F\) are nonzero. But then \((F/B)^{16}=11^8=7\ne1\), impossible.
If exactly one is zero, the centroid equation is also impossible. If
\(B=F=0\), the first equation requires \(1+\alpha=0\); among the four
\(\beta=0\) masks, this occurs only for
\(\epsilon=(0,0,0,1)\). That chart has every support witness in
\(\{1,1+\Delta\}\), and is excluded by the existing exact two-value
certificate.

For \(\beta\ne0\), the case \(B=0,F\ne0\) has no solution. The case
\(B=F=0\) is impossible because \(\eta\ne0\) and the centroid equation
would give \(\beta\eta=0\). Exactly four nontrivial leading charts survive:
\[
\begin{array}{c|c|c|c}
\epsilon & (F/B)^2 & \eta/B^2 & \text{nonzero high displacements}\\
\hline
(1,0,0,0)&1&17&U_3\\
(0,1,1,0)&1&2&U_{10},U_{12}\\
(1,1,0,1)&-1&-1&U_3,U_{10},U_{14}\\
(0,1,1,1)&0&6&U_{10},U_{12},U_{14}
\end{array}
\tag{32}
\]
The first three have \(B,F\ne0\); the fourth has \(F=0,B\ne0\).
The exhaustive check also verifies there is no \(B=0,F\ne0\) chart.
These are leading-order possibilities, not solutions of the original
polynomial equations: terms of higher \(\pi\)-adic order have not yet
been imposed. The present computation is specifically the
\(v_\pi(\Delta)=2\) boundary and does not claim to handle every possible
higher valuation of \(\Delta\).


**Update (29 December 2026):** the remaining valuation-two mixed charts are
now excluded by [the exact higher-lift audit](degree20_seven_S1_C0_higher_lift_audit.md).
It reconstructs \(G=f(1)/19\) and \(H_2,\ldots,H_5\) from the triangular
recurrence through degree four, then checks the corrected root and centroid
equations in all four charts. Charts 1--3 fail at order \(\pi^3\). Chart 4
is split into \(U_{15}=0\) (exact centre) and \(U_{15}=\Delta\) (exceptional
root); their order-\(\pi^4\) centroid coefficients are respectively
\(B^4\) and \(12B^4\), both nonzero.

The earlier valuation comparisons already exclude \(s\ne1\), and the
\(\Delta=0\) case reduces to the exact two-value configuration. Hence the
\(C=0\) branch is closed under the root-cluster and two-value hypotheses
recorded above. The older leading-chart census remains the source of the
four candidate masks; the new higher-lift audit supplies the missing
characteristic-zero contradiction in each one.


The current conditional conclusion is now stronger:

- The \(C\ne0\) branch is excluded by the exact finite-field, resultant,
  repeated-root, and Groebner certificates described above, including all
  centre/non-centre patterns.
- The \(C=0\) residue census forces \(a=c=d=e=0\). The earlier valuation
  comparison reduces this to four valuation-two mixed charts, all of which
  are now excluded by
  [degree20_seven_S1_C0_higher_lift_audit.py](degree20_seven_S1_C0_higher_lift_audit.py).
  Both possible lifts of the zero \(F\)-residue in chart 4 are treated.
- Therefore the S1 seven-support profile
  \(S_1=(3,4,10,12,14,15,19)\) is excluded, conditional on the common
  root-factor construction, valuation reductions, and exact two-value
  certificate. Other degree-20 support profiles and the unrestricted
  Casas--Alvero conjecture remain open.

The residual-exclusion verifier certifies the finite-field resultants,
Groebner calculations, repeated-root census, and first-residue equations.
The separate higher-lift audit resolves the zero-residue/exceptional-root
ambiguity in the (C=0) valuation-two charts, including both possible lifts
of the index-15 witness. Together these close both residual-constant
branches under the root-cluster and valuation hypotheses stated above.

## Reproduction of the current residual audits

\`\`\`sh
python3 research/casas-alvero/degree20_seven_S1_root_cluster_bridge.py
python3 research/casas-alvero/degree20_seven_S1_repeated_root_census.py
python3 research/casas-alvero/degree20_seven_S1_residual_exclusion.py
python3 research/casas-alvero/degree20_seven_S1_C0_higher_lift_audit.py
python3 -m unittest discover -s research/casas-alvero -p "test_degree20_seven_S1_C0_higher_lift_audit.py" -v
python3 research/casas-alvero/degree20_seven_S1_two_value_audit.py
\`\`\`
