# Two-core search with coprime quotient-centre primes (2026-12-25)

## Construction tested

A possible way around the cyclic-correction obstruction is to take two
nonabelian factors whose orders share the prime 3 but whose normal quotients
have centers supported on different primes.

The first factor is
[
A(m,t)=C_m\rtimes C_{3^t},
]
where (m) has only prime factors (q\equiv1\pmod3), and the action factors
through (C_3) without fixed points on any prime coordinate. Its normal
quotient centers are 3-groups, and
[
\delta(A(m,t))=
1+\frac{\sigma(m)}m\frac{1-3^{-t}}2.
]

For the second factor, take
[
B=V\rtimes C_{p^s},\qquad V\cong (C_3)^d,
]
where (p\ne3) is prime and the action factors through (C_p), with no
trivial irreducible constituent. Write (f=\operatorname{ord}_p(3)), and
decompose (V) into isotypic components of the nontrivial irreducible
(\mathbb F_3[C_p])-modules, each of dimension (f), with multiplicities
(k_i). The invariant-subspace order sum is
[
S(V)=\prod_i\Phi_{k_i}(3^f),\qquad
\Phi_k(Q)=\sum_{j=0}^k {k\brack j}_Q Q^j.
]
The normal-subgroup formula gives
[
\delta(B)=1+\frac{S(V)}{3^d}\frac{1-p^{-s}}{p-1}.
]
The normal quotient centers of (B) are p-groups. Thus the Goursat common
quotient between (A(m,t)) and (B) is simultaneously a 3-group and a
p-group, so it is trivial. Their normal-subgroup order sums therefore
multiply, even though both group orders are divisible by 3.

The target equation is exactly
[
\delta(A(m,t))\,\delta(B)=2.
]

## Exact bounded search

The following finite parameter box was checked using reduced rational
arithmetic throughout:

- (5\le p<100), with (p) prime and (f=\operatorname{ord}_p(3));
- all nontrivial irreducible module types, with each multiplicity
  (k_i\in\{0,1,2\}), not all zero;
- (1\le s\le5) and (1\le t\le8);
- (m\le1{,}000{,}000), with every prime factor congruent to 1 modulo 3;
  prime powers were allowed in this (m)-search.

For each (B), its exact rational abundancy determined the required
\(\sigma(m)/m\). The table of all admissible (m\le1{,}000{,}000\) was
computed from exact prime factorizations. There were no matches in this box.

## Scope

This is a promising structural alternative to adjoining a cyclic factor:
the shared 3-part does not by itself obstruct Goursat splitting when the
quotient-centre primes differ. The finite scan found no exact parameter
match, but does not rule out larger (p,s,t,m), higher module
multiplicities, or other module types. No infinite family follows from
this search.
