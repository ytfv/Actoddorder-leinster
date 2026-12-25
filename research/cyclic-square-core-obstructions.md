# Cyclic-square core: arithmetic and abelian-core obstructions

Date: 2026-12-25

## The conditional construction target

The Lean file `Leinster/CyclicSquareTarget.lean` verifies the following
conditional reduction. If an odd-order nonabelian group (B) exists with
[
|B|=r^2+r+1,qquad D(B)=2r^2
]
for an odd prime (r), then
[
B\times C_{r^2}
]
is an odd-order nonabelian Leinster group. The cyclic correction has
[
D(C_{r^2})=1+r+r^2,
]
and
[
(2r^2)(1+r+r^2)=2(r^2+r+1)r^2.
]
Also (gcd(r^2,r^2+r+1)=1), so the normal-subgroup order sum
factors across this direct product.

The Lean development proves the product implication and several
obstructions, but it does not construct (B).

## New necessary condition if the core is abelian

Suppose, for contradiction or reduction, that (B) is abelian and
[
|B|=N=r^2+r+1,qquad D(B)=2r^2.
]
Write (B=\prod_{q\mid N}B_q), where (|B_q|=q^{e_q}). Since every
subgroup of an abelian group splits into its Sylow components,
[
D(B)=\prod_{q\mid N}D(B_q).
]
For each (q), every nontrivial subgroup of the (q)-group (B_q)
has order divisible by (q). Therefore
[
D(B_q)\equiv1\pmod q,qquad D(B_q)\ge1+q^{e_q}>2.
]
In particular, each (D(B_q)) is a divisor of (2r^2).

First, (3\nmid N). If (3\mid N), then (r\equiv1\pmod3), and
writing (r=3k+1) gives
[
N=3(3k^2+3k+1),
]
so (v_3(N)=1). Then (B_3\cong C_3), whence
(D(B_3)=1+3=4). This would make (4\mid D(B)=2r^2), impossible
because (r) is odd.

Now let (q>3) be any prime divisor of (N). Since
[
r^3-1=(r-1)(r^2+r+1)
]
and (r\not\equiv1\pmod q), the multiplicative order of (r)
modulo (q) is exactly (3). The positive divisors of (2r^2)
larger than (2) are (r,r^2,2r,2r^2). Since
(D(B_q)\equiv1\pmod q), it cannot equal (r) or (r^2), as
that would give (r) order (1) or (2) modulo (q). Thus
[
D(B_q)\in\{2r,2r^2\}.
]
It follows that (q\mid 2r-1) or (q\mid2r^2-1). But
[
4N-(2r-1)(2r+3)=7,
]
and, modulo (N), (2r^2-1\equiv-(2r+3)). Hence in either case
(q\mid7), so (q=7).

We have proved that every prime divisor of (N) is (7), and hence
[
oxed{r^2+r+1=7^b.}
]
Moreover (D(B)=D(B_7)=2r^2\equiv1\pmod7), so
(r\equiv2\pmod7). Since (N\equiv3\pmod4), the exponent (b)
is odd. For an odd prime (r\ge3), (N>7), so (b\ge3).

Thus an abelian core is possible only in the very special residual
Diophantine case
[
r\text{ an odd prime},\qquad r\equiv2\pmod7,qquad
r^2+r+1=7^b\quad(b\ge3\text{ odd}).
]
This argument does not yet eliminate that final exponential-Diophantine
case, so it is a reduction rather than a complete abelian-core
impossibility theorem.

## Existing Lean obstructions

The Lean file also proves:

- A core with exactly three normal subgroups cannot meet the target once
  (r\ge5).
- For (r\ge7), the required sum of proper normal subgroup orders is
  greater than two-thirds of the core order. Since every proper subgroup
  of an odd-order group has index at least three, at least seven proper
  normal subgroups are required.

These are useful structural constraints: for \(r\ge7\), the sum of
proper normal subgroup orders is \(r^2-r-1>2|B|/3\). Since every proper
subgroup of an odd-order group has order at most \(|B|/3\), there must be
at least three proper normal subgroups (including the trivial subgroup),
so the core cannot have exactly three normal subgroups.

## Status

The product construction is formally verified conditionally. The core
existence problem remains open in this project. The abelian reduction
above narrows the abelian possibility to a prime-power equation; it does
not provide a nonabelian core or an infinite family.
