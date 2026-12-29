# Rotational symmetry and near-prime degree restrictions

**Status:** Direct general necessary conditions; mathematical audit requested. Not a proof for arbitrary CA polynomials.

Let \(F\) be centered monic nontrivial CA in characteristic zero, \(F(0)=0\), support indices \(S=\{j>0:a_j\ne0\}\). Put \(d=\gcd S\). Then all ordinary exponents with nonzero coefficients are congruent to \(n\) modulo \(d\), so \(F(\zeta X)=\zeta^nF(X)\) for \(\zeta^d=1\); nonzero roots form rotation orbits, with equal multiplicities.

For \(p^a\parallel n\), take an algebraic realization and normalize at \(p\) so the centered roots are integral, at least one unit. The prime-to-p part \(d_{p'}\) of the rotation order reduces injectively into distinct residue roots of unity. The reduction of any unit root therefore has \(d_{p'}\) distinct nonzero orbit elements, and zero is another residue root. The Lucas reduction is a \(p^a\)-Frobenius lift of a polynomial of degree \(m=n/p^a\). Consequently \(d_{p'}+1\le m\), or the sharper bound from whatever modular CA classification is available at degree m. In particular \(n=3\cdot2^e\) forces d a power of2 because characteristic-two degree-three CA has at most two residue labels. The prime 3 additionally gives \(d\le2^e-1\). These do not rely on how many recycled roots are chosen.

## New elementary near-prime restriction

Suppose \(n=p+u\), \(1\le u<p\), and degree \(u\) CA holds in characteristic p. Then **\(d\le u\)**.

If d≥p, at most one index in 1,…,n−1 is divisible by d (since n<2p), so F has exactly one nonleading term. A nontrivial two-term characteristic-zero CA polynomial \(X^n+cX^k\), \(1\le k<n\), is impossible: at a common nonzero root with Hasse order k, \(\binom nk=1\) would be required. Thus d<p.

If d>u, reduction modulo p is \(X^p A+B\) of degree u for A, degree at most u for B, by the Lucas support lemma. Since high exponents p,…,p+u contain only one exponent congruent to n modulo d, necessarily \(A=X^u\). The lower exponents 0,…,u likewise contain at most one admissible exponent k. The reduction is nonmonomial and vanishes at zero, hence \(B=cX^k,\ 1\le k\le u,\ c\ne0\). Hasse order k at its common root forces \(\binom nk=\binom uk=1\) in characteristic p.

If \(k<u\), the degree-u two-term polynomial \(X^u+cX^k\) is itself Hasse-CA over characteristic p: all orders except k share zero, and order k shares a nonzero root by the binomial criterion. This contradicts the good-degree-u premise. Thus k=u, and congruence \(k\equiv n\pmod d\) implies \(d\mid p\), impossible for \(1<d<p\). The restriction follows; it exploits support geometry even in the all-small high-root-count alternative.

For u=1,2,3 with p>3, the relevant degree-u CA statements are elementary, yielding d≤u. More generally if \(p>\max_{0<k<u}\binom uk\) then the same direct proof needs only the binomial criterion (not full degree-u CA).
