# Odd Frobenius-factor reduction: corrected equation and elementary test

Last updated: 2026-12-25

## Status

This is an exploratory research note, not a Lean-verified theorem and not an infinitude construction. It records a corrected algebraic reduction and a small test family. The odd-order infinitude problem remains unresolved by this route.

## Setup

Let \(\ell\) be an odd prime, let \(p_0\equiv1\pmod\ell\) be prime, and let
\[
F_0=C_{p_0}\rtimes C_\ell
\]
with faithful action. Let \(B\) be an odd finite group with
\[
|B|=\ell^mK,\qquad \gcd(|B|,p_0u_1)=1,
\]
and let \(u_1\) be odd and coprime to \(\ell p_0\). Put
\[
G=B\times F_0\times C_{u_1}.
\]

For \(N\triangleleft B\), define
\[
S=\sum_{N\triangleleft B,\ N\ne B}|N|,
\qquad
T=\ell^{-m}\sum_{N\triangleleft B,\ N\ne B}
|N|\,|Z(B/N)[\ell]|,
\]
where \(Z(B/N)[\ell]=\{z\in Z(B/N):z^\ell=1\}\). The expression defining \(T\) is an integer in the intended applications; this divisibility should be proved whenever the notation is used.

## Normal subgroups of the Frobenius factor

The normal subgroups of \(F_0\) are \(1,C_{p_0},F_0\). Indeed, a normal subgroup containing an element outside \(C_{p_0}\) has commutators with \(C_{p_0}\) generating \(C_{p_0}\), and hence is all of \(F_0\).

Consequently
\[
D(F_0)=(p_0+1)+\ell p_0.
\]

## Goursat count and the corrected equation

For a normal subgroup of \(B\times F_0\), Goursat data consist of normal subgroups \(N\triangleleft B\), \(J\triangleleft F_0\), and an isomorphism between suitable quotients. Equivalently, after fixing \(N,J\), the relevant data can be described by homomorphisms into the centre of \(B/N\).

- For \(J=1\) or \(J=C_{p_0}\), the homomorphism is trivial by coprimality.
- For \(J=F_0\), a homomorphism to the abelian group \(Z(B/N)\) factors through \(F_0^{\rm ab}\cong C_\ell\), and the number of choices is \(|Z(B/N)[\ell]|\).

Including the case \(N=B\), this gives the proposed sum
\[
D(B\times F_0)
=(p_0+1)(\ell^mK+S)
+\ell p_0\ell^m(K+T).
\]
This formula is conditional on a complete, correctly stated normal-subgroup/Goursat parametrisation; the parametrisation and its normality conditions should be formalised before relying on it.

Since \(C_{u_1}\) has order coprime to \(|B\times F_0|\), the coprime direct-product multiplicativity gives
\[
D(G)=D(B\times F_0)\sigma(u_1).
\]
Imposing \(D(G)=2|G|=2p_0\ell^{m+1}Ku_1\) yields
\[
(p_0+1)(\ell^mK+S)\sigma(u_1)
+\ell^{m+1}p_0(K+T)\sigma(u_1)
=2\ell^{m+1}p_0Ku_1.
\]
Thus the correct rearrangement is
\[
\boxed{
(p_0+1)(\ell^mK+S)\sigma(u_1)
=\ell^{m+1}p_0
\bigl(2Ku_1-(K+T)\sigma(u_1)\bigr).
}
\]
In particular, the alternative right-hand side \(\ell^{m+1}p_0u_1(K-T)\) sometimes proposed for this setup is not algebraically equivalent.

Solving for the abundancy ratio gives
\[
\boxed{
\frac{\sigma(u_1)}{u_1}
=
\frac{2\ell p_0K}
{(p_0+1)(K+S/\ell^m)+\ell p_0(K+T)}.
}
\]
This is the target that any prime-selection or abundancy-approximation argument must use.

## Elementary test: \(B=C_r\)

Take \(B=C_r\), with \(r\) prime and \(r\notin\{\ell,p_0\}\). Then \(m=0\), \(K=r\), and \(S=T=1\). The target reduces to
\[
\boxed{
\frac{\sigma(u_1)}{u_1}
=\frac{2\ell p_0r}{(r+1)(p_0+1+\ell p_0)}.
}
\]

For \(\ell=3,p_0=7\), this is
\[
\frac{\sigma(u_1)}{u_1}=\frac{42r}{29(r+1)}.
\]
For \(r=5\), \(D(B\times F_0)=6(8+21)=174\) and \(|B\times F_0|=5\cdot7\cdot3=105\). The exact correction equation is therefore
\[
174\sigma(u_1)=210u_1,
\qquad
\frac{\sigma(u_1)}{u_1}=\frac{35}{29}.
\]
(The factor on the right is \(210u_1\), not \(630u_1\); the latter would incorrectly use order 315 for the base group.)

## Necessary parity and square conditions in this cyclic-prime test

Write the target as \(A/C\) before reduction:
\[
\frac{A}{C}
=\frac{2\ell p_0r}{(r+1)(p_0+1+\ell p_0)}.
\]
The factor \(p_0+1+\ell p_0\) is odd, and \(v_2(A)=1\). Since the reduced denominator of \(\sigma(u_1)/u_1\) must divide odd \(u_1\), it must be odd. Therefore \(v_2(r+1)=1\), i.e.
\[
r\equiv1\pmod4.
\]
After cancellation the reduced numerator is odd. Since \(u_1\) is odd, this forces \(\sigma(u_1)\) odd. For odd integers, \(\sigma(n)\) is odd if and only if \(n\) is a square. Hence \(u_1\) must be a square.

