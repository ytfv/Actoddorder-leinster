# Rotational quotient reduction and two all-degree exclusions

**Scope.** This is an all-degree result for a structured stratum, not a proof of the unrestricted Casas–Alvero conjecture. It attacks a global algebraic obstruction that is independent of the degree-20 support searches. Every displayed reduction is exact in characteristic zero. The accompanying checker verifies the coefficient identity and the integer inequalities; the two exclusions below have direct proofs and do not depend on the checker.

## 1. The rotationally symmetric stratum

Let
\[
f(X)=X^sP(X^d),\qquad d\ge2,\quad 1\le s\le d,
\]
where \(P\in\mathbb C[Z]\) is monic of degree \(m\ge1\) and \(P(0)\ne0\). Put \(n=s+dm\), and write
\[
P(Z)=Z^m+c_1Z^{m-1}+\cdots+c_m,\qquad
P^\vee(U)=U^mP(U^{-1})=\sum_{h=0}^m c_hU^h
\]
with \(c_0=1\), \(c_m\ne0\). This is a centered rotationally symmetric subfamily: \(f(\zeta X)=\zeta^s f(X)\) for every \(\zeta^d=1\). We restrict to representations whose least positive exponent is \(s\le d\), so \(P(0)\ne0\). The case \(s=d\) is the residue-zero symmetry with a factor \(X^d\); the result does not cover every sparse polynomial with that symmetry when its least positive exponent is a larger multiple of \(d\).

Write the distinct nonzero roots of \(P\) as \(\beta_1,\ldots,\beta_q\), with multiplicities \(\mu_1,\ldots,\mu_q\). The nonzero roots of \(f\) are the \(d\)-th roots of the \(\beta_i\), each with multiplicity \(\mu_i\), and zero has multiplicity \(s\).

Fix a nonzero root \(\alpha\) of \(f\), with \(\alpha^d=\beta_i\). The root-difference generating polynomial is
\[
G_\alpha(T)=\prod_{\rho:\,f(\rho)=0}
(1+(\alpha-\rho)T)^{\operatorname{mult}_f(\rho)}.
\]
The product over the \(d\)-th roots of a single \(\beta_j\) is
\[
\prod_{\rho^d=\beta_j}(1+(\alpha-\rho)T)
=(1+\alpha T)^d-\beta_jT^d.
\]
The factor corresponding to \(\rho=\alpha\) is \(1\), so this formula is valid even for \(j=i\). Therefore
\[
\begin{aligned}
G_\alpha(T)
&=(1+\alpha T)^s
  \prod_{j=1}^q\big((1+\alpha T)^d-\beta_jT^d\big)^{\mu_j}\\
&=(1+\alpha T)^n
  P^\vee\!\left(\frac{T^d}{(1+\alpha T)^d}\right)\\
&=\sum_{h=0}^m c_hT^{dh}(1+\alpha T)^{n-dh}.
\end{aligned}
\]
For \(1\le\ell\le m\), define the degree-\(\ell\) polynomial
\[
H_\ell(Z)=
\sum_{h=0}^{\ell}
c_h\binom{n-dh}{d(\ell-h)}Z^{\ell-h}.
\]
Since \(f(\alpha+X)=X^nG_\alpha(X^{-1})\), the coefficient of \(T^{d\ell}\)
in \(G_\alpha\) is the Hasse derivative
\(D^{[n-d\ell]}f(\alpha)\). The preceding expansion gives the exact identity
\[
D^{[n-d\ell]}f(\alpha)=H_\ell(\alpha^d).
\tag{1}
\]

At zero,
\[
D^{[n-d\ell]}f(0)=c_\ell.
\]
Every derivative order \(k\) not among \(s,s+d,\ldots,s+(m-1)d\) has
\(D^{[k]}f(0)=0\). Hence the Casas–Alvero property for \(f\) is
equivalent to the following finite quotient condition:
\[
\boxed{\quad
c_\ell\ne0\ \Longrightarrow\
\gcd(P,H_\ell)\ne1
\quad(1\le\ell\le m).
\quad}
\tag{2}
\]
This formulation keeps the independent derivative witnesses independent: for each active \(\ell\), its common root may be a different root of \(P\). It does not impose a common marked witness.

## 2. All-degree exclusion when \(P\) has only one distinct root

**Proposition.** If \(P\) has only one distinct root, then \(f\) is not Casas–Alvero.

**Proof.** Write \(P(Z)=(Z-\beta)^m\), with \(\beta\ne0\). Then \(c_1=-m\beta\ne0\), so (2) applies at \(\ell=1\). We have
\[
H_1(Z)=\binom nd Z-m\beta.
\]
The only root of \(P\) is \(\beta\), and
\[
H_1(\beta)=\left(\binom nd-m\right)\beta\ne0.
\]
Indeed \(1\le d\le n-1\), so \(\binom nd\ge n=s+dm>m\). This contradicts (2). \(\square\)

## 3. All-degree exclusion when \(\deg P=2\)

**Proposition.** For \(d\ge2\), \(1\le s\le d\), and \(P(0)\ne0\), no polynomial \(f(X)=X^sP(X^d)\) with \(\deg P=2\) is Casas–Alvero.

**Proof.** Write
\[
P(Z)=(Z-\beta)(Z-\gamma),\qquad \beta\gamma\ne0.
\]
Set
\[
C=\binom nd,\qquad A=\binom n{2d},\qquad
B=\binom{n-d}{d}.
\]
Then
\[
H_1(Z)=CZ-(\beta+\gamma),\qquad
H_2(Z)=AZ^2-B(\beta+\gamma)Z+\beta\gamma.
\]
The \(\ell=2\) condition is always active because \(c_2=\beta\gamma\ne0\).

