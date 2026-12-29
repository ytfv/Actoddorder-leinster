# Degree-20 seven-support S1: reported exceptional-root calculation

> **Audit status — 29 December 2026.** The repository's `degree20_seven_support_checkpoint.md` explicitly retains S1 as unresolved, and PR #109 also leaves both S1 Hensel branches open. PR #89 records that the nonzero-residue argument still needs the common-integral-root-polynomial correspondence; the changed files of PR #109 do not include an executable verifier for the zero-residue eight-pattern enumeration, the third-order residual calculation, or the characteristic-17 endpoint reduction. I could not locate a tracked script that independently reproduces those steps. Accordingly, the calculations below are retained as a research lead only. **Do not count S1 as excluded, or include it in any claimed support-exclusion tally, until the proof bridge and all exceptional cases are independently reproduced.**

Support \(S_1=(3,4,10,12,14,15,19)\). This audit concerns the specialist's newer exact-coincidence and exceptional-root analysis, not the earlier invalid raw quadratic scripts. This is a specialist-reported analysis, not an accepted exclusion certificate.

## Nonzero first residue a

Minimum shift valuation \(s=1/16\), even if the \(A_2\) constant merely vanishes modulo 19 instead of identically: its valuation is at least 1 while \(s<1\), and \(H_3\) is a unit after division by 19. Normalize actual shift \(a\). The residual equations give \(q=-L-1\) and \(c+d=2\). Put \(c=1+u,d=1-u\). The sum of the 17th-power equations yields a polynomial whose quotient by \(u^2\) has factors (ascending coefficient lists)
[2,11,1], [2,8,1], [13,1,18,8,12,1], [6,1,1,8,7,1].
In each field, verified \(L=2,\ e=1+8u\ne0,\ P(e)\ne0\); at \(u=\pm1\), direct \(e=9,12,\ P(e)=2,6\). Hence \(c=d=1\). The relation for \(q\) yields \(e=L-1\), with cases \(e=0,1,\deg17\). In all, \(P'(1)=1-2L\) is a unit and the constant \(P_0\) is a unit; actual \(a,c,d\) are the SAME simple root, so the G-linear contribution is negligible on this restriction. Unlike earlier incorrect scripts, no derivative-root equation is treated as independent after normalization, and no nonzero Hensel correction is dropped.

The independently reproduced quadratic is
\(G_2=6a^2+8b^2+3ab+f^2+17ef\).
Write \(f^2=2ef+A(b)\), \(A=-8b^2-3b-6\); iterate residual powers to form resultant \(r_0^2+2er_0r_1-Ar_1^2\) of degree 34. Its gcd with \(P(b)\) is 1 in each of the three fields. The value at \(b=0\) is nonzero and \(\gcd(8b^2+3b+6,P)=1\) in all cases. The degree-17 field modulus [2 repeated 17 times,1] passes Rabin irreducibility.

## Zero first residue a

For \(q=0\), the Newton residual zero has multiplicity 3, permitting at most one exceptional root besides the center of multiplicity at least 2. The equations exclude \(c=-d\ne0,\ e=8c\), and force \(e^{17}=0\). Recomputed \(G_2=8b^2+f^2\) on the bulk and \(H_{2,2}=15b^2+7f^2\). No nontrivial bulk zero of the former since 11 is not in \(\mu_8\). Exact subset enumeration over GF(19^4) yields eight patterns. The nonzero \(E_J\) forces exceptional valuation \(v(U)=2s\). Simple bulk relative corrections are \(O(t)\), so \(G=0\) forces \(U=t^2u+O(t^3)\) through the unit \(E_J\), with unknown next correction \(w\). The expansion
\[
f(1+U)/(19U^2)=A_2+A_3U+O(t^4)
\]
is valid (the \(H_{19}\) term has valuation at least \(-1+34s>3s\)). At order \(t^3\) eliminate \(w\) via \(E_JF_3-q_JG_3\), not via a raw quadratic evaluation. Independent residuals:
\(0,0,12,1,5+5i,17,4,5-5i\).

For the first two exceptional patterns, \(w_3=w_{19}=1\) are an actual coincident witness. Now normalize at prime 17 by a maximal-norm root. Only indices 3 and 19 survive; common witness \(r\) gives normalized \(c_3=-r^3,c_{19}=-r^{19}\) (all \(\binom{19}{m}\) for \(m=3,4,10,12,14,15\) vanish mod17). Ordinary polynomial is \(x^{20}-r^3x^{17}-3r^{19}x\). If \(r=0\) there is no unit root; otherwise \(f(r)=-3r^{20}\ne0\), contradiction.

The note above reports that both cases are excluded, but that conclusion is **not certified by the current repository state**: the zero-residue enumeration and endpoint reduction have no tracked executable verifier, and the nonzero-residue Hensel correspondence remains explicitly open in the checkpoint/PR history. Treat S1 as unresolved and do not count it among the excluded masks. The calculations are a concrete lead for the next audit, not a theorem. Degree 20 and the full conjecture remain unresolved.
