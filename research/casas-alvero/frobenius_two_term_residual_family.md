# Two-term Frobenius residual families in characteristic p

**Status:** Exact general finite-characteristic construction, independently checked. These are not characteristic-zero Casas–Alvero counterexamples.

Let \(p\) be prime and \(1\le v<u<p\) with
\[
\binom uv\equiv1\pmod p.
\]
Put \(A(X)=X^u+X^v=X^v(X^{u-v}+1)\).

For \(1\le j<v\), the \(j\)-th Hasse derivative
\[
D^{[j]}A=\binom ujX^{u-j}+\binom vjX^{v-j}
\]
is divisible by \(X^{v-j}\), so zero is a common root. At \(j=v\),
\[
D^{[v]}A=\binom uvX^{u-v}+1=X^{u-v}+1
\]
in characteristic \(p\), and this divides \(A\). For \(v<j<u\), the derivative is \(\binom ujX^{u-j}\), again with common root zero. Thus \(A\) is a nonmonomial Hasse–CA polynomial.

Now put \(F=X^pA=X^{p+u}+X^{p+v}\). The Hasse product rule and \(\binom pi=0\) for \(0<i<p\) give
\[
D^{[j]}F=X^pD^{[j]}A\quad(0\le j<p),\qquad
D^{[p]}F=A,\qquad
D^{[p+j]}F=D^{[j]}A\quad(1\le j<u).
\]
For \(u\le j<p\), \(D^{[j]}F=0\). Every proper derivative therefore has a common root with \(F\), so \(F\) is Hasse–CA as well.

Since \(p>u\), \(X^{u-v}+1\) is separable and has no zero root. The root multiplicities of \(F\) over an algebraic closure are exactly
\[
(p+v,\underbrace{1,\ldots,1}_{u-v}).
\]

## Exact test cases

The dependency-free checker verify_cross_prime_two_term_family.py uses ascending coefficient arrays, exact binomial coefficients, and Euclidean gcd over each stated prime field. It verifies every proper Hasse derivative.

| \(p,u,v\) | \(\binom uv\) | \(F\) | Multiplicity profile |
|---|---:|---|---|
| \(19,6,3\) | \(20\equiv1\pmod{19}\) | \(X^{25}+X^{22}\) | \((22,1^3)\) |
| \(11,10,2\) | \(45\equiv1\pmod{11}\) | \(X^{21}+X^{13}\) | \((13,1^8)\) |
| \(17,13,4\) | \(715\equiv1\pmod{17}\) | \(X^{30}+X^{21}\) | \((21,1^9)\) |
| \(23,8,4\) | \(70\equiv1\pmod{23}\) | \(X^{31}+X^{27}\) | \((27,1^4)\) |
| \(251,10,5\) | \(252\equiv1\pmod{251}\) | \(X^{261}+X^{256}\) | \((256,1^5)\) |

The first example has \(p>2u\) and \(p\ge4u-6\). These examples disprove any proposed blanket cutoff saying that sufficiently large \(p/u\) makes every degree-\(u\) modular Hasse–CA polynomial monomial.

FrobeniusTwoTermCertificate.lean formalizes exact finite-field examples in ZMod 19 and the cross-prime derivative obstruction in ZMod 7. It is a concrete Lean certificate, not a formalization of the p-adic transfer.

**Scope:** These constructions explain why modular residual branches can survive. They do not construct a characteristic-zero CA polynomial and do not refute the conjecture.