If \(\beta+\gamma=0\), then
\(H_2(\beta)=H_2(\gamma)=(A-1)\beta^2\ne0\), since
\(A=\binom ns>1\). So \(H_2\) shares no root with \(P\), a contradiction.

Suppose \(\beta+\gamma\ne0\). The \(\ell=1\) condition forces
\((\beta+\gamma)/C\) to be one of \(\beta,\gamma\). After swapping the labels and scaling \(Z\), take
\[
\beta=1,\qquad \gamma=C-1.
\]
The two possible common roots required by the \(\ell=2\) condition are therefore exactly \(1\) and \(C-1\). We show neither is a root of \(H_2\).

First,
\[
H_2(1)=A-BC+C-1<0,
\]
because \(A=\binom ns\le\binom nd=C\) (as \(s\le d\le n/2\)) and
\(B=\binom{s+d}{d}\ge d+1\ge3\).

For the other root, use the exact binomial identity
\[
A\binom{2d}{d}=CB.
\]
Also \(C=\binom{s+2d}{d}>\binom{2d}{d}\), so \(C-1\ge\binom{2d}{d}\). Consequently
\[
\begin{aligned}
H_2(C-1)
&=(C-1)\big(A(C-1)-BC+1\big)\\
&=(C-1)\left(
CB\left(\frac{C-1}{\binom{2d}{d}}-1\right)+1
\right)>0.
\end{aligned}
\]
Thus neither root of \(P\) is a root of \(H_2\), contradicting (2). \(\square\)

Together, Sections 2 and 3 show that any nontrivial Casas–Alvero polynomial in this rotationally symmetric subfamily must have
\[
\deg P\ge3
\quad\text{and}\quad
P\text{ has at least two distinct nonzero roots}.
\]

## 4. What this does not prove

This is not an unrestricted result. It leaves open:

1. the quotient systems (2) with \(\deg P\ge3\) and at least two distinct roots;
2. the generic centered case, where the gcd of the supported exponents is \(1\) and no nontrivial rotational symmetry is available;
3. any argument that would reduce an arbitrary counterexample to the rotationally symmetric subfamily.

In particular, the reduction does not assume the witnesses for different derivative orders coincide. Any extension must preserve that freedom. A tempting but invalid shortcut is to use only the \(\ell=1\) equation to claim that its witness is a root of maximum modulus: the equation instead identifies a particular root at the weighted centroid divided by \(\binom nd\), and other roots can have larger modulus.

## 5. Reproduction

Run the command:
    python3 research/casas-alvero/rotational_quotient_certificate.py

The script checks the exact root-difference coefficient identity in a collection of integer-root quotient examples and verifies the binomial inequalities used in the two propositions over a broad finite parameter range. The proofs above are elementary symbolic arguments; the finite checker is a reproducibility aid, not a substitute for them.


## 6. Geometric strengthening from the all-degree interior-root theorem

The shared research branch also establishes that every nontrivial characteristic-zero Casas–Alvero polynomial has at least two distinct root labels in the relative interior of its root convex hull; see the file `at_least_two_interior_root_labels.md`. Combining that theorem with the rotational symmetry gives a stronger necessary condition in the present stratum.

**Corollary.** If \(f(X)=X^sP(X^d)\), \(d\ge2\), \(s\ge1\), and \(P(0)\ne0\) were a nontrivial CA polynomial, then at least \(d\) nonzero root labels of \(f\) would lie in the relative interior of its convex hull. In particular, at least one complete nonzero \(d\)-th-root orbit would be strictly interior.

**Proof.** The root set is invariant under multiplication by every \(d\)-th root of unity. It contains zero and at least one nonzero full orbit. For \(d\ge3\), that orbit is a regular \(d\)-gon around zero, so zero belongs to the relative interior of the root hull. For \(d=2\), the set is centrally symmetric and contains a pair \(\{\alpha,-\alpha\}\), so zero again lies in the relative interior of its affine hull. Thus zero is one interior root label. The cited all-degree theorem supplies a second interior label \(\rho\ne0\). Rotational invariance of the convex hull implies that all \(d\) distinct labels \(\zeta\rho\), \(\zeta^d=1\), are interior labels as well. \(\square\)

A useful immediate exclusion is that **the roots of \(P\) cannot all have the same modulus**. If they did, every nonzero root of \(f\) would lie on one circle centered at zero. Each such point is an extreme point of the convex hull of the root set: its tangent line to that circle is a supporting line meeting the circle only at that point. The origin would then be the only interior root label, contradicting the corollary.

This is a genuine all-degree geometric restriction, but not an exclusion of the remaining quotient systems: they may have root orbits at different radii, with at least one nonzero root orbit in the relative interior of the full root hull. It also relies on the separate all-degree interior-root theorem in the shared branch, not on the quotient calculation alone.

## 7. Remaining unrestricted gap

The rotational quotient problem remains open for \(\deg P\ge3\) with at least two distinct nonzero roots, different root moduli, and at least one nonzero root orbit in the relative interior of the full root hull. The generic centered case, where the gcd of the supported exponents is \(1\), is untouched. No reduction of an arbitrary counterexample to this rotationally symmetric subfamily is claimed.

In particular, the quotient reduction does not assume the witnesses for different derivative orders coincide. Any extension must preserve that freedom. A tempting but invalid shortcut is to use only the \(\ell=1\) equation to claim that its witness is a root of maximum modulus: it identifies a particular quotient root at the weighted centroid divided by \(\binom nd\), and other quotient roots can have larger modulus.
