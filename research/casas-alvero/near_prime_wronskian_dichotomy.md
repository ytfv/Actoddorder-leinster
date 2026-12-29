# Near-prime degree: Wronskian root-count dichotomy

**Status:** Direct proof, independently checked by two mathematical reviewers. Necessary condition for a characteristic-zero Casas–Alvero counterexample; not an unrestricted solution.

Let \(p\) be prime, \(1\le u<p\), and \(F\) a nonmonomial degree \(p+u\) monic Hasse-CA polynomial over an algebraically closed field of characteristic \(p\). By the Lucas support lemma,
\[
F=X^p A+B,\qquad \deg A=u,\quad\deg B\le u.
\]
The polynomial \(A\) is monic. If \(B=cA\), then \(F=(X-\alpha)^p A\), where \(\alpha^p=-c\), and there is a block of multiplicity at least \(p\).

Otherwise let \(D=\gcd(A,B)\) be monic, of degree \(d\). Since \(H_pF=A\) shares a root with \(F\), it also shares a root with \(B\), so \(1\le d\le u-1\). Write \(A=DA_0,B=DB_0\) and \(F=DG\), where \(G=X^pA_0+B_0\). Put \(v=u-d\) and
\[
W=A_0G'-A_0'G=A_0B_0'-A_0'B_0.
\]
Both reduced polynomials have degree at most \(v<p\), \(A_0\) has degree \(v\ge1\), and they are coprime. The Wronskian is nonzero: if it were zero, coprimality would imply \(A_0\mid A_0'\), so \(A_0'=0\), impossible for a monic polynomial of degree \(1\le v<p\). The leading terms cancel if \(\deg B_0=v\), hence \(\deg W\le2v-2\) in every case.

At each root \(\beta\) of \(G\) of multiplicity \(m\), both terms defining \(W\) are divisible by \((X-\beta)^{m-1}\). Thus, if \(G\) has \(s\) distinct roots,
\[
p+v-s\le\deg W\le2v-2,\quad
s\ge p-v+2=p-u+d+2.
\]
All these roots are roots of \(F\). If \(r\) is the number of distinct roots of \(F\), the nonproportional alternative therefore forces
\[
\boxed{r\ge p-u+d+2\ge p-u+3.}
\]
This is stronger than merely forcing a large block if \(ru<p+u\).

In particular, for a characteristic-zero CA polynomial of degree \(n=p+u\) with original distinct-root count \(R<p-u+3\), every integral-model nonmonomial normalized reduction at \(p\) has a block of weight at least \(p\). If degree \(u\) CA holds in characteristic \(p\), the block must have exactly weight \(p\): if its multiplicity exceeded \(p\), the shared-root identities for Hasse orders \(p\) through \(p+u-1\) would make the residual degree-\(u\) factor a nonmonomial Hasse-CA polynomial. Consequently a subset of the original multiplicities sums to \(u\).

Example: for \(n=20,p=17,u=3\), any profile with at most 16 labels forces a p-block. Degree-three CA in characteristic 17 is elementary (center at zero, write \(X^3+bX\); its first Hasse derivative is \(3X^2+b\); nonzero shared root would force \(2b=0\), while zero would force \(b=0\)). Hence the profile must admit a subset sum of exactly 3.

**Sharpness caveat.** Nonproportional cases really do occur for \(u=3\). For example \(F=X^8+2X^2+2X\) in characteristic 5 is Hasse-CA and has no block of multiplicity 5 or greater: \(H_3F=X^5\) has only the root 0 and \(F\) is simple there. Low-order Hasse gcds can be checked directly; the remaining nonzero high Hasse derivatives are monomials with root 0. Thus unconditional p-block classification cannot simply extend the \(u=2\) result.


## Independent audits and refinements

Two separate mathematical reviewers confirmed the Wronskian argument, including support, coprime reduction, degree counting, and root multiplicity bounds.

A shorter p+2 exclusion follows immediately. In a nonproportional \(u=2\) case \(d=v=1\); \(W\) is a nonzero constant, so \(G\) is squarefree. The common root of \(F\) and \(F'\) must be the sole root of the linear \(D\), and it must also be a root of \(G\). Translate this root to 0. Then \(D=X,\ A_0=X-\alpha,\ B_0=bX\), where \(\alpha,b\ne0\) by coprimality and nonproportionality. Hence
\[
F=X^{p+2}-\alpha X^{p+1}+bX^2,\qquad H_2F=X^p+b.
\]
At the unique Hasse-order-two witness \(\beta^p=-b\) we obtain \(F(\beta)=\alpha b\beta\ne0\), contradiction. This proves proportionality without an enumeration. The centroid witness of the proportional factorization yields the two normal forms in near_prime_degree_p_plus_2.md.

For \(u=3\), translate the unique \(H_3\) witness to zero. Then \(F=X^pA+C\), \(\deg C\le2,\ C(0)=0\). If \(C\) is nonzero quadratic and \(d=1\), then \(A_0=X^2+aX+b,\ C_0=cX+e\) with \(c\ne0\). Its Wronskian is
\[
W=-cX^2-2eX+cb-ae
\]
with discriminant \(4c^2 A_0(-e/c)\ne0\) by coprimality. Thus \(G\) has at most two double roots and no triple root. A triple root of \(F\) could only occur from its overlap with the linear factor \(D\). If \(d=2\), then \(A_0\) is linear, \(C_0\) is a nonzero constant, and \(G\) is squarefree. This constrains the all-small residue profiles even at high distinct-root counts.



## Unconditional near-prime subset-sum requirement when p is large relative to u

Suppose degree \(u\) CA holds in characteristic \(p\), and \(p\ge4u-6\). Then **every characteristic-zero CA multiplicity profile of degree \(p+u\) has a subset of its labels whose multiplicities sum to \(u\)**, without an assumed bound on the number of roots.

Indeed, a proportional reduction yields a block of exactly \(p\) and complementary weight \(u\). Otherwise the Wronskian bound gives at least \(r=p-u+3\) original labels. For any multiplicity profile of degree \(n\) having \(R\) labels, the number of simple labels is at least \(2R-n\): each nonsimple label contributes at least one to \(n-R\). Here this lower bound is \(p-3u+6\ge u\), so choose \(u\) simple labels.

For \(u=3\), characteristic-\(p\) CA at degree three holds for all \(p>3\), and \(p\ge7\) suffices. Thus every hypothetical characteristic-zero degree \(p+3\) CA profile for primes \(p\ge7\) has subset sum three, even though a p-block need not appear in the nonproportional residue case.
