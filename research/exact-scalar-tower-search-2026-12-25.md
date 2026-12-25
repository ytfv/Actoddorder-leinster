# Exact bounded search for scalar-action ZM corrections (2026-12-25)

## Family tested

Let (m) be squarefree with every prime divisor (qequiv1pmod3), and let
(H(m,t)=C_mtimes C_{3^t}), where the complement action factors through
(C_3) and is nontrivial on every prime coordinate. The normal-subgroup
formula for this family is

[
D(H(m,t))=sigma(m)sigma(3^{t-1})+3^t m,
]
so
[
rac{D(H(m,t))}{|H(m,t)|}
=1+rac{sigma(m)}mrac{3^t-1}{2cdot3^t}.
]

A coprime cyclic correction (C_n), with (3
mid n), would have to satisfy

[
rac{sigma(n)}n=
rac{2}{
1+rac{sigma(m)}mrac{3^t-1}{2cdot3^t}
}.
]

This is only a search for corrections to this particular scalar-action family.
It is not a necessary condition for an arbitrary odd-order Leinster group.

## Search bounds and method

The search used exact integer arithmetic and reduced rational numbers throughout.

- (mle 1{,}000{,}000), squarefree, with all prime factors among the
  45 primes (q<500) satisfying (qequiv1pmod3).
- (1le tle12).
- (1le nle2{,}000{,}000), with (3
mid n).
- The (m)-enumeration produced 3,994 admissible values and hence 47,928
  ((m,t)) targets.
- The (n)-enumeration contained 1,333,334 eligible integers. For each,
  (sigma(n)) was computed from its exact prime factorisation; its
  abundancy ratio was stored as a reduced rational number. Each target was
  matched by exact rational equality, not floating-point approximation.

## Result

There was exactly one match within these bounds. The first twelve values of
\(t\) were searched in one pass; the range \(13\le t\le20\) was checked in a
separate exact-integer pass. The combined result was:

[
(m,t,n)=(1729,3,833),
qquad 1729=7cdot13cdot19,quad 833=7^2cdot17.
]

For this match,

[
sigma(1729)=2240,qquad
D(H(1729,3))=2240(1+3+9)+27cdot1729=75803,
]
[
|H(1729,3)|=46683,qquad
rac{D(H(1729,3))}{|H(1729,3)|}=rac{75803}{46683}.
]
The correction ratio is
[
rac{sigma(833)}{833}=rac{1026}{833}
=rac{2cdot46683}{75803}.
]

Thus the search recovers the existing candidate and no additional correction
in the stated finite box.

## Interpretation and next search

This does **not** show that the scalar-action family has only one solution:
the correction (n) may exceed the search bound, (m) may exceed the bound
or use larger primes, and (t) may exceed 12. It does show that a fairly
broad small-parameter scan does not immediately reveal a second example.

A more useful next step is to exploit exact prime-adic and multiplicative-order
constraints on
[
b,sigma(n)=a,n
]
for the reduced target (a/b), before extending the brute-force bounds.
The search is not an infinitude proof and should not be described as one.
