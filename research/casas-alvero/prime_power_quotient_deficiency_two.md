# A deficiency-two classification for prime-power Casas–Alvero quotients

**Status (29 December 2026).** This is an unconditional all-degree refinement of the repository's prime-power quotient theorem. It does not solve the unrestricted Casas–Alvero conjecture and does not bound the number of distinct roots uniformly. The new conclusion is that, for an odd prime power \(q=p^a\parallel n\), a hypothetical counterexample with deficiency below \(3q\) forces the cofactor \(m=n/q\) into a small explicit set of residue classes modulo \(p\).

## 1. Input: the prime-power quotient theorem

Use the notation of unbounded_root_count_quotient_and_load_bounds.md. If \(f\) is a hypothetical nontrivial complex Casas–Alvero polynomial of degree \(n\), with maximum root multiplicity \(M\) and deficiency
\[
\delta=n-M,
\]
and \(q=p^a\parallel n\), \(m=n/q\), the p-adic coefficient-gap argument gives a nonmonomial Hasse–Casas–Alvero polynomial
\[
F\in\overline{\mathbb F}_p[Y],\qquad \deg F=m,
\]
whose deficiency \(\varepsilon=m-\max_\xi\operatorname{mult}_\xi(F)\) satisfies
\[
1\le\varepsilon\le\left\lfloor\frac{\delta}{q}\right\rfloor.
\tag{1}
\]
The nonmonomiality is essential: a nonzero normalized root survives reduction, so \(F\) has a nonzero root. In particular \(\delta\ge q\).

The new step is to classify the possibilities \(\varepsilon=1,2\), rather than stopping at \(\varepsilon\le1\).

## 2. Deficiency one

Let \(F\) be a nonmonomial Hasse–Casas–Alvero polynomial of degree \(m\ge2\) and deficiency one over an algebraically closed field of characteristic \(p\). Translate a root of maximum multiplicity to zero and scale the other root to one. Then
\[
F(Y)=Y^{m-1}(Y-1).
\]
All Hasse derivatives of orders \(1,\ldots,m-2\) vanish at zero. The last one is
\[
F^{[m-1]}(Y)=mY-1.
\]
It cannot vanish at zero; at the other root it equals \(m-1\). Consequently
\[
\boxed{m\equiv1\pmod p.}\tag{2}
\]
Conversely, this polynomial is Hasse–Casas–Alvero when \(m\equiv1\pmod p\).

## 3. The top-two-derivative calculation in deficiency two

Let \(p\) be odd, \(m\ge3\), and let \(F\) have deficiency exactly two. Translate a maximum-multiplicity root to zero. After writing the remaining quadratic factor, we have
\[
F(Y)=Y^{m-2}Q(Y),\qquad Q(Y)=Y^2+aY+b,\quad b\ne0.
\tag{3}
\]
The Hasse derivatives of orders below \(m-2\) vanish at zero. The only remaining two conditions are that \(F^{[m-1]}\) and \(F^{[m-2]}\) each have a common root with \(F\). Direct expansion gives
\[
R_1(Y):=F^{[m-1]}(Y)=mY+a,
\]
\[
R_2(Y):=F^{[m-2]}(Y)=
\binom m2Y^2+(m-1)aY+b.
\tag{4}
\]

Because \(b\ne0\), the roots of \(F\) are zero and the roots of \(Q\). The exact resultants are
\[
\operatorname{Res}_Y(Q,R_1)=m^2b-(m-1)a^2,
\tag{5}
\]
\[
\operatorname{Res}_Y(Q,R_2)
=-\frac{b(m-2)^2}{4}
\left(2a^2(m-1)-b(m+1)^2\right).
\tag{6}
\]
Also \(\operatorname{Res}(Y^{m-2},R_1)=a^{m-2}\), while
\(\operatorname{Res}(Y^{m-2},R_2)=b^{m-2}\ne0\). Thus the two common-root conditions imply
\[
a=0\quad\text{or}\quad m^2b=(m-1)a^2,
\tag{7}
\]
and
\[
m\equiv2\pmod p
\quad\text{or}\quad
2a^2(m-1)=b(m+1)^2.
\tag{8}
\]

Now split into cases.

- If \(a=0\), (8), together with \(b\ne0\), gives \(m\equiv2\) or \(m\equiv-1\pmod p\).
- If \(a\ne0\), (7) forces \(m\not\equiv0,1\pmod p\) and \(b=(m-1)a^2/m^2\). If \(m\equiv2\), we are done. Otherwise substitute this value of \(b\) into (8) and cancel \(a^2(m-1)\ne0\). The result is
  \[
  (m+1)^2=2m^2,
  \qquad\text{or}\qquad
  m^2-2m-1\equiv0\pmod p.
  \]