If the reduced target is \(a/b\), then \(b\mid u_1\). Define the least square multiple
\[
M(b)=\prod_{q^e\parallel b}q^{2\lceil e/2\rceil}.
\]
Necessarily \(M(b)\mid u_1\), and multiplicativity/monotonicity of abundancy gives the necessary inequality
\[
\frac{\sigma(M(b))}{M(b)}\leq\frac ab.
\]
A violation rules out that parameter choice for every possible correction \(u_1\).

For \((\ell,p_0)=(3,7)\), examples of the target are
\[
r=5: \frac{35}{29},\qquad
r=13: \frac{39}{29},\qquad
r=29: \frac75,\qquad
r=37: \frac{777}{551}.
\]
The corresponding necessary square divisibilities include \(29^2\mid u_1\) for \(r=5,13\), \(5^2\mid u_1\) for \(r=29\), and \(551^2\mid u_1\) for \(r=37\). For \(r=29\), the first abundancy test does not eliminate the case:
\[
\frac{\sigma(25)}{25}=\frac{31}{25}<\frac75.
\]
This is only a surviving necessary-condition test, not an exact solution.

## What is and is not established

- The normal-subgroup list and divisor-order sum of \(F_0\) are established by the elementary Frobenius argument above.
- The displayed Goursat sum is a proposed formula whose full parametrisation and normality details still require a rigorous proof.
- The corrected Leinster equation follows algebraically from that sum.
- The cyclic-prime specialisation and its parity/square necessary conditions follow from the corrected equation.
- No exact \(u_1\) is constructed here; no infinite family follows.
- An odd-order Leinster group does not, merely from its defining normal-subgroup sum, imply an odd perfect number: \(D(G)\) sums orders of normal subgroups, whereas \(\sigma(|G|)\) sums all integer divisors of \(|G|\).

## Suggested next checks

1. Prove the precise Goursat parametrisation for normal subgroups of \(B\times F_0\), including the claimed centrality and count of homomorphisms.
2. Formalise the corrected identity independently of any candidate construction.
3. Search the cyclic-prime test for exact odd-square corrections, using the least-square-multiple bound as a safe rejection filter.
4. Only if this elementary family survives exact arithmetic should the more complicated odd-characteristic gadget replacement be pursued.

No claim of an odd-order infinitude proof is made.

## Extended square scan for the same test

A second independent scan enumerates every \\(u=k^2\\le10^{14}\\) with
\\(\\gcd(u,21)=1\\), without first filtering r to primes. For r≠29, the
exact rearrangement is
\\[
r=\\frac{29\\sigma(u)}{42u-29\\sigma(u)}.
\\]
For prime r≠29, reducing the cleared equation
\\(42ru=29(r+1)\\sigma(u)\\) modulo r and modulo 29 gives
\\(r\\mid\\sigma(u)\\) and \\(29\\mid u\\), respectively. Thus
\\(29^2\\mid u\\) because u is a square. These are necessary conditions
in addition to r≡1 (mod 4) and u being an odd square.

The program `research/search_frobenius_square_correction.cpp` found no
integral r at all among 5,714,286 eligible k values. The exceptional r=29
equation \\(5\\sigma(u)=7u\\) had no solution among 5,517,242 eligible k
values with \\(29\\nmid u\\). This extends the square-correction screen to
\\(u\\le10^{14}\\), but remains a bounded result for the single
\\((\\ell,p_0)=(3,7)\\), \\(B=C_r\\) test family.



## Exact finite search for the cyclic-prime test

For \((\ell,p_0)=(3,7)\) and \(B=C_r\), the target is
\[
\frac{\sigma(u)}u=\frac{42r}{29(r+1)}.
\]
Oddness forces \(r\equiv1\pmod4\), and then the reduced denominator is
odd. Since \(u\) is odd and the reduced numerator is odd, \(\sigma(u)\)
must be odd, so \(u\) is a square. If \(a/b\) is the reduced target,
then \(b\mid u\). Writing
\[
R(b)=\prod_{q^e\parallel b}q^{\lceil e/2\rceil},
\]
every square multiple of \(b\) is \(u=(R(b)k)^2\).

The exact C++ search in
research/search_frobenius_prime_correction.cpp tested all primes
\(r\equiv1\pmod4\) up to \(144,827,686\). This bound is exhaustive
for \(u\le10^8\): except for \(r=29\), the gcd of the unreduced
numerator and denominator divides \(42\), so
\[
b\ge\frac{29(r+1)}{42};
\]
the exceptional prime \(29\) is included separately within the bound.
The search then tested every admissible odd square correction
\(u\le10^8\), with \(\gcd(u,21r)=1\), using exact divisor sums.

Results:
- primes \(r\equiv1\pmod4\) examined: 4,084,524;
- parameters passing the denominator, coprimality, and least-square filters: 465;
- odd square corrections tested: 1,821;
- exact solutions: **none**.

This rules out the cyclic-prime Frobenius test family in this finite box,
conditional on the Goursat normal-subgroup formula above. It does not
rule out larger corrections, other choices of \((\ell,p_0)\), or
noncyclic choices of \(B\).


## Extended square scan to \(4\times10^{14}\)

The same exact integer search was rerun with \(1\le k\le20,000,000\), so \(u=k^2\le4\times10^{14}\). The source now uses this bound. It checked 11,428,572 values satisfying \(\gcd(k,21)=1\), found no integral value of the reconstructed parameter \(r\), and found no exceptional \(r=29\) correction among 11,034,484 eligible values. This is a tenfold extension in the square bound over the previous run; it remains computational evidence for this single test family, not a proof for unbounded \(u\).
