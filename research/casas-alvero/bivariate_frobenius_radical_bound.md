# Bivariate Frobenius-radical bound for general degrees modulo p

**Status:** Derived general theorem; independently audited. Structural restriction, not a full solution.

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


## Independently audited stronger bound

The coordinator's proof and both \(u=1,\ n=2p+1\) specializations were independently checked. A reviewer also supplied a stronger resultant-degree estimate.

Monicity of \(F\) forces the top corner \(X^uY^m\) of \(H\) to have nonzero coefficient. Degrees add under products, so every factor has nonzero coefficient in its own top corner, including \(J\). Hence \(\deg G=pd+a\) exactly. The \(Y\)-degree of \(J_X\) equals \(d\), because \(0<a<p\). Define \(C=XJ_X-aJ\). It is nonzero by the coprimality argument, and \(\deg_XC\le a-1,\ \deg_Y C=e\le d\). Over \(K(X)\), using the resultant root formula,
\[
X^d\operatorname{Res}_Y(J,J_X)
=\operatorname{lc}_Y(J)^{d-e}\operatorname{Res}_Y(J,C).
\]
The right side has degree at most \((d-e)a+d(a-1)+ea=d(2a-1)\). Therefore \(\deg R\le d(2a-2)\), improving the earlier bound by \(d\). Consequently
\[
\boxed{r_F\ge d(p-2a+2)+a.}
\]
For \(p\ge2u-2\) and \(m_0>0\), the expression is decreasing in a since d≥1, so \(r_F\ge \lceil m_0/u\rceil(p-2u+2)+u\). In particular if \(R<p-u+2\) in a characteristic-zero profile, the entire normalized residue must be \(A(X)Q(X^p)\). For \(a=1\) the bound is the exact degree of \(G\), so it is squarefree. One can also remove pure-\(X\) factors before defining \(J\), which can lower \(a\) further and increase the bound.



## Simple-root corollary, arbitrary quotient

For \(u=1\), remove the full \(Y\)-gcd \(D\). The squarefree residual \(G=XA_0(X^p)+B_0(X^p)\) has degree \(pm_0+1\), where \(m_0=m-\deg D\). At most \(m-m_0\) of these distinct roots can overlap a root of \(D(X^p)\); all other \(G\)-roots are simple in \(F\). If \(s\) counts simple residue roots,
\[
s\ge(p+1)m_0+1-m.
\]
If \(s=0\) and \(m\le p+1\), this forces \(m_0=0\). Centering the highest linear Hasse derivative gives \(F=XQ(X^p)\) with \(Q(0)=0\), otherwise zero would be simple. Lucas gives \(H_{kp+1}F=H_kQ(X^p)\) for \(1\le k<m\), and all \(F\)-roots are \(Q(X^p)\)-roots because \(Q(0)=0\); hence \(Q\) is Hasse-CA of degree \(m\). If degree \(m\) CA holds in characteristic \(p\), \(Q\) is monomial (its root is zero), contradiction to nonmonomial \(F\). Thus in these conditions the normalized reduction, and therefore the original characteristic-zero candidate, must possess a simple root. For example \(m=3,\ p\ge3\); more generally fixed \(m\) with degree-\(m\) CA known and sufficiently large \(p\) outside its finite set of bad primes.


More generally, in the full-factor case \(F=A(X)Q(X^p)\), \(\deg A=u<p\), Hasse product and Lucas give \(H_{kp+u}F=H_k Q(X^p)\) for \(1\le k<m\). If every root of \(A\) belongs to \(Q(X^p)\), all these witnesses come from \(Q\); then \(Q\) is degree-\(m\) Hasse-CA in characteristic \(p\). If degree-\(m\) CA holds, \(Q\) is monomial and every \(A\)-root coincides with its one root, forcing monomial \(F\), contradiction. Thus at least one root of \(F\) lies solely in \(A\), of multiplicity at most \(u\). By the sharpened radical bound, for \(p\ge2u-2\) and original distinct-root count \(R<p-u+2\), whenever degree-\(m\) CA holds in characteristic \(p\) the original CA profile has a multiplicity at most \(u\).

For \(u=1\) there is a stronger dichotomy: if degree-\(m\) CA holds and \(m\le p+1\), either \(m_0=0\) with exactly one simple residue root at the centroid, or \(m_0\ge1\) and at least \(p+2-m\) simple residue roots. Thus an original profile with fewer than \(p+2-m\) simple labels forces the centroid itself to be simple, and after maximal-radius normalization all other roots lie at unit distance from it.



## Exact interpretation of the Y-only factor

There is also an elementary supplementary bound independent of the resultant argument. Since \(u<p\), express \(H=\sum_{i=0}^u X^if_i(Y)\). If \((X-\alpha)^p=X^p-\alpha^p\) divides \(F\), reducing modulo it gives the polynomial \(\sum_i X^i f_i(\alpha^p)\) of degree \(<p\), so every coefficient vanishes. Hence \(Y-\alpha^p\) divides each \(f_i\), and iteratively its exponent in the common \(Y\)-gcd is precisely the floor of the residue-root multiplicity divided by \(p\). After removing the whole \(Y\)-factor, the residual \(H_0(X,X^p)\) has root multiplicities \(b\bmod p\), each at most \(u\), since translation preserves the lowest-digit support restriction. Its degree is \(pm_0+u\), so
\[
r_F\ge\left\lceil pm_0/u\right\rceil+1
\]
for all \(1\le u<p\), even when \(p<2u-2\). In particular \(m_0\le u(r_F-1)/p\), and \(r_F<1+p/u\) forces full Frobenius factorization. The exact identity \(\sum_{\text{residue blocks}}(b\bmod p)=pm_0+u\) makes the residual degree directly observable from a profile. Combine with the sharper resultant bound when \(p\) is large relative to \(u\).
