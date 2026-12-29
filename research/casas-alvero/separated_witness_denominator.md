# Separated witness patterns: descent-count denominator obstruction

**Status:** General exact necessary condition proved by specialist; exhaustive search results specialist-reported and not independently reproduced yet. Unrestricted CA and universal denominator conjecture remain open.

Let \(n=m+r,\ 2\le m\le n-2\). In centered form consider
\[
f=x^n+a_mx^{n-m}+\sum_{b\in B}a_bx^{n-b},
\quad\varnothing\ne B\subseteq\{m+1,\dots,n-1\}.
\]
All omitted derivative orders use root 0, \(H_{n-m}\) uses \(t\ne0,1\), and \(H_{n-b}\) uses root 1. Define \(\beta_N(T)\) as the number of permutations of N with descent set exactly T. Define
\[
g_T(X)=1+\sum_{j\in T}c_j\binom Xj,\quad
c_j=-g_{T\cap[1,j-1]}(j).
\]
Inclusion–exclusion over increasing run lengths gives \(g_T(N)=(-1)^{|T|}\beta_N(T)\) when \(N>\max T\).

For each \(b\in B\), coefficient recurrence at witness 1 gives \(a_b=-\sum_{i<b}\binom{n-i}{b-i}a_i\), with \(a_0=1\). Applying it linearly to the leading monic term and the \(a_m\) term, evaluating \(f(1)=0\) gives \(g_B(n)+a_mg_{B-m}(r)=0\). Hence \(a_m=-\beta_n(B)/\beta_r(B-m)\). At t, first exceptional derivative requires \(t^m=R=\beta_n(B)/[\binom nm\beta_r(B-m)]\in(0,1)\). The strict inequality follows from comparing permutations with an increasing first m-block and the specified tail descents; imposing an ascent across the boundary makes a proper subset. Put \(S=n-B\subseteq[1,r-1]\); reversal/complement gives
\[
R=\frac{\beta_n(S)}{C\,\beta_r(S)},\qquad C=\binom nr.
\]

## Valuation obstruction
If p divides the reduced denominator of R, put \(s=-v_p(R)>0\), so \(v_p(t)=-s/m\). If \(a_m=-CR\) is integral, all coefficients are integral via recurrence, contradicting the nonintegral root of a monic polynomial. If \(v_p(C)>0\), then \(v_p(a_m)>-s\) and the other tail coefficients have valuations at least \(\min(0,v_p(a_m))\). In \(f(t)/t^{n-m}\), the term \(t^m\) is then uniquely of minimum valuation, impossible. Thus \(p\nmid C\), \(v_p(a_m)=-s\). The identity
\[
0=(1-C)R+\sum_{b\in B}a_bt^{m-b}
\]
requires \(v_p(C-1)\ge\lceil(\min B-m)s/m\rceil\). In particular every prime in the reduced denominator of R must divide C−1.

## Exact finite all-n reduction for each r
If the denominator is supported on primes dividing C−1, then \(C\mid \beta_n(S)\). Put \(L=\mathrm{lcm}(1,\dots,r)\), \(g=g_S\). For each \(0\le k<r\) and \(M=n-k\), Vandermonde and \(h\binom Mh=M\binom{M-1}{h-1}\) give
\[
\binom nj\equiv\binom kj\pmod{M/\gcd(M,L)} \quad(0\le j\le r).
\]
Hence \(C\equiv0\) and \(g(n)\equiv g(k)\) modulo \(M/\gcd(M,L)\), and \(M\mid Lg(k)\). In particular \(n\mid L\) (k=0).

Deterministic exhaustive pseudocode:
- For r from 2 to desired bound, L=lcm(1,...,r); enumerate divisors n of L with n≥r+2 and C=choose(n,r).
- Depth-first search over k=1,...,r−1, initial selected indices I=[0], coefficients c=[1], value v=1.
- At index k compute w=sum c_i*choose(k,I_i). Skip k only if (n−k) divides L*w; when including k append k to I, −w to c, subtract w*choose(n,k) from v.
- At leaf require nonempty S and C divides v. Compute tail=sum c_i*choose(r,I_i); reduce abs(v)/(C*abs(tail)) by gcd. Repeatedly divide denominator by gcd(denominator,C−1) until gcd=1. Record exception iff residual denominator is 1.

The specialist reported the previous r!-based verifier found zero exceptions for all n at r≤23, and direct exhaustive search through n≤27 checked 67,108,512 separated scenarios without exceptions. The optimized lcm-based run extends further; independently reproduce before citing counts. No universal proof of the denominator obstruction follows from finite cases. A counterexample to the arithmetic obstruction would not be a CA counterexample. Additional filter: if \(X^m-R\) is irreducible over \(\mathbb Q\), a positive real conjugate gives Rolle contradiction. For singleton B and terminal blocks B, specialist derived unconditional denominator rejection; see ongoing research.
