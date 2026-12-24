# Bounded search: order-three ZM cores with cyclic corrections

Date: 2026-12-24

## Search question

For a ZM core with complement order 27 and an action of exact order 3,
the normal-subgroup-sum ratio supplied by the ZM divisor formula is

\[
\delta(H(m,3))=1+\frac{13}{27}\frac{\sigma(m)}m.
\]

A cyclic correction of order \(n\), with \(3\nmid n\), would need

\[
\frac{\sigma(n)}n=\frac{2}{\delta(H(m,3))}.
\]

Here \(\sigma(k)\) is the sum of positive divisors.  This is only an
arithmetic necessary condition for the construction; the group-theoretic
normal-subgroup classification and the Goursat splitting argument are
separate obligations.

## Finite search performed

I enumerated all core parameters \(m\le 10,000,000\) whose prime
factorisation uses only primes \(q<1000\) with \(q\equiv1\pmod3\),
and whose prime exponents are at most 2.  For every such \(m\), I computed
the target rational number exactly (using reduced integer fractions).

I separately enumerated every correction order \(n\le500,000\), computed
\(\sigma(n)\) by a divisor-sieve, and indexed the exact reduced ratios
\(\sigma(n)/n\).  I retained only \(n\) not divisible by 3.

The only exact matches in these bounds were:

| core parameter \(m\) | correction order \(n\) | core \(\sigma(m)/m\) | required correction ratio |
|---:|---:|---:|---:|
| 1,729 | 833 | \(320/247\) | \(1026/833\) |
| 87,451 | 69,725 | \(15,888/12,493\) | \(17,298/13,945\) |

The second correction is the product \(C_{25}\times C_{2789}\), since
\(25\) and \(2789\) are coprime and
\(\sigma(25)\sigma(2789)=31\cdot2790=86,490\).  Its order is 69,725
and its abundancy is \(86,490/69,725=17,298/13,945\).

The two resulting total orders are 38,886,939 and 164,633,066,325.



## Complement-exponent extension

I repeated the exact-ratio comparison for complement orders \(3^t\),
for every \(1\le t\le7\), using the same bounded set of \(m\)'s and
odd correction orders \(n\le500,000\) with \(3\nmid n\).  The geometric
factor is now \(\sum_{j=1}^{t}3^{-j}\).  After excluding \(m=1\) (which
does not give a nonabelian core), the counts of exact matches were:

| \(t\) | matches |
|---:|---:|
| 1 | 0 |
| 2 | 0 |
| 3 | 2 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |

Thus the two recorded candidates are the only hits in this expanded
bounded search as well.  This remains a finite computational observation,
not a theorem for all \(t,m,n\).

## What this does and does not establish

- It independently recovers the two exact arithmetic candidates already
  recorded in the Lean project.
- It finds no third candidate in the stated finite search region.
- It is **not** a proof that there are only two candidates globally.
- It is **not** a proof of infinitude, nor a formal Lean certificate of
  the sieve computation.
- The parameter restrictions (prime factors below 1000, exponents at most
  2, core parameter at most 10 million, correction order at most 500,000)
  are explicit and must not be silently widened into a universal claim.

## Next useful attack

The most promising computational extension is to enlarge the correction
search while varying the complement exponent and the action image order,
then formalise any structural pattern that survives.  A proof of
infinitude will require a parameterised construction or a theorem that
forces infinitely many exact correction matches; finite searches alone
cannot supply it.
