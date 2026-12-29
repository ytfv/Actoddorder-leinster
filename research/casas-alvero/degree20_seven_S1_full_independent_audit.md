# Degree-20 seven-support S1: reported elimination sketch (not yet independently certified)

**Status (29 December 2026): NOT AN ESTABLISHED EXCLUSION.** This file preserves a specialist-reported argument for the support
\[
S_1=(3,4,10,12,14,15,19),
\]
but its decisive calculations have not yet been independently reproduced by an executable checker on the current research line. Do not count S1 among the excluded seven-support masks, and do not use the reported “57 of 68” total as a proved reduction.

## Why this status is necessary

There is a direct status conflict in the workspace:

- The current [degree-20 seven-support checkpoint](degree20_seven_support_checkpoint.md) says that S1 remains unresolved pending independent reproduction of the newer branch-specific exceptional-root argument, including the exact residual-pattern enumeration and the prime-17 endpoint reduction.
- The current [PR #109](https://github.com/ytfv/Actoddorder-leinster/pull/109) likewise states that the multiple-zero/exceptional branch is not yet independently verified by executable code, and that the nonzero-residue branch still needs its characteristic-zero Hensel bridge established.
- The available degree20_seven_no18_S1_full_audit.py explicitly describes itself as an exploratory raw-G2 check. It omits first Hensel corrections that can contribute at the same order, and explicitly says it is not an exclusion certificate. It does not implement the eight residuals or the prime-17 endpoint argument recorded below.

The newer argument may be correct. The point is that the displayed factor lists and residual values are not, by themselves, a reproducible certificate of the valuation reductions that lead to them. In particular, a finite-field enumeration is only useful after the map from every characteristic-zero candidate to one of the enumerated residue patterns has been proved.

To promote this note to a theorem, the missing verification should include:
1. the exact normalized equations and the derivation of the Newton/residual cases, with all valuation hypotheses stated;
2. an executable construction of the residue fields and the listed factors/patterns, including assertions for the number and completeness of the cases;
3. the full first- and higher-correction calculation leading to each residual, with the unknown correction eliminated as stated;
4. an independently checkable derivation of the prime-17 endpoint contradiction, including the maximal-norm normalization and the exact reduction of the polynomial;
5. a proof that the two branches exhaust all S1 possibilities and that every division or normalization is valid.

Until those items are available and checked, retain S1 on the unresolved list. This correction changes the status label, not the reported algebra below.

## Reported nonzero first-residue branch

The specialist report states that the minimum shift valuation is \(s=1/16\), even if the \(A_2\) constant merely vanishes modulo 19 instead of identically: its valuation is at least 1 while \(s<1\), and \(H_3\) is a unit after division by 19. Normalize actual shift \(a\). The reported residual equations give \(q=-L-1\) and \(c+d=2\). Put \(c=1+u,d=1-u\). The sum of the 17th-power equations is reported to yield a polynomial whose quotient by \(u^2\) has factors (ascending coefficient lists)
\[
[2,11,1],\quad [2,8,1],\quad [13,1,18,8,12,1],\quad [6,1,1,8,7,1].
\]
In each field, the report states \(L=2,\ e=1+8u\ne0,\ P(e)\ne0\); at \(u=\pm1\), it gives \(e=9,12\) and \(P(e)=2,6\). It then concludes \(c=d=1\). The relation for \(q\) is reported to yield \(e=L-1\), with cases \(e=0,1,\deg17\). Finally, it claims \(P'(1)=1-2L\) and the constant \(P_0\) are units, so the actual \(a,c,d\) are the same simple root and the \(G\)-linear contribution is negligible.

The report gives the quadratic
\[
G_2=6a^2+8b^2+3ab+f^2+17ef.
\]
It writes \(f^2=2ef+A(b)\), \(A=-8b^2-3b-6\), and reports a resultant \(r_0^2+2er_0r_1-Ar_1^2\) of degree 34. Its gcd with \(P(b)\) is claimed to be 1 in each of three fields; the value at \(b=0\) is claimed nonzero, and \(\gcd(8b^2+3b+6,P)=1\) in all cases. The degree-17 field modulus is reported as \([2\text{ repeated }17\text{ times},1]\), with a Rabin irreducibility check.

These are retained as reported claims. The current executable nonzero-\(a\) audit does not yet verify this complete argument or establish the missing characteristic-zero correspondence.

## Reported zero first-residue branch

For \(q=0\), the report says the Newton residual zero has multiplicity 3, allowing at most one exceptional root besides the center of multiplicity at least 2. It states that the equations exclude \(c=-d\ne0,\ e=8c\), and force \(e^{17}=0\). It gives
\[
G_2=8b^2+f^2,\qquad H_{2,2}=15b^2+7f^2
\]
on the bulk, and claims that there is no nontrivial bulk zero of the former because 11 is not in \(\mu_8\).

The report then claims that an exact subset enumeration over \(\mathbb F_{19^4}\) yields eight patterns. A nonzero \(E_J\) is said to force exceptional valuation \(v(U)=2s\). It states that \(G=0\) forces \(U=t^2u+O(t^3)\), with unknown next correction \(w\), and uses the expansion
\[
f(1+U)/(19U^2)=A_2+A_3U+O(t^4).
\]
At order \(t^3\), the report says to eliminate \(w\) via \(E_JF_3-q_JG_3\), not by a raw quadratic evaluation. The eight reported residuals are
\[
0,\ 0,\ 12,\ 1,\ 5+5i,\ 17,\ 4,\ 5-5i.
\]

For the first two exceptional patterns, it reports that \(w_3=w_{19}=1\) are an actual coincident witness. It then normalizes at prime 17 by a maximal-norm root and claims that only indices 3 and 19 survive. With common witness \(r\), the normalized coefficients are reported as \(c_3=-r^3,c_{19}=-r^{19}\), since the relevant \(\binom{19}{m}\) vanish modulo 17. The resulting ordinary polynomial is claimed to be
\[
x^{20}-r^3x^{17}-3r^{19}x.
\]
The report concludes that \(r=0\) gives no unit root, while \(r\ne0\) gives \(f(r)=-3r^{20}\ne0\).

This branch is the largest outstanding verification item: the eight-pattern enumeration, the order-\(t^3\) residual calculation, and the prime-17 endpoint reduction need a runnable independent checker and a complete derivation from the original characteristic-zero equations.

## Consequence for the frontier

The final sentence of the earlier version of this file claimed: “Both cases excluded. Thus 57 of the 68 initially remaining size-seven support masks are now independently excluded; 11 remain.” That count is **not certified by this file**. It is retained here only as the specialist report's claimed consequence, not as an established count.

The unrestricted Casas–Alvero conjecture remains open. The degree-20 case also remains open.