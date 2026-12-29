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

The repeated-root census is retained as an independent cross-check of the Hensel collision. It shows that if \(\bar F\) has a repeated root \(\rho\), then
\[
17\rho^{16}+1=0,\qquad \rho^{16}=10,\qquad C=-11\rho.
\]
On setting \(x=a/\rho, y=c/\rho, z=d/\rho, w=e/\rho\), the residual equations reduce to roots (or zero) of
\[
R(T)=10T^{17}+T-11,qquad y+z=2x,quad w=11+9x+8y.
\]
The exact degree-ten field census in degree20_seven_S1_repeated_root_census.py exhausts all 272 possible \((x,y)\) choices and finds only
\[
(x,y,z,w)=(10,10,10,10).
\]
Consequently the four corresponding displacements share the simple residue \(10\rho\), so Hensel uniqueness again gives \(u_3=u_{10}=u_{12}=u_{14}\). This independent repeated-root calculation is supplementary; the complete \(C\ne0\) exclusion by the centroid resultant is given below.

The intermediate root-cluster lemma alone is not enough to exclude S1: the residual analysis below is required to resolve both constant branches.

## Reproduction

Run:

\`\`\`sh
python3 research/casas-alvero/degree20_seven_S1_root_cluster_bridge.py
python3 -m unittest research/casas-alvero/test_degree20_seven_S1_root_cluster_bridge.py -v
\`\`\`

The checker verifies the first-order recurrence inputs (4)–(5), the coefficient \(b_{19}\bmod19\), and the binomial divisibility giving (2). The valuation deductions (6)–(14) are proved above and are not inferred from a finite-field search.

**Scope of this intermediate section:** the root-cluster lemma alone does not eliminate S1. The completed support-specific exclusion is proved in the following section; other support profiles and the full Casas–Alvero conjecture remain open.


## Completing the S1 support exclusion

The preceding root-cluster lemma leaves a residual constant \(C\). The new
checker, degree20_seven_S1_residual_exclusion.py, treats both cases \(C=0\)
and \(C\ne0\). It reconstructs the centroid Taylor polynomial through degree
two, checks the generic branch by exact resultants over \(\mathbb F_{19}\),
and checks the zero-constant branch in a Rabin-certified model of
\(\mathbb F_{19^8}\). Together with the exact two-value certificate
degree20_seven_S1_two_value_audit.py, this excludes \(S_1\).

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

Each scaled witness residue is either zero (the corresponding
characteristic-zero witness is exactly $1$) or a root of
$P_C(Z)=Z^{17}+Z+C$. If a witness is not exactly $1$, its
displacement is a root of $g$, hence its scaled reduction is a root
of $\\bar F$; conversely, a nonzero displacement cannot reduce to
zero because $P_C(0)=C\\ne0$.

We already know $a\\ne0$, so $a$ is a root. Equation (20) gives
\\[
c+d=2a.
\\]
Neither $c$ nor $d$ can be zero. If $c=0$, then $d=2a\\ne0$;
comparing $P_C(d)=P_C(a)=0$ gives $a^{16}=2$. The constant equation
then gives $e=12a$, and
\\[
P_C(e)/a=2\\cdot12^{17}+12-3=6\\ne0,
\\]
a contradiction. If $d=0$, the same comparison gives $c=2a$,
$a^{16}=2$, and $e=9a$, but
\\[
P_C(e)/a=2\\cdot9^{17}+9-3=2\\ne0.
\\]
The case $c=d=0$ contradicts $c+d=2a$. These exact modular
checks are asserted by c_d_zero_case_certificate in the residual
script. Thus $a,c,d$ are all nonzero roots, and the equations below
are justified. From (20),
\[
d=2a-c.
\]
Also \(a\ne0\), since \(P_C(0)=C\ne0\). Put \(x=c/a\) and \(t=a^{16}\).
Subtracting \(P_C(a)=0\) from \(P_C(c)=P_C(d)=0\) gives
\[
t(x^{17}-1)+(x-1)=0,\qquad
t((2-x)^{17}-1)+(1-x)=0.
\]
Adding these equations and using \(t\ne0\) yields
\[
Q(x)=x^{17}+(2-x)^{17}-2=0.
\tag{23}
\]
If \(x\ne1\), then \(D=x^{17}-1\ne0\) and
\[
t=\frac{1-x}{D}.
\]
Equation (22), together with \(C=-a^{17}-a\), gives
\[
\frac ea=t+10+8x.
\]
Set
\[
E=1-x+(10+8x)D,\qquad
N=(1-x)E^{17}+(E-(1-x))D^{17}-D^{18}.
\]
The equation \(P_C(e)=0\), after clearing \(D^{18}\), gives \(N(x)=0\).
For \(R=N\bmod Q\), the following exact identity holds in
\(\mathbb F_{19}[x]\):
\[
U(x)Q(x)+V(x)R(x)=(x-1)^2,
\tag{24}
\]
where coefficients are listed in ascending order:
\[
\begin{aligned}
U={}&(0,13,9,17,2,4,16,1,0,13,14,1,12),\\
V={}&(10,7,8,11,4,15,3,7,15,15,17,8,8,6).
\end{aligned}
\]
Thus \(Q(x)=N(x)=0\) forces \(x=1\). Consequently
\[
a=c=d.
\]
The derivative of \(P_C\) at \(a\) is nonzero. Indeed, if
\(17a^{16}+1=0\), then \(t=10\), whereas
\[
10\cdot9^{17}=18\ne2\pmod{19}.
\]
The constant equation gives $e=a(t-1)$ regardless of whether
the index-14 witness is exactly $1$. Split this point carefully:

- If $e\\ne0$, then $e$ is a root of $P_C$, so
  $t(t-1)^{17}=2$. For this branch, the exact resultant checks
  treat $b,f\\ne0$, then separately treat $b=0$ or $f=0$;
  if both are zero the quadratic form is $6a^2\\ne0$.
- If $e=0$, then $t=1$, and $P_C$ scales to $Z^{17}+Z-2$
  after division by $a$. The index-4 and index-15 witness residues
  $b/a,f/a$ are each either zero or roots of this polynomial. The
  checker encodes these alternatives by the ideal
  \\[
  (x(x^{17}+x-2), y(y^{17}+y-2), 6+8x^2+3x+y^2)
  \\]
  and verifies that its Groebner basis over $\\mathbb F_{19}$ is
  $\\{1\\}$.

In both branches $P_C'(a)\\ne0$: for $e=0$, it is $18$;
for $e\\ne0$, the equation $t(t-1)^{17}=2$ rules out $t=10$,
the only repeated-root value. Thus the simple-root Hensel
identification $U_3=U_{10}=U_{12}$ is valid in every case.Since \(a,c,d\) are roots of the same integral polynomial \(F\), and their
common residue is a simple root of \(\bar F\), Hensel uniqueness now proves
that their actual lifts coincide exactly. This is the step that allows the
linear centroid term to be controlled: after setting the actual
\(U_3=U_{10}=U_{12}\), its coefficient is divisible by 19 because
\(14+12+12=38\equiv0\pmod{19}\); the other three linear coefficients are
also divisible by 19.

It remains to show that the quadratic centroid residual cannot vanish.
After the exact equality \(a=c=d\), (19) becomes
\[
G_2=6a^2+8b^2+3ab+f^2+17ef.
\]
Using \(e=a(t-1)\), (25), and \(C=-a^{17}-a\), any hypothetical residue
solution would satisfy the following four polynomial equations over
\(\mathbb F_{19}\):
\[
\begin{aligned}
A(a)&=a^{16}(a^{16}-1)^{17}-2=0,\\
B(a,b)&=b^{17}+b-a^{17}-a=0,\\
D(a,f)&=f^{17}+f-a^{17}-a=0,\\
T(a,b,f)&=6a^2+8b^2+3ab+f^2
          +17a(a^{16}-1)f=0.
\end{aligned}
\tag{26}
\]
Eliminate \(f\), then \(b\):
\[
R_f(a,b)=\operatorname{Res}_f(D,T),\qquad
R_b(a)=\operatorname{Res}_b(B,R_f).
\]
The exact checker verifies
\[
\deg A=288,\quad
(\deg_aR_f,\deg_bR_f)=(306,34),\quad
\deg R_b=5202,
\]
and, crucially,
\[
\gcd_{\mathbb F_{19}[a]}(A,R_b)=1.
\tag{27}
\]
The resultant chain is a necessary condition for a common solution of
(26), so (27) proves that no such residue tuple exists.

Finally, this nonzero quadratic residue really is the leading term of
\(G\). The linear contribution has valuation at least \(1+1/16\), because
of the exact equality \(U_3=U_{10}=U_{12}\) and the coefficient sum
\(14+12+12\equiv0\). Terms of degree at least three have valuation at least
\(3/16\). A nonzero value of \(G_2\) has valuation exactly \(2/16\), so it
cannot be cancelled. This contradicts \(G=0\), excluding \(C\ne0\).

### The case \(C=0\)

Now \(\bar F(Z)=Z^{17}+Z=Z(Z^{16}+1)\). It is squarefree: its derivative
is 1 at zero and \(-16\) at every nonzero root. All 16 nonzero roots have
order 32, so they lie in \(\mathbb F_{19^8}\), since
\(32\mid19^8-1\). The checker certifies the displayed degree-eight
defining polynomial for this field by Rabin's irreducibility test and
constructs all 17 roots (including zero).

Exhausting the \(17^4=83,521\) possibilities for \((a,c,d,e)\) in this
root set, subject to (20) and (22) with \(C=0\), leaves just
\[
a=c=d=e=0.
\tag{28}
\]
All four actual witness shifts \(U_3,U_{10},U_{12},U_{14}\) are therefore
roots of the same integral polynomial \(F\) reducing to the simple root
zero. Hensel uniqueness proves that these four actual shifts are exactly
equal.

Substituting \(a=c=d=e\) in (19), and then reducing using (28), leaves
\[
G_2=8b^2+f^2.
\tag{29}
\]
The only pair of roots \(b,f\) of \(Z^{17}+Z\) satisfying (29) is
\((0,0)\). To see this, if exactly one is zero the other must be zero; if
both are nonzero, then \(b^{16}=f^{16}=-1\), so
\((f/b)^{16}=1\). But (29) gives \((f/b)^2=-8=11\), whence
\((f/b)^{16}=11^8=7\ne1\) in \(\mathbb F_{19}\), a contradiction.
The exact checker also exhausts all \(17^2=289\) pairs.

If \(G_2\ne0\), its valuation \(2/16\) is again strictly smaller than the
linear contribution (at least \(1+1/16\)) and every term of degree at least
three (at least \(3/16\)); this contradicts \(G=0\). Therefore \(b=f=0\)
as well. All six witness residues are zero. Since zero is a simple root of
\(\bar F\), Hensel uniqueness shows that all six actual witness shifts are
the same exact root of \(F\). Thus the six support witnesses take at most
two values together with the normalized order-one witness \(1\). The exact
two-value audit degree20_seven_S1_two_value_audit.py excludes every
nonempty \(\{1,x\}\) assignment (and separately the all-one assignment).
This contradiction excludes \(C=0\).

We have therefore excluded the complete support mask
\[
\boxed{S_1=(3,4,10,12,14,15,19)}
\]
in degree 20. The new executable audit is
degree20_seven_S1_residual_exclusion.py; the existing exact two-value
certificate is a separate necessary final input. Both are wired into the
Casas--Alvero workflow. This is a support-specific result only: the other
degree-20 support masks and the full Casas--Alvero conjecture remain open.

## Reproduction of the completed S1 exclusion

\`\`\`sh
python3 research/casas-alvero/degree20_seven_S1_root_cluster_bridge.py
python3 research/casas-alvero/degree20_seven_S1_residual_exclusion.py
python3 research/casas-alvero/degree20_seven_S1_two_value_audit.py
\`\`\`