Therefore every deficiency-two quotient in odd characteristic satisfies
\[
\boxed{m\equiv2,\ -1,\ \text{or a root of }T^2-2T-1
       \pmod p.}\tag{9}
\]
This is a necessary condition. The calculation uses only the last two Hasse derivatives; all lower ones are already witnessed at the multiplicity-\((m-2)\) root.

For characteristic two, the cofactor \(m=n/2^a\) in (1) is odd. In the same factorization, \(R_1=mY+a\) can share a root with \(F\) only if \(a=0\); then \(Q=Y^2+b\) and \(R_2=\binom m2Y^2+b\) share a root only if \(m\equiv3\pmod4\). This gives no additional restriction on the odd cofactor, because the deficiency-one case already allows every odd \(m\).

## 4. Prime-power deficiency-three obstruction

**Theorem.** Let \(f\) be a hypothetical nontrivial complex Casas–Alvero polynomial of degree \(n\), with deficiency \(\delta=n-M\). Let \(p\) be an odd prime, \(q=p^a\parallel n\), and \(m=n/q\). If
\[
m\bmod p\notin
\{1,2,-1\}\ \cup\
\{x\in\mathbb F_p:x^2-2x-1=0\},
\tag{10}
\]
then
\[
\boxed{\delta\ge3q.}\tag{11}
\]

**Proof.** Suppose \(\delta<3q\). By (1), the quotient \(F\) has deficiency \(\varepsilon\le2\); it is nonmonomial, so \(\varepsilon=1\) or \(2\). If \(\varepsilon=1\), (2) forces \(m\equiv1\pmod p\). If \(\varepsilon=2\), (9) forces \(m\equiv2,-1\), or \(m^2-2m-1\equiv0\pmod p\). This contradicts (10). Hence \(\delta\ge3q\). \(\square\)

The exceptional set in (10) has at most five residues. The theorem is a stronger all-degree prime-power deficiency bound, not a claim that the exceptional residue classes actually lift to characteristic-zero counterexamples.

### Concrete consequences

1. **No degree \(3p^a\) with \(p\) odd.** If \(n=3p^a\) and \(p\ne3\), then \(q=p^a\), \(m=3\), and \(3\) is outside the set (10): \(3\) is not \(1,2,-1\pmod p\), and \(3^2-2\cdot3-1=2\not\equiv0\pmod p\). The theorem would force \(\delta\ge3q=n\), impossible because \(M\ge1\). If \(p=3\), \(n\) is a prime power and the earlier bound \(\delta\ge q=n\) already excludes it. Therefore
   \[
   \boxed{\text{No nontrivial complex CA polynomial has degree }3p^a
          \text{ for any odd prime }p.}
   \]
2. **Large-prime/cofactor range.** If \(m\ge3\) and \(p>m^2\), then none of the exceptional congruences in (10) can hold: \(m\) is not \(1,2,p-1\), and \(0<m^2-2m-1<p\). Thus \(\delta\ge3p^a\). For example, at degree \(4p^a\) with \(p>16\), any hypothetical CA polynomial must have maximum root multiplicity at most \(p^a\).

## 5. Exact symbolic and finite-field audit

The companion script prime_power_quotient_deficiency_two_audit.py checks the two resultant identities (5)–(6) symbolically over \(\mathbb Q[m,a,b]\). It then exhausts all \(a\in\mathbb F_p\), \(b\in\mathbb F_p^\times\), and cofactor residues \(m\in\mathbb F_p\) for
\[
p=3,5,7,11,13,17,19,23,29,31.
\]
For each prime, the realized deficiency-two residue set agrees exactly with (9). The characteristic-two top-two-derivative calculation is separately checked across all four residue classes of \(m\bmod4\). No floating-point calculations are used.

The symbolic identities are the proof certificates; the finite-field enumeration is a hostile regression against missed residue classes. It is not a proof for all primes and is not used as one.

## 6. Remaining obstacle

This refinement does not force a contradiction for all \(n\). It leaves the explicit exceptional cofactor residues in (10), and it does not couple different primes strongly enough to show that a single degree cannot satisfy all their local requirements. It also does not address the multi-interior-root interpolation problem directly.

The next meaningful step is to retain one more \(p\)-adic lift after the quotient has deficiency two, or classify deficiency-three quotients and determine whether the exceptional residue set shrinks further. The repository's hostile characteristic-\(p\) Hasse–CA examples show why one cannot simply assert that the quotient must be monomial when \(p\) is large.
