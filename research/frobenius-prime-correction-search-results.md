# Exact square-correction screen for the cyclic-prime Frobenius route

Date: 2026-12-25

## Setup and equation

This records an exact bounded arithmetic search for the elementary test case
in `odd-frobenius-factor-review.md`: `ell=3`, `p0=7`, and
`B=C_r`, with (r) prime, (r\ne7), and a cyclic correction (C_u)
coprime to (21r).

The proposed Goursat formula reduces the Leinster condition to

\[
\frac{\sigma(u)}u=\frac{42r}{29(r+1)}.
\]

Parity forces (r\equiv1\pmod4), and forces (sigma(u)) to be odd.
For odd (u), this means (u) is a square. The search below deliberately
uses a larger domain than the valid one: it includes even squares and does
not require (r) to be prime or (1\pmod4). Thus a zero-hit result is
valid for the intended subfamily.

## Eliminating (r) for (r\ne29)

For (r\ne29), solve the equation for (r):

\[
r=\frac{29\sigma(u)}{42u-29\sigma(u)}.
\]

Therefore an integer (r) requires the denominator to be positive and to
divide the numerator. The exceptional value (r=29) has reduced target
(7/5), and is tested separately.

The reproducible program is `research/search_frobenius_square_correction.cpp`.
It writes (u=k^2), factors (k) using a smallest-prime-factor sieve, and
computes (sigma(k^2)) exactly as a product of geometric sums. It checks
all (1\le k\le10^7) with (3\nmid k) and (7\nmid k). For the
exceptional (r=29) test it additionally requires (29\nmid k).

## Exact run

Compiled with:

```sh
g++ -O3 -march=native -std=c++20 research/search_frobenius_square_correction.cpp -o /tmp/frob-square
/tmp/frob-square
```

Output:

```text
k_checked=5714286 integral_r=0 admissible_integer_r=0 exceptional_r29_checked=5517242 exceptional_r29_hits=0
```

Thus, throughout this search box:

- no (u=k^2\le10^{14}) with (3\nmid k), (7\nmid k) gives an
  integral value of (r\ne29);
- no (u=k^2\le10^{14}) with (\gcd(k,3\cdot7\cdot29)=1) satisfies
  the exceptional (r=29) equation (5\sigma(u)=7u).

The nonexceptional screen is stronger than a prime search: it found no
integer (r) at all, before imposing primality, (r\equiv1\pmod4),
or the remaining coprimality conditions.

## Scope

This is an exact finite computation, not a proof for all square (u).
It is also conditional on the Goursat normal-subgroup formula in
`odd-frobenius-factor-review.md), whose full parametrisation still needs
a rigorous proof. It rules out only the (B=C_r), ((\ell,p_0)=(3,7))
test family through correction order (10^{14}); it says nothing about
general (B), other Frobenius parameters, or the infinitude problem.
