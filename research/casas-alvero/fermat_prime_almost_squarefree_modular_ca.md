# A maximal-root-count modular Casas–Alvero model in degree p−1

**Status:** Exact theorem in positive characteristic, with an arbitrary-prime classification for this one explicit family and a standard-library verifier. This is a hostile test for residue-field/root-count arguments, **not** a characteristic-zero counterexample and not a proof of the unrestricted conjecture.

## The family

Let p be an odd prime, n=p−1, and define over F_p

\[
F_p(X)=X^2(1+X^2+\cdots+X^{p-3})
      =\sum_{j=1}^{(p-1)/2}X^{2j}
      =X^2\,\frac{X^{p-1}-1}{X^2-1}.
\]

Its roots are exactly
- 0, with multiplicity 2; and
- every element of F_p^× except 1 and −1, each with multiplicity 1.

Indeed, \(X^{p-1}-1=\prod_{a\in F_p^\times}(X-a)\), while the quotient removes the two factors \(X-1\) and \(X+1\). At either omitted point the geometric sum is \((p-1)/2\ne0\) in F_p. Consequently

\[
\deg F_p=p-1,\qquad
\#\{\text{distinct roots}\}=p-2=\deg(F_p)-1,
\]
with multiplicity profile \((2,1,\ldots,1)\). This is the maximum possible number of distinct roots for a nontrivial Casas–Alvero polynomial: the derivative of order \(n-1\) has a unique root, so a common root with F_p forces at least one repeated root.

## Exact Hasse-derivative formula

Write \(H_kF_p\) for the k-th Hasse derivative. Fix a nonzero root \(x\in F_p^\times\setminus\{1,-1\}\), and put \(h_k=H_kF_p(x)\), \(h_0=F_p(x)=0\).

The polynomial identity
\[
(X^2-1)F_p(X)=X^{p+1}-X^2
\]
and the Hasse product rule give, in F_p,

\[
(x^2-1)h_1=-x,\qquad
(x^2-1)h_2+2xh_1=-1,
\]
and, for \(3\le k\le p-2\),
\[
(x^2-1)h_k+2xh_{k-1}+h_{k-2}=0.
\]

For the right-hand side, this uses
\(\binom{p+1}{k}=0\) in F_p for \(2\le k\le p-1\), by Lucas's theorem. The unique sequence satisfying these initial values and recurrence is

\[
\boxed{\displaystyle
H_kF_p(x)=\frac{(-1)^k}{2}
 \left((x+1)^{-k}+(x-1)^{-k}\right).}
\tag{1}
\]

The formula can also be checked directly: its two exponential terms are the roots of the recurrence's characteristic polynomial
\[
(x^2-1)T^2+2xT+1
=((x+1)T+1)((x-1)T+1).
\]

Now set \(t=(x-1)/(x+1)\). Equation (1) yields the exact zero criterion

\[
H_kF_p(x)=0\quad\Longleftrightarrow\quad t^k=-1.
\tag{2}
\]

The Möbius map \(x\mapsto t\) sends the nonzero roots of F_p bijectively to
\(F_p^\times\setminus\{1,-1\}\). At the remaining root 0 one has
\[
H_kF_p(0)=[X^k]F_p=
\begin{cases}
0,&k\text{ odd},\\
1,&k\text{ even}.
\end{cases}
\tag{3}
\]

## Classification for every odd prime

Write
\[
p-1=2^s u,\qquad u\text{ odd},\qquad q=2^s.
\]
The multiplicative group \(F_p^\times\) is cyclic of order \(2^su\). The equation \(t^k=-1\) has a solution in this group exactly when
\[
\gcd(k,p-1)\mid (p-1)/2,
\]
equivalently when \(v_2(k)<s\).

For completeness, if \(k=2^\nu v\) with v odd and \(\nu<s\), and g is a primitive element of \(F_p^\times\), then
\[
t=g^{u\,2^{s-\nu-1}}
\]
has order \(2^{\nu+1}\) and satisfies \(t^k=-1\). It is neither 1 nor −1, so it gives a nonzero root \(x=(1+t)/(1-t)\) of F_p with \(H_kF_p(x)=0\).

If \(v_2(k)\ge s\), no nonzero root can witness \(H_kF_p\), by (2), and zero cannot witness it by (3). Thus the missing derivative orders are **exactly**
\[
\boxed{\{q,2q,\ldots,(u-1)q\}.}
\]

In particular, for this explicit family,

\[
\boxed{F_p\text{ is Hasse–Casas–Alvero over }F_p
       \quad\Longleftrightarrow\quad p-1\text{ is a power of }2.}
\tag{4}
\]

Since \(k!\ne0\) for \(1\le k\le p-2\), Hasse and ordinary derivatives have the same zero sets here. So (4) also classifies the ordinary Casas–Alvero property for this family.

When \(p-1=2^s\), every proper derivative order has a witness, and the model has \(p-2\) distinct roots. In that case the marked witness sets are particularly explicit: odd derivative orders have the **unique** common root 0; if \(k\) is even and \(v_2(k)=\nu\), its nonzero common roots are the Möbius images of the primitive \(2^{\nu+1}\)-st roots of unity. Thus all orders with the same 2-adic valuation have exactly the same witness-label set.

## Exact checks

The companion script uses only Python's standard library. It:
- reconstructs the polynomial and checks its complete root set and multiplicities;
- verifies (1) directly at every nonzero root and every proper Hasse order for the smaller test primes;
- constructs an explicit witness for every predicted passing derivative order;
- checks that every predicted missing order has no witness at any root;
- checks the exact missing-order list.

It tests p = 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 73, 97, 193 and 257. In particular, p=17 and p=257 give positive-characteristic CA polynomials of degrees 16 and 256 with respectively 15 and 255 distinct roots. The negative examples p=13 and p=19 miss precisely the orders predicted by (4).

## Why this matters, and why it does not solve the conjecture

This is a sharp hostile model for any proposed argument that tries to rule out a large number of distinct residue roots merely because the residue characteristic is larger than the degree. At p=257, the degree is 256, the residue characteristic is 257, and the reduction has 255 distinct roots while satisfying every proper derivative condition.

It is **not** a characteristic-zero counterexample. In the positive cases of (4), the degree p−1 is itself a power of 2, a prime-power degree already covered by the characteristic-zero theorem. In the other cases this particular polynomial misses the explicitly listed derivatives. No lift of this family to a characteristic-zero CA polynomial is asserted.

The precise open use is therefore as a test case for the unrestricted p-adic strategy: any profile/cluster argument must accommodate a residue model with one double root and almost all other roots simple. To obtain a characteristic-zero contradiction one still needs a lift-level argument using more than the residue Hasse incidences, or a genuinely cross-prime condition on the same marked witnesses.

No Lean formalization is claimed in this patch. The repository already formalizes Lucas-driven coefficient restrictions in ModularSupport.lean; the new contribution is the exact root/witness classification (1)–(4). A Lean/Mathlib toolchain was not available in the current execution environment, so I have not represented the unformalized proof as kernel-checked.
