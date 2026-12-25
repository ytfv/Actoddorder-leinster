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

## Additional exponent-one parameter boxes

The parameterized search accepts `K P0MAX ELLMAX` as command-line
arguments. Further exact runs, each again recovering no valid hit beyond
Brunault's example, were:

| (k\le K) | (p_0\le P0MAX) | (\ell\le ELLMAX) | parameter pairs | pair checks | integral candidates | valid hits |
|---:|---:|---:|---:|---:|---:|---:|
| (10^6) | (10^4) | 101 | 1,942 | 804,411,588 | 2 | 1 |
| (10^5) | (5\cdot10^4) | 101 | 8,075 | 334,397,212 | 3 | 1 |
| (10^5) | (10^5) | 101 | 15,136 | 626,972,108 | 3 | 1 |
| (10^4) | (10^6) | 1,000 | 154,605 | 665,921,868 | 3 | 1 |
| (10^3) | (10^7) | 1,000 | 1,309,104 | 563,864,276 | 2 | 0 |

In the first four boxes the only valid hit remains Brunault's example. The
additional integral candidates are the same coprimality failures
((\ell,p_0,r,u)=(3,31,5,25)) and
((3,19531,5,15625)): in each, (r\mid u), so the assumed coprime
product formula does not apply. In the last box only these two invalid
integral candidates remain.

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

Exact output at the default bounds:

\`\`\`text
ell_max=101 p0_max=2000 correction_n_max=100000000000000 tested_r_e_k=382094 parameter_checks=8771126 hits=0
\`\`\`

The same program was also run with (p_0\le10^7) and (\ell\le1000):

\`\`\`text
ell_max=1000 p0_max=10000000 correction_n_max=100000000000000 tested_r_e_k=382094 parameter_checks=62881172 hits=0
\`\`\`

Together, the exponent-one and higher-exponent searches cover every odd
cyclic correction (n\le10^{14}) with the required 2-adic parity pattern
for the stated ((\ell,p_0)) bounds. The exponent-one search additionally
covers (u=k^2\le10^{14}) with (r) solved as an integer, so it can include
some total correction orders (ru\) larger than (10^{14}).

## Composite cyclic complements

The same normal-subgroup argument extends from prime complements to
[
F=C_p\rtimes C_m,
]
where (m) is any odd integer dividing (p-1), and the action is faithful
scalar multiplication. The normal subgroups are (1,C_p), and the full
preimages (C_p\rtimes C_d) for (d\mid m), (d>1). Therefore
[
D(F)=1+p\sigma(m).
]
A coprime cyclic correction (C_n) must satisfy
[
\frac{\sigma(n)}n=\frac{2pm}{1+p\sigma(m)}.
]

There are two parity cases:
- If (m) is not a square, then (\sigma(m)) is even and
  (1+p\sigma(m)) is odd. The correction has exactly one odd prime
  exponent, necessarily (1\pmod4).
- If (m) is a square, then (\sigma(m)) is odd and the target has
  2-adic valuation zero. Thus (\sigma(n)) is odd and (n) must be a
  square.

Exact bounded searches gave:

| Case | Bounds | Integral candidates | Valid hits |
|---|---|---:|---:|
| (m) nonsquare, exponent one | (m\le1000, p\le2000, k\le10^6) | 3 | 1 |
| (m) nonsquare, exponent one | (m\le5000, p\le10^4, k\le10^5) | 3 | 1 |
| (m) nonsquare, exponent one | (m\le5000, p\le10^5, k\le10^4) | 4 | 1 |
| (m) nonsquare, exponent one | (m\le10^4, p\le10^6, k\le10^3) | 2 | 0 |
| (m) nonsquare, exponent (e\ge5, e\equiv1\pmod4) | (m\le1000, p\le2000, n\le10^{14}) | 0 | 0 |
| (m) square, correction square | (m\le10^4, p\le10^6, n=k^2\le10^{14}) | 0 | 0 |

Every valid hit in the first three rows is again Brunault's
((m,p,r,k)=(7,127,113,1881)). The extra integral candidates fail
primality or required coprimality. No new group was found.

This extends the bounded investigation from prime complements to small
composite cyclic complements. It still does not prove that all possible
odd-order Leinster groups have this form, nor does it prove infinitude.

This remains a finite parameter search, not a new example and not an
infinitude argument. It does not exclude other Frobenius parameters,
larger (p_0), or more general base groups.
