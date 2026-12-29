# No nontrivial Casas–Alvero polynomial has three distinct roots

**Theorem.** Let \(f\in\mathbb C[X]\) be a nontrivial monic Casas–Alvero polynomial of degree \(n\ge2\). Then \(f\) has at least four distinct roots.

Here “nontrivial” means that \(f\) is not a power of a single linear factor.

## 1. One or two distinct roots

One distinct root gives exactly a power of a linear factor.

Suppose there are two distinct roots \(u,v\), of positive multiplicities \(m_1,m_2\). The Hasse derivative of order \(n-1\) is
\[
f^{[n-1]}(X)=nX+c_{n-1},
\]
whose unique root is the multiplicity-weighted centroid
\[
\gamma=\frac{m_1u+m_2v}{m_1+m_2}.
\]
The Casas–Alvero condition says that this centroid is a root of \(f\). But it is a strict convex combination of two distinct complex points with positive real weights, so it is neither \(u\) nor \(v\). Contradiction.

## 2. Three distinct roots

Assume the three distinct roots are \(0,1,\beta\), with multiplicities \(a,b,c\in\mathbb Z_{>0}\), respectively. This normalization is legitimate: the order-\((n-1)\) Hasse condition makes the centroid a root, translate it to zero, and scale one of the other roots to one.

The centroid equation is
\[
b+c\beta=0,
\qquad \beta=-\frac bc.
\]
Thus all three normalized roots are rational, with the third strictly negative.

For any root \(r\) of multiplicity \(m_r\), write
\[
f(r+T)=T^{m_r}\prod_{s\ne r}(T+r-s)^{m_s}.
\]
The order-\((n-2)\) Hasse derivative evaluated at \(r\) is the coefficient of \(T^{n-2}\). If the multiset \(\Delta_r\) consists of the differences \(r-s\), with each difference repeated according to the multiplicity of \(s\), this coefficient is precisely
\[
f^{[n-2]}(r)=e_2(\Delta_r),
\]
the second elementary symmetric function of those differences.

For \(m\) copies of \(x\) and \(q\) copies of \(y\), that function is
\[
E_2(m,q;x,y)
=\binom m2x^2+\binom q2y^2+mqxy.
\]

Applying this at each of the three roots gives exact values.

At the centroid root \(0\), the differences are \(b\) copies of \(-1\) and \(c\) copies of \(b/c\):
\[
f^{[n-2]}(0)
=E_2\!\left(b,c;-1,\frac bc\right)
=-\frac{b(b+c)}{2c}<0.
\]

At the root \(1\), the differences are \(a\) copies of \(1\) and \(c\) copies of \((b+c)/c\):
\[
f^{[n-2]}(1)
=\frac{a(a-1)}2
+\frac{(c-1)(b+c)^2}{2c}
+a(b+c)>0.
\]

At the root \(\beta=-b/c\), the differences are \(a\) copies of \(-b/c\) and \(b\) copies of \(-(b+c)/c\):
\[
f^{[n-2]}(\beta)
=\frac{a(a-1)b^2}{2c^2}
+\frac{b(b-1)(b+c)^2}{2c^2}
+\frac{ab^2(b+c)}{c^2}>0.
\]

All three evaluations are nonzero. Therefore \(f^{[n-2]}\) has no common root with \(f\), contradicting the Casas–Alvero condition. This proves the theorem.

The argument is characteristic-zero and does not use any \(p\)-adic transfer, multiplicity bound, or computer-assisted conjecture. The only arithmetic certificate needed is rational algebra and positivity for positive integer multiplicities.

## 3. Formal arithmetic certificate

The file ThreeRootObstruction.lean records the three exact \(E_2\) identities and proves their nonvanishing for positive rational multiplicities using Lean's kernel-checked arithmetic tactics. The Lean file formalizes the scalar arithmetic core; the short bridge from the Hasse derivative coefficient to \(e_2(\Delta_r)\), and the affine normalization, are given explicitly above rather than hidden behind the computation.

## Consequence for the research frontier

Any nontrivial characteristic-zero counterexample must have at least four distinct roots. This removes the two- and three-root strata outright, independently of the degree-20 residue arguments. It does not bound the number of roots from above and does not solve the Casas–Alvero conjecture.
