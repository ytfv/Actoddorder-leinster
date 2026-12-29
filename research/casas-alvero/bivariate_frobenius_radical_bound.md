# Bivariate Frobenius-radical bound for general degrees modulo p

**Status:** Derived general theorem; independent audit pending. Structural restriction, not a full solution.

Let \(n=mp+u\), \(m\ge1\), \(1\le u<p\), \(p\) prime. Over an algebraically closed field of characteristic \(p\), the Hasse-CA Lucas support lemma gives
\[
F=H(X,X^p),\qquad H\in K[X,Y],\quad \deg_X H\le u,\quad\deg_Y H=m.
\]
Remove all irreducible factors depending only on \(Y\) (they give root blocks of weight at least \(p\) after substitution), with all multiplicities, writing \(H=Q(Y)H_0\). Let \(m_0=\deg_YH_0\), and \(J=\prod_i P_i\) be the radical of \(H_0\), the product of its distinct irreducible factors. Every \(P_i\) has positive \(X\)-degree, each exponent in \(H_0\) is at most \(u\), so
\[
d=\deg_YJ\ge\lceil m_0/u\rceil,\qquad a=\deg_XJ\le u.
\]

If \(m_0>0\), at least one \(P_i\) also has positive \(Y\)-degree. Such a factor is primitive over \(K[X]\), hence irreducible in \(K(X)[Y]\) by Gauss, where different primitive factors remain nonassociate. Its \(X\)-derivative is nonzero since \(0<\deg_XP_i<p\). It cannot divide that derivative in \(K(X)[Y]\), because primitive divisibility would also hold in \(K[X,Y]\), contradicting lower \(X\)-degree. Modulo \(P_i\), \(J_X=P_{i,X}\prod_{j\ne i}P_j\), so \(J\) and \(J_X\) are coprime in \(K(X)[Y]\); factors depending only on \(X\) are units there.

The \(Y\)-resultant \(R=\operatorname{Res}_Y(J,J_X)\in K[X]\) is therefore nonzero. The Sylvester adjugate gives polynomials \(U,V\in K[X,Y]\) with \(UJ+VJ_X=R\). Since \(\deg_YJ_X\le d,\deg_XJ_X\le a-1\),
\[
\deg R\le d(2a-1).
\]
Now put \(G=J(X,X^p)\). The exponent blocks cannot cancel as \(a<p\), so \(\deg G\ge pd\), and \(G'=J_X(X,X^p)\). Every root of \(G\) of multiplicity \(b\) contributes a factor \((X-\alpha)^{b-1}\) to \(R(X)\) by the substituted resultant identity, even if the derivative vanishes to higher order. Thus the distinct root count of \(F\), which includes that of \(G\), satisfies
\[
r_F\ge\deg G-\deg R\ge d(p-2a+1).
\]
In particular for \(p\ge2u-1\),
\[
\boxed{r_F\ge\left\lceil m_0/u\right\rceil(p-2u+1).}
\]
If an original characteristic-zero profile has fewer than \(p-2u+1\) labels, its normalized residue polynomial must have \(m_0=0\) and hence factor as \(A(X)Q(X^p)\), \(\deg A=u,\deg Q=m\). This obtains a Frobenius factorization even when \(p\le n/2\).

## Special case u=1

Here \(H=X A(Y)+B(Y)\) and ordinary derivative \(F'=A(X^p)\). The required common root \(\alpha\) of \(F,F'\) forces \(A(\alpha^p)=B(\alpha^p)=0\). Thus there is a nonconstant common \(Y\)-factor for every \(n\equiv1\pmod p\). Removing the full gcd \(D\) of the two coefficients leaves \(X A_0(X^p)+B_0(X^p)\), which is squarefree because its derivative is \(A_0(X^p)\) and \(\gcd(A_0,B_0)=1\).

For \(n=2p+1\), odd \(p\), translate the highest linear Hasse witness to zero. Write \(F=X A(X^p)+B(X^p)\), \(A=Y^2+aY+c,\ B=bY\). If \(b\ne0\), the derivative common root forces \(c=0\), so \(F=X^p(X^{p+1}+aX+b)\). But \(H_pF=X(2X^p+a)+b\); a common root must be nonzero, and subtracting the bracket from this Hasse expression gives \(X^{p+1}=0\), contradiction. Consequently \(b=0\). The \(H_{p+1}\) witness satisfies \(2X^p+a=0\); if \(a=0\), nonmonomial \(F=X(X^{2p}+c)\) has weights \(1,p,p\). If \(a\ne0\), the witness is nonzero and implies \(c=a^2/4\), giving \(F=X(X^p+a/2)^2\), weights \(1,2p\). For \(p=2\), the same argument forces \(b=0\) because the actual Lucas support contains no terms with exponent \(p\) or \(p+1\); it also forces \(a=0\). In any case every nonmonomial model has a singleton block, so a characteristic-zero profile must have a simple root.

Do not assert that \(B=0\) also for all \(m\): exact checks already exhibit nonzero \(B\) for \(m=3\) in small characteristics (e.g. \(p=5,\ A=Y^3,\ B=2Y+2Y^2\)). The theorem is a structural bound, not unrestricted CA.
