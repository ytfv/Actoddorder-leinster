# Bounded Frobenius parameter search recovers Brunault's known example

Date: 2026-12-25

## Status

This search did **not** discover a new Leinster group. Its only valid hit is
Brunault's already-known odd-order example, which is recorded in
`RESEARCH.md` and has an arithmetic certificate in
`Leinster/BrunaultArithmetic.lean`. The value of this run is an independent
recovery from a broader parameter search and a reproducible record of the
search bounds.

## The recovered example

The hit is
\[
\ell=7,\qquad p_0=127,\qquad r=113,\qquad
u=3^4\cdot11^2\cdot19^2=3,538,161.
\]
The Frobenius factor is
\[
F=C_{127}\rtimes C_7,
\]
with a generator of (C_7) acting by multiplication by (2) modulo (127).
Since (2^7\equiv1\pmod{127}) and (2\not\equiv1\pmod{127}), this action
is faithful. The full group can be written either as
\[
(C_{113}\times F)\times C_u
\]
or, since (113\nmid u), as
\[
F\times C_{399,812,193},\qquad
399,812,193=113u.
\]

The normal subgroups of (F) are (1,C_{127},F), so
\[
D(F)=1+127+889=1017.
\]
Also
\[
\sigma(u)=121\cdot133\cdot381=6,131,433,
\qquad
\sigma(113u)=114\cdot6,131,433=698,983,362.
\]
The already-recorded Brunault arithmetic certificate checks
\[
1017\cdot698,983,362
=2\cdot889\cdot399,812,193
=710,866,079,154.
\]
The group order is (355,433,039,577).

## Search equation

For (B=C_r), (F_0=C_{p_0}\rtimes C_\ell), and a cyclic correction
(C_u), with the three factor orders pairwise coprime, the required
abundancy identity is
\[
(p_0+1+\ell p_0)(r+1)\sigma(u)
=2\ell p_0ru.
\]
Put (C=p_0+1+\ell p_0). An integral (r>1) must satisfy
\[
r=\frac{C\sigma(u)}{2\ell p_0u-C\sigma(u)}.
\]
The reproducible program is
`research/search_frobenius_parameter_family.cpp`. It searches:
- primes (\ell\le101);
- primes (p_0\le2000) with (p_0\equiv1\pmod\ell);
- odd square corrections (u=k^2\le10^{14}), with
  (\gcd(k,\ell p_0)=1).

It checks the divisibility exactly, then requires (r) prime,
(r\equiv1\pmod4), (r\notin\{\ell,p_0\}), and (\gcd(k,r)=1).

## Exact run

```text
INTEGER ell=3 p0=31 r=5 u=25 sigma=31
INTEGER ell=7 p0=127 r=113 u=3538161 sigma=6131433
HIT ell=7 p0=127 r=113 u=3538161 sigma=6131433
ell_primes=25 p0_max=2000 parameter_pairs=456 k_checked=5000000 pair_checks=1878271176 integral_candidates=2 oversize_r=0 valid_hits=1
```

The first integral candidate is invalid because (u=25) shares the prime
(r=5). The only valid hit is Brunault's known example. No integral (r)
larger than 64 bits occurred in the search box.

## Higher odd exponents

For an odd cyclic correction (n), the target ratio has 2-adic valuation
one. Hence exactly one prime exponent in (n) is odd. LTE gives, for odd
prime (r) and odd (e),
\[
v_2(\sigma(r^e))=v_2(r+1)+v_2(e+1)-1.
\]
For this valuation to equal one, both terms on the right must be one:
(r\equiv1\pmod4) and (e\equiv1\pmod4). The (e=1) case is the
search above. The remaining cases have (e=5,9,13,\ldots).

The independent program `research/search_frobenius_higher_odd_exponent.cpp`
searches all (n=r^e k^2\le10^{14}) with (e\ge5), (e\equiv1\pmod4),
(r) prime, (k) odd, and ((k,r)=1), for the same parameter bounds
(\ell\le101), (p_0\le2000). It solves directly for
\[
p_0=\frac{\sigma(n)}{2\ell n-(\ell+1)\sigma(n)}
\]
and checks integrality, primality, (p_0\equiv1\pmod\ell), and the
coprimality conditions.

Exact output:
\`\`\`text
ell_primes=25 p0_max=2000 correction_n_max=100000000000000 odd_exponents_e_ge_5_e1mod4 tested_r_e_k=382094 parameter_checks=8771126 hits=0
\`\`\`

Together, the exponent-one and higher-exponent searches cover every odd
cyclic correction (n\le10^{14}) with the required 2-adic parity pattern
for the stated ((\ell,p_0)) bounds. The exponent-one search additionally
covers (u=k^2\le10^{14}) with (r) solved as an integer, so it can include
some total correction orders (ru\) larger than (10^{14}).

This remains a finite parameter search, not a new example and not an
infinitude argument. It does not exclude other Frobenius parameters,
larger (p_0), or more general base groups.
