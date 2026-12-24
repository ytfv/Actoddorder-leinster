# Exact residual arithmetic for the target 450/329

## Scope and status

This note records the next-step arithmetic analysis for the candidate
`450/329`. It is a necessary-condition investigation, not a proof that
`450/329` is attained as an abundancy index and not a proof that it is an
abundancy outlaw.

The exact target is
\[
I(N)=\frac{\sigma(N)}N=\frac{450}{329},\qquad
N=7^a47^bM,\quad \gcd(M,329)=1.
\]
The initial denominator-divisibility property gives \(329\mid N\).
The parity argument gives \(a,b\) even and exactly one odd prime exponent
in the remaining factor.

## Parity argument

Since \(N\) is odd and \(v_2(450/329)=1\), we have
\[
v_2(\sigma(N))=1.
\]
For an odd prime \(p\) and odd exponent \(e\), LTE gives
\[
v_2(\sigma(p^e))=v_2(p+1)+v_2(e+1)-1.
\]
For \(p=7\) this is at least 3, and for \(p=47\) it is at least 4.
Multiplicativity of \(\sigma\) therefore forces \(a,b\) to be even.
For every odd prime power with even exponent, its divisor sum is odd.
Thus exactly one prime exponent in \(M\) is odd. If that prime is \(q\)
and its exponent is \(e\), its local 2-adic valuation must be exactly 1.
The displayed formula then forces
\[
q\equiv1\pmod4,\qquad e\equiv1\pmod4.
\]
So the odd exponent is \(4t+1\), and all other exponents in \(M\) are
even. In particular,
\[
M=q^{4t+1}R^2,\qquad q\equiv1\pmod4,
\]
where \(q\nmid R\). This notation allows other even exponents in \(R^2\).

## Smallest exponent branch

For \(a=b=2\),
\[
I(7^2)=\frac{57}{49},\qquad
I(47^2)=\frac{2257}{2209}.
\]
Dividing the target by these two local abundancy factors gives
\[
\boxed{I(M)=\frac{49350}{42883}},
\qquad 42883=19\cdot37\cdot61.
\]
The fraction is reduced, and therefore \(42883\mid M\). Write
\[
M=42883h,\qquad \sigma(M)=49350h.
\]
The elementary outlaw test does not eliminate this target:
\[
\sigma(42883)=20\cdot38\cdot62=47120<49350.
\]

## Exact p-adic valuation budgets

For each \(p\in\{19,37,61\}\), taking valuations in
\[
42883\,\sigma(M)=49350M
\]
gives
\[
\boxed{v_p(\sigma(M))=v_p(M)-1.}
\]
Since \(\sigma(p^{e_p})\equiv1\pmod p\), the prime-power factor
\(p^{e_p}\) itself contributes nothing to this valuation. By
multiplicativity,
\[
\boxed{
\sum_{\substack{r\mid M\\r\ne p}}
v_p(\sigma(r^{e_r}))=e_p-1.
}
\]
These are exact budgets: contributions from all other prime powers must
sum to precisely \(e_p-1\).

## Multiplicative-order restrictions

For distinct primes \(r,p\), if \(p\mid\sigma(r^e)\), then
\[
p\mid\frac{r^{e+1}-1}{r-1}.
\]
If \(r\equiv1\pmod p\), this forces \(p\mid e+1\).
Otherwise, the multiplicative order \(d=\operatorname{ord}_p(r)\)
satisfies \(d>1\) and \(d\mid e+1\).

For even \(e\), the integer \(e+1\) is odd. Hence the possible
nontrivial orders are the odd divisors greater than one of \(p-1\):

| valuation prime \(p\) | possible nontrivial orders |
|---|---|
| 19 | 3, 9 |
| 37 | 3, 9 |
| 61 | 3, 5, 15 |

The exceptional prime \(q\), with exponent \(4t+1\), must be handled
separately because \(e_q+1\) is even.

If \(d=\operatorname{ord}_p(r)>1\), then LTE gives the exact contribution
\[
v_p(\sigma(r^e))
=v_p(r^d-1)+v_p((e+1)/d).
\]
Thus the three valuation budgets are coupled through the same prime
factors \(r^{e+1}-1\). Any contradiction must use these budgets
simultaneously, not one denominator prime at a time.

## Exponent parity of the denominator primes

The primes 19, 37, and 61 all divide \(M\). Since exactly one prime
exponent in \(M\) is odd, at most one of these three exponents is odd.
More precisely:
- 19 cannot be the distinguished odd-exponent prime because
  \(19\not\equiv1\pmod4\), so \(v_{19}(M)\) is even;
- at least one of 37 and 61 has even exponent;
- if the distinguished prime is neither 37 nor 61, both have even
  exponent.

Equivalently, writing \(M=42883h\), we have \(19\mid h\), and
\(37\mid h\) or \(61\mid h\). This is a consequence of the parity
restriction, not an additional independent hypothesis.

## Lean formalisation status

`Leinster/Abundancy450329.lean` records the exact integer residual
equation, the prime factorisations, coprimality, the denominator divisor
sum, and the failure of the elementary outlaw inequality.

The general p-adic valuation-budget and multiplicative-order arguments
are documented here but are not yet formalised as Lean theorems. In
particular, no theorem asserting existence or nonexistence of a residual
solution is included. The Lean file must not use `sorry`; any unfinished
formalisation should remain an explicit research obligation rather than
being represented as a compiled proof.
